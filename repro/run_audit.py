#!/usr/bin/env python3
"""Run the clean-room POMDP value-geometry audit and write portable JSON."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.audit import run_all


def convert(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    raise TypeError(f"Cannot JSON encode {type(value)!r}")


if __name__ == "__main__":
    report = run_all()
    root = Path(__file__).resolve().parents[1]
    output = root / "outputs" / "summary.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2, default=convert) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, default=convert))

