#!/usr/bin/env bash
set -euo pipefail

python -m mobile_signing_lab.demo \
  --url "https://example.invalid/api/demo?aid=123456" \
  --body '{"hello":"world"}' \
  --timestamp 1712345678 \
  --pretty
