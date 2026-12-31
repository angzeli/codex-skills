# Shared by the public Bash entry points. Paths are relative to the caller script.
set -o pipefail
repo_root=$(CDPATH= cd -- "$script_dir/.." && pwd -P) || exit 1

valid_name() {
    local LC_ALL=C
    case "$1" in
        ''|*[!a-z0-9-]*|-*|*-|*--*) return 1 ;;
    esac
}

# Convert NUL records to lines only after validating each complete name.
discover() {
    local root=$repo_root/$1 filter=${2:-all} path name failed=0
    find "$root" -mindepth 1 -maxdepth 1 -type d ! -name '.*' -print0 |
        {
            while IFS= read -r -d '' path; do
                name=${path##*/}
                if ! valid_name "$name"; then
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
        if [ ! -d "$repo_root/evals/$name" ]; then
            printf 'error: missing evals/%s for skills/%s\n' "$name" "$name" >&2
            failed=1
        fi
    done <<< "$1"
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        if [ ! -f "$repo_root/skills/$name/SKILL.md" ]; then
            printf 'error: evals/%s has no matching skills/%s/SKILL.md\n' "$name" "$name" >&2
            failed=1
        fi
    done <<< "$2"
    return "$failed"
}
