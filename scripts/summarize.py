#!/usr/bin/env python3
"""Reproduce headline statistics from data/coverage-study.json."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
study = json.loads((root / "data" / "coverage-study.json").read_text())
tot = study["total"]
print(f"Readable contractor websites: {tot['n']:,}")
print(f"Closes by 6 PM (readable hours): {tot['closes_by_6pm']:,} / {tot['hours_readable']:,} ({100*tot['closes_by_6pm']/tot['hours_readable']:.1f}%)")
print(f"Claims 24/7: {tot['claims_24_7']:,} / {tot['n']:,} ({100*tot['claims_24_7']/tot['n']:.1f}%)")
print(f"Mentions answering service: {tot['answering_service']}")
print(f"Names AI phone receptionist: {tot['ai_receptionist']}")
print(f"Promises live human: {tot['human_promise']:,}")
print("\nBy Trade:")
for t in study["byTrade"]:
    p6 = 100 * t["closes_by_6pm"] / t["hours_readable"] if t["hours_readable"] else 0.0
    p24 = 100 * t["claims_24_7"] / t["n"]
    print(f"  {t['label']:18s} n={t['n']:4d} | 24/7={p24:5.1f}% | <=6pm={p6:5.1f}% | ans_svc={t['answering_service']:2d} | ai={t['ai_receptionist']}")
