#!/usr/bin/env bash

set -u

usage() {
    printf 'usage: %s [--dry-run] <skill-name>\n' "${0##*/}" >&2
}

if [ "$#" -eq 1 ] && { [ "$1" = --help ] || [ "$1" = -h ]; }; then
    usage 2>&1
    exit 0
fi

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
. "$script_dir/collection.sh" || exit 1

dry_run=false
skill_name=
for argument in "$@"; do
    case "$argument" in
        --dry-run)
            if [ "$dry_run" = true ]; then usage; exit 2; fi
            dry_run=true
            ;;
        -* )
            usage
            exit 2
            ;;
        *)
            if [ -n "$skill_name" ] || ! valid_name "$argument"; then
                usage
                exit 2
            fi
            skill_name=$argument
            ;;
    esac
done

if [ -z "$skill_name" ]; then
    usage
    exit 2
fi

source_path=$repo_root/skills/$skill_name
install_root=${CODEX_SKILLS_INSTALL_ROOT:-"$HOME/.agents/skills"}
destination=$install_root/$skill_name

"$script_dir/check_skill.sh" "$skill_name" || exit 1

printf 'Source:      %s\n' "$source_path"
printf 'Destination: %s\n' "$destination"

correct_link() {
    [ -L "$destination" ] && [ "$destination" -ef "$source_path" ]
}

if [ "$install_root" -ef "$repo_root/skills" ]; then
    printf 'error: installation root is the runtime source directory: %s\n' "$install_root" >&2
    exit 1
fi

if correct_link; then
    printf 'Already installed with the correct symbolic link\n'
    exit 0
fi

if [ "$dry_run" = true ]; then
    if [ -e "$destination" ] || [ -L "$destination" ]; then
        printf 'DRY RUN: preserve the existing installation as a timestamped backup\n'
    else
        printf 'DRY RUN: create the installation directory if needed\n'
    fi
    printf 'DRY RUN: link the individual skill directory\n'
    exit 0
fi

if [ -e "$install_root" ] && [ ! -d "$install_root" ]; then
    printf 'error: installation root exists but is not a directory: %s\n' "$install_root" >&2
    exit 1
fi
mkdir -p -- "$install_root" || exit 1

backup_path=
if [ -e "$destination" ] || [ -L "$destination" ]; then
    timestamp=$(date '+%Y%m%d-%H%M%S') || exit 1
    backup_path=$destination.backup-$timestamp
    suffix=0
    while [ -e "$backup_path" ] || [ -L "$backup_path" ]; do
        suffix=$((suffix + 1))
        backup_path=$destination.backup-$timestamp-$suffix
    done
    if ! mv -n -- "$destination" "$backup_path" ||
       [ -e "$destination" ] || [ -L "$destination" ] ||
       { [ ! -e "$backup_path" ] && [ ! -L "$backup_path" ]; }; then
        printf 'error: could not back up %s to %s\n' "$destination" "$backup_path" >&2
        exit 1
    fi
    printf 'Preserved existing installation: %s\n' "$backup_path"
fi

if [ -e "$destination" ] || [ -L "$destination" ] ||
   ! ln -s -- "$source_path" "$destination" || ! correct_link; then
    printf 'error: failed to install symbolic link: %s\n' "$destination" >&2
    if [ -n "$backup_path" ]; then
        if [ ! -e "$destination" ] && [ ! -L "$destination" ] &&
           mv -n -- "$backup_path" "$destination" &&
           [ ! -e "$backup_path" ] && [ ! -L "$backup_path" ] &&
           { [ -e "$destination" ] || [ -L "$destination" ]; }; then
            printf 'Restored previous installation after link failure\n' >&2
        else
            printf 'error: check destination %s before recovering backup %s\n' \
                "$destination" "$backup_path" >&2
        fi
    fi
    exit 1
fi

printf 'Installed %s\n' "$skill_name"
