#!/usr/bin/env bash

set -u

usage() {
    printf 'usage: %s [skill-name | --require-checks skill-name]\n' "${0##*/}" >&2
}

if [ "$#" -eq 1 ] && { [ "$1" = --help ] || [ "$1" = -h ]; }; then
    usage 2>&1
    exit 0
fi

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
. "$script_dir/collection.sh" || exit 1

required=false
if [ "${1:-}" = --require-checks ] && [ "$#" -eq 2 ]; then
    required=true
    shift
elif [ "$#" -gt 1 ] || [ "${1:-}" = --require-checks ]; then
    usage
    exit 2
fi

evals_root=$repo_root/evals

if [ "$#" -eq 1 ]; then
    skill_name=$1
    if ! valid_name "$skill_name"; then
        printf 'error: invalid kebab-case skill name: %s\n' "$skill_name" >&2
        exit 2
    fi
    if [ ! -d "$evals_root/$skill_name" ]; then
        printf 'error: evaluation directory not found: evals/%s\n' "$skill_name" >&2
        exit 1
    fi
    check_pairs "$skill_name" "$skill_name" || exit 1
    eval_names=$skill_name
else
    skills=$(discover skills) || exit 1
    eval_names=$(discover evals) || exit 1
    check_pairs "$skills" "$eval_names" || exit 1
fi

if [ -z "$eval_names" ]; then
    printf 'error: no evaluation directories found\n' >&2
    exit 1
fi

failures=0
while IFS= read -r eval_name <&3; do
    check_script=$evals_root/$eval_name/checks.sh
    if [ "$required" = true ] && [ ! -f "$check_script" ]; then
        printf 'error: missing required evals/%s/checks.sh\n' "$eval_name" >&2
        exit 1
    fi
    if [ ! -e "$check_script" ] && [ ! -L "$check_script" ]; then
        printf 'SKIP  %s has no checks.sh\n' "$eval_name"
        continue
    fi

    printf 'RUN   %s\n' "$eval_name"
    if bash "$check_script"; then
        printf 'PASS  %s\n' "$eval_name"
    else
        printf 'FAIL  %s\n' "$eval_name" >&2
        failures=$((failures + 1))
    fi
done 3<<< "$eval_names"

if [ "$failures" -ne 0 ]; then
    printf 'error: %s evaluation suite(s) failed\n' "$failures" >&2
    exit 1
fi

printf 'All available fixture checks passed\n'
