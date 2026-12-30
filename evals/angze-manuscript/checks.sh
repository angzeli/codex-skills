#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 run.py check
python3 -m unittest -q test_campaign
printf '%s\n' 'Offline checks only. Synthetic records carry no behavioural scores.'
