#!/usr/bin/env python3
"""Compatibility entry point that delegates to pentrax.py.

Preserves compatibility for existing integrations while pentrax.py
serves as the primary command-line entry point.
"""

import sys
from pathlib import Path

# Ensure ROOT_DIR in sys.path
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from pentrax import *

if __name__ == "__main__":
    main()
