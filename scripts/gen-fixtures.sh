#!/usr/bin/env sh
# Regenerate web/fixtures/fixtures.json from the Python oracle and stage it.
set -eu
cd "$(dirname "$0")/.."
python oracle/generate_fixtures.py
git add web/fixtures/fixtures.json
echo "fixtures regenerated and staged: web/fixtures/fixtures.json"
