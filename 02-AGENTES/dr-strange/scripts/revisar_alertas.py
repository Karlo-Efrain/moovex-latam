#!/usr/bin/env python3
"""Hook invocado por el scheduler MOOVEX cada 5 minutos."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motor import alertas


if __name__ == "__main__":
    print(json.dumps(alertas.revisar(), ensure_ascii=False))
