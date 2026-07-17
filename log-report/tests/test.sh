#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

# pytest is baked into the environment image (environment/Dockerfile).
pytest /tests/test_outputs.py -rA --json-report --json-report-file=/logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
