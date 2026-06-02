#!/usr/bin/env bash
# Run a single pytest file N times, print row of check marks / crosses.
# Used by `make verify-claim`.

set -u

test_file="${1:?test file path required}"
label="${2:?label string required}"
n="${3:-10}"

printf "%s" "$label"
for ((i=1; i<=n; i++)); do
  if pytest -q "$test_file" >/dev/null 2>&1; then
    printf "  ✓"
  else
    printf "  ✗"
  fi
done
printf "\n"
