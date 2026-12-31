# Datasheet: Crimean Gothic NLP Legacy (`crim1255` / `got`)

## 1. Motivation & Scope
- **Purpose:** Complete, philologically verified, license-audited microcorpus and 5-tokenizer MBA benchmark for **Crimean Gothic** (extinct East Germanic language of Crimea; Glottocode: `crim1255`, subsumed under ISO 639-3: `got`).
- **Primary Source:** Ogier Ghiselin de Busbecq (1589), *Legationis Turcicae Epistolae Quatuor*, Epistola IV (dated 16 Dec 1562), verified verbatim against Richard Loewe (1896), *Die Reste der Germanen am Schwarzen Meere*, pp. 128–130 (Public Domain).
- **Creator:** Maria Contreras / Disentangle Lab (2026).

## 2. Microcorpus Structure (101 Units across 4 Sections)
1. `busbecq_1589_nostratia`: 44 items (articles `tho`/`the`, 40 Germanic-cognate words, `Knauen`, `Knauen tag`).
2. `busbecq_1589_non_congruentia`: 27 items (obscure/non-cognate words and short clauses like `Tzo warthata`, `Ies varthata`, `Ich malthata`).
3. `busbecq_1589_numerals`: 18 numerals (`Ita` 1 through `hazer` 1000).
4. `busbecq_1589_cantilena`: 3-line Crimean Gothic *cantilena* + distinct attested words.

## 3. Methodological Note on Microcorpus Evaluation
Because the entire surviving corpus of Crimean Gothic consists of ~93 unique words, held-out statistical BPE is **degenerate / descriptive only** and is explicitly flagged as such in `tokenization_probe.json`. Zero-shot LLM tokenizer probes (Fertility, Tokens/Char, MBA F1, matched-k random baseline, 95% bootstrap CIs) are evaluated across all locked unique words.

## 4. Provenance & License Audit (`LicenseGate`)
| `source_id` | Edition | License | Exported? |
|---|---|---|---|
| `busbecq_1589_epistola_iv` | Busbecq (1589) / Loewe (1896, pp. 128–130) | Public Domain (1589/1896) | Yes |
| `stearns_1978_crimean_gothic` | MacDonald Stearns, Jr. (1978) | **IN COPYRIGHT** | **Blocked** |
