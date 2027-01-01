#!/usr/bin/env bash

set -u

usage() {
    printf 'usage: %s <skill-name>\n' "${0##*/}" >&2
}

if [ "$#" -eq 1 ] && { [ "$1" = --help ] || [ "$1" = -h ]; }; then
    usage 2>&1
    exit 0
fi

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
. "$script_dir/collection.sh" || exit 1

fail() {
    printf 'error: %s\n' "$1" >&2
    exit 1
}

if [ "$#" -ne 1 ]; then
    usage
    exit 2
fi

skill_name=$1
valid_name "$skill_name" || fail "invalid kebab-case skill name: $skill_name"

skill_root=$repo_root/skills/$skill_name
skill_file=$skill_root/SKILL.md

# Follow relative links one component at a time. Leaving the package and
# returning via a sibling path would still break a standalone installation.
package_target() {
    local dir=$1 rest=$2 part target
    case "$rest" in /*) return 1 ;; esac
    [ -e "$dir/$rest" ] || return 1
    while [ -n "$rest" ]; do
        part=${rest%%/*}
        if [ "$part" = "$rest" ]; then rest=; else rest=${rest#*/}; fi
        case "$part" in
            ''|.) continue ;;
            ..)
                [ "$dir" != "$skill_root" ] || return 1
                dir=${dir%/*}
                continue ;;
        esac
        if [ -L "$dir/$part" ]; then
            target=$(readlink "$dir/$part") || return 1
            case "$target" in /*) return 1 ;; esac
            rest=$target/$rest
        else
            dir=$dir/$part
        fi
    done
    printf '%s\n' "$dir"
}

if [ -L "$skill_root" ]; then
    fail "linked candidate: skills/$skill_name"
fi
if [ ! -f "$skill_file" ]; then
    fail "missing skills/$skill_name/SKILL.md"
fi

find "$skill_root" -type l -print0 | while IFS= read -r -d '' symlink_path; do
    target=$(package_target "$skill_root" "${symlink_path#"$skill_root/"}") ||
        fail "broken or non-local symbolic link: ${symlink_path#"$repo_root/"}"
    case "$symlink_path" in
        "$target"/*) fail "recursive symbolic link: ${symlink_path#"$repo_root/"}" ;;
    esac
done || exit 1

first_line=$(sed -n '1p' "$skill_file")
if [ "$first_line" != '---' ]; then
    fail "skills/$skill_name/SKILL.md must begin with a YAML frontmatter delimiter"
fi

closing_line=$(awk 'NR > 1 && $0 == "---" { print NR; exit }' "$skill_file")
if [ -z "$closing_line" ]; then
    fail "skills/$skill_name/SKILL.md has no closing frontmatter delimiter"
fi

frontmatter=$(sed -n "2,$((closing_line - 1))p" "$skill_file")
if ! printf '%s\n' "$frontmatter" | awk '
    /^[[:space:]]*$/ || /^[[:space:]]*#/ { next }
    /^[A-Za-z0-9_-]+:[[:space:]]*[^[:space:]].*$/ { next }
    { exit 1 }
'; then
    fail "skills/$skill_name/SKILL.md contains malformed or unsupported frontmatter"
fi

name_count=$(printf '%s\n' "$frontmatter" | grep -c '^name:[[:space:]]*' || true)
description_count=$(printf '%s\n' "$frontmatter" | grep -c '^description:[[:space:]]*' || true)
if [ "$name_count" -ne 1 ]; then
    fail "skills/$skill_name/SKILL.md: frontmatter must contain exactly one name field"
fi
if [ "$description_count" -ne 1 ]; then
    fail "skills/$skill_name/SKILL.md: frontmatter must contain exactly one description field"
fi

declared_name=$(printf '%s\n' "$frontmatter" | sed -n 's/^name:[[:space:]]*//p')
case "$declared_name" in
    \"*\") declared_name=${declared_name#\"}; declared_name=${declared_name%\"} ;;
    \'*\') declared_name=${declared_name#\'}; declared_name=${declared_name%\'} ;;
esac
if [ "$declared_name" != "$skill_name" ]; then
    fail "skills/$skill_name/SKILL.md: frontmatter name '$declared_name' does not match directory '$skill_name'"
fi

description=$(printf '%s\n' "$frontmatter" | sed -n 's/^description:[[:space:]]*//p')
case "$description" in
    \"*\") description=${description#\"}; description=${description%\"} ;;
    \'*\') description=${description#\'}; description=${description%\'} ;;
esac
if [ "${#description}" -lt 40 ]; then
    fail "skills/$skill_name/SKILL.md: frontmatter description must be meaningful (at least 40 characters)"
fi
case "$description" in
    *TODO*|*TBD*|*placeholder*) fail "skills/$skill_name/SKILL.md: frontmatter description still contains placeholder text" ;;
esac

find "$skill_root" -type f -print0 | while IFS= read -r -d '' file; do
    if grep -IHnE '(/Users/[^/$[:space:]]+/|/home/[^/$[:space:]]+/|[A-Za-z]:\\Users\\[^\\]+\\)' "$file" >&2; then
        fail "runtime files contain a personal absolute path"
    elif [ "$?" -ne 1 ]; then
        fail "cannot inspect $file"
    fi
done || exit 1

# Read the collection's Markdown link destinations and ATX heading anchors.
# A definition is a dependency even if its label is used on another line.
markdown_records() {
    awk -v mode="$1" '
        function destination(value) {
            sub(/^[[:space:]]+/, "", value)
            if (match(value, /^<[^>]+>/)) print substr(value, 2, RLENGTH - 2)
            else {
                sub(/[[:space:]]+["\047(].*$/, "", value)
                sub(/[[:space:]]+$/, "", value)
                if (value != "") print value
            }
        }
        /^ *(```+|~~~+)/ {
            marker = substr($1, 1, 3)
            if (!fence) fence = marker
            else if (marker == fence) fence = ""
            next
        }
        fence { next }
        mode == "headings" {
            if (!sub(/^ *#+[[:space:]]+/, "")) next
            sub(/[[:space:]]+#+[[:space:]]*$/, "")
            sub(/[[:space:]]+$/, "")
            gsub(/[^[:alnum:]_ -]/, "")
            gsub(/ /, "-")
            base = slug = tolower($0)
            n = 0
            while (slug in seen) slug = base "-" (++n)
            seen[slug] = 1
            print slug
            next
        }
        {
            gsub(/`[^`]*`/, "")
            if (pending || sub(/^ *\[[^]]+\]:[[:space:]]*/, "")) {
                pending = !pending && $0 == ""
                destination($0)
                next
            }
            while (match($0, /\]\([^)]+\)/)) {
                value = substr($0, RSTART + 2, RLENGTH - 3)
                $0 = substr($0, RSTART + RLENGTH)
                destination(value)
            }
        }
    ' "$2"
}

find "$skill_root" -type f -name '*.md' -print0 | while IFS= read -r -d '' markdown_file; do
    links=$(markdown_records links "$markdown_file") || fail "cannot inspect $markdown_file"
    while IFS= read -r reference; do
        case "$reference" in
            ''|http://*|https://*|mailto:*|skill://*|'$'*) continue ;;
        esac
        path=${reference%%#*}
        path=${path%%\?*}
        target=$markdown_file
        if [ -n "$path" ]; then
            target=$(package_target "${markdown_file%/*}" "$path") ||
                fail "broken or non-local reference '$reference' in ${markdown_file#"$repo_root/"}"
        fi
        if [[ "$reference" == *#?* && "$target" == *.md ]]; then
            if ! markdown_records headings "$target" | grep -Fx -- "${reference#*#}" >/dev/null; then
                fail "missing heading '$reference' in ${markdown_file#"$repo_root/"}"
            fi
        fi
    done <<< "$links"
done || exit 1

printf 'PASS %s\n' "$skill_name"
