#!/usr/bin/env python3
"""Numerical diagnostic for section 3a of proof_audit/RH_BRIDGE_RESEARCH.md (not a proof).

Prints 5^m times the lowest eigenvalues of the non-commuting connection operator H_m(theta_m)
with theta_m = c * 5^(-m/2), for several c and levels m = 1..6.

Usage: ET_PATH=<Evgeny-Theorem checkout at the pinned revision> python3 computational/low_spectrum_scaling.py
Needs numpy. Level 6 uses a dense 2190 x 2190 eigenproblem.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem")) / "src"))
from operators.operators import build_su2_bundle  # noqa: E402

K = 8
MAX_LEVEL = int(os.environ.get("RH_BRIDGE_MAX_LEVEL", "6"))
if not 1 <= MAX_LEVEL <= 6:
    raise SystemExit("RH_BRIDGE_MAX_LEVEL must be between 1 and 6")
for c in (0.0, 1.0, 3.0, 10.0):
    print(f"c = {c}: 5^m * lowest {K} eigenvalues, theta_m = c * 5^(-m/2)")
    for m in range(1, MAX_LEVEL + 1):
        h, _ = build_su2_bundle(m, c * 5 ** (-m / 2), commuting=False)
        print(f"  m={m} " + " ".join(f"{x:8.4f}" for x in np.linalg.eigvalsh(h)[:K] * 5 ** m), flush=True)
