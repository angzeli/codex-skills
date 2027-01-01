#!/usr/bin/env bash

set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 "$script_dir/harness/eval.py" validate
python3 -B -m unittest discover -s "$script_dir/harness" -p 'test_*.py'
