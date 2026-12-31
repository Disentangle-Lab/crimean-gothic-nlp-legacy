# Crimean Gothic NLP Legacy (`crim1255` / `got`) — v0.1.0

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

Reproducible computational linguistics microcorpus for **Crimean Gothic** (extinct East Germanic language of Crimea; Glottocode: `crim1255`, ISO 639-3: `got`), verified verbatim against **Ogier Ghiselin de Busbecq's Fourth Turkish Letter (1589)** and **Richard Loewe (1896)**, built on Disentangle Lab's `ainu-nlp-legacy` architecture.

## Contents
- **100% of surviving Crimean Gothic** across 4 sections: `nostratia` (44), `non_congruentia` (27), `numerals` (18), and `cantilena` (3 verse lines + distinct tokens).
- **Five immutable linguistic layers** (`text_original` → `text_translit` → `text_norm` → `morph_seg` → `gloss`), Latin + English glosses, CLDF v1.0, Parquet/HF bundle, and 5-tokenizer MBA probe.

## Quickstart

```bash
python -m src.database.build_db
python -m src.evaluation.splits_and_stats
python -m src.dataset.build_cldf
python -m src.dataset.build_parquet
python -m src.evaluation.tokenization_probe
pytest
```

## License
- **Code & pipeline:** **Apache License 2.0** ([`LICENSE`](LICENSE)).
- **Primary text:** Public Domain (Busbecq 1589 / Loewe 1896); Disentangle Lab curation CC-BY-4.0.
