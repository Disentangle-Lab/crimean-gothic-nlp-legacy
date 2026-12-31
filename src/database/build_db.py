"""Build the multi-layer Crimean Gothic microcorpus database (CSV, JSONL, SQLite)."""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path
from typing import Any

from src.connectors.base import LicenseGate, SourceConnector
from src.connectors.busbecq_1589 import Busbecq1589Connector
from src.database.schema import CSV_COLUMNS, CrimeanGothicUnit

REPO_ROOT = Path(__file__).resolve().parents[2]
DB_DIR = REPO_ROOT / "data" / "database"
DB_CSV = DB_DIR / "crimean_gothic_units.csv"
DB_JSONL = DB_DIR / "crimean_gothic_units.jsonl"
DB_SQLITE = DB_DIR / "crimean_gothic_corpus.sqlite"
DEDUP_REPORT = DB_DIR / "dedup_report.json"


def deduplicate_units(units: list[CrimeanGothicUnit]) -> tuple[list[CrimeanGothicUnit], dict[str, Any]]:
    seen: set[tuple[str, str, str, str]] = set()
    kept: list[CrimeanGothicUnit] = []
    dropped_by_source: dict[str, int] = {}

    for u in units:
        key = (u.dialect, u.doc_id, u.unit_type, u.text_norm)
        if key in seen:
            dropped_by_source[u.source_id] = dropped_by_source.get(u.source_id, 0) + 1
            continue
        seen.add(key)
        kept.append(u)

    return kept, {
        "input_units": len(units),
        "kept_units": len(kept),
        "duplicates_removed": len(units) - len(kept),
        "duplicates_removed_by_source": dropped_by_source,
    }


def _write_sqlite(units: list[CrimeanGothicUnit], sqlite_path: Path) -> None:
    if sqlite_path.exists():
        sqlite_path.unlink()
    conn = sqlite3.connect(sqlite_path)
    try:
        cols_sql = ", ".join(f"{c} INTEGER" if c == "line_num" else f"{c} TEXT" for c in CSV_COLUMNS)
        conn.execute(f"CREATE TABLE units ({cols_sql}, PRIMARY KEY (id))")
        placeholders = ", ".join(["?"] * len(CSV_COLUMNS))
        rows = [tuple(getattr(u, c) for c in CSV_COLUMNS) for u in units]
        conn.executemany(f"INSERT INTO units ({', '.join(CSV_COLUMNS)}) VALUES ({placeholders})", rows)
        conn.execute("CREATE INDEX idx_units_doc ON units(doc_id)")
        conn.commit()
    finally:
        conn.close()


def build_database(connectors: list[SourceConnector] | None = None, out_dir: Path = DB_DIR) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    gate = LicenseGate()
    if connectors is None:
        connectors = [Busbecq1589Connector()]

    raw_units: list[CrimeanGothicUnit] = []
    loaded_by_source: dict[str, int] = {}
    for conn in connectors:
        loaded = conn.load_units()
        loaded_by_source[conn.source_id] = len(loaded)
        raw_units.extend(loaded)

    deduped, dedup_report = deduplicate_units(raw_units)
    redistributable, blocked = gate.filter_redistributable(deduped)

    with (out_dir / "crimean_gothic_units.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for u in deduped:
            writer.writerow(u.model_dump())

    with (out_dir / "crimean_gothic_units.jsonl").open("w", encoding="utf-8") as f:
        for u in deduped:
            f.write(json.dumps(u.model_dump(), ensure_ascii=False) + "\n")

    _write_sqlite(deduped, out_dir / "crimean_gothic_corpus.sqlite")

    summary = {
        "loaded_by_source": loaded_by_source,
        "deduplication": dedup_report,
        "redistributable_units": len(redistributable),
        "license_blocked_units_by_source": blocked,
    }
    (out_dir / "dedup_report.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    print(json.dumps(build_database(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
