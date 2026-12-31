#!/usr/bin/env python3
"""Apply a JSON update spec to data/predictions.csv and data/notes/.

Usage:
  uv run scripts/apply_updates.py /tmp/spec.json

Spec format:
{
  "add":   [ {<csv fields...>, "notes": {"sources": [...], "numbers": "..."}} ],
  "score": [ {"id": "...", "exit_price": "...", "benchmark_exit": "...",
              "lesson": "...", "scored_at": "YYYY-MM-DD HH:MM"} ]
}
Scoring computes stock_return_pct, excess_return_pct and result
(hit / miss / flat when |excess| < 0.5%) from ref_price / benchmark_ref
(leading number of each field). Uses csv.DictReader/DictWriter with the
existing fieldnames. Refuses to add a duplicate id or a duplicate open
ticker+direction.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "predictions.csv"
NOTES = ROOT / "data" / "notes"


def lead(text: str) -> float:
    m = re.search(r"-?\d[\d,]*\.?\d*", text)
    if not m:
        raise ValueError(f"no number in {text!r}")
    return float(m.group(0).replace(",", ""))


def main() -> None:
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    with CSV.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    by_id = {r["id"]: r for r in rows}

    for s in spec.get("score", []):
        r = by_id[s["id"]]
        if r["status"] != "open":
            print("skip (not open):", s["id"])
            continue
        ref, bref = lead(r["ref_price"]), lead(r["benchmark_ref"])
        ex, bex = lead(s["exit_price"]), lead(s["benchmark_exit"])
        sr = (ex / ref - 1) * 100
        br = (bex / bref - 1) * 100
        excess = sr - br
        sign = 1 if r["direction"] == "up" else -1
        if abs(excess) < 0.5:
            result = "flat"
        elif excess * sign > 0:
            result = "hit"
        else:
            result = "miss"
        r.update(status="scored", exit_price=s["exit_price"], benchmark_exit=s["benchmark_exit"],
                 stock_return_pct=f"{sr:.2f}", excess_return_pct=f"{excess:.2f}",
                 result=result, scored_at=s["scored_at"])
        note_path = NOTES / f"{s['id']}.json"
        note = json.loads(note_path.read_text(encoding="utf-8")) if note_path.exists() else {}
        note["lesson"] = s["lesson"]
        note_path.write_text(json.dumps(note, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"scored {s['id']} {r['ticker']} {r['direction']} conf={r['confidence']}: "
              f"stock {sr:+.2f}% bench {br:+.2f}% excess {excess:+.2f}% -> {result}")

    for a in spec.get("add", []):
        if a["id"] in by_id:
            print("skip duplicate id:", a["id"])
            continue
        if any(r["status"] == "open" and r["ticker"] == a["ticker"] and r["direction"] == a["direction"] for r in rows):
            print("skip duplicate open ticker+direction:", a["ticker"], a["direction"])
            continue
        notes = a.pop("notes", None)
        row = {k: a.get(k, "") for k in fields}
        if not row.get("status"):
            row["status"] = "open"
        rows.append(row)
        by_id[row["id"]] = row
        if notes:
            (NOTES / f"{row['id']}.json").write_text(json.dumps(notes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("added", row["id"], row["ticker"], row["direction"])

    with CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
