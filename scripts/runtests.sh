#!/usr/bin/env bash
set -u
LOG_FILE="${1:-test_runs.log}"
{
    echo "=== Test run: $(date '+%Y-%m-%d %H:%M:%S') ==="
    cd ..
    uv run pytest -v
    echo ""
} >> "$LOG_FILE" 2>&1