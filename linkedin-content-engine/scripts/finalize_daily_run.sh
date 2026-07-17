#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DEFAULT_PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PROJECT_DIR="${PROJECT_ROOT:-$DEFAULT_PROJECT_DIR}"
RUN_DATE="${1:-$(TZ=Asia/Kolkata date +%F)}"
exec python3 "$SCRIPT_DIR/audit_daily_run.py" --date "$RUN_DATE" --project "$PROJECT_DIR" --finalize-seen
