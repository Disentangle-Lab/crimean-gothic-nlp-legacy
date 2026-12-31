---
license: cc-by-4.0
task_categories:
  - text-generation
  - translation
language:
  - got
tags:
  - crimean-gothic
  - east-germanic
  - busbecq-1589
  - crimea
  - microcorpus
  - extinct-languages
  - low-resource-nlp
  - cldf
  - disentangle-lab
pretty_name: Crimean Gothic NLP Legacy (Busbecq 1589, crim1255 / got) — v0.1.0
configs:
  - config_name: text
    data_files:
      - split: train
        path: data/text/train.parquet
      - split: test
        path: data/text/test.parquet
  - config_name: annotations
    data_files:
      - split: train
        path: data/annotations/train.parquet
      - split: test
        path: data/annotations/test.parquet
---

# Crimean Gothic NLP Legacy (`crim1255` / `got`) — v0.1.0

Complete philologically verified microcorpus of **Crimean Gothic** (extinct East Germanic language of Crimea), extracted from **Ogier Ghiselin de Busbecq's Fourth Turkish Letter (1589)** as critically edited by Richard Loewe (1896, pp. 128–130), built with Disentangle Lab's reproducible `*-nlp-legacy` architecture.

- **Total license-verified units:** 101 (`train`: 57, `test`: 44) across all 4 sections (`nostratia`, `non_congruentia`, `numerals`, `cantilena`).
- **Code License:** Apache-2.0
- **Data / Annotation License:** Public Domain primary text (1589/1896); CC-BY-4.0 Disentangle Lab curation and morphological segmentation.
