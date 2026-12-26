#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O3 -o count861 count861.c
nice -n 10 ./count861 40 40 | grep -q "^40 1112081 "
python3 verify_independent.py
sha256sum -c SHA256SUMS
echo "RUN PASS"
