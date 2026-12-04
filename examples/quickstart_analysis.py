#!/usr/bin/env python3
"""Standalone zero-dependency quickstart analysis for us-municipal-permit-portals-benchmark."""

import csv
import statistics
from collections import Counter
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / 'data' / 'us-municipal-permit-portals-benchmark.csv'
with CSV_PATH.open(encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

print(f'Loaded {len(rows)} rows from {CSV_PATH.name}')
plats = Counter(r['portal_platform'] for r in rows)
print('Platforms:', dict(plats.most_common()))
val_pct = sum(1 for r in rows if r['supports_valuation'] == 'True') / len(rows) * 100
print(f'Valuation coverage: {val_pct:.1f}%')
