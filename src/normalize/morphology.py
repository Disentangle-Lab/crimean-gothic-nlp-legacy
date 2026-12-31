"""Crimean Gothic (East Germanic) morphological boundary policy and parser."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from typing import Literal

BoundaryType = Literal["clitic", "affix"]
GoldLevel = Literal["full_gold", "partial_gold_clitic", "unsegmented"]


@dataclass(frozen=True)
class MorphSegmentation:
    morph_seg: str
    surface: str
    segments: tuple[str, ...]
    clitic_boundaries: frozenset[int]
    affix_boundaries: frozenset[int]
    all_boundaries: frozenset[int]
    boundary_types: dict[int, BoundaryType]
    n_morphemes: int
    gold_level: GoldLevel


def strip_boundary_markers(text: str) -> str:
    return unicodedata.normalize("NFC", text).replace("=", "").replace("-", "")


def parse_morph_seg(morph_seg: str, explicit_gold_level: GoldLevel | None = None) -> MorphSegmentation:
    seg_nfc = unicodedata.normalize("NFC", morph_seg.strip())
    if not seg_nfc:
        return MorphSegmentation(
            morph_seg="",
            surface="",
            segments=(),
            clitic_boundaries=frozenset(),
            affix_boundaries=frozenset(),
            all_boundaries=frozenset(),
            boundary_types={},
            n_morphemes=0,
            gold_level=explicit_gold_level or "unsegmented",
        )

    segments: list[str] = []
    buf: list[str] = []
    clitic_b: set[int] = set()
    affix_b: set[int] = set()
    b_types: dict[int, BoundaryType] = {}
    char_pos = 0

    for ch in seg_nfc:
        if ch in ("=", "-"):
            if buf:
                segments.append("".join(buf))
                buf = []
            if char_pos > 0:
                if ch == "=":
                    clitic_b.add(char_pos)
                    b_types[char_pos] = "clitic"
                else:
                    affix_b.add(char_pos)
                    b_types[char_pos] = "affix"
        else:
            buf.append(ch)
            char_pos += 1

    if buf:
        segments.append("".join(buf))

    surface = "".join(segments)
    all_b = frozenset(clitic_b | affix_b)

    if explicit_gold_level is not None:
        glevel: GoldLevel = explicit_gold_level
    elif clitic_b and not affix_b:
        glevel = "partial_gold_clitic"
    else:
        glevel = "full_gold"

    return MorphSegmentation(
        morph_seg=seg_nfc,
        surface=surface,
        segments=tuple(segments),
        clitic_boundaries=frozenset(clitic_b),
        affix_boundaries=frozenset(affix_b),
        all_boundaries=all_b,
        boundary_types=b_types,
        n_morphemes=len(segments),
        gold_level=glevel,
    )


def verify_surface_alignment(text_norm: str, morph_seg: str) -> bool:
    norm_surface = strip_boundary_markers(text_norm.strip())
    seg_surface = strip_boundary_markers(morph_seg.strip())
    return bool(norm_surface) and (seg_surface == norm_surface)
