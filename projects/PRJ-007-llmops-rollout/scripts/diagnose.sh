#!/usr/bin/env bash
set -euo pipefail
echo "cwd=$(pwd)"
echo "python=$(python3 --version)"
echo "node=$(node --version)"
ps -eo pid,comm | head
