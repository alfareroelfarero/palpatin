#!/usr/bin/env python3
"""Regenerate the two atlas themes, bilingual cover plates and public evidence map."""
import subprocess
from pathlib import Path
if __name__ == "__main__":
    subprocess.run(["node", str(Path(__file__).with_name("plates.mjs"))], check=True)
