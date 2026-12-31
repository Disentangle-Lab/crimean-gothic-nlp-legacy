"""Pydantic v2 schema for the Crimean Gothic (crim1255 / got) microcorpus."""

from __future__ import annotations

import unicodedata
from typing import Literal

from pydantic import BaseModel, Field, field_validator

DialectId = Literal["crimean_gothic"]
ScriptType = Literal["latin"]
UnitType = Literal["word", "phrase", "clause", "verse_line"]
GlossStatus = Literal["attested", "analysis", "unverified"]
BoundaryGoldLevel = Literal["full_gold", "partial_gold_clitic", "unsegmented"]
ConfidenceLevel = Literal["high", "medium", "low"]


class CrimeanGothicUnit(BaseModel):
    """A single traceable multi-layer Crimean Gothic linguistic unit."""

    id: str = Field(..., min_length=1, description="Unique stable unit ID, e.g., CRG-BUSBECQ-0001")
    source_id: str = Field(..., min_length=1)
    doc_id: str = Field(..., min_length=1)
    line_num: int = Field(..., ge=1)
    dialect: DialectId = Field(default="crimean_gothic")
    period: str = Field(..., min_length=1)
    script_original: ScriptType = Field(default="latin")

    # 5 immutable linguistic layers
    text_original: str = Field(..., min_length=1, description="Layer 1: Diplomatic 1589 Busbecq spelling")
    text_translit: str = Field(..., min_length=1, description="Layer 2: Cleaned NFC diplomatic form")
    text_norm: str = Field(..., min_length=1, description="Layer 3: Versioned NFC normalized surface form")
    morph_seg: str = Field(default="", description="Layer 4: East Germanic morpheme segmentation ('=' clitic, '-' affix/compound)")
    gloss: str = Field(default="", description="Layer 5: English gloss")

    gloss_status: GlossStatus = Field(default="attested")
    boundary_gold_level: BoundaryGoldLevel = Field(default="full_gold")
    gloss_latin: str = Field(default="", description="Original Latin gloss from Busbecq (1589)")
    section: str = Field(default="", description="Letter section: nostratia | non_congruentia | numerals | cantilena")
    unit_type: UnitType = Field(default="word")
    confidence: ConfidenceLevel = Field(default="high")
    rules_version: str = Field(default="1.0.0")

    @field_validator("text_original", "text_translit", "text_norm", "source_id", "doc_id")
    @classmethod
    def _non_empty(cls, v: str) -> str:
        s = v.strip()
        if not s:
            raise ValueError("Field must be non-empty")
        return s

    @field_validator("text_translit", "text_norm", "morph_seg")
    @classmethod
    def _enforce_nfc(cls, v: str) -> str:
        return unicodedata.normalize("NFC", v.strip())


CSV_COLUMNS: list[str] = [
    "id",
    "source_id",
    "doc_id",
    "line_num",
    "dialect",
    "period",
    "script_original",
    "text_original",
    "text_translit",
    "text_norm",
    "morph_seg",
    "gloss",
    "gloss_status",
    "boundary_gold_level",
    "gloss_latin",
    "section",
    "unit_type",
    "confidence",
    "rules_version",
]
