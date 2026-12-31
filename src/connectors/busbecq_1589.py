"""Complete philologically verified Crimean Gothic microcorpus from Busbecq (1589) / Loewe (1896).

Source:
  Ogier Ghiselin de Busbecq (1589), Legationis Turcicae Epistolae Quatuor, Epistola IV
  (dated Frankfurt, 16 December 1562; Paris: Gilles Beys, 1589), verified verbatim
  against Richard Loewe (1896), Die Reste der Germanen am Schwarzen Meere, pp. 128-130.

Contains 100% of the surviving Crimean Gothic attestations across 4 natural letter sections:
  1. `busbecq_1589_nostratia`: 40 Germanic-cognate words + articles (`tho`, `the`) + `Knauen tag`
  2. `busbecq_1589_non_congruentia`: 27 non-cognate/obscure words & short clauses
  3. `busbecq_1589_numerals`: 18 numerals (1-13, 20, 30, 40, 100, 1000)
  4. `busbecq_1589_cantilena`: 3-line Crimean Gothic song (*cantilena*) + attested words
"""

from __future__ import annotations

from src.connectors.base import LicenseGate
from src.database.schema import CrimeanGothicUnit, UnitType
from src.normalize.morphology import verify_surface_alignment
from src.normalize.orthography import CrimeanGothicOrthographyNormalizer

# Tuple format: (section_doc, text_original, morph_seg, gloss_latin, gloss_en, unit_type)
_BUSBECQ_1589_RECORDS: tuple[tuple[str, str, str, str, str, UnitType], ...] = (
    # --- 1. Articles & Nostratia (44 items) ---
    ("nostratia", "tho", "tho", "articulus", "the (article)", "word"),
    ("nostratia", "the", "the", "articulus", "the (article)", "word"),
    ("nostratia", "Broe", "broe", "Panis", "bread", "word"),
    ("nostratia", "Plut", "plut", "Sanguis", "blood", "word"),
    ("nostratia", "Stul", "stul", "Sedes", "seat / stool", "word"),
    ("nostratia", "Hus", "hus", "Domus", "house", "word"),
    ("nostratia", "Wingart", "win-gart", "Vitis", "vine / vineyard", "word"),
    ("nostratia", "Reghen", "reghen", "Pluvia", "rain", "word"),
    ("nostratia", "Bruder", "brud-er", "Frater", "brother", "word"),
    ("nostratia", "Schuuester", "schuues-ter", "Soror", "sister", "word"),
    ("nostratia", "Alt", "alt", "Senex", "old", "word"),
    ("nostratia", "Wintch", "wintch", "Ventus", "wind", "word"),
    ("nostratia", "Siluir", "siluir", "Argentum", "silver", "word"),
    ("nostratia", "Goltz", "goltz", "Aurum", "gold", "word"),
    ("nostratia", "Kor", "kor", "Triticum", "wheat / grain", "word"),
    ("nostratia", "Salt", "salt", "Sal", "salt", "word"),
    ("nostratia", "Fisct", "fisct", "Piscis", "fish", "word"),
    ("nostratia", "Hoef", "hoef", "Caput", "head", "word"),
    ("nostratia", "Thurn", "thurn", "Porta", "door / gate", "word"),
    ("nostratia", "Stern", "stern", "Stella", "star", "word"),
    ("nostratia", "Sune", "sun-e", "Sol", "sun", "word"),
    ("nostratia", "Mine", "min-e", "Luna", "moon", "word"),
    ("nostratia", "Tag", "tag", "Dies", "day", "word"),
    ("nostratia", "Oeghene", "oeghen-e", "Oculi", "eyes", "word"),
    ("nostratia", "Bars", "bars", "Barba", "beard", "word"),
    ("nostratia", "Handa", "hand-a", "Manus", "hand", "word"),
    ("nostratia", "Boga", "bog-a", "Arcus", "bow", "word"),
    ("nostratia", "Miera", "mier-a", "Formica", "ant", "word"),
    ("nostratia", "Rinck", "rinck", "Annulus", "ring", "word"),
    ("nostratia", "Ringo", "ring-o", "Annulus", "ring (variant)", "word"),
    ("nostratia", "Brunna", "brunn-a", "Fons", "spring / well", "word"),
    ("nostratia", "Waghen", "waghen", "Currus", "wagon / cart", "word"),
    ("nostratia", "Apel", "apel", "Pomum", "apple", "word"),
    ("nostratia", "Schieten", "schiet-en", "Mittere sagittam", "to shoot an arrow", "word"),
    ("nostratia", "Schlipen", "schlip-en", "Dormire", "to sleep", "word"),
    ("nostratia", "Kommen", "komm-en", "Venire", "to come", "word"),
    ("nostratia", "Singhen", "singh-en", "Canere", "to sing", "word"),
    ("nostratia", "Lachen", "lach-en", "Ridere", "to laugh", "word"),
    ("nostratia", "Criten", "crit-en", "Flere", "to weep / cry", "word"),
    ("nostratia", "Geen", "ge-en", "Ire", "to go", "word"),
    ("nostratia", "Breen", "bre-en", "Assare", "to roast", "word"),
    ("nostratia", "Schuualth", "schuual-th", "Mors", "death", "word"),
    ("nostratia", "Knauen", "knau-en", "Bonum", "good", "word"),
    ("nostratia", "Knauen tag", "", "Bonus dies", "good day", "phrase"),

    # --- 2. Non Congruentia & Short Clauses (27 items) ---
    ("non_congruentia", "Iel", "iel", "Vita sive sanitas", "life or health", "word"),
    ("non_congruentia", "Ieltsch", "iel-tsch", "Vivus sive sanus", "alive or healthy", "word"),
    ("non_congruentia", "Iel vburt", "", "Sit sanum", "may it be well", "clause"),
    ("non_congruentia", "Marzus", "marz-us", "Nuptiae", "wedding", "word"),
    ("non_congruentia", "Schuos", "schuos", "Sponsa", "bride", "word"),
    ("non_congruentia", "Statz", "statz", "Terra", "earth / land", "word"),
    ("non_congruentia", "Ada", "ad-a", "Ovum", "egg", "word"),
    ("non_congruentia", "Ano", "an-o", "Gallina", "hen", "word"),
    ("non_congruentia", "Telich", "tel-ich", "Stultus", "foolish", "word"),
    ("non_congruentia", "Stap", "stap", "Capra", "goat", "word"),
    ("non_congruentia", "Gadeltha", "gadel-tha", "Pulchrum", "beautiful", "word"),
    ("non_congruentia", "Atochta", "atoch-ta", "Malum", "bad / evil", "word"),
    ("non_congruentia", "Wichtgata", "wicht-gata", "Album", "white", "word"),
    ("non_congruentia", "Mycha", "mych-a", "Ensis", "sword", "word"),
    ("non_congruentia", "Baar", "baar", "Puer", "boy", "word"),
    ("non_congruentia", "Ael", "ael", "Lapis", "stone", "word"),
    ("non_congruentia", "Menus", "men-us", "Caro", "flesh / meat", "word"),
    ("non_congruentia", "Rintsch", "rintsch", "Mons", "mountain", "word"),
    ("non_congruentia", "Fers", "fers", "Vir", "man", "word"),
    ("non_congruentia", "Lista", "list-a", "Parum", "too little", "word"),
    ("non_congruentia", "Schediit", "schediit", "Lux", "light", "word"),
    ("non_congruentia", "Borrotsch", "borrotsch", "Voluntas", "will / wish", "word"),
    ("non_congruentia", "Cadariou", "cadariou", "Miles", "soldier", "word"),
    ("non_congruentia", "Kilemschkop", "kilem-schkop", "Ebibe calicem", "drink up the cup", "word"),
    ("non_congruentia", "Tzo warthata", "", "Tu fecisti", "thou didst", "clause"),
    ("non_congruentia", "Ies varthata", "", "Ille fecit", "he did", "clause"),
    ("non_congruentia", "Ich malthata", "", "Ego dico", "I say", "clause"),

    # --- 3. Numerals 1-1000 (18 items) ---
    ("numerals", "Ita", "ita", "Unus (1)", "one (1)", "word"),
    ("numerals", "tua", "tua", "Duo (2)", "two (2)", "word"),
    ("numerals", "tria", "tria", "Tres (3)", "three (3)", "word"),
    ("numerals", "fyder", "fyder", "Quattuor (4)", "four (4)", "word"),
    ("numerals", "fyuf", "fyuf", "Quinque (5)", "five (5)", "word"),
    ("numerals", "seis", "seis", "Sex (6)", "six (6)", "word"),
    ("numerals", "sevene", "seven-e", "Septem (7)", "seven (7)", "word"),
    ("numerals", "athe", "ath-e", "Octo (8)", "eight (8)", "word"),
    ("numerals", "nyne", "nyn-e", "Novem (9)", "nine (9)", "word"),
    ("numerals", "thiine", "thiin-e", "Decem (10)", "ten (10)", "word"),
    ("numerals", "thiinita", "thiin-ita", "Undecim (11)", "eleven (11)", "word"),
    ("numerals", "thunetua", "thune-tua", "Duodecim (12)", "twelve (12)", "word"),
    ("numerals", "thunetria", "thune-tria", "Tredecim (13)", "thirteen (13)", "word"),
    ("numerals", "stega", "steg-a", "Viginti (20)", "twenty (20)", "word"),
    ("numerals", "treithyen", "trei-thyen", "Triginta (30)", "thirty (30)", "word"),
    ("numerals", "furdeithien", "furdei-thien", "Quadraginta (40)", "forty (40)", "word"),
    ("numerals", "sada", "sada", "Centum (100)", "hundred (100)", "word"),
    ("numerals", "hazer", "hazer", "Mille (1000)", "thousand (1000)", "word"),

    # --- 4. Cantilena (3 verse lines + distinct attested forms) ---
    ("cantilena", "Wara wara ingdolou", "", "Cantilena line 1 (untranslated by Busbecq)", "Cantilena line 1 (untranslated)", "verse_line"),
    ("cantilena", "Scu te gira Galtzou", "", "Cantilena line 2 (untranslated by Busbecq)", "Cantilena line 2 (untranslated)", "verse_line"),
    ("cantilena", "Hæmisclep dorbiza ea", "", "Cantilena line 3 (untranslated by Busbecq)", "Cantilena line 3 (untranslated)", "verse_line"),
    ("cantilena", "wara", "wara", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "ingdolou", "ingdolou", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "scu", "scu", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "gira", "gira", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "Galtzou", "galtzou", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "Hæmisclep", "haemisclep", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "dorbiza", "dorbiza", "Cantilena token", "untranslated (cantilena)", "word"),
    ("cantilena", "warthata", "wartha-ta", "fecisti (from Tzo warthata)", "didst (2sg/3sg pret.)", "word"),
    ("cantilena", "malthata", "maltha-ta", "dico (from Ich malthata)", "say / spoke", "word"),
)


class Busbecq1589Connector:
    """Load the complete philologically verified Crimean Gothic microcorpus (Busbecq 1589)."""

    source_id: str = "busbecq_1589_epistola_iv"

    def __init__(self, normalizer: CrimeanGothicOrthographyNormalizer | None = None) -> None:
        self.normalizer = normalizer or CrimeanGothicOrthographyNormalizer()
        self.gate = LicenseGate()
        self.meta = self.gate.get(self.source_id)

    def load_units(self) -> list[CrimeanGothicUnit]:
        units: list[CrimeanGothicUnit] = []
        sec_counters: dict[str, int] = {}

        for idx, (section, orig, mseg, gloss_lat, gloss_en, utype) in enumerate(_BUSBECQ_1589_RECORDS, start=1):
            norm_res = self.normalizer.normalize(orig, orthography_system=self.meta.orthography_system)
            if utype == "word" and mseg:
                assert verify_surface_alignment(norm_res.text_norm, mseg), f"Mismatch: {norm_res.text_norm} vs {mseg}"

            doc_id = f"busbecq_1589_{section}"
            sec_counters[doc_id] = sec_counters.get(doc_id, 0) + 1

            units.append(
                CrimeanGothicUnit(
                    id=f"CRG-BUSBECQ-{idx:04d}",
                    source_id=self.source_id,
                    doc_id=doc_id,
                    line_num=sec_counters[doc_id],
                    dialect="crimean_gothic",
                    period="1560-1589",
                    script_original="latin",
                    text_original=orig,
                    text_translit=norm_res.text_translit,
                    text_norm=norm_res.text_norm,
                    morph_seg=mseg,
                    gloss=gloss_en,
                    gloss_status="unverified" if "untranslated" in gloss_en else "attested",
                    boundary_gold_level="full_gold" if mseg else "unsegmented",
                    gloss_latin=gloss_lat,
                    section=section,
                    unit_type=utype,
                    confidence="high" if section != "cantilena" else "medium",
                    rules_version=norm_res.rules_version,
                )
            )

        return units
