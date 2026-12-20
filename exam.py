#!/usr/bin/env python3
"""Stable entry point for Killercoda and previously published setup instructions."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    engine = Path(__file__).resolve().parent / "engine"
    sys.path.insert(0, str(engine))
    runpy.run_path(str(engine / "exam.py"), run_name="__main__")
