#!/usr/bin/env sh
# Full verification: pytest (oracle + fixtures_match) and Playwright UI tests.
set -eu
cd "$(dirname "$0")/.."
python -m pytest
npx playwright test
