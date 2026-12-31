#!/usr/bin/env bash

set -u

usage() {
    printf 'usage: %s [--dry-run]\n' "${0##*/}" >&2
}

if [ "$#" -eq 1 ] && { [ "$1" = --help ] || [ "$1" = -h ]; }; then
    usage 2>&1
    exit 0
fi

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
. "$script_dir/collection.sh" || exit 1

if [ "$#" -gt 1 ]; then
    usage
    exit 2
fi
if [ "$#" -eq 1 ]; then
    if [ "$1" != '--dry-run' ]; then
        usage
        exit 2
    fi
fi

skills=$(discover skills) || exit 1

if [ -z "$skills" ]; then
    printf 'error: no valid skill directories found\n' >&2
    exit 1
fi

# Preflight every candidate before creating the first link.
evals=$(discover evals) || exit 1
check_pairs "$skills" "$evals" || exit 1
install_root=${CODEX_SKILLS_INSTALL_ROOT:-"$HOME/.agents/skills"}
while IFS= read -r skill_name; do
    check_install_destination "$install_root" "$skill_name" || exit 1
    "$script_dir/check_skill.sh" "$skill_name" >/dev/null || exit 1
done <<< "$skills"

failures=0
while IFS= read -r skill_name; do
    printf 'INSTALL %s\n' "$skill_name"
    if "$script_dir/install_skill.sh" "$@" "$skill_name"; then
        printf 'PASS    %s\n' "$skill_name"
    else
        printf 'FAIL    %s\n' "$skill_name" >&2
        failures=$((failures + 1))
    fi
done <<< "$skills"

if [ "$failures" -ne 0 ]; then
    printf 'error: %s skill installation(s) failed\n' "$failures" >&2
    exit 1
fi

printf 'All skill installations completed successfully\n'
