#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
python3 -B -m unittest -v test_contracts
