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
skills=$(discover skills installable) || exit 1
if [ -n "$skills" ]; then
    printf '%s\n' "$skills"
fi
