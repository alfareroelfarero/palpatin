#!/usr/bin/env python3
"""Replay local EWTAR 2.0 finite checks without modifying the source snapshot."""
from __future__ import annotations

import io
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent

def main() -> int:
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(HERE), pattern="test_*.py")
    outcome = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    checks = {"unit_cases": outcome.testsRun, "failures": len(outcome.failures),
              "errors": len(outcome.errors), "skipped": len(outcome.skipped)}
    if not outcome.wasSuccessful() or outcome.skipped:
        print(stream.getvalue(), file=sys.stderr)
        return 1
    for name, args in (
        ("alternative_controls", ["alternative_controls.py"]),
        ("integration_check", ["integration_check.py"]),
        ("frozen_benchmark_replay", ["benchmark.py", "--check"]),
    ):
        result = subprocess.run([sys.executable, "-B", "-W", "error", *args],
                                cwd=HERE, capture_output=True, text=True, timeout=180)
        if result.returncode:
            print(result.stdout + result.stderr, file=sys.stderr)
            return 1
        checks[name] = "PASS"
    print(json.dumps({"status": "PASS", **checks, "scope": "finite synthetic, local, no external blind validation"}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
