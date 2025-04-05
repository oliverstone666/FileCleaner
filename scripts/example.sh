#!/usr/bin/env bash
set -euo pipefail

# Example usage: list 10 largest files under CWD as JSON
python3 -m src.cli . --mode largest --limit 10 --json || true

