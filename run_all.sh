#!/bin/sh
# Runs all checks; exit code 0 only if every one passes. Needs python3 with mpmath. PYTHON=... selects the interpreter.
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}; mkdir -p logs; bad=0
for p in check_constants check_embedding check_lower; do
  "$PY" -B "src/$p.py" > "logs/$p.log" 2>&1; rc=$?
  tail -1 "logs/$p.log" | sed "s/^/$p: /"
  if [ $rc -ne 0 ] || ! grep -q "^ALL CHECKS PASSED" "logs/$p.log"; then echo "$p FAILED (exit code $rc)"; bad=1; fi
done
[ $bad -eq 0 ] && echo "run_all: everything passed"
exit $bad
