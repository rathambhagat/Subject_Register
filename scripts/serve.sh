#!/usr/bin/env sh
# Serve web/ at http://localhost:8000 (override port with: ./scripts/serve.sh 8080).
# Uses scripts/serve.py (stdlib only) so parallel test workers get a large accept backlog.
set -eu
cd "$(dirname "$0")/.."
exec python scripts/serve.py "${1:-8000}"
