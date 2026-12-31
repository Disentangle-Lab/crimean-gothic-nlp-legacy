"""End-to-end verification tests for Crimean Gothic NLP Legacy (crim1255 / got)."""

from __future__ import annotations

import json
import sqlite3
import unicodedata
from pathlib import Path

import pyarrow.parquet as pq
import pytest

from src.connectors.base import LicenseGate
from src.connectors.busbecq_1589 import Busbecq1589Connector
from src.database.build_db import build_database, deduplicate_units
from src.database.schema import CrimeanGothicUnit
from src.dataset.build_cldf import build_cldf
from src.dataset.build_parquet import build_parquet
from src.evaluation.splits_and_stats import build_splits_and_stats
from src.normalize.morphology import parse_morph_seg, verify_surface_alignment
from src.normalize.orthography import CrimeanGothicOrthographyNormalizer

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_license_gate_blocks_stearns_and_allows_busbecq() -> None:
    gate = LicenseGate()
    assert gate.is_redistributable("busbecq_1589_epistola_iv") is True
    assert gate.is_redistributable("stearns_1978_crimean_gothic") is False
    with pytest.raises(KeyError):
        gate.get("unregistered_crg_source")


def test_orthography_normalizer_expands_ligature_and_preserves_original() -> None:
    norm = CrimeanGothicOrthographyNormalizer()
    r1 = norm.normalize("Hæmisclep", orthography_system="busbecq_1589_latin")
    assert r1.text_original == "Hæmisclep"
    assert r1.text_norm == "haemisclep"
    assert unicodedata.is_normalized("NFC", r1.text_norm)


def test_connector_loads_complete_busbecq_microcorpus() -> None:
    units = Busbecq1589Connector().load_units()
    assert len(units) >= 95
    sections = {u.section for u in units}
    assert sections == {"nostratia", "non_congruentia", "numerals", "cantilena"}
    words = [u for u in units if u.unit_type == "word"]
    assert all(verify_surface_alignment(u.text_norm, u.morph_seg) for u in words)
    p = parse_morph_seg("win-gart")
    assert p.n_morphemes == 2 and p.affix_boundaries == frozenset({3})


def test_deduplication_in_doc_only() -> None:
    u1 = CrimeanGothicUnit(
        id="CRG-T-1",
        source_id="busbecq_1589_epistola_iv",
        doc_id="doc_a",
        line_num=1,
        period="1560-1589",
        text_original="Broe",
        text_translit="Broe",
        text_norm="broe",
        morph_seg="broe",
        gloss="bread",
    )
    u2 = u1.model_copy(update={"id": "CRG-T-2", "line_num": 2})
    u3 = u1.model_copy(update={"id": "CRG-T-3", "doc_id": "doc_b"})
    kept, report = deduplicate_units([u1, u2, u3])
    assert len(kept) == 2 and report["duplicates_removed"] == 1


def test_full_pipeline_zero_leakage_and_exports(tmp_path: Path) -> None:
    db_dir = tmp_path / "db"
    summary = build_database(out_dir=db_dir)
    assert summary["redistributable_units"] >= 95
    assert summary["license_blocked_units_by_source"] == {}

    csv_path = db_dir / "crimean_gothic_units.csv"
    sqlite_path = db_dir / "crimean_gothic_corpus.sqlite"
    conn = sqlite3.connect(sqlite_path)
    try:
        n_sql = conn.execute("SELECT COUNT(*) FROM units").fetchone()[0]
    finally:
        conn.close()
    assert n_sql == summary["deduplication"]["kept_units"]

    stats_path = tmp_path / "stats.json"
    splits_path = tmp_path / "splits.json"
    stats, splits = build_splits_and_stats(csv_path=csv_path, stats_out=stats_path, splits_out=splits_path)
    assert stats["morph_audit"]["mismatches"] == 0
    for d_name, d_payload in splits["dialects"].items():
        assert set(d_payload["train_doc_ids"]).isdisjoint(set(d_payload["test_doc_ids"])), f"Leak in {d_name}"

    cldf_dir = tmp_path / "cldf"
    cldf_res = build_cldf(csv_path=csv_path, out_dir=cldf_dir)
    assert cldf_res["exported_examples"] == n_sql

    hf_dir = tmp_path / "hf_repo"
    pq_res = build_parquet(csv_path=csv_path, splits_path=splits_path, out_dir=hf_dir)
    assert pq_res["text_train"] + pq_res["text_test"] == n_sql
    assert len(pq.read_table(hf_dir / "data" / "text" / "train.parquet")) == pq_res["text_train"]


def test_production_artifacts_exist() -> None:
    assert (REPO_ROOT / "data" / "database" / "crimean_gothic_units.csv").exists()
    assert (REPO_ROOT / "data" / "processed" / "cldf" / "examples.csv").exists()
    assert (REPO_ROOT / "data" / "processed" / "hf_repo" / "data" / "text" / "train.parquet").exists()
    probe = REPO_ROOT / "data" / "processed" / "tokenization_probe.json"
    if probe.exists():
        data = json.loads(probe.read_text(encoding="utf-8"))
        assert data["audit"]["locked_unique_words"] >= 85
