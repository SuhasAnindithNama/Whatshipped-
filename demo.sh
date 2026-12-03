#!/usr/bin/env bash
# Runs whatshipped against a public repo and writes an HTML report (needs git and Python 3.10+).
set -euo pipefail
pip install -q -r requirements.txt
tmp=$(mktemp -d)
git clone -q --depth 100 https://github.com/pallets/click "$tmp/click"
python -m whatshipped --local "$tmp/click" --limit 60 --repo-url https://github.com/pallets/click --format html --out report.html
echo "Wrote report.html"
