#!/usr/bin/env bash

set -u
if [ "$#" -eq 1 ] && { [ "$1" = --help ] || [ "$1" = -h ]; }; then
    printf 'usage: %s\n' "${0##*/}"
    exit 0
elif [ "$#" -ne 0 ]; then
    printf 'usage: %s\n' "${0##*/}" >&2
    exit 2
fi

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
. "$script_dir/collection.sh" || exit 1
failed=0
skills=$(discover skills) || exit 1
evals=$(discover evals) || exit 1
check_pairs "$skills" "$evals" || failed=1

count=0
while IFS= read -r skill_name; do
    [ -n "$skill_name" ] || continue
    count=$((count + 1))
    "$script_dir/check_skill.sh" "$skill_name" || failed=1
done <<< "$skills"

if [ "$count" -eq 0 ]; then
    printf 'error: no skill directories found\n' >&2
    exit 1
fi
[ "$failed" -eq 0 ] || exit 1
printf 'All %s skill(s) passed validation\n' "$count"
