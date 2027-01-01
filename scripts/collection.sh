# Shared by the public Bash entry points. Paths are relative to the caller script.
set -o pipefail
repo_root=$(CDPATH= cd -- "$script_dir/.." && pwd -P) || exit 1

valid_name() {
    local LC_ALL=C
    case "$1" in
        ''|*[!a-z0-9-]*|-*|*-|*--*) return 1 ;;
    esac
}

# Check the nearest existing ancestor before mkdir, including for previews.
check_install_destination() {
    local root=$1 name=$2 parent=$1
    case "$parent" in /*) ;; *) parent=$PWD/$parent ;; esac
    while [ ! -d "$parent" ]; do
        if [ -e "$parent" ] || [ -L "$parent" ] || [ "${parent##*/}" = .. ]; then
            printf 'error: cannot resolve installation root: %s\n' "$root" >&2
            return 1
        fi
        parent=$(dirname -- "$parent") || return 1
    done
    parent=$(CDPATH= cd -P -- "$parent" && pwd -P) || return 1
    while [ "$parent" != / ]; do
        if [ "$parent" -ef "$repo_root/skills" ] || [ "$parent" -ef "$repo_root/evals" ]; then
            printf 'error: installation root overlaps runtime source or evaluations: %s\n' "$root" >&2
            return 1
        fi
        parent=${parent%/*}
        [ -n "$parent" ] || break
    done

    # A conflicting directory must never move the checkout into a backup.
    if [ -d "$root/$name" ] && [ ! -L "$root/$name" ]; then
        parent=$(CDPATH= cd -P -- "$root/$name" && pwd -P) || return 1
        case "$repo_root/" in
            "$parent/"*)
                printf 'error: destination contains the checkout: %s\n' "$parent" >&2
                return 1 ;;
        esac
    fi
}

# Convert NUL records to lines only after validating each complete name.
discover() {
    local root=$repo_root/$1 filter=${2:-all} path name failed=0
    find "$root" -mindepth 1 -maxdepth 1 ! -name '.*' \( -type d -o -type l \) -print0 |
        {
            while IFS= read -r -d '' path; do
                name=${path##*/}
                if [ -L "$path" ]; then
                    # Never skip a linked suite or follow it into another checkout.
                    if [ -d "$path" ] || [ ! -e "$path" ]; then
                        printf 'error: linked candidate: %q\n' "$1/$name" >&2
                        failed=1
                    fi
                elif ! valid_name "$name"; then
                    printf 'error: invalid kebab-case directory: %q\n' "$1/$name" >&2
                    failed=1
                elif [ "$filter" = all ] || [ -f "$path/SKILL.md" ]; then
                    printf '%s\n' "$name" || exit 1
                fi
            done
            exit "$failed"
        } | LC_ALL=C sort
}

check_pairs() {
    local name failed=0
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        if [ ! -d "$repo_root/evals/$name" ] || [ -L "$repo_root/evals/$name" ]; then
            printf 'error: missing or linked evals/%s for skills/%s\n' "$name" "$name" >&2
            failed=1
        fi
    done <<< "$1"
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        if [ ! -f "$repo_root/skills/$name/SKILL.md" ] || [ -L "$repo_root/skills/$name" ]; then
            printf 'error: evals/%s has no matching skills/%s/SKILL.md\n' "$name" "$name" >&2
            failed=1
        fi
    done <<< "$2"
    return "$failed"
}
