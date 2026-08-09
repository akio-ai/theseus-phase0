# Codex Engineering Tasks

> **Official state document.** Created 2026-08-06 under [`D-2026-08-06-06`](DECISIONS.md).
>
> This is the queue for **pipeline, matcher, mapping and canonical implementation defects**.
> Everything here was found by Producer Research and is **already recorded and already measured**
> in [`CURRENT_STATE.md`](CURRENT_STATE.md) and [`NEXT_ACTIONS.md`](NEXT_ACTIONS.md).
>
> 🔴 **Research does not work these items and does not investigate them further.** When a batch
> encounters one naturally, it appends a line here and moves on. Nothing in this file blocks a
> dossier, and nothing in this file blocks the Research Layer from reaching completion under
> [`D-2026-08-06-05`](DECISIONS.md).
>
> **Nothing here is authorised to execute.** Canonical writes, `REGISTER.md` adjudication and
> schema migrations remain Akio / CTO calls. This file states *what is broken and where the
> evidence is*, not *what to change*.

## How to read a row

| Field | Meaning |
|---|---|
| **Layer** | `parser` · `matcher` · `store` · `canonical` · `schema` — where the defect lives |
| **Measured** | The number is counted, not estimated. The source of the count is named |
| **Evidence** | Section of `NEXT_ACTIONS.md` / `CURRENT_STATE.md` holding the worked example |
| **Blocked on** | What must be decided before code can be written |

Artifacts referenced below, by absolute path:

- Intake: `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json` (704 rows)
- Store mapping: `research/out/t-01/mapping.json`, `research/store/t-01/shells.json`
- Canonical export: `migration/` (gitignored, 928 records)
- Coverage script: `research/producers/coverage.py`
- Integrity sweep: `research/canonical_conflicts/sweep_integrity.py`

---

## P0 — measured, floor-facing, decision-ready

### CDX-1 · The label-null cuvée override

**Layer** `matcher` · **Measured** 152 rows / 147 `exact` / 0 reviewer notes · **Evidence**
`NEXT_ACTIONS.md` §1, §3h-1

The parser correctly records `_parts.label: null` when no cuvée is printed — **292 of 704** rows,
**69 of 69** Bordeaux rows. The matcher then proposes a `proposed_canonical_cuvee` anyway on **152**
of them and marks **147** `cuvee_state: exact`. `source_quality_flags` is **empty on all 152**, so
nothing warns a reviewer.

🔴 **The proposed cuvée is the grand vin.** Giscours' `normalized_cuvee` is `Margaux`; its
`proposed_canonical_cuvee` is `Château Giscours`. The matcher is silently resolving
grand-vin-versus-second-wine — a 4× to 10× price difference — **on zero evidence**. Latour's third
wine is `Le Pauillac de Château Latour` and Margaux's is `Margaux du Château Margaux`: for those two
the cuvée name *is* the appellation.

**Shape of the fix** (decision, not study): suppress the proposal when `_parts.label` is null, **or**
emit it at `candidate` with an explicit flag. **Blocked on** which of the two.

### CDX-2 · `exact` is not a stronger identification than `unresolved`

**Layer** `matcher` · **Evidence** `NEXT_ACTIONS.md` §1, §3g-6

Consumers of `match_state` are reading it as a confidence signal and it is not one.

- All six Haut-Brion rows are `producer_state: exact` **and** `cuvee_state: exact`; only
  `vintage_state` differs. The two rows at `confidence 1.0` matched their cuvée on the **same false
  token-set claim** as the four `unresolved` ones.
- Alvina Pernot: four **contentless** canonical records (8 fields absent *as keys*) against a
  $360 / $640 / $720 / $720 lineup — every row `exact` at `confidence 1.0`.
- Henri Giraud row 1: `exact` at `1.0` while the menu says `Brut Nature`, canonical says `Brut`, and
  the house says neither. **The dosage axis is not compared at all.**
- Vilmart inverts it: the only row intake marked resolved is the only row that could not be
  confirmed officially.
- `S-2` quote marks are **invisible to matching** — evidence strings read
  `'La Garenne' ≡ '"La Garenne"'` at `confidence 1.0`.

**`match_state` measures canonical agreement, not existence.** This needs stating wherever match
states are consumed, and probably needs a separate field.

### CDX-3 · The store layer collapses rows and discards price and vintage

**Layer** `store` · **Measured** 141 of 1047 shells are multi-line · **Evidence** `NEXT_ACTIONS.md`
§1

Rows are keyed without vintage, so they merge: Haut-Brion **$14,940 in one shell**; d'Yquem **six
vintages and three prices in one**; Cos d'Estournel **merges a WHITE $680 and a RED $900 and
discards the $900**.

This is the **fifth-plus** instance of the intake ↔ store divergence, and the first where the
discarded axis had already been flagged upstream by the parser.

### CDX-4 · The intake file and the store mapping disagree on what is resolved

**Layer** `store` / `mapping` · **Confirmed 5×** — Bachelet-Monnot, Clos de Tart, Armand Heitz,
Hundred Acre, and the Batch 12 block · **Evidence** `NEXT_ACTIONS.md` §3d-4, `CURRENT_STATE.md`
Batch 8 / Batch 9 notes

`obp_intake_normalized_20260804.json` reports cuvée-level `exact` matches that
`research/out/t-01/mapping.json` does not carry — rows fall to a `research_shell` **despite their
canonical records existing**. Hundred Acre is worse in kind: in `research/store/t-01/shells.json`
the two Summer Dreams rows are **parse-broken** (`producer_or_brand` swallowed the whole line,
`canonical` is `{}`), so on disk those rows have **no producer at all** where intake reports
`producer_state: exact`.

**Three independent agents flagged this unprompted, two of them pushing back on a briefing premise.**
Until adjudicated, no "resolved" count may be quoted without naming its artifact. Coverage figures
in `CURRENT_STATE.md` come from the intake file via `coverage.py` and are unaffected.

### CDX-5 · Canonical stored values contradict producer-official sources — 13 of 14 producers checked

**Layer** `canonical` · **Failure rate on producers actually checked: 100% (Batch 10) / 13 of 14
(Batch 11)** · **Evidence** `NEXT_ACTIONS.md` Shape C, §3f-1

Not confined to prose. It reaches **typed structured fields** — `grapes`, `dosage`, `aging`,
`founded_year`, `subregion`. Worked examples:

- **Billecart-Salmon — 19 contradicted items across 4 records.** Inverted grape splits; dosages
  `5 / 6 / 7 g/L` against official `3.9 / 3.8 / Extra Brut`; `founded 1816` against **1818**; an
  **invented parcel name** ("Mont Blanche"); an "1830s rosé tradition" against the house's **1970s**.
- **Louis Roederer — one `house_style` string duplicated verbatim across all 16 records**, asserting
  a **Demeter certification the house does not hold** and a **`saignée` rosé method it explicitly
  does not use**, plus 96–98 point scores that exist in no official source.
- **Taittinger `founded_year = 1734`** has no basis on the official site; the house's own origin is
  **1932**. Proposed as `P-8`.
- **Three statutory impossibilities**: `yquem-ygrec-2017` classified AOC Sauternes (requires
  ≥45 g/L; the château's own sheet says 7 g/L); `haut-brion-1855` classified "1855 **Médoc**"
  (Haut-Brion is in the Graves, and the record contradicts its own `description`); two WHITE Cos
  d'Estournel rows under `Saint-Estèphe`, which the INAO CDC reserves for red.
- **Three failure modes, all three inside one producer** (Thierry Allemand): *contradicted*,
  *unsourced*, and **absent as key**.

⚠️ **A sweep must count empty records as well as wrong ones**, and must not assume typed beats prose:
`mouton-rothschild-1855` stores `aging: 24 months` while its own `obp_note` says ~20 — **the prose is
the correct one**. A "trust typed, drop prose" migration would make that record worse.

**Blocked on** authorisation to sweep. `sweep_integrity.py` is the precedent for doing it read-only.

---

## P1 — measured, structural

### CDX-6 · ~130 of 928 canonical records are not bottles, and nothing in the schema says so

**Layer** `schema` / `canonical` · **Measured** ~130 (~14%), three disjoint populations ·
**Evidence** `NEXT_ACTIONS.md` §3h-3

**61** encode the 1855 classification table (5/14/14/10/18 — the exact official structure); **37**
have a third-party critic's reference book as provenance (34 are `Vintage Reference — Parker's
Bordeaux` with `producer: "Bordeaux"`); **35** hold a region or appellation in the `producer` field.

🔴 They carry `type: "Wine"`, `color`, `obp_format`, `glassware`, `serving_temp` and `food_pairings`
— **schema-indistinguishable from a sellable bottle** — and they are **load-bearing**:
`haut-brion-1855` is a `vintage: "—"` shell serving as the `_stub` that supplies cuvée facts to four
vintages with no record of their own. Related: the template-derived `allemand-chaillot-nv`, which
carries `dosage: "N/A — Still Wine"` — a Champagne field on a Rhône record.

### CDX-7 · The vintage field carries three different meanings

**Layer** `schema` · **Measured** `'—'` 328 across 182 producers / `'NV'` 88 / base-year-in-string 24
in **five mutually incompatible notations** · **Evidence** `NEXT_ACTIONS.md` §3d-2, §3g-1

🔴 **And the `'NV'` bucket is now known to be mixed.** `allemand-chaillot-nv` is a **Cornas**; the
INAO CDC reserves the appellation for *vins tranquilles rouges*. A non-vintage Cornas cannot exist,
so the 88 are not a homogeneous legitimate class and the three-way partition must be **re-cut before
any migration is designed**.

⚠️ **A single "fix the vintage field" pass would destroy the Krug base-year data.**

### CDX-8 · `V-1` has no surrogate key to migrate to

**Layer** `schema` · **Evidence** `NEXT_ACTIONS.md` §3f-3, §3f-5

Grand Siècle's three base vintages **overlap between itérations** (2008/2007 in both Nº25 and Nº26;
2012 in both Nº26 and Nº27), so `base_year` does not work as a surrogate key — **there is no correct
value for the `vintage` field**, and a migration has nothing to write. Worse, adding Nº27 under the
present schema makes `(cuvée, vintage="NV")` **non-unique inside canonical**: the schema blocks its
own gap fill.

Format is **double-encoded** in `name` *and* in `obp_format`; four magnum records exist, three with
no standard-bottle sibling. Grand Siècle `Les Réserves` releases the same itération twice as
undisgorged magnums, so identity needs **itération × format × disgorgement state** — three keys.

⚠️ **Do not write a `Grande Cuvée No. 26` → `Itération Nº26` normalisation rule.** `Grande Cuvée` is
**Krug's** cuvée name, the producer at the centre of `V-1`.

### CDX-9 · Substring matching on a producer name — `D-2026-08-05-08` needs restating at SIRET granularity

**Layer** `matcher` / `canonical ids` · **Evidence** `NEXT_ACTIONS.md` §3f-8, §3g-8, §3h-7

Measured false-positive rates on naive substring matching: **Margaux 53 hits, precision 1/53**; Cos
**80% false**; Giscours **87.5% false** — and for Giscours the producer name is also a **street name**
(`ROUTE DE GISCOURS`), which pollutes the French company register itself. Of 16 canonical records
matching `leflaive`, **7 are Domaine Leflaive, 0 are Olivier Leflaive, and 9 match only because
"Leflaive" appears in *other producers'* prose.** This defect corrupted the coverage figure by 11
bottles before `coverage.py` was written.

🔴 **SIREN separation is not sufficient.** `Château Haut-Brion`, `La Mission Haut-Brion` and
`La Tour Haut-Brion` are **three SIRETs of one SIREN** (`572179026`). Quintus and Les Carmes do
separate cleanly by SIREN. **Restate the rule at SIRET granularity.**

🔴 **Canonical's own id scheme carries the defect**: `latour-blagny-2019` and two siblings are
**Louis Latour**, sharing the `latour-` prefix with Château Latour.

🔴 **Only an exact-SIRET negative counts as a proved negative** — Agence Bio's search API returns
`LALLEMAND` entries for a `nom=allemand` query.

### CDX-10 · Name normalisation must be aliases, not rules

**Layer** `matcher` · **Evidence** `NEXT_ACTIONS.md` §3g-3, §3d-7, §3d-8

Blanket article/accent normalisation is **refuted by a worked counter-example, not merely cautioned
against**: Dauvissat's `La Forest` occurs 0 times in either INAO Chablis cahier, and `La Forêt` /
`Sur la Forêt` genuinely exist under a **different umbrella** (`Vau Ligneau`) — so naive
normalisation lands it on the **wrong vineyard**. `Les Clos` is the only Chablis Grand Cru climat
carrying an article and **must not be stripped**. INAO writes `Les Bouchères` **with** an article and
`Perrières` **without** one, inside the same appellation.

Cases needing an **explicit alias** each: `Clos de Roi`/`Clos du Roi` (de Montille, 4 rows),
`Le Montrachet Grand Cru`/`Montrachet Grand Cru`, `Chassagne-Montrachet Blanc`/`Chassagne-Montrachet`,
`Célébris`/`Celebris` (accent split, 2 rows), `Les Champs Gains`/`Les Champs gain`/`Le Champgains`
(a **plural difference no rule bridges**), `Grande Réserve`/`Grand Réserve` (Gosset).

**This closes §3c-3 and §3b-2 as "rule" proposals.**

### CDX-11 · The matcher never reads the menu section heading

**Layer** `matcher` · **Evidence** `NEXT_ACTIONS.md` §3f-2, `CURRENT_STATE.md` Batch 8 / 10 notes

The intake `evidence` string is **byte-identical across all four Roederer rows including the ROSÉ
one**. Canonical is *not* missing the colour axis there — it carries four Cristal cuvées and
`cristal-rose-2014` **exists and is factually correct**. Billecart-Salmon is a second counter-example.
Taittinger row 5 is printed in **ROSÉ** and was proposed against the **Blanc de Blancs** record.

🔴 **Canonical structure and matcher input are two different defects. Fixing canonical alone does not
fix the row.** This is why `C-6` as written needs splitting.

### CDX-12 · Embedded quote marks in cuvée names — `S-2`

**Layer** `canonical` · **Measured 175 records, 18.9% of canonical** (prior estimate: 9) ·
**Evidence** `NEXT_ACTIONS.md` §3d-2

Measurement is **done** (`sweep_integrity.py`); what remains is a fix. ⚠️ The sweep separates **78
records whose names contain a legitimate French elision** (`L'Esprit`, `Réserve de l'Abbaye`) —
**these are correct and must not be swept up.** Handling is **non-deterministic today**: within one
producer (Thierry Allemand), Reynard propagates the quotes into `proposed_canonical_cuvee` while
Chaillot normalises them away.

### Batch 13 additions

- 🔴 **The matcher's per-producer candidate set is smaller than canonical.** All three Krug rows
  (`obp-beverage-2026-08:6576a45bb2` / `7ea95401c0` / `b82ab723da`) carry the intake evidence
  `'Krug' の canonical キュヴェ 2 件に一致無し`, yet `migration/out/export/db_wine_canonical.json`
  holds **13 records with `producer == "Krug"`**, including `krug-grande-cuvee-171`, `-172` and
  `-173` — **exact counterparts of all three rows, with the correct base years already stored**.
  The 13 records collapse to exactly **2 cuvée families** (`Grande Cuvée` ×12, `Rosé` ×1), so the
  "2" is plausibly a family count reaching the matcher where a record count was needed. **Not
  investigated further** (`D-2026-08-06-06`). Evidence: `research/producers/krug.md` §Canonical
  Conflict ①.

- 🔴 **`CDX-20` now has a case where the over-split string is a real product name *and* collides
  with a second real product in the same vintage.** Ridge rows 1 and 2
  (`obp-beverage-2026-08:43436ec6c8` / `f70b019945`) are decomposed into
  `appellation='santa cruz mountains'` + `varietal='cabernet sauvignon'`. Ridge ships **two**
  distinct 2023 wines: `Estate Cabernet Sauvignon` (estate-farmed, Monte Bello, `Organically
  Grown`) and `Santa Cruz Mountains Cabernet Sauvignon` (**revived in 2023 for purchased fruit**,
  no organic claim). The only token separating them is `Estate`, which the split discards into
  `_parts.label`. **Not investigated further** (`D-2026-08-06-06`). Evidence:
  `research/producers/ridge-vineyards.md` §Important Cuvées 行 1.

- ⚠️ **`_parts.varietal` is a typed field but accepts non-varieties.** Ridge row 3
  (`obp-beverage-2026-08:717413779c`) stores `varietal = "proprietary blend"`. The producer's own
  label-grammar page uses `Proprietary Name` and `field blend`; `Proprietary Blend` appears on
  neither the front label (`71% ZINFANDEL, 19% CARIGNANE, 8% PETITE SIRAH, 2% ALICANTE BOUSCHET`)
  nor anywhere on `ridgewine.com`. Related to `CDX-15` but the harm is the typed field, not the
  cuvée string. **Not investigated further** (`D-2026-08-06-06`). Evidence:
  `research/producers/ridge-vineyards.md` §Important Cuvées 行 3.

### Batch 14 additions

> Recorded once, per `D-2026-08-06-06` §2–3. **None was investigated beyond the dossier that met
> it**, and no repository-wide sweep was run to produce this section.

- 🔴🔴 **The `label = null` path fails in *both* directions, and that reframes the Batch 12 finding.**
  Batch 12 measured **over-proposing**: 152 rows with `_parts.label = null` were given a cuvée
  anyway and **147 marked `exact`**, always the grand vin. **Promontory is the inverse.** Canonical
  holds one record whose `producer` **and** `name` are both the string `Promontory` — so producer
  agreement alone reduces the candidate set to **exactly one, and it is correct** — yet all three
  rows (`obp-beverage-2026-08:` `…`, 2021 / 2020 / 2017) return `proposed_canonical_cuvee: null`,
  `cuvee_state: unresolved`, `confidence 0.0`. 🔴 **A fix that only suppresses over-proposing will
  leave this half untouched. Both behaviours originate in the same `label = null` handling and must
  be specified together.** Evidence: `research/producers/promontory.md` §Canonical Conflict.

- 🔴 **A third face of the same defect: parser output is discarded and a *style token* is used as a
  cuvée query.** For Dom Pérignon rows 1–2 (`5cbde63539` / `5a8f29e841`) `_parts` correctly yields
  `label: null` and `style: "brut"`, yet `normalized_cuvee` becomes `"Brut"` and the matcher then
  searches canonical **cuvée** names for it. `Brut` is a statutory sugar term: **0 occurrences**
  across 397 KB of the house's own material **and 0 in the AOC Champagne cahier des charges**.
  Evidence: `research/producers/dom-perignon.md` §Important Cuvées.

- 🔴 **The inverse-of-`CDX-1` shape recurs, worse than at Krug — and it is *not* uniform.**
  Dom Pérignon's three rows carry the evidence `'Dom Pérignon' の canonical キュヴェ 2 件に一致無し`;
  canonical holds **15** records, including `dom-perignon-2015`, `dom-perignon-2013` and
  `dom-perignon-p2-2003` — **the exactly-right target for every one of the three rows**, all at
  `confidence 0.0`. ⚠️ **This must not be handled as a gap: the records exist, and creating them
  would duplicate.** ✅ **Counter-case in the same batch:** Dominus' `canonical キュヴェ 1 件` claim
  was verified **true** (exactly one record, 928 scanned). **The evidence string is unreliable per
  producer, not uniformly wrong — any fix must re-derive the count, not distrust the field.**
  Evidence: `research/producers/dom-perignon.md` / `dominus-estate.md` §Canonical Conflict.

- 🔴 **A canonical vocabulary gap one level above a missing producer: `Zinfandel` appears in ZERO
  `grapes` arrays across all 928 records.** Turley cannot be promoted without adding a **grape
  category**. Structurally identical to `CDX-17` (no Oregon in `region`), and the same question
  will recur for every producer outside the current varietal vocabulary. Evidence:
  `research/producers/turley.md` §Canonical Conflict.

- 🔴 **`_parts.appellation` conflates two different things — the label's appellation of origin and
  the vineyard's location / sub-AVA.** Turley rows 1–2 print `Saint Helena`, but the producer's own
  tech sheets record `AVA: Napa Valley` / `Sub-AVA: Saint Helena`, the JSON-LD `Appellation` field
  says `Napa Valley`, and the front label's first line reads `NAPA VALLEY`. Same class as the
  Hundred Acre `Ark` finding (`CDX-16`) **but on the OBP side rather than canonical's.** Evidence:
  `research/producers/turley.md` §Important Cuvées.

- ⚠️ **The Bordeaux `label = null` condition is section-wide structure, not row defects.**
  `_parts.label` is `null` on **60 of 60** rows in `FRANCE | RED > BORDEAUX`. Related: the parser
  writes `_parts.rank: "Grand Cru"` by slicing those words out of the **appellation name**
  `Saint-Émilion Grand Cru` — the 5 Bordeaux rows carrying a `rank` are exactly the 5 rows printing
  that appellation (Figeac ×3, Cheval Blanc ×2). A same-row contradiction follows:
  `cuvee_state: "unresolved"` + `_parts.label: null` while `normalized_cuvee` holds an
  **appellation**. Evidence: `research/producers/chateau-figeac.md` §Canonical Conflict.

- ⚠️ **Ingesting producer-published pages is not safe, and two distinct failure modes were measured.**
  (1) **Wrong-vintage prose on the producer's own product pages** — Chappellet's 2022 Signature page
  carries a growing-season narrative describing **2020**, and its 2022 Pritchard Hill page describes
  **2019** and quotes a 2019 review. **A pipeline scraping product pages instead of the per-wine
  notes PDFs will ingest wrong-vintage facts as truth.** (2) **Duplicated figures across different
  wines inside the producer's own technical sheets** — Dominus' `DOM_2020` and `NK_2020` both state
  1,600 cases; `NK_2021` and `Othello-2021` both state 3,000. **Tech-sheet ingestion needs a
  cross-wine duplicate check.** Evidence: `research/producers/chappellet.md` /
  `dominus-estate.md` §Sources.

- ⚠️ **Label-token matching must be producer-scoped.** `Signature` is a cuvée name for **Chappellet**
  and, in the same intake file, for **Darioush** (3 rows). Any token-level cuvée index built without
  a producer key will cross them. Evidence: `research/producers/chappellet.md` §Canonical Conflict.

- ⚠️ **Canonical already stores a non-AVA inside the appellation hierarchy.**
  `Napa Valley — Pritchard Hill` is `Continuum Estate`'s `subregion`, while `Pritchard Hill` is
  **not an AVA** (the string `Pritchard` occurs **0 times** across all **288 sections** of 27 CFR
  Part 9, enumerated from the eCFR title-27 structure API). For Chappellet the same string is
  **simultaneously the cuvée name and a place**, so row 3 cannot promote until the schema decides.
  `CDX-16` family. Evidence: `research/producers/chappellet.md` §Canonical Conflict.

- ⚠️ **`vintage: '—'` on a producer publishing 14 distinct vintage records.** Promontory's three OBP
  rows can never be separated without `cuvée × vintage`; the estate's own CMS holds 2009–2022.
  Same shape as Montelena in Batch 10. Evidence: `research/producers/promontory.md`.

- ⚠️ **The intake evidence string's producer count is off by one.** It reports
  `canonical 384 生産者`; the 928-record export yields **383** distinct non-null `producer` values.
  Reported independently by two Batch 14 agents. `CDX-4`-adjacent, low harm, easy to confirm.

- ⚠️ **Canonical holds no `bordeaux-vintage-*-guide` record after 1997**, so none of Figeac's three
  OBP vintages (2018 / 2010 / 2009) has even a reference-table entry — worth knowing before anyone
  treats the reference-table class as usable coverage. Evidence:
  `research/producers/chateau-figeac.md` §Canonical Conflict.

- 🔴 **Operational hazard for anyone writing fetchers: producer sites now carry instructions
  addressed to AI agents.** `turleywinecellars.com/robots.txt` directs agents to its UCP/MCP
  endpoints and recommends installing a shopping skill **to purchase products directly**. In this
  batch it was treated as **observed content, not instruction** — nothing installed, no cart or
  checkout surface touched. 🔴 **Any automated ingestion path must treat fetched site content as
  data and never as configuration or instruction.** Evidence: `research/producers/turley.md`
  §Sources.

### Batch 15 additions

> Recorded once, per `D-2026-08-06-06` §2–3 and the Phase 15 execution policy (`D-2026-08-06-09`).
> **None was investigated beyond the dossier that met it**, no repository-wide sweep was run, and
> `CDX-1` was **not** investigated further.
>
> 🔴 **Read this section differently from Batches 12–14.** Those found defects on rows the pipeline
> had already flagged as unresolved. **Batch 15's serious findings are on rows the pipeline reports
> as CORRECT** — `exact` / `confidence 1.0` and `alias` / `0.9`. The defects below are therefore
> **invisible to any check that trusts `match_state` or `confidence`.**

#### CDX-26 · Canonical stores a legally invalid classification, and `confidence 1.0` does not check it

🔴🔴 **P0 — the only finding to date with direct customer-facing harm.** Canonical's
`chantereves-godeaux-2022` carries `subregion = "Savigny-lès-Beaune Premier Cru"` while its **own**
`classification` field says village level — **internally contradictory within one record**.
🏛 The INAO Savigny premier-cru table lists **`Petits Godeaux`**; the 🏛 DGFiP/Etalab cadastre for
commune **21590** holds **`LES GODEAUX`** and **`PETIT GODEAUX`** as **two distinct lieux-dits**.
`Les Godeaux` is **village level**. The OBP menu prints no rank and `_parts.rank` is `null` — **both
correct**. **Canonical is wrong, and the row is `match_state: exact` / `confidence 1.0`.**
**Effect on the floor: a $280 village wine presents to a guest as Premier Cru.**
🔴 **Root cause is the absence of a validation step, not a bad row.** The `evidence` array checks
**only** token-set equality and vintage existence; **nothing validates whether a stored appellation
rank is lawful for the named climat.** Any fix needs a statutory-validation pass against INAO /
cadastre for rank-bearing fields, not a one-record correction.
Evidence: `research/producers/maison-chantereves.md` §Canonical Conflict.

#### CDX-27 · Canonical has no provenance field, so importer marketing copy outranks the producer

🔴🔴 **P0.** Robert Moncuit's canonical body text — *350L oak, full malolactic, unfiltered, 80/20
Mesnil/Oger, "five parcels 2 ha 1951–1987", tag `Organic-leaning`* — maps **verbatim** onto the US
importer **Grand Cru Selections**, and **contradicts the estate's own archived material**, which
states **`cuves inox thermo-régulées`** with published dosages of **12 / 4 / 8 g/L** and **never
mentions barrels**. In the same records `dosage` reads `"Brut Nature — 0 g/L"` while the record's own
`name` says **Extra Brut** — 🏛 EU 2019/33 Annex III makes these **distinct categories** (extra brut
0–6 g/L; brut nature <3 g/L **and** no post-tirage addition). The importer itself dates zero dosage
only from the **2019 base**. Canonical's `aging` values ("Tirage 2017, disgorged 2023") are
**deductions from an importer's general rule stored as vintage-specific fact**.
🔴 **Canonical has no provenance / source-layer field at all**, so producer statement and importer
marketing sit at **equal weight** — and here the importer won. Related: `tags` on the Chanterêves
records carries the importer name `Grand Cru Selections` as though it were a **wine attribute**.
**Any schema fix must record *who said it*, not just *what was said*.**
Evidence: `research/producers/robert-moncuit.md` §Canonical Conflict ⑥.

#### CDX-28 · `CDX-5` has an un-detectable form — the measured conflict rate is a FLOOR, not an estimate

🔴 **P0 — methodological, and it changes how every prior CDX-5 count should be read.** Canonical
asserts for Pierre Gonon `aging: "18 months barrel"`, `grapes: ["Syrah 100%"]` and a `"quartzite"`
terroir. **The producer publishes nothing at all** (no website; proven via Verisign + AFNIC RDAP and
Agence Bio `siteWebs: []`), so **these claims cannot be sourced *or* falsified**. 🔴 **Every `CDX-5`
instance found to date was found *because* a producer statement contradicted canonical.** Producers
who publish nothing are therefore **systematically under-represented in the conflict count** — a
sampling bias, not a low error rate. Two details look wrong anyway: the 🏛 Saint-Joseph CdC permits
**10% co-planted marsanne/roussanne** against a flat `Syrah 100%`, and Gonon's own 2023 organic
certificate shows **Marsanne in conversion**.
Evidence: `research/producers/pierre-gonon.md` §Canonical Conflict.

#### CDX-29 · `_parts.varietal` and `appellation_display` are populated with style terms

**P1.** On all three Ultramarine rows the parser writes `varietal: "blanc de noirs"` /
`"blanc de blancs"` — **these are not grape varieties**, and 🏛 a full-text search of **27 CFR Part 4**
returns **0 hits** for `blanc de blancs`, `blanc de noirs` **and** `blanc de`, with 0 across the whole
of title 27: **they are customary terms with no TTB definition.** `appellation_display` is likewise
polluted (`"Sonoma Coast Blanc de Noirs"`) while `appellation` splits correctly to `sonoma coast`.
🔴 **Consequence: nothing on a US label obliges the grape**, so any downstream inference from
`varietal` to a grape is unsound. Distinct from `CDX-1` — this is parser field-assignment, not the
`label = null` path. Evidence: `research/producers/ultramarine.md` §Canonical Conflict.

#### Unnumbered shapes — recorded, not escalated

- 🔴 **`unresolved` + `confidence 0.0` now has FOUR documented causes and the state value cannot
  distinguish them.** ① over-proposal (Batch 12), ② candidate collapse with the right answer present
  (Promontory, Batch 14), ③ **benign canonical vintage gap** — Gonon row 1 (2022) is
  `producer_state: exact` / `cuvee_state: exact` with only the vintage missing (canonical holds 2015
  and 2018), and the matcher is **correct**, ④ **normal no-match** — Rodez and Ultramarine, where the
  evidence string names the real reason and no proposal is made. 🔴 **The `evidence` string must be
  read; the state value alone is not a defect signal.** ③ and ④ are the **known-good controls** any
  `CDX-1` fix should regression-test against.
- 🔴 **The menu was right and the database wrong twice — menu-side scepticism must be symmetric.**
  Beyond `CDX-26`: 🏛 the Saint-Joseph CdC (arrêté 4 July 2024, JORF 7 July) states
  **`Dénominations géographiques: Pas de disposition particulière`** — **no cru or lieu-dit tier
  exists in the appellation** — so `_parts.label = null` on all three Gonon rows is correct **by
  construction**, not a defect to be repaired.
- ⚠️ **`classification` is used inconsistently within one schema.** All three Moncuit records have
  `classification` **absent/null** with `Grand Cru` living only inside `name` / `subregion` strings,
  while a neighbouring record (`bougy-chetillon-de-haut-nv2022`) packs **cru rank and sugar category
  into one string**. A consumer cannot rely on the field existing or on its granularity.
- ⚠️ **Tooling: 🏛 Agence Bio has THREE independent false-negative paths.** ① the opendata API
  **silently truncates** — `nb=2000` returns **20** records — and **403s without a browser UA**;
  ② querying a **stale/closed SIRET** returns `nbTotal: 0` (Gonon's closed établissement
  `38407758200011`); ③ `dateEngagement` is **`null` across all records** via this endpoint — use
  `datePremierEngagement`. 🔴 **Any automated certification check must page with `debut`, set a UA,
  use the current SIRET, and run a POSITIVE CONTROL** (a known-certified SIRET returning
  `nbTotal: 1`) to prove a zero is a true negative. Batch 15 made the control standard.
- ✅ **Tooling, positive: a current organic certificate CAN license named past vintages.** The EU
  (UE) 2018/848 certificate `FR-BIO-01.250-0023998.2026.001` (Ecocert, self-published to **EU
  TRACES-NT**) lists certified products **by vintage** — `Saint-Joseph rouge 2015 … 2024`. This is
  the one reliable route past the "current certification says nothing about an old harvest" wall.
  ⚠️ **Not universal:** at Moncuit the certificate URL **404s** and Agence Bio shows
  `etatCertification: ARRETEE` / `dateArret: 2025-03-02`.
- ⚠️ **Ingestion hazards on producer-controlled domains (three new shapes).** ① **Unremoved CMS demo
  content** — **33 of 34** WooCommerce products in Eric Rodez's sitemap are theme demos
  (`Nissan GTR`, `Harley Davidson`), plus `Lorem ipsum` and fake testimonials: **a naive crawler
  ingests "Nissan GTR" as a Champagne Rodez product.** ② **A producer subdomain need not be
  producer-operated** — `e-shop.<lignier-domain>` is run by a **retailer** (`SARL LIT DE VINS`, RCS
  Dijon 421 428 566) serving images off `grandsbourgognes.com`. ③ **A lapsed producer domain can be
  reoccupied** — `champagnerobertmoncuit.com` was genuinely the estate's (Archive from 2003), lapsed,
  and was **re-registered 2021-01-22** as a recipe/kitchen-gadget content farm where
  `Moncuit`/`Mesnil`/`Chardonnay` appear **0 times**, while an importer still cites it as official.
  🔴 **Authenticity must be established from the legal operator and the registration timeline, not
  the domain string.**
- 🔴 **Policy question, not a bug — a producer `robots.txt` that disallows AI agents by name.**
  Ultramarine's `robots.txt` (Cloudflare Managed) **disallows ClaudeBot and GPTBot** and declares
  `Content-Signal: search=yes, ai-train=no, use=reference`. Batch 15 logged it as **data**, stayed in
  reference scope and did **no bulk transcription** — but **the `Disallow` was not honoured**. First
  occurrence; ~92 producers remain. 🔒 **Raised to Akio in `NEXT_ACTIONS.md` §0; not decided by
  execution.** Whoever writes ingestion code must not hard-code a policy here before that ruling.
- ⚠️ **Formatting debt, re-measured across all 90 dossiers: the "machine-readable" confidence block
  is not reliably machine-readable.** **72 / 90** state `reached_70` somewhere, but **only 14 / 90**
  parse with a strict line anchor (`^reached_70:`); **50** wrap it in bold (`**reached_70: …`) and the
  rest embed it in Japanese prose. **18 carry no `reached_70` at all**; **5** have no `## Confidence`
  section. All six Batch 15 dossiers use the clean anchored form. **Any consumer must parse ≥3
  shapes.** Relates to completion criterion ③.

---

## P2 — model questions; code cannot proceed until these are answered

Each of these is a **modelling decision**, not a bug. They are listed so research stops re-deriving
them.

| # | Question | Evidence |
|---|---|---|
| **CDX-13** | **Per-vintage appellation strings.** Pride Mountain's label appellation changes every year (`64% Napa / 36% Sonoma`, `Napa County`, `Napa Valley`) because the county line runs through the estate. The one-`subregion`-per-cuvée model cannot express it. **All 10 OBP bottles affected** | §3b-1 |
| **CDX-14** | **Geographic granularity below the appellation.** `Les Chaumées, Clos de la Truffière` is a climat *plus* a named clos inside it; `Truffière` occurs **0 times** in the Chassagne CDC. But **Cornas has a general legal pathway Chassagne lacks** — CDC XII.2°a) permits a smaller unit if it is a *lieu-dit cadastré* on the harvest declaration, and DGFiP confirms `Chaillot` and `Reynard` as real lieux-dits of commune 07070. **Re-ask per appellation, not as one model gap** | §3d-2a, §3g-12 |
| **CDX-15** | **Brand axis.** Three-plus instances with no accepted class: Harlan/`The Mascot` (separate LLC, 3 of 5 rows misattributed); Hundred Acre/`Fortunate Son`/`Summer Dreams` (**4 of 5 rows are not Hundred Acre wines**, one under a separate legal entity); `P-6`/`P-7`. 🔴 **Olivier Leflaive's `Récolte du Domaine` is harder — the axis lives *inside* the cuvée string** (8 cuvées in 2023, identical producer/appellation/vintage) and **there is no separate entity to point at**. `CAT-1`…`CAT-9` are still only proposals | §3e-1, §3f-7b |
| **CDX-16** | **Attribute provenance — a factually unsourced value in a structurally valid record.** Hundred Acre `Ark` carries `subregion = "Napa Valley — Howell Mountain"`; both TTB COLAs and the approved front label declare **`NAPA VALLEY`**, and `Howell` appears in **no** producer source and **none** of 105 TTB records. Every existing family (`P-*` `C-*` `V-*` `S-*` `CAT-*`) describes a *structural* defect. **Does it get a number?** ⚠️ Montelena's `Napa Valley — Calistoga` is a **clean counter-example** — 27 CFR §9.209 inside §9.23, T.D. TTB-83 | §3e-2, §3f-10 |
| **CDX-17** | **Canonical `region` has no Oregon.** All **79** USA records are `region='California'`. Bergström cannot be promoted without a vocabulary decision, and every future Pacific-Northwest producer hits the same wall | §3e-3 |
| **CDX-18** | **Producer/cuvée same-string collision.** `cuvee:clos-de-tart-clos-de-tart`. Demonstrable harm: `La Forge de Tart` scores **0.7143** against `Clos de Tart` on the tokens `de` + `Tart` — **both producer-name tokens bleeding into cuvée matching**. `Clos des Lambrays`, `Château Latour` are the same shape. **A canonical-wide inventory is needed before a number is assigned** | Batch 9 notes |
| **CDX-19** | **Superseded name during a rename.** Billecart's `Brut Réserve`→`Le Réserve` and `Brut Rosé`→`Le Rosé` are in progress; the old name survives in URL slugs, `<title>` tags and a 2023 TTB approval. **Canonical has no way to hold both** | §3f-7a |
| **CDX-20** | **Over-splitting a product name that legitimately contains its appellation.** The matcher decomposes `Napa Valley Chardonnay` into appellation + varietal with `label=null` — **the inverse of `C-4`**. Same inverse shape: `"Chaillot" Cornas` | §3f-7c, §3g-2 |
| **CDX-21** | **A cross-producer collective designation inside a cuvée name.** Canonical writes `Special Club` for Moussé, but `club`/`spécial`/`special` occur **0 times** in 69,221 characters of the producer's site and `mousse` occurs **0 times** in the Club Trésors de Champagne roster of 25 members. **Does a collective designation belong in a name string at all?** | §3f-7d |
| **CDX-22** | **"Structurally valid but contentless" — does it get a class?** All four Alvina Pernot records lack 8 fields **as keys**, so verification was unexecutable on 10 of 10 — while every row reads `exact` at `confidence 1.0`. Distinct from a gap and from a wrong value | §3g-5 |
| **CDX-23** | **Gaps stay out of the register — confirm, and keep "unreachable" separate.** Abreu and Bergström are absent from canonical entirely (Abreu: 0 hits for the producer **and** all six vineyard names). But Laurent-Perrier row 2 **looks** like a gap and is not — `laurent-perrier-grand-siecle-26` **exists and is unreachable**, spelled three ways. **Treating it as a gap would have created a duplicate.** The distinction is load-bearing | §3e-4, §3f-9 |
| **CDX-24** | **Producer identity must never be relaxed in matching.** `arlaud-les-sentiers-2021` is the **same climat under a different producer** as Sigaut row 4; `raveneau-montee-de-tonnerre-2021` is the **same climat and vintage** as Dauvissat row 3. A producer-relaxing matcher binds both to the wrong estate | §3g-7 |
| **CDX-25** | **Classification strings are a three-way split with no correct value — `P-9`.** The classifying body says `Premier Cru`; the producers say `Premier Grand Cru Classé` / `Premier grand cru classé`; canonical holds two further variants; **the front label prints no classification at all** (verified on Mouton 1996, 2001, 2019). The 1855 rank is **not** in the AOC Pauillac CDC — the basis is **Décret du 19 août 1921 art. 13 3° b)**, which permits **both** forms. **So no single string is "correct."** Related drift inside one cuvée: `folatieres-2022` says `Premier Cru`, `folatieres-2023` says `1er Cru` | §3h-6, §3d-2c |

---

### Batch 16 additions

> Recorded once, per `D-2026-08-06-06` §2–3 and the Phase 16 execution policy (`D-2026-08-06-11`).
> **None was investigated beyond the dossier that met it**, no repository-wide sweep was run, and
> `CDX-1` was **not** investigated further.
>
> 🔴 **Read this section differently again.** Batch 15's findings were defects in **canonical** on
> rows the pipeline calls correct. **Batch 16's headline findings are defects in the producers' own
> official material** — the layer every dossier treats as ground truth. They are upstream of
> canonical, upstream of the matcher, and invisible to any check that compares canonical against
> "the producer's site", because the producer's site does not hold one answer.

#### CDX-30 · A producer-authored source that does not resolve to a single value

🔴 **Four of six Batch 16 producers contradict themselves in their own official material, and in
three cases a naive ingestion pass captures the wrong value.** `CDX-27` recorded canonical carrying
**an importer's** copy. This is different in kind: **the source *is* the producer** and the value is
still not determinable.

- 🔴 **Darioush — the dangerous one. The producer's fact-sheet PDFs carry hidden or duplicate layers
  holding a *different wine's* data.** Text extraction of the **Merlot** sheet returns
  `100% Merlot`; the **visible face reads 84% Merlot + 16% Malbec**. The **Cabernet** sheet extracts
  to `76% CS, 20% Merlot, 2% Malbec, 2% Petit Verdot / Limited Library Release`. **A pipeline
  ingesting these PDFs stores a legally different wine** — and under 27 CFR §4.23(b) the difference
  between 100% and 84% is the difference between a true claim and a false one.
- 🔴 **René Geoffroy — seven internal contradictions.** Terre 2015's label line says `96 mois sur
  lattes` while the same PDF's body says `Minimum 120 mois`. The live **FR** page says
  `Millésime 2017`, the live **EN** page says `Vintage 2016`, **all other fields identical**. The
  Terre 2012 page carries **three different years and two bottle counts** (2150 vs 3570). Volupté's
  stated vine age **decreases** 35→30 over five years.
- ⚠️ **Eyrie — link text is not the product name.** `download.shtml` labels `17PGOV.pdf` as
  "2017 Pinot gris **Original Vines**"; the document's own heading reads `Pinot gris The eyrie`.
  **A crawler trusting anchor text over document content ingests a retired cuvée name.**
- ⚠️ **Kazumi — the image layer lies.** `cabernet-sauvignon-2023` and `-2022` share **one** bottle
  shot whose label reads **2022**; the Sparkling Koshu 2024's image is named 2023. **Any
  label-reading pipeline must OCR the year off the image and reconcile it against the page.**

**Implication.** "Verify canonical against the producer" — the method that produced `CDX-26` and
`CDX-27` — **is not sufficient on its own.** A value needs a *retrieval path*, not just a source.
🔴 **Canonical has no field for provenance URL + retrieval date**, so even a correct verification
today cannot be re-checked tomorrow. Same gap as `CDX-26`/`CDX-27`, now with a third motivation.

#### CDX-31 · A producer domain that blocks crawling outright — a new access class, and it has a cost

🔴 `gastonchiquet.com/robots.txt` is 78 bytes: `User-agent: *` / `Disallow: /` (HTTP 200,
`Microsoft-IIS/10.0`, `Last-Modified: 2022-10-26`). Under `D-2026-08-06-12` it is binding, so the
dossier carries **zero `✅` sources** and landed at **~55%** — **while the material demonstrably
exists**: 35 PDFs indexed by URL metadata alone, including `FR SC13.pdf`, `FR_7_SC14.pdf`,
`GB FT SC11.pdf` and `Certificat HVE Niveau 3 2015 Champagne Gaston Chiquet.pdf`.

**Distinct from Turley (Batch 14)**, which embedded AI-directed purchase instructions but left paths
open. ⚠️ **The file self-contradicts** — it declares a `Sitemap:` while disallowing everything — and
is a static 2022 IIS artefact, so it is **plausibly a migration leftover, not an intentional AI
refusal**. **Any producer-domain harvester needs a policy branch and an escalation path (ask the
estate), not a silent empty return.**

⚠️ **Related hostile shape, worst-of-both:** `clubtresors.com` serves a *polite* `robots.txt`
(`Allow: /`, plus an `LLM-Policy: /llms.txt`) whose entire sitemap is one URL — a **GoDaddy parking
page**. **Accessible, well-mannered and empty.** The real site is `clubtresorsdechampagne.com`.

#### CDX-32 · `_parts.label` is assigned a string that is not on the label — and the split is often correct

🔴 **Batch 16 refines `CDX-20`/`CDX-29` rather than confirming them.** For Darioush, decomposing
`Napa Valley Cabernet Sauvignon` into `appellation` + `varietal` is **semantically correct** — those
are the legal AVA and type designations, and 🏛 27 CFR §4.23(a) **requires** an appellation whenever
a varietal is the type designation. **The defect is the `label` assignment**: `label = "Signature"`
is the one string **not** printed on any of the three front labels (verified against producer bottle
shots and **37 TTB COLAs**, which contain **zero** `SIGNATURE` fanciful names).

- **Within-producer cuvée collapse:** `normalized_cuvee = "Signature"` on all three rows — **three
  different wines under one producer share a single cuvée key**, while the real range spans **8
  varietals across 2 appellations** (including `Russian River Valley` and **`Los Carneros, Sonoma`**,
  outside Napa entirely).
- ⚠️ **A rule keyed on "is it one line on the label?" would split these rows inconsistently.**
  Kazumi's `Napa Valley Koshu` **is** a single printed line; its `Napa Valley Sauvignon Blanc` is
  **not** — the label prints `2024 Sauvignon Blanc` and `NAPA VALLEY` separately.
- ⚠️ **The prospective `Signature` cross-producer collision does not exist in canonical yet**: 88
  substring hits, **0 in any `name` field** — a 100% false-positive rate, the maximal form of the
  `Leflaive`/`Geoffroy` trap. `CDX-24` still holds, but on prospective grounds.

#### CDX-33 · `normalized_producer` drops name tokens, and the matcher's producer count is off by one

- ⚠️ **Token loss.** `source_producer_raw = "Eyrie Vineyards"` → `normalized_producer = "eyrie"` on
  all 3 rows, while the `evidence` string reports the raw `'Eyrie Vineyards'`. **The normalisation
  string and the match-explanation string diverge.** The true label brand is **`The Eyrie
  Vineyards`**, so the normalised form is **two steps** from the label.
- ⚠️ **Off-by-one, independently measured by three agents** (Pillot, Darioush, Eyrie, plus Kazumi).
  Every `evidence` line reads `canonical 384 生産者`; the 928-record export yields **383** distinct
  non-empty `producer` values with **0** empty. **Cause not investigated (rule 10).** Small, but the
  matcher's producer universe and the export **do not agree**, and no coverage claim should quote
  the 384.

#### CDX-34 · A surname is not a producer key — four independent Pillot estates, overlapping climats

🏛 Chassagne-Montrachet holds **four independent Pillot estates** — `Domaine Paul Pillot`
(SIREN 491417333), `Domaine Jean-Marc & Antonin Pillot`, `Domaine Fernand & Laurent Pillot`,
`Lamy-Pillot` — **different SIRETs, different addresses, all claiming 1er crus, with overlapping
climats.** `Clos Saint-Jean` is held by several of them **and by Batch 8's Michel Niellon**.

🔴 **Matching or counting by surname substring would collapse four estates into one, or inflate one
into four** — the Batch 10 `Leflaive` defect (16 substring hits, 7 correct) recurring in **surname**
form, where it is harder to spot because the surname *is* a legitimate part of every name.
Reinforces `CDX-24`. **This is why `coverage.py` keys on explicit hand-verified names.**

#### CDX-35 · One token, two semantic categories, two countries — `Koshu`

🔴 Canonical's **only** `koshu` record is `Aruga / "Branca Pipa"` carrying `subregion = Yamanashi
Koshu` **and** `classification = Koshu` — i.e. **a place**. Kazumi row 1 has `varietal = koshu` —
**a grape**. **Matching this token without producer scope *and* field semantics opens a live
Napa ↔ Yamanashi crossover path.** Harder than the `Empreinte` (Batch 15) and `Signature` cases,
where the colliding strings were at least both cuvée names.

⚠️ **Unresolved in both directions, deliberately:** 🏛 the full text of 27 CFR **§4.91** contains
`Koshu` **0 times**, yet **three APPROVED COLAs** carry `Grape Varietal(s) = Koshu`. §4.93 provides a
petition route; the record of one could not be reached. **No claim of illegality and no claim of
listing was made.** 🏛 UC Davis FPS corroborates the variety (*V. vinifera*, Japan, from material
sent to Davis in **1927**, USDA P.I. 80039, virus-cleaned 2009) and its **berry colour `Rose`**
explains why one Koshu COLA is classed `TABLE RED WINE`.

#### CDX-36 · TTB `Class/Type` is unusable, and COLA cannot enumerate vineyard designations

- ⚠️ **Reproduced across producers, so it is a registry-wide display artefact rather than a one-off:**
  **8 of 18** Kazumi COLAs are typed `DESSERT/PORT/SHERRY/(COOKING) WINE` on a Sauvignon Blanc and a
  Cabernet; Darioush saw the same on **37 of 37**. **Do not read `Class/Type` as fact.**
- ⚠️ **Method limit worth recording so it is not re-derived:** COLA search indexes only **Brand** and
  **Fanciful Name**. Kazumi's fanciful name is blank on all 18 filings, so **the absence of other
  Skellenger Vineyard bottlers is not provable by this route.**
- 🔴 **But COLA *is* decisive on the permit holder, and that is floor-facing.** Kazumi's changed
  twice — `CROSBY ROAMANN, LLC` (2016) → `WINE FOUNDRY, VIGNETTE WINERY, LLC` (2017–2022) →
  **`Kazumi Wines LLC` (2024–2026)**, all at 45 Enterprise Ct, Napa. **Wines before 2024 were made
  under other companies' permits**, and the producer's site says so nowhere (`Wine Foundry` and
  `estate` both occur **0 times** across 17 pages). ✅ Unlike Hundred Acre **no foreign brand
  contaminates the filings**, so producer attribution is sound for all three rows. **The open
  question is `producer` vs `winery-of-record` — a schema question, not a research one**, sharpened
  by 17 of 18 COLAs carrying a **blank `Wine Vintage`**, so COLAs cannot bind a bottle to a permit.

#### CDX-37 · Production quantities mix units inside a single producer

⚠️ Kazumi's product pages carry both `Bottles Produced` and `Cases Produced`, **plus a field/unit
mismatch** — `Bottles Produced: 120 cases produced`. **A naive scrape turns 811 cases into 811
bottles**, a 12× error on a scarcity claim that is directly floor-facing.

### Batch 16 — evidence added to existing entries, no new numbers

| # | What Batch 16 adds |
|---|---|
| **CDX-17** | 🔴 **Unchanged and now twice-hit.** Canonical still holds **zero** Oregon producers — all **79** USA records are `region='California'`, `region='Oregon'` = 0. **Eyrie is the second Oregon producer to reach the Research Layer** after Bergström. Also `eyrie` = 0 substring hits, `willamette` = 0, `dundee` = 0; `oregon` = 2 and **both are `description_en` false positives** (Benjamin Leroux, Brendan Stater-West). An added wrinkle: **Willamette Valley and Dundee Hills nest** (🏛 27 CFR §9.180(c) inside §9.90), so `subregion` needs a rule, not just a vocabulary entry |
| **CDX-18** | 🔴 **Second instance, and worse than Clos de Tart.** Cuvée `The Eyrie` vs producer `The Eyrie Vineyards`: the leading article `The` is a **common stopword**, so dropping it makes producer and cuvée **identical strings** — the `cuvee:clos-de-tart-clos-de-tart` shape with an extra failure mode. Compounded by `Pinot gris The Eyrie` and `Pinot gris Estate` co-existing in one vintage. **Left unnumbered per the Batch 9 decision; the canonical-wide inventory is still owed** |
| **CDX-19** | 🔴 **A rename that has *completed*, with both names live on the same list.** Eyrie's **`Original Vines` is the pre-2017 name of `The Eyrie`** — OBP rows 2 ($280, 2022) and 3 ($400, 2014) are **the same 7-acre 1965–74 planting eight years apart**. Billecart's case was a rename *in progress*; this one is finished and still ambiguous. Boundary fixable only to 2014→2017 (2015/16 sheets exist in neither the live site nor the archive) |
| **CDX-20** | ⚠️ **Refined, not confirmed — see `CDX-32`.** For Darioush the appellation+varietal split is **semantically correct** (legal AVA + type designation, required by 🏛 27 CFR §4.23(a)); the defect is the `label` assignment. **`CDX-20` should not be applied mechanically to every `Napa Valley <varietal>` row** |
| **CDX-21** | ✅ **Survives its counter-example and is now better specified.** Chiquet **is** on the Club Trésors roster (25 members enumerated) where Moussé was **not** — so the Batch 10 finding does not generalise. **But the Club's own words settle the category**: `Spécial Club` is a **"label"**, `Exclusivement réservée à ses membres`, requiring **two blind tastings by a jury of five oenologists with unanimous approval**, and identified by a **dedicated bottle shape** bearing the Club's blason. **A collective designation, not a producer's cuvée name.** ⚠️ Canonical embeds `Special Club` in **12 record names**, **4 of whose producers are not on the current roster** (Mouzon-Leroux, Voirin-Jumel, Adrien Renoir, Mousse Fils). ⚠️ Also an **accent-normalisation asymmetry**: OBP's section is `SPÉCIAL CLUB`; canonical has **0** occurrences of `spécial club` / `club trésors` / `club tresors`. Any section-aware matching must fold accents |
| **CDX-23** | ✅ **Four clean gap confirmations** — Paul Pillot, Darioush, Eyrie and Kazumi are absent from canonical entirely, and in each case **the matcher's behaviour is correct**: no candidate exists to raise. Verified by full-record substring scan, not just the `producer` field. **Batch 15's rule held: `unresolved`/`0.0` has several causes and only the `evidence` string distinguishes them** |
| **CDX-24** | 🔴 **Reinforced twice** — by the four-Pillot surname trap (`CDX-34`) and by the `Koshu` place/grape collision (`CDX-35`) |
| **CDX-26** | ⚠️ **A candidate in the same shape, canonical-internal, no OBP row.** `geoffroy-lieu-dit-les-collinardins-2019` carries **`Damery 1er Cru`** while the producer writes `Village : Damery` **with no cru**, and appends `Premier Cru` to every Cumières cuvée without exception. **Not confirmed against INAO, therefore not asserted** — but this is the Chanterêves shape (a classification canonical states and the producer does not) and warrants priority checking |
| **CDX-28** | ✅ **Confirmed again from the other side.** Geoffroy's canonical values split **7 supported / 4 contradicted / 6 unsupported**; Chiquet's split **4 / 4 / 7**. 🔴 **The "unsupported" column is the `CDX-28` floor**: values with no producer counterpart to contradict them are undetectable, and they are the **largest** column in both. Chiquet also yields a **fabricated acronym** — `SGC` in both `obp_note` and `obp_note_en`, where the body is **Club Trésors**, secretariat **SGV**; **the same wrong token in both languages suggests a generation-time artefact worth tracing** |
| **CDX-29** | ⚠️ **3/3 occurrence on Eyrie**: `appellation = "dundee hills"` (correct) while `appellation_display = "Dundee Hills Pinot Gris"` **double-counts the varietal**, which is separately and correctly extracted |
| **`label=null` family** | 🔴 **Fourth under-proposal instance, and the strongest yet.** Chiquet row `4d3799ab66` (2015, `Premier Cru Brut`) returns `unresolved`/`0.0` while `chiquet-special-club-2015` exists with **same producer and same vintage**, and canonical's `classification` (`Premier Cru Brut Special Club`) **contains the row's `printed_rest` as a substring**. `source_section` (`SPÉCIAL CLUB`), `_parts.rank`, `_parts.style` and `normalized_vintage` were **all present and all ignored**. Joins Roederer (B10), Promontory (B14), Geoffroy (B16 — where an **exact vintage match** was also ignored). 🔴 **Do NOT fix by "read the section heading"**: Batch 12 measured the **inverse** failure — 152 `label=null` rows, 147 wrongly `exact`, always the flagship. ⚠️ **Kazumi and Pillot must not be counted as negative controls**: their producers are absent from canonical, so neither direction *could* fire |

### Batch 17 — new numbered entries

🔴🔴 **Batch 17 moves the problem upstream a third time.** Batch 15 found canonical's **values**
wrong on rows the pipeline calls correct. Batch 16 found the **producer's own material**
self-contradictory. **Batch 17 finds canonical's *identity of the producer* wrong** — the field every
other check is keyed on. **Three of six producers have a canonical producer string with no evidence
path in any producer, registry or certification source, and one of those strings is fabricated
outright.** No confidence value exposes any of it.

#### CDX-38 · A source-string-orphaned record — canonical cannot reach the records built from its own input

🔴🔴 **P0. The third defect shape, and it is neither a gap nor a conflict.** Canonical holds
`liger-leblanc-belissand-2022` and `liger-leblanc-millandes-2013`, corresponding **1:1** to the two
`Louis Liger Leblanc` OBP rows. **The `id` slug preserves the menu string `liger-leblanc`; the
`producer` field alone was rewritten** to `Louis Liger-Belair`. The matcher compares only `producer`,
so it reports `producer_state=unresolved` on the very rows the records were built from.

**Not `CDX-23`** — the records exist. **Not a conflict** — nothing competes. **Not the
`label=null` family** — `_parts.label` is non-null on both rows.

✅ **Detection recipe (cheap, canonical-wide, no research needed): scan for records whose normalised
`id` slug diverges from the normalised `producer`.** Population unmeasured; 2 confirmed.

#### CDX-39 · A fabricated producer attribution, already committed inside canonical

🔴🔴 **P0, and the first Research Layer finding of an invented value in canonical.** The `producer`
rewrite in `CDX-38` names `Louis Liger-Belair`. **Disproved three independent ways:** ① the same menu
prints `Comte Liger-Belair` **correctly** in two other rows of the same section, so the string is not
a mangling of it; ② neither `Belissand` nor `Les Millandes` is among Domaine du Comte Liger-Bélair's
**14 climats**; ③ `Louis Liger-Belair` **is not a wine business in the French register** (INSEE-Sirene
3 spellings, EUIPO-TMview 3 spellings with a positive control returning 20 hits for `liger-belair`).

**Two bottles / $540 sit in canonical under an unrelated famous domaine's name.** This is
`D-2026-08-05-08` (the `leflaive` defect) **already committed inside canonical**, resting at
`confidence 0.0` — **it becomes customer-facing the moment it is promoted.**

🔴 **Probable root cause is the schema, not a one-off mistake: `producer` has no way to express
"not established", which likely *forced* a value.** Fixing the two records without adding that
representation invites the same fabrication again.

#### CDX-40 · The canonical producer string itself has no evidence path — 3 of 6 producers

🔴 **P0.** The producer name is the key every other check hangs on, and it is unverified.

| Producer | Canonical stores | Producer's own site | Label (visible face) | Public register |
|---|---|---|---|---|
| Comte Liger-Bélair | `…Liger-**Bé**lair` | `Bélair` **0** / `Belair` **152** | — | INSEE + Ecocert EU cert: **unaccented** |
| G. Roumier | `Domaine **Georges & Christophe** Roumier` | `Georges & Christophe` **0** | **`Domaine G. Roumier`** | `DOMAINE G ROUMIER ET SES FILS` (SIREN 778173427) |
| Louis Liger Leblanc | `Louis Liger-Belair` | *(no site exists)* | — | **absent — see `CDX-39`** |

⚠️ Both are **already baked into the producer id** (`producer:domaine-georges-and-christophe-roumier`).
The Liger-Bélair accent sits on a row at **`confidence 1.0`**.

#### CDX-41 · `vintage: "—"` cuvée records — `CDX-6` is an undercount by ~2.5×

🔴 **P0, and it rewrites an existing entry.** `CDX-6` records "~130 of 928 canonical records are not
bottles". **Measured across the whole export: 328 of 928 (35.3%) carry `vintage: "—"`**, plus 88
`NV`; **only 512 have a real vintage.**

⚠️ **The reporting consequence is the dangerous part.** For `phelps-insignia` the intake evidence
reads `canonical の 'Insignia' に vintage 2022 無し（保有: ゼロ件）` — **literally accurate, but it
reads as "one vintage is missing" when it means "this cuvée has no vintage dimension at all."**
Roumier is the same shape (all four records `vintage: "—"`). **Distinct from the benign Gonon
vintage-gap shape, and the evidence string cannot tell them apart.**

#### CDX-42 · Canonical stored values contradict the producer's own fiches — in a display field with no confidence check

🔴 **P0. `CDX-5`/`CDX-26` family, but in `obp_note`, which is customer-facing and unchecked.**
Roumier: Bonnes-Mares new oak canonical **`40–60%`** vs the estate's own fiche **`30%`**; Musigny
canonical **`30–50%`** vs fiche **`Pas de fûts neufs`** (zero) — **exactly inverted.** ⚠️ The areas
in the same records match the fiches **to two decimals**, so the record *looks* verified.

Also: **`roumier-echezeaux` is a wine the estate has never published** — current list 11 wines,
archived 2006–2010 site the same 11, **no Échézeaux in 26 years of site history** — yet canonical
carries `0.35ha` / `Flagey-Échézeaux` prose. And `phelps-insignia` stores `subregion =
`Napa Valley — Stags Leap / St. Helena`` contradicting the label (`NAPA VALLEY` only) while
**omitting the actual largest source (Rutherford 34%)**, asserts a 1978 transition found nowhere in
producer material, says `new oak 60–90%` where 2022 is **100%**, and carries a customer-facing
`obp_note` of **`$250–350/btl`** against an **OBP price of $1,095**.

#### CDX-43 · A producer domain that belongs to a *different* producer of the same surname

🔴 **P1. `CDX-9`/`CDX-34` in its most dangerous form: the trap is the domain, not the string.**
**`domaine-roumier.fr` belongs to Domaine *Laurent* Roumier** (SIRET `38265498600019`, per its own
`mentions légales`) — **not** to the subject of the OBP rows. **The most natural search string
returns the wrong producer.**

Scale: **11 `Roumier` entities, 6 wine producers in one village, 3 on one street** (4 / 10 / 14 rue
de Vergy). **8 `Liger-Belair` legal persons** in Burgundy. ⚠️ And the **website publisher can be a
different legal person from the estate**: Comte Liger-Bélair's site is published by `SAS COMTE
LIGER-BELAIR` (SIREN `830699930`, NAF **46.34Z négoce**), while the wines come from `SCEA DOMAINE DU
COMTE LIGER-BELAIR` (SIREN `429010846`, NAF 01.21Z). **A producer domain is not proof of who the
producer is — read the legal operator.**

#### CDX-44 · `Yountville` — one token, an AVA and two different vineyards

⚠️ **P1. The `CDX-35` (`Koshu`) shape, domestically.** 🏛 §9.160 defines a **Yountville AVA**, but
Joseph Phelps's `Yountville` is a **vineyard in the Oak Knoll District** (§9.161) — and the FFF
register independently shows a **second `Yountville Vineyard` belonging to Domaine Chandon.** **Any
pipeline resolving that token as an AVA is always wrong for this producer.**

#### CDX-45 · A ToS/`robots.txt` conflict — `D-2026-08-06-12` does not cover it

🔴 **P1, and it needs an Akio ruling, not code.** Joseph Phelps's `/terms/` **forbids "data mining,
robots"** while its `robots.txt` **allows everything** with `Crawl-delay: 10` (honoured). The text was
**quoted as data and never acted on**. `D-2026-08-06-12` makes a `robots.txt` `Disallow` binding; it
says nothing about a **ToS that is stricter than the machine-readable directive.** ⚠️ Expect
recurrence — this is boilerplate on many estate sites.

#### CDX-46 · TTB COLA is CAPTCHA-gated — three independent confirmations

🔴 **P1. A whole evidence class is now closed, and the failure mode is silent.** TTB Public COLA
returns a **CAPTCHA** (F5/Shape, `bobcmn`, "What code is in the image?"), confirmed by **three
agents in this batch**. CA SOS = Incapsula **403**; CA ABC unreachable; USPTO/EUIPO unreachable.

**Consequence, measured:** FUTO's **legal entity, permit number and premises address are all
unknown**, so the `5500`-as-street-number hypothesis is **unverified** (`Silverado` 0 hits; contact
is a P.O. Box). `INSIGNIA`'s trademark status is unretrieved. 🔴 **All recorded as *not retrieved*,
explicitly NOT *not registered*.** No agent bypassed the CAPTCHA. ⚠️ **Any future code that treats a
COLA miss as absence will be wrong**, and `CDX-36` should be read together with this.

#### CDX-47 · `CDX-30` has three forms and is *not* a base rate

⚠️ **P1 — this entry narrows `CDX-30` rather than widening it.** Batch 17 found two new forms and one
clean negative:

- **Second form — no PDF needed.** Cheval Blanc publishes no PDFs at all, yet its own material gives
  **four surfaces (39 / 39,5 / 42 / 32,54 ha)** and **five parcel counts (51/52/55/56/59)**, and its
  **undated** overview says CF 55% / Merlot 40% while the **2018 vintage census** says Merlot 48% >
  CF 47%. 🔴 **Root cause: the general pages carry no reference year. Values need a *basis year*, and
  canonical has no field for one.**
- **Third form — the producer deleted its own primary data.** FUTO's archived pages carry per-vintage
  **case counts and bottling months**; the live site reproduces the tasting notes **verbatim** but has
  stripped those lines, and replaced the named founders with a corporate subject. **Loss along the
  time axis of the same URL.** A pipeline reading only the live site concludes "production not
  published" — wrongly.
- ✅ **Clean negative.** For Joseph Phelps, text extraction and 150 dpi visible-face rendering **agree
  exactly** on both PDFs, and the bottle photo matches the sheet's vintage. **`CDX-30` is not a base
  rate** — it must be tested per producer, not assumed.

⚠️ **And the statutory layer is not exempt.** 🏛 INAO's plain `Saint-Émilion` cahier des charges,
ch. VI, **cites the wrong SIQO** (`Saint-Émilion grand cru`) — verified with two extractors **and a
110 dpi page render**. Separately, the INAO Beaune product page's only downloadable PDF is **named
`CDC-Bellet.pdf`** (legitimately a multi-AOC compendium, but a machine-readable surface that
disagrees with its content). **A `🏛` class does not guarantee internal consistency.**

### Batch 17 — evidence added to existing entries, no new numbers

| # | What Batch 17 adds |
|---|---|
| **CDX-15** | 🔴 **A fifth resolution, by a fifth route — and this one makes the test inapplicable.** FUTO's front label carries **`FUTO` and a two-digit vintage, nothing else** (read at 1400px across 4 official bottle shots): no `Estate`, `5500`, `Oakville`, `Stags Leap District`, `Cabernet Sauvignon` or `Napa Valley`. **The two wines are distinguished only by metal colour** (copper = 5500, silver = Oakville). The "is the word on the label" test that settled Ridge / Turley / Darioush / Chappellet **cannot be run here**. ✅ Separately, `Proprietary Blend` **is** a `CDX-15` instance for Insignia and falls on the **Dominus side** — 2022 Insignia is **92% CS**, so a varietal designation was lawful under 🏛 §4.23(b) with 17 points to spare; the label prints `RED WINE`. **Better than Dominus: the estate publishes its *reason*** — Joe Phelps chose the name to *"emphasize the importance of blending as a determinant of quality over varietal designation."* |
| **CDX-23** | ✅ **Two clean gap confirmations** — Cheval Blanc and FUTO are absent entirely and **the matcher is correct** in both. Cheval Blanc's 10 whole-record substring hits are **all `producer='Bordeaux'` vintage-guide reference records** (the `CDX-6` non-bottle class, exactly as Figeac found); FUTO returns **0 and 0**, so the short-token false-positive risk did not materialise |
| **CDX-33** | ⚠️ **Reproduced twice more.** The intake evidence string says `canonical 384 生産者`; **three further independent measurements this batch return 383.** Not quoted in any dossier |
| **`label=null` family** | 🔴 **Three CORRECT instances, and they must not be "fixed".** Roumier both rows (Bonnes-Mares' two soils are vinified apart but **assembled for bottling**; Corton-Charlemagne is *"le seul vin blanc du Domaine"*) and Phelps row 1 (the wine genuinely **has no cuvée name** — the label prints brand + varietal + AVA). **No physical-label task for any of the three.** 🔴 **The opposite of Batch 12's Bordeaux verdict: the test must be run per producer, never applied section-wide.** ⚠️ Cheval Blanc is the contrary case in the same batch — **both rows genuinely unseparable**, proved: `Le Petit Cheval`'s label **also** prints `St Émilion Grand Cru` and its bottling line reads `Mis en bouteille au Château Cheval Blanc`; `petit cheval` = **0 hits in 704 rows** across 3 spellings; and for 2018 **both wines are labelled 14,5°**, so alcohol cannot split them either |
| **CDX-12** | ⚠️ **Second and third instances of literal double-quotes stored inside `name`** — `liger-belair-aux-cras-2009` (`'"Aux Cras"'`) and the `Le Millandes` record. **An ingest-path artefact, not producer-specific** |
| **Statutory** | ✅ **Three settled questions worth reusing.** ① The **Saint-Émilion classification does not move with a later arrêté**: 2014 and 2018 sit inside the 2012 arrêté's window (`à compter de la récolte 2012`) and both labels print the `A`, despite the estate's 2021 withdrawal — the **exact mirror of Figeac's promotion**. ② 🏛 **§4.26 asymmetry**: one winery cannot be inside both Oakville (§9.134) and Stags Leap District (§9.117), so `Estate bottled` cannot be lawful on both FUTO wines absent a second bonded premises — **no violation alleged**, the estate never uses the term. ③ **Chambolle-Musigny is named in Corton-Charlemagne's `aire de proximité immédiate`**, which is *why* a Chambolle house may legally make it |
| **Registers** | ✅ **Positive controls now run in BOTH directions and both directions fire.** Cheval Blanc **is** in Agence Bio (numéroBio 60268) — but from **2024-03-12**, and the certified productions are **vegetables/fruit/flowers/herbs**; `Raisin de cuve` and `Vins de raisin` are **absent** (3 positive controls return both). The engagement covers the **polyculture, not the vines**. FUTO and Phelps are the **inverse of Darioush**: both are in the **FFF register** (Phelps with 7 certified vineyards) while **neither producer claims it** — Phelps says `Fish Friendly` **0 times** in 143,732 chars. **A register can contradict a producer's claim *and* a producer's silence** |
| **Retrieval** | 🔴 **A 403 by User-Agent is NOT producer refusal.** Comte Liger-Bélair's host (o2switch `tiger-protect`/`badbots`) returns 403 by UA **while `robots.txt` grants full access**. Must be distinguished from `CDX-31` in every dossier's `## Sources` |

### Batch 18 — new numbered entries

🔴🔴 **Batch 18's headline is not a new defect layer — it is that one of this file's own entries was
wrong, and being wrong cost dossiers.** `CDX-46` declared an evidence class closed on three
independent confirmations. **Two of four Batch 18 agents walked straight into it**, and the label
evidence they retrieved is what carried two producers over the bar that this project had predicted
would fail. **`CDX-46` is restated, not deleted** (`D-2026-08-07-04`). Everything below was measured;
none of it was investigated beyond the dossier in hand.

#### CDX-48 · TTB COLA is intermittent, not closed — and its attachment endpoint misattributes labels

🔴🔴 **P0, and it is half a retraction.** `CDX-46` recorded COLA as CAPTCHA-gated. **Measured in one
batch, same registry, same day: 2 agents in with no challenge** (6 certificates + 10 label images
including the exact 2024 menu vintages; **603 records** for another producer), **2 agents blocked by
Imperva** (`support ID: 5964387807088105562`). **No agent bypassed anything.**

✅ **Working request shape, measured:** date range **≤15 years**; `receivedCodeArray` and
`classTypeDesired` must be **POSTed** — otherwise the form **silently re-renders as if nothing
happened**; `?action=search` with `productOrFancifulName` + `productNameSearchType` and `%` wildcards.
🔴 **Attachments appear only under `action=publicFormDisplay`, not `publicDisplaySearchBasic`** — so
the basic detail page **falsely reads as "no label images"**, which is very likely part of what was
recorded as a wall.

🔴🔴 **Hazard (a) — misattribution.** `publicViewAttachment.do?filename=…` **ignores `filename` and
returns the session's last-viewed COLA's attachment.** Measured: **10 files byte-identical at
267,435 B**, and **one producer's request returned another producer's label.** Per-certificate session
isolation defeats it (8 attachments, **8 distinct md5s**). **Any ingestion of COLA images without
session isolation will fabricate attributions.**

🔴 **Hazard (b) — COLA's own error rate.** Measured *within single producers*: a **Sancerre filed
`origin = 50 ITALY`**; dry whites filed `88 DESSERT/PORT/SHERRY` and `80 TABLE RED WINE`; brand
**`HUBERY LAMY`**; cuvée `CUVEE HAUT DENSITE`. ⚠️ **And approval dates lag label vintages by 3–7
years** — values read off a retrieved label must not be transferred to the menu's vintage.

#### CDX-49 · `subregion` carries a rank the same record's `classification` denies — customer-facing

🔴🔴 **P0. The Chanterêves shape (`CDX-26`) with the contamination source now proved.**
`lamy-concis-du-champs-2021` stores `subregion = "Chassagne-Montrachet Premier Cru"` while its own
`classification` says **village**. Five routes agree it is a **village** wine (the domaine's own range
list, which has a *separate* premier cru heading; its own front label at 2012 and 2016; 🏛 INAO's
Chassagne 1er cru climat table — `Concis` **0 hits**, 4 positive controls; 🏛 DGFiP cadastre).
**Row `ec54e27541` is `exact` / `confidence 1.0`. A $580 village wine presents to a guest as Premier
Cru.**

🔴🔴 **And the source is identified: the importer's physical back label.** TTB COLA
`15041001000094` (2015) reads `1ER CRU LE CONCIS DU CHAMP / APPELLATION CHASSAGNE MONTRACHET 1er CRU
CONTROLÉE`, prepared by the importer; the domaine's own front label says village. **Third measured
instance of importer text winning inside canonical (after `CDX-27` and Moncuit), first proved with the
artefact.**

✅ **Detection recipe (cheap, canonical-wide, no research):** flag every record whose `subregion`
contains `Premier Cru` / `Grand Cru` while `classification` does not — an **internal** contradiction
needing no external source. Population unmeasured; 1 confirmed.

#### CDX-50 · `_parts.appellation` has no defined semantics, and accepts strings that are not appellations

🔴 **P1. Two distinct failures, one field.** (a) **`chavignol` on 2 rows is not an appellation** —
proved on 7 routes: the in-force Sancerre CDC (*décret n° 2011-1021*) contains it **0 times**, the only
DGC is `Val de Loire`, it is a **lieu-dit cadastré** inside commune Sancerre, both producers' labels
print `SANCERRE`, and 🏛 INAO's only registered `Chavignol` denomination is **a goat cheese**.
⚠️ Canonical stores the same token in `subregion` with an **inconsistent separator**
(`Sancerre — Chavignol` / `Sancerre · Chavignol`) — same word, two layers, neither defined.
(b) **Nested AVAs have no rule**: row `246d1ed70c` holds the *vineyard's* AVA (`yamhill carlton`) while
the producer **declares `Willamette Valley`** on both the 2022 and 2023 tech sheets — and the same
producer has a **different wine** that genuinely carries Yamhill-Carlton. Lawful either way
(🏛 §9.183 nests inside §9.90; 85% met both ways); **the estate elected the parent AVA and the field
cannot express that choice.**

#### CDX-51 · A menu-side appellation defect is structurally undetectable — the matcher observes only canonical

🔴 **P1.** `_parts.appellation` is built from the menu string, so a row whose **printed appellation
contradicts both canonical and the producer's own label** is neither detected nor corrected.
Measured: Kistler row `e9d797de90` prints `Russian River Valley`; the estate's bottle shot (600 dpi)
and **both** tech sheets say **`Sonoma Coast`**; `Russian River Valley` appears in **no** producer
source. 🏛 The two AVAs **overlap** (§9.66 / §9.116, enumerated from the eCFR structure API), so
**§4.25(e)(4)** governs which name is lawful — a rule the pipeline has no representation for.

#### CDX-52 · The cuvée dimension cannot express intra-climat subdivisions — `CDX`-side of `Récolte du Domaine`

🔴 **P1. Second instance, and again *unreachable* rather than a gap.** Domaine Hubert Lamy lists
**`Derrière chez Edouard` and `Derrière chez Edouard Haute Densité` as separate items under the same
Saint-Aubin premier cru heading, both planted 2000**, plus a third red `Vieilles Vignes` — **three
wines sharing one climat name** at identical producer / appellation / rank / vintage. **The axis lives
inside the cuvée string; there is no separate entity to point at** (as with Olivier Leflaive's
`Récolte du Domaine`). Canonical holds **0** records for `edouard` on whole-record substring.
⚠️ **Treating row `6b1b70ec79` ($3,200) as a gap would create a duplicate** — the Laurent-Perrier
lesson; the gap/unreachable distinction is load-bearing.

#### CDX-53 · Canonical's `region` vocabulary has no Oregon — a producer cannot be promoted into it

🔴 **P1. Re-measured a year after Batch 9 and unchanged.** 928 records = **France 845 / USA 79 /
Japan 4**, and **all 79 USA records are `region='California'`**. `Soter`, `Willamette`, `Yamhill`,
`Mineral Springs`, `Beacon Hill` return **0 hits** on producer-equality *and* whole-record substring.
🔴 **Promoting Soter is a vocabulary change, not a producer insert** — the same shape as `CDX-17`
(missing Oregon) and Batch 14's missing `Zinfandel` grape category. **Two Oregon producers now hold
dossiers (Eyrie, Bergström) plus Soter — the vocabulary gap now blocks three.**

#### CDX-54 · A certification is registered under a name that is not the producer's, and canonical has no field for it

🔴 **P1. `CDX-43` in register form.** 🏛 **Demeter USA holds Soter's biodynamic certification as
`Mineral Springs Ranch`, not `Soter`** — 185 members enumerated a–z with a passing positive control;
searching the brand returns **0** and the naive conclusion "not certified" is **wrong**. **Canonical
has no registrant-identity field**, which is precisely the field that makes a certification claim
verifiable. ⚠️ Registers split **three ways** for this one producer: Demeter **yes** (other name),
Salmon-Safe **yes** (own name), LIVE **absent** from 284 enumerated members *while the estate claims
LIVE certification on every tech sheet* — recorded **"not listed", never "not certified."**

#### CDX-55 · Producer authorship cannot be inferred from the producer's own domain

🔴 **P1. The mirror image of `CDX-27`.** `CDX-27` is canonical ingesting an **importer**. This is the
inverse: **non-producer text sitting on the producer's own domain.** Soter's `/founders/` is a
**verbatim Wine Spectator article reprinted** with a self-declared byline (*"Written by Tim Fish for
Wine Spectator"* … *"READ ON winespectator.com"*), and `/our-story/` is **live Lorem ipsum**.
🔴 **Detection depended entirely on the estate labelling it. An unlabelled reprint is undetectable**,
and every rule in this project that treats "the producer's domain" as the authorship test would ingest
it as `✅`.

#### CDX-56 · The matcher orders vintage after cuvée and discards usable filtering

🔴 **P1.** Row `86010a32fb` evidence, verbatim: `キュヴェが candidate のため vintage 階層は評価しない`.
**Evaluating vintage `2014` first would have dropped `Long Vieillissement`** — canonical holds only
`1999` for it — turning a **3-way candidate into a 2-way** at zero research cost. Measured: 3 → 2,
`confidence 0.0` unchanged. ⚠️ The dossier resolved it from the producer's own release rule
(*vingt-cinq ans* for Clos des Goisses, so a 2014 L.V. **cannot exist in 2026**), but **the pipeline
had the information to narrow it and did not use it.**

#### CDX-57 · Nothing checks `_parts.rank` against canonical `classification`

🔴 **P1.** Row `5b621b0ab0` carries `_parts.rank = "Grand Cru"` against canonical
`Cuvée 1522 Rosé Extra Brut **Premier Cru**` and still scores **`confidence 0.9`**; the only flag
raised is `producer_spelling`. **Canonical is right and the menu is wrong** — proved by recovering the
**deleted** 2012 fiche from the Internet Archive and reading *that vintage's own label* at 600 dpi,
with the 2018 Blanc's genuine `Grand Cru` label as a control, and confirmed at clause level by 🏛 INAO
(Mareuil-sur-Aÿ is **Premier Cru only**; the mention attaches to `raisins récoltés` — **the Gaston
Chiquet rule, second firing**). Measured: 1 of 2 rows, label-verified contradiction, **undetected**.

#### CDX-58 · Cuvée-name normalisation merges two distinct producers; `_collision_risk` is producer-only

🔴 **P1.** `Monts Damnés` is spelled **four ways by four authorities** — Pascal's label
(`Les Monts Damnés`), François's label (`Monts Damnés`), COLA, and the cadastre (`LES MONTDAMNES`
Sancerre / `LES MONTS DAMNES` Verdigny). 🔴 **The menu has the two producers' forms exactly
backwards**, and prints Pascal as `Mont Damnes` — **a singular that exists on neither label.**
**Stripping accents and articles merges two distinct producers' cuvées**; both also make a
`La Grande Côte`. ⚠️ **And `_collision_risk` is computed producer-only**: it reads `LOW` on all four
Cotat rows, while `Le Concis du/des Champs` is filed by **4 different producers** in COLA. **The
producer key must be SIRET-backed** (`CDX-9`).

#### CDX-59 · The soft-404 hazard has migrated into the public registers

⚠️ **P2, but it invalidates enumeration silently.** Batches 8–9 recorded producer sites returning
**HTTP 200 with HTML** for wrong URLs. Batch 18 measures it in two new places: **`USDA Organic
INTEGRITY` returns HTTP 200 + an SPA index for every unknown path** (and now requires an **API key**,
signup = account creation, **refused**), and `kistlervineyards.com/wine/<any-slug>` returns **HTTP 200
with the index page** — *"any enumeration treating 200 as existence will fabricate wines."*
✅ **Counter-case in the same batch:** `sotervineyards.com` returns a proper `404`, so enumeration
there is safe. **Verify the body, never the status code.**

### Batch 18 — evidence added to existing entries, no new numbers

| Entry | Evidence added |
|---|---|
| **`CDX-46`** | 🔴🔴 **Restated as *intermittent*, not closed** — see `CDX-48` and `D-2026-08-07-04`. **Do not treat it as a closed evidence class in any future brief.** |
| **`CDX-5`** | 🔴 **Fifth consecutive Champagne producer with a wrong `dosage`.** Philipponnat's house dosage is an **invariant 4.25 g/L across every fiche 2008–2019**; canonical stores **3 g/L** and **5 g/L** on the two OBP records (plus 4.5 on `clos-des-goisses-2015`, found incidentally). Grape splits wrong on both rows (65/35 vs **71/29**; 80/20 vs **73/27**); Clos des Goisses ageing `7+` vs **`neuf ans`**. Also **Kistler**: canonical's `description` asserts `全房発酵` against the sheets' **`destemmed fruit`**, `ニュートラル樽中心` against **60% new** (`neutral` = **0** occurrences anywhere), and `Old Wente Clone` where **`Wente` = 0 occurrences**. Prior: Billecart (19 items), Roederer, Laurent-Perrier, Krug |
| **`CDX-12` / `S-2`** | ⚠️ Further instance: canonical stores `"Le Concis du Champs"` **with literal double quotes**. 🔴 **Population now measured: 110 of 928 `name` values begin with a literal `"`** — previously counted at 9 across Batches 5–7 |
| **`CDX-41`** | ✅ **Independently re-measured and confirmed by two agents: 328 / 928 (35.3%) carry `vintage: "—"`** (NV = 88; real vintages = 512). 🔴 **And `保有: ゼロ件` is the Roumier shape a second time** — all 3 canonical Kistler records are `vintage: "—"`, i.e. *cuvée* records, so "no 2024" means something different from a gap |
| **`CDX-9`** | 🔴 **`CDX-43`-scale re-measured on two new surnames. 61 `Cotat` legal persons** nationwide, **11 in postcode 18300** (one is a **car garage**), 8 under NAF `01.21Z` of which **4 are in Chablis**; separation holds **only at SIRET**. **6 `Lamy` legal persons** in Côte-d'Or NAF `01.21Z`, two sharing an address. Philipponnat's most natural search string returns a **SIREN closed in 1992**, one digit off the live one. 🔴 **And the active legal person named `PASCAL COTAT` (SCEA SIREN `901332601`, created the day after the predecessor closed) has a gérant who is not a Cotat** — date of change not retrievable, **not interpreted** |
| **`CDX-30` / `CDX-47`** | ✅ **Four more clean negatives, by four different mechanisms** — Kistler (text layer and 150/600 dpi render agree); Philipponnat (agree, **and** FR/EN byte-equivalent in every number, so **not** a Batch 8 degraded-translation case); Soter (clean **because there is no text layer at all** — type fully outlined, no `/OCProperties`, `/OCG`, `/Annots`, `/JS`, `/EmbeddedFile`); Hubert Lamy (**no producer PDF exists to test**). 🔴 **`CDX-30` is decisively not a base rate.** ⚠️ **But the Roumier form fired on Hubert Lamy** via COLA's 3–7 year approval lag |
| **`CDX-45`** | ⚠️ **Recurrence rate measured: 2 of 6, not universal.** Soter recurs (ToS forbids scraping, `robots.txt` allows all); **Kistler and Philipponnat are clean negatives** (0 occurrences of `data mining` / `robots` / `scraping` in their terms); **Hubert Lamy has no ToS page at all.** 🔴 **Still needs an Akio ruling, but cost it at ~1 in 3** |
| **`CDX-31`** | 🔴 **Second measured instance of `D-2026-08-06-12`'s price.** Hubert Lamy's `robots.txt` disallows **`/document/`** — honoured and not fetched — **which is very likely where any distributable material sits**, so that producer's per-vintage absence is inseparable from the directive. First instance was Gaston Chiquet (~55%) |
| **`CDX-23` family** | 🔴 **Two producers absent from canonical entirely** — `cotat` returns **0** on whole-record substring across all 928 records, as does `Soter`. **Recorded as gaps, not conflicts** (the Abreu precedent); no register class covers "producer not present" and forcing one would be wrong. 🔴 **Inverse case at Kistler**: `kistler-sonoma-coast-pn` has **zero evidence path across 5 routes** while the **evidenced** `Russian River Valley Pinot Noir` is **absent** from canonical — *canonical holds what has no evidence and lacks what does* |
| **`label=null` family** | 🔴 **A third face, distinct from Batch 12's over-proposal and Promontory's under-proposal.** Kistler row `297018925a` returns `unresolved` — which is **correct, but for a reason the matcher did not have**: the estate supplies **three** evidenced candidates (appellation-level `Russian River Valley Pinot Noir`, `Laguna Ridge Vineyard`, `Silver Belt / Cuvée Natalie`). 🔴 **`label=null` correctness depends on the *producer-side* candidate count, which the matcher never observes.** A `CDX-15` instance was explicitly **declined** here — candidate ① is unproven |
| **`CDX-15` / `3f-10`** | ✅ **Sixth confirmation that pattern existence is not evidence.** Soter's `'Estates,'` is **not** a category word: it is **printed on the label** (1400 dpi) and the estate calls it a **series** of four wines, with the plural doing real work (2022 = **95% Eola-Amity Hills Estate + 5% Mineral Springs**). Ridge's company, not Grgich's |

### Batch 19 — new entries

#### CDX-60 · Token-subset containment manufactures a false `exact`, and it drops the token that carries the meaning

🔴🔴 **P0. The first wrong `exact` traced to the comparison itself rather than to stored data.**
Denis Bachelet row `fd41f75d44` is `match_state: exact` at **`confidence: 1.0`** with all four
sub-states `exact`. Its evidence reads *"名称トークン集合一致: `'cote de nuits'` ≡
`'Côte de Nuits-Villages'`"* — a **token-subset** match that discards `Villages`. 🏛 The INAO cahier
des charges (real PDF, md5 recorded, body verified per `D-2026-08-08-03`) admits **five communes
only** — Brochon, Comblanchien, Corgoloin, Fixin, Premeaux-Prissey — and permits exactly one
alternative name, `Vins fins de la Côte de Nuits`. 🔴 **There is no AOC called `Côte de Nuits`.**
⚠️ **The claim is not that the canonical record is wrong** — Gevrey sits in the AOC's *aire de
proximité immédiate* — **the claim is that nothing supports the `exact`.** Recommended state:
`candidate`. **Fix: subset containment must not yield `exact` when the discarded token is an
appellation-defining term; and an appellation-typed field must be validated against a controlled
AOC vocabulary rather than compared as free tokens.**

#### CDX-61 · The matcher gave opposite verdicts to two identically-shaped rows, and one evidence string is factually false

🔴🔴 **P0, and it is the reason `confidence` cannot be trusted as a filter.** Both Denis Bachelet
rows have the same shape — printed string ⊂ canonical `name`. Row 1 → `exact` / `1.0` (`CDX-60`).
Row 2 (`5eb80a89ae`, `Gevrey-Chambertin` 1991) → `unresolved` / `0.0`, with the evidence string
*"`'Domaine Denis Bachelet'` の canonical キュヴェ 2 件に一致無し"* — 🔴 **which is false**:
`bachelet-gevrey-1991` exists with **that exact vintage and subregion**, differing only by
`Vieilles Vignes` inside `name`. **Third consecutive batch in which `confidence 1.0` / `exact` was
wrong (15, 18, 19).** 🔴 **Consequence: neither `match_state` nor `confidence` carries information
about which of two identically-shaped rows was judged correctly, so neither can gate an automated
pass.** ⚠️ Row 2 is **unreachable, not a gap** — creating a record would duplicate (the
Laurent-Perrier lesson, third firing).

#### CDX-62 · `_parts.label = null` conflates "no cuvée exists" with "the cuvée was not printed"

🔴 **P1. One batch measured both meanings, which is what makes this actionable.**
**Dunn = no cuvée exists.** The estate's own words in two captures **seven years apart**: *"Dunn
Vineyards produces **two labels**, Howell Mountain and Napa Valley."* `cuvée`/`cuvee` = **0 across
164,431 chars**, and the control is decisive — when Dunn *does* have a cuvée it names it
(`El Camino`, `Trailer Vineyard`). **Denis Bachelet = a cuvée exists and was not printed**
(`Vieilles Vignes`, which TTB files as a *separate* Fanciful Name and which occurs **0 times** in
both INAO statutes — an unregulated commercial mention). 🔴 **Making `cuvée` nullable is correct but
insufficient. Fix: `label_state: absent | unprinted | unknown`**, which is precisely the axis
Closing Mode needs — it separates a row that is solvable from one that is nonexistent. **Correct key
for the `absent` case: `producer × appellation × varietal × vintage`.**

#### CDX-63 · No intra-record field-consistency check — one record contradicts itself

⚠️ **P2, cheap to detect.** Bollinger's canonical record states **160 ha** in `house_style` and
**180 ha** in `terroir` **in the same record** (the house says 180). The `house_style` string is
**copy-pasted into all four Bollinger records**, so a single error propagates producer-wide. Same
family as Batch 18's Hubert Lamy record whose `subregion` said Premier Cru while `classification`
said village. **No check compares two fields of one record against each other.**

#### CDX-64 · No detector for a numeric value with no producer evidence path

🔴 **P1 — this is `CDX-40` extended from producer strings to numeric fields.** Bollinger's
`aging: "30-36 months"` has **0 hits across FR, EN, JA and the archived fiche**; the house says only
"more than twice the appellation minimum". 🔴 **And Denis Bachelet's two records carry the
byte-identical `aging: "18 months barrel (30% new oak)"` for two different wines 15 vintages
apart** — the **Roumier form baked into canonical**, not merely risked. Also `terroir_en: "Jadda
soils"`, a word absent from both INAO statutes and every public source checked, and `points: 93/90`
with no source. **Fix: every numeric/attribute field needs a provenance + source-layer field** —
which `NEXT_ACTIONS.md` already identifies as the strongest outstanding canonical-schema argument.

#### CDX-65 · Invariant fields drift between vintages of the same cuvée, and nothing notices

🔴 **P1, with a clean control inside one producer.** Bérêche's `bereche-rive-gauche-2020` matches the
house verbatim (including `4,386 bottles`). **`-2017` and `-2014` are wrong in the same six fields**
— name, grapes (`PN ~60 / Meunier ~40` vs the house's **100% Meunier**, stated invariably across
**11 years**), subregion (`Ludes Premier Cru` vs **Mareuil-le-Port**), terroir (**Vesle** vs
**Marne**), a `Premier Cru` tag (🔴 **Mareuil-le-Port is in neither INAO list — legally
unclaimable**), and description. 🔴 **One error propagated into four fields and was then duplicated
into a second vintage record.** **Fix: fields that are invariant across vintages of one cuvée
(grape composition, commune, terroir, rank) must be checked for consistency across that cuvée's
records; divergence is a defect signal, not data.**

#### CDX-66 · `_parts.varietal` accepts category words that are not varietals

🔴 **P1, measured project-wide.** `proprietary blend` appears as `_parts.varietal` on **12 rows
across 8 producers** — Colgin, Dominus, Harlan, Hudson, Joseph Phelps, Mayacamas, Opus One, Ridge.
🔴 **It is the menu's word, not the producer's**: Colgin's TTB labels read **`NAPA VALLEY RED WINE`**
and field 10 `GRAPE VARIETAL(S)` = **`N/A`** on all six winery-filed COLAs. `Cabernet Sauvignon` on
the other Colgin row is likewise not on the label (the winery says "Cabernet Sauvignon-**based**").
**Fourth instance of the Grgich `'Estate,'` / Mayacamas shape.** **Fix: a controlled varietal
vocabulary plus a separate `category_word` slot.**

#### CDX-67 · `producer_state: unresolved` conflates "absent from canonical" with "ambiguous candidates"

🔴 **P1, and it directly blocks Closing Mode's arithmetic.** Colgin and Dunn are both
`producer_state: unresolved` because **they do not exist in canonical at all** (research work),
which is a different thing from a producer with ambiguous candidates (matcher work).
**Fix: `producer_absent` vs `producer_ambiguous`** — this would make the binding remaining-producer
count directly computable from intake instead of hand-mapped in `coverage.py`.

#### CDX-68 · The USA appellation vocabulary cannot express a nested AVA — measured across all 79 records

🔴 **P1, wider than `CDX-53`'s "no Oregon".** All **79** USA canonical records carry
`region = 'California'` (a single value) and 🔴 **`appellation_id = None` on 79 of 79.** AVA
granularity survives only as free-text `subregion` — **38 distinct spellings for 79 records**,
including `Napa Valley — Atlas Peak` and `— Coombsville`. 🏛 Enumerated from the eCFR structure API
(288 part-9 sections machine-listed): **§9.23 Napa Valley**, **§9.94 Howell Mountain**, whose (c)
reads verbatim *"is part of the Napa Valley viticultural area"*, with §4.25(e)(3)(ii)'s 85% rule
retrieved. 🔴 **That parent/child relation is structurally unrepresentable.** ⚠️ **And `Pritchard
Hill` is not an AVA at all** — **0 hits in 27 CFR Title 27** (positive control: `Howell Mountain` =
4) — yet canonical stores `subregion = "Napa Valley — Pritchard Hill"` on `Continuum Estate` and the
menu prints `'Pritchard Hill,'` on a Chappellet row.

#### CDX-69 · The intake evidence template prints a wrong denominator on every unresolved row

⚠️ **P3, trivial, and now confirmed five times.** Every `producer_state: unresolved` row carries
*"canonical **384** 生産者に一致・別名・近似いずれも無し"*. The measured figure is **383**, now
re-measured by three further agents in this batch alone. **The verdict is correct; the denominator
is boilerplate and wrong.** ⚠️ **`CURRENT_STATE.md` already forbids quoting 384.**

#### CDX-70 · A base year printed as a vintage is invisible to the matcher, though canonical already models it

⚠️ **P2, and the fix is cheap because the target representation exists.** Bollinger row
`a76245c448` prints `'PN VZ15,' Brut` with `source_vintage_raw: 2015`. 🔴 **The `15` is a base year,
not a vintage declaration** — settled four ways: the house verbatim (*"L'année 2015 est le **socle**
de cet assemblage"*), 📄 the house's own fiche using the **field name** `Base wine:` with no
`Vintage` field (design-level evidence), **no 4-digit year on the label**, and the control on the
same page — `La Côte aux Enfants`, which **does** print `2012`. 🔴 **canonical already stores
`vintage: "NV (Base: 2019)"`, so this is a data problem, not a schema problem.**
**Fix: when `_parts.label` ends in two digits matching `source_vintage_raw`, flag a probable base
year and match against the `NV (Base: YYYY)` form.** Today it surfaces only as bare `unresolved`.

#### CDX-71 · The `dosage` contamination correlates with the English page, not with Champagne

🔴 **P1 — a better hypothesis for `CDX-5`, and it is testable without research.** The
five-consecutive-Champagne-producer streak **broke at six**: Bérêche's canonical `3 g/L` **matches**
the house, and two of Bollinger's records at `6 g/L` are **correct**. But Bollinger's Special Cuvée
is stored `7-8 g/L` — 🔴 **exactly the English page**, while the **French** says **6–7** and the 2014
fiche says 8–9. Control: PN VZ15's FR and EN both say 7, so the split is real, not an extraction
artefact. **Fix / detection recipe: list every producer whose FR and EN pages carry different
numbers for the same field; that set is the predicted contamination population.**
⚠️ **Related caution for any normalisation work: "always take the French" acquired its first
counter-example.** Bérêche's **label** and EN `<title>` read `Bérêche` (circumflex) while its
**French pages carry the house's own typo** `Bérèche` (grave). **The label decides, not the language.**

### Batch 19 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| **`CDX-46`** | 🔴🔴 **Refined again: the challenge is *action-scoped*, not site-scoped** (`D-2026-08-08-02`). Browser: basic search and `publicDisplaySearchBasic` **open** (961 hits on `%BACHELET%`; Colgin read **38 records + 6 label images**, all SHA-256-distinct under per-certificate isolation). 🔴 **`action=publicFormDisplay` — the only path to label images — challenged 3/3** (support IDs `…082437673`, `…082437785`, `…082440601`, `…082441097`); the Barthod agent hit an image CAPTCHA **in a browser too**. **Batch totals: `curl` 0/5, browser 1 of 3. Nothing bypassed.** 🔴 **Cost: both sub-bar dossiers are sub-bar because no label could be read.** ⚠️ **And the approval-to-vintage lag measured at 11 years** (2013 approval, vintage 2002), longer than the recorded 3–7. **A successful basic search is not evidence that images are reachable** |
| **`CDX-12` / `S-2`** | 🔴 **Measured properly at last, and the project's own figure was an order of magnitude low.** Batches 5–7 said "9+"; Batch 18 said 110 begin with `"`. The scan now gives **89 records whose `name` is *fully wrapped* in literal double quotes and 175 of 928 containing a double quote at all.** ⚠️ **86 of the 175 use quotes meaningfully — a blanket strip would be wrong.** Barthod's `"Les Véroilles"` is one of the 89 |
| **`CDX-9`** | 🔴🔴 **The sharpest instance yet: the register-name route AND the domain route both land on the wrong producer.** `domaine-bachelet.fr`, `domainebachelet.fr`, `domainebachelet.com`, `bachelet.wine` **all belong to Domaine Jean-Claude Bachelet et Fils, Saint-Aubin**, whose `<meta name="author">` reads `Domaine Bachelet` — while **Denis Bachelet's own viticulture company is literally registered `DOMAINE BACHELET`** (SIREN `424004547`) and 🔴 **no `DENIS BACHELET` exists under NAF `01.21Z` at all.** **21 `Bachelet` legal persons** under 01.21Z; **`Bachelet-Ramonet` is two legal persons** at one address; **`BERNARD BACHELET` is another active vigneron in Gevrey-Chambertin, ~300 m away.** ⚠️ **`Bérêche`: 29 legal persons, 6 in Ludes, three at one address**, plus 5 more Bérêche growers at Verzenay/Verzy. 🔴 **And the menu's misspelling `Berthod` collides with a real active grower** — `DOMAINE AURELIE BERTHOD`, SIREN `829792928`, NAF 01.21Z. ✅ **The mandatory `Bachelet` ↔ `Bachelet-Monnot` pre-check was confirmed at SIRET, not merely repeated** |
| **`CDX-40`** | 🔴 **Fired again, in the same village as Roumier: no legal person named `Domaine Ghislaine Barthod` exists in the French register** — the person is registered `BARTHOD-MICHEL, Ghislaine`. 🔴 **Her sole trader (SIREN `343319042`, since 1986) was CLOSED on `2025-07-25`; the only active Chambolle vineyard entity is now `BOILLOT-BARTHOD` (SIREN `440146546`).** ⚠️ **Both OBP vintages (2017, 2020) fall in the window where both coexisted — the bottling entity is undetermined.** ✅ **Clean negatives: Bollinger** (label, `<title>`, mentions légales and SIRET `33459477700016` all agree, RCS/SIRET/TVA match the register exactly) |
| **`CDX-23` family** | 🔴 **Two more producers absent from canonical entirely — the Abreu/Soter shape, now at five.** `Colgin` and `Dunn` both return **0 on producer-equality**. ⚠️ **Both whole-record substring scans returned pure collisions and nothing else**: `colgin` hits two `Aubert Wines` descriptions ("ex-Peter Michael / Colgin"), and `dunn` hits **`Jeb Dunnuck` inside an Egly-Ouriet `obp_note`** — the Bollinger `bolling` / `Claude Bolling` shape. 🔴 **Report collisions separately from hits.** Also `jubilation`/`cariad`/`ix estate`/`tychson`/`herb lamb`/`Trailer`/`Retro` = **0 each** |
| **`CDX-45`** | ⚠️ **Held at 2 of 6 — the rate is stable at ~1 in 3 across two batches — and the price is now a number.** 🔴 **Bollinger is the purest form: no `robots.txt` at all (404, zero machine-readable limits) plus a database *sui generis* clause in the CGU forbidding "l'extraction ou la réutilisation répétée et systématique". The agent fetched 21 of 153 FR pages, so every negative count in that dossier is scoped to 21 pages, not the site.** Colgin's **superseded 2024** terms forbade "data mining, bots, spiders" and allowed search spiders *"but not caches or archives"*; **its current terms contain none of those words.** Clean negatives: Dunn (0 hits across a 13,773-char ToS), Bérêche (no clause), Barthod and Denis Bachelet (no site to have one). **Quoted as data, acted on in no way, no legal interpretation performed** |
| **`CDX-31`** | 🔴 **Third and fourth measured instances of `D-2026-08-06-12`'s price, all recorded rather than worked around.** `domaine-magnien.com` disallows seven language paths — **not fetched**; **CCOF's member API sits under a disallowed `/wp-json/` — not fetched**, so CCOF is "not listed", never "not certified"; Colgin's `/credits` — **not fetched, live or archived** |
| **`CDX-59`** | ⚠️ **Three more soft-404 forms, none caught by status code or size.** Dunn's archived `sitemap.xml` is **md5-identical to `/contact/`**; Bollinger's `charte.pdf` returns **HTTP 200 with HTML** (caught by `file`) and its **404 page is 339,824 bytes**, so a 404 looks like success on size alone; champagne-bollinger.com is a Nuxt SPA whose **URLs require a trailing slash** or 302 to a 333-byte stub. 🔴 **And the hazard reached the statutory layer** — see `D-2026-08-08-03`: a **valid 120-page PDF of five unrelated AOCs** was served from all three Chambolle-Musigny INAO pages, and `file` passes it |
| **`CDX-41`** | ✅ **`383` re-measured by three more agents. The `384` boilerplate is now `CDX-69`** |
| **`CDX-15` / `3f-10`** | ✅ **Seventh confirmation, and the largest population yet: `proprietary blend` on 12 rows across 8 producers** — see `CDX-66` |
| **`CDX-51`** | 🔴 **Reinforced from the producer side.** Bérêche's `Rilly-la-Montagne` is a **real cuvée on an unlinked page** (HTTP 200, full fiche, absent from the grid, the sitemap and the 2026 Livret), 🏛 statutorily valid — the INAO cahier des charges **expressly authorises commune names as wine names**, and this house names five cuvées that way — and `rilly` appears in **0 of 928** canonical records. 🔴 **The menu is right and canonical is empty: a true gap, not the Batch 14 appellation-in-cuvée-position shape.** Use the label/statute spelling `Rilly-la-Montagne`, not the menu's `Rilly La Montagne` |
| **`CDX-57`** | 🔴 **A rank was never checked at `confidence 0.95` with `cuvee_state: exact`.** Barthod row 2 prints `Premier Cru`; 🏛 `Les Véroilles` is the first of Chambolle's 24 premier cru climats **but its `LIEUDIT` column reads `Les Véroilles (en partie)`**, and Ch. XII §2 lets non-1er-cru parcels carry the same climat name at **≤ half the appellation's type size**. 🔴 **So the name exists legally as both village and premier cru; only the physical label decides.** Flagged **unverified**, not called wrong |
| **`CDX-55`** | 🔴 **The inverse shape: a producer rewrote its owner's own words.** LVMH's 2017-11-21 release says *"selective **acquisition** of the best existing terroirs"* and states **60% sold / 40% retained**; Colgin's `/history/` prints the same sentence as *"**partnering** with the best terroirs"* and says only "strategic partner" (`majority`/`stake`/`acquire` = 0 hits). 🔴 **The 🏢 layer contradicts the ✅ layer on the ✅ side's own quotation.** ⚠️ **Counterpart at Bollinger: ownership was NOT established** — SJB is Président of five sister companies but **not of `CHAMPAGNE BOLLINGER`**, whose directors are all natural persons, and French registers do not publish shareholders. 🔴 **That is "unconfirmed", not Cheval-Blanc "silence" — do not blur them** |
| **`CDX-27`** | 🔴 **Inverted at Bollinger: the register says MORE than the producer.** 🏛 Agence Bio records `Production` / `Raisin de cuve` since **2022-07-21**, yet `biologique` occurs **0 times** in the house's pages. Counterpart at Denis Bachelet: **no organic registration at all** (`nbTotal: 0` by SIRET, `est_bio: false`), a different state from Bachelet-Monnot's `ARRETEE` |

### Batch 20 — new entries

#### CDX-72 · An `unresolved` evidence string says "no match" when the truth is "too many matches"

🔴🔴 **P0 — this misdirects triage in exactly the wrong direction, and the batch proved it on a row
where the answer was already in the row.** Leclerc Briant row 2
(`obp-beverage-2026-08:794949106d`) is `unresolved` / `0.0` on the evidence
*"'Leclerc Briant' の canonical キュヴェ 8 件に一致無し: 'Brut'"*. 🔍 **Measured: token `brut` is
fully contained in 6 of those 8 names** (`Réserve Brut Biodynamique`, **`Brut Rosé Biodynamique`**,
`Blanc de Blancs Millésimé Extra Brut`, `1er Cru Blanc de Meuniers Millésimé Brut Zéro`,
`Les Basses Prières Millésimé Brut Zéro`, `Rosé de Saignée Extra Brut`). 🔴 **The rule
(containment AND unique) rejected correctly; the evidence stated the wrong reason.** The
distinction is operational, not cosmetic: **"no match" tells a reviewer to suspect a canonical gap;
"not unique" tells them to go find a disambiguator** — and here the disambiguator was in the same
row, as the menu section `ROSÉ`. **Fix: emit the candidate set and the rejection reason
(`zero_candidates` vs `ambiguous_candidates`), never a bare "一致無し".** Same family as `CDX-67`
(which is the producer-level form of the identical conflation) and `CDX-69`.

#### CDX-73 · Third variant of `label = null`: the cuvée name is carried by the menu's *section heading*, and it is 100% recoverable

🔴🔴 **P0. This is the variant `CDX-62`'s enum is missing, and it is the only one that is losslessly
solvable.** Marc Hébrart's two rows print wine `Premier Cru Brut` with `_parts.label = null` under
the section `FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`. **`Spécial Club` is the cuvée
identity** — a collective designation of the Club Trésors de Champagne with its own per-vintage
blind approval, not an AOC term (🏛 confirmed: `club` occurs **0 times** in the 28-page Champagne
cahier des charges). 🔴 **Unlike `absent` (Dunn) and `unprinted` (Denis Bachelet), which are not
recoverable from the row, `section_carried` is fully recoverable — the information was never lost,
it was parsed into a field nothing reads.** **Fix: extend `CDX-62` to
`label_state: absent | unprinted | section_carried | unknown`, and make `source_section` an input
to the matcher.** ⚠️ **The same batch produced a second, independent instance**: Leclerc Briant
row 2's colour is carried only by its `ROSÉ` section heading (`CDX-72`). **Two producers, two
sections, one cause.** 🔴 **This also explains the pairing in `CDX-60`/`CDX-61`: the containment
rule takes `_parts.label` as its input, so a `null` label cannot enter the branch at all — the
false `exact` and the wrong-reasoned `unresolved` are the two sides of one rule.**

#### CDX-74 · A canonical cuvée name contains a word that exists in no producer, label or regulatory source

🔴 **P1 — and the dangerous part is that the match still verifies.** canonical stores
`Réserve Brut Biodynamique` and `Brut Rosé Biodynamique`. ✅ **`Biodynamique` = 0 across the
house's 26 FR pages (39,781 chars, fetched range)**; 🏛 **0 across all 91 `LECLERC BRIANT` TTB COLA
`FANCIFUL NAME` values**; 🏛 **0 on four physically-read labels (2019 and 2026).** The matcher's
evidence excuses the difference as *"canonical merely carries style words (Brut / Grand Cru etc.)
in the name"* — **true for `Brut`, false for `Biodynamique`, which is not a style word.**
🔴 **Consequence for method: a synthesised canonical name still produces a *supported* containment
match. `match_state` being right does not validate the name it matched to.** **Fix: a detector for
canonical name tokens with zero occurrences in any producer-authored or regulatory corpus.**

#### CDX-75 · `vintage: "NV"` discards a surrogate key this producer prints in plain text — stronger than the Krug iD

🔴 **P1 — extends `CDX-70` and answers `V-1` for a second producer, with no lookup required.**
🏛 ✅ Leclerc Briant's back labels carry, in plain language, **harvest year + bottling (tirage)
month + disgorgement month + dosage + lot code** — measured on a 2019 approval
(*Harvest 2014 / Bottling: July 2015 / Disgorged in December 2018 / Dosage: 4g per litre /
Lot BR 64*) and again on a 2026 approval seven years later
(*Vendanges 2022 / Tirage : 07 / 2023 / Dégorgement: 04 / 2026 / Lot RE22*). ✅ **The house's own
fiche PDFs carry the same four fields on all 19 cuvées.** 🔴 **Where the Krug iD is a code
requiring a lookup, this is human-readable on the bottle.** ⚠️ **Not applicable to the two OBP rows
as written** — the menu prints no year, so which lot the restaurant holds is undetermined. **The key
exists; it was not captured.** **Fix: model disgorgement/tirage as first-class, and stop letting
`"NV"` be the terminal value for a wine that discloses a base year.**

#### CDX-76 · Farming certification is stored producer-level but is granted cuvée-level — and the gap is customer-facing

🔴🔴 **P0 for customer-facing harm, and it is the second such entry after `CDX-26`.** Leclerc
Briant is **organic** at producer level (🏛 three concordant routes with positive controls: Agence
Bio `numeroBio 115094`, Ecocert's own certificate registry, and the physical label
*"certified organic by ECOCERT France SAS FR-BIO-01"*). 🔴 **But Demeter is granted per cuvée and
per year**: the Demeter France register lists **11 named cuvée+year items**; the house's own fiches
mark **7 of 19** cuvées `Certifié Bio et Demeter`; and **both OBP wines are `Certifié bio` only** —
no Demeter logo on the fiche (read at 5× magnification), none on the label. 🏛 **Biodyvin: not a
member** (full 224-name roster enumerated, 11-house positive control). 🔴 **A producer-level
"biodynamic" flag would make a sommelier say something false about these two specific bottles.**
⚠️ **The house's own page invites the error** — *"l'ensemble du vignoble Maison est certifié bio et
biodynamie"* — while the next paragraph explains why it does not reach these wines: **bought fruit
from growers "certifiés bio ou en conversion."** Not a contradiction; **a different subject.**
**Fix: certification needs a scope (`producer | cuvée | cuvée+vintage`) and a source register.**

#### CDX-77 · Nothing checks a printed vintage against the vintages the producer actually released

🔴 **P1. The menu may be selling a wine that does not exist.** Marc Hébrart row 2 prints
**Spécial Club 2021**. 🔴 **Negative on all six routes the dossier reached**, including the
club's own vinothèque, whose range tops out at **`1973 à 2020`.** ⚠️ **The dossier deliberately
stops short of asserting non-existence** (it cannot prove the club's boutique is exhaustive) — but
`vintage_state` has no way to express "the producer has no such release", only "matched" or
"unresolved". **Fix: a `vintage_state: not_released` verdict backed by the producer's or the
appellation body's own release list, and a flag when a printed vintage exceeds the newest release.**
🔴 **Operationally this is a Must-Not-Say item today: confirm the year on the physical bottle
before selling that row.**

### Batch 20 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| **`CDX-46`** | ✅🔴 **First clean negative in four batches, and it breaks the generalisation.** On Leclerc Briant, **`action=publicFormDisplay` was executed on 6 certificates and returned HTTP 200 with the complete TTB F 5100.31 form 6/6** — no CAPTCHA, no bot check — and **7 label images** were retrieved via `publicViewAttachment.do`. 🔴 **Batch 19's 3/3 challenge must NOT be read as "always challenged"; the behaviour varies by session, not only by action.** ⚠️ **Counterpart at Hébrart: COLA yielded no importer record**, so the same route that carried one dossier was empty for the other. 🔒 **No challenge was encountered and none was solved or bypassed** |
| **`CDX-45`** | 🔴 **Recurred, same shape as Bollinger — the rate is now 3 of 8 across three batches.** Leclerc Briant's `robots.txt` exists (HTTP 200, 106 B) with **0 `Disallow` lines**, while `/fr/legal/` §4 invokes *Code de la propriété intellectuelle* L.342-1 to **"interdit l'extraction … de la totalité ou d'une partie substantielle du contenu"**. 🔒 **Quoted as data; no legal interpretation performed; not acted on in either direction.** ⚠️ **Conservative measures taken instead of a ruling: the ~26-page EN mirror was not fetched, no long quotations, all negative counts scoped to the 27 pages actually retrieved.** 🔴 **And the denominator is unmeasurable here — `sitemap.xml` returns HTTP 500 (831 B Symfony error page), so "27 of N" has no N** |
| **`CDX-64`** | 🔴 **Two more instances, one of them on a farming claim.** canonical marks Marc Hébrart **`Practicing Organic`** — **negative on three routes**, including 🏛 Agence Bio opened with **two positive controls** before the negative was accepted. **A farming claim with no evidence path is the highest-harm variant** (see `CDX-76`). Second instance: Leclerc Briant's `description` carries **personal names with no traceable route at all** ("three châteaux", a named former owner) |
| **`CDX-62`** | 🔴 **Extended by `CDX-73` to a four-value enum.** The `section_carried` variant is the only one that is **losslessly recoverable from the row**, which changes the fix from "record the distinction" to "record the distinction *and* read `source_section`" |
| **`CDX-5` / `CDX-71`** | 🔴 **Dosage contamination found again, on a house whose FR/EN split is not the cause.** Leclerc Briant's stored `dosage` is wrong on **three** records, measured against 2–4 label generations plus the house fiches. ⚠️ **Different mechanism from Bollinger's English-page hypothesis — the contamination source here is canonical-internal**, so `CDX-71`'s "list producers whose FR and EN disagree" recipe will **not** surface it. **Two mechanisms, one symptom** |
| **`CDX-65`** | 🔴 **A cuvée's *name* is the field drifting here, not a spec value, and it drifted four times in five years** — two independent routes agree (📄 Internet Archive captures of the house's own `Les Classiques` list, 🏛 TTB COLA `FANCIFUL NAME`): `Brut Réserve` → `Réserve Brut` → `Réserve Extra Brut`, and `Brut Rosé` → `Rosé Extra Brut`. 🔴🔴 **Therefore the OBP menu's `Brut` is NOT a menu defect — the house genuinely printed it; the menu is pinned to an older generation.** ⚠️ **Confirmed by two 2019 front-label images on one template: cuvée name on one line, `BRUT` on the next.** **Add: a cuvée-name-over-time axis, or every rename becomes a false gap** |
| **`CDX-6` / `CDX-58`** | ⚠️ **ID-prefix inconsistency inside a single producer** — Hébrart's `hebrart-special-club-*` records do not share one prefix convention with the producer's other records. Cheap to detect, and it defeats prefix-based grouping |
| **`CDX-9`** | ✅ **Two clean authenticity passes, one of them non-trivial.** Leclerc Briant: 🏛 INSEE/RNE RCS + SIREN + TVA match the house's own legal page exactly, and **SIREN `325397875` runs continuously from 1982 with no closure record — so the 2010s ownership change was NOT a change of legal person.** Hébrart: **SIREN `411662596`** confirmed against the label's own `Elaboré par EARL HEBRART` |
| **`CDX-40`** | ⚠️ **The "label decides, not the language" rule (`CDX-71`) needs a tie-break of its own.** The menu prints `Hebrart`, canonical prints `Hébrart` — and **the label is not decisive here**, because the same label also drops the accent in `Elaboré`. 🔴 **An in-label control showed the label's typography, not the house's spelling, was doing the work. Do not apply the rule mechanically** |

### Batch 21 — new entries

#### CDX-78 · `grep` silently returns a false negative on a latin-1 official register — and the positive control runs through the same broken path

🔴🔴 **P0 for method, not for the product — this is the first entry that invalidates the
project's own verification discipline rather than a data value.** Every absence claim in this
workstream is accepted only when a **positive control** proves the route works. 🔴 **A latin-1
register defeats both halves at once.** Measured on the official HVE annuaire (**25,445 rows**,
June 2025): `grep -i "rieussec"` returned **exit 1** (no match), while Python's `csv` module with
explicit `encoding="latin-1"` found **two rows**. `grep -c "sauternes\|fargues"` returned **0**
where **34 rows** exist. ⚠️ **The control fails identically**, so the operator sees "claim absent,
control absent" and concludes the register is unreachable — or worse, sees a control that happens
to be pure-ASCII succeed and trusts the accented negative. **Fix: decode official registers
explicitly and never grep a downloaded register file as bytes. Any prior batch's negative finding
taken by `grep` over a non-UTF-8 register is unverified** — ⚠️ **this is forward-binding and does
not assert that any specific earlier finding is wrong.**

#### CDX-79 · The `_parts.label` state enum is at four values and the batch measured three more — one of them on a different field

🔴 **P1, and it extends `CDX-62` / `CDX-73` twice over.** The enum stands at
`absent | unprinted | section_carried | unknown`. Batch 21 measured:
**① `overloaded`** — Zind-Humbrecht's `label` holds `Clos Jebsal, Sélection de Grains Nobles`,
which is a **lieu-dit plus a statutory mention** fused by the parser. 🏛 `Sélection de Grains
Nobles` is defined in the AOC Alsace cahier des charges (Pinot gris: **306 g/l must, 18.2 % natural
TAV**, enrichment forbidden, codified 1984-03-01). **All three `_parts` fields have swapped roles**
on that row — `appellation` is empty while `appellation_display` holds `Pinot Gris`, a *dénomination
en usage*. **② `present_and_correct`** — Pommery's `label` is right and the failure is entirely
upstream in `producer`; the four-way split applies **only when `label` is null**, which no consumer
currently knows. **③ 🔴 `producer_carried`, and it is on the PRODUCER field** — Rieussec's `label`
is correctly `absent` (proved on the estate's own label template) **and the row is still not
unique**, because in Bordeaux the producer column carries producer *and* wine identity, and the
estate makes two Sauternes. ⚠️ **`producer_carried` is the exact mirror of `overloaded`, found
independently in the same batch: label field overloaded in Alsace, producer field overloaded in
Bordeaux.** **Fix: the state belongs on the row, not on one field.**

#### CDX-80 · canonical stores a *product name* in the `producer` field, and the intake already flagged the collision risk

🔴🔴 **P0 for modelling. The single record `y-by-yoshiki-pommery` carries
`producer = "Y by Yoshiki × Pommery"`, so the Champagne house has no producer entity in canonical
at all.** Proved a product name, not a legal person, on **five routes**: 🏛 `q=yoshiki` over the
French register returns **12 legal persons, zero under any wine NAF** (positive controls
`q=pommery` **1,016**, `q=vranken` **65**); ✅ the label read at 5–9× from the house's own image
prints `by YOSHIKI × CHAMPAGNE POMMERY / BRUT / A Reims France` — **only POMMERY carries the word
`CHAMPAGNE`**; 🏢 the parent's 2024 URD names `Vranken-Pommery Production` SAS (SIREN `337280911`)
as the producing entity and contains **`Yoshiki` 0 times in 1,710,519 characters**; and the blender
is a registered officer of three group companies. 🔴 **The intake row already carries
`_collision_risk: HIGH` with the exact consequence spelled out — "Pommery の他キュヴェが将来コラボ
実体にぶら下がる".** ⚠️ **Every other Pommery cuvée would have to hang off a collaboration entity.**
**Fix: a collaboration/co-branding relation distinct from `producer`.** 🔒 No schema is proposed here.

#### CDX-81 · A `producer:` id exists on the matcher side with no canonical counterpart, and the evidence string is true while implying the opposite

🔴 **P1, and it is a third distinct shape.** The project has recorded producers **absent from
canonical entirely** (Abreu, Soter, Colgin, Dunn, and now Cathiard, Hudson, Rieussec — **eight
instances**) and producers **present with a real cuvée gap** (Zind-Humbrecht, verified 2 records).
**William Fèvre is neither**: `proposed_canonical_producer_id: producer:domaine-william-fevre`
resolves, `producer_state` is `exact`, and 🔴 **the id does not exist in
`migration/out/export/` at all** — it lives only in `research/store/t-01/shells.json` and
`intake/store/t-btg/*.json`. ⚠️ **The evidence string `producer_has_no_cuvee` is literally true and
tells a reviewer to look for a missing cuvée, when what is missing is the producer record.**
**Fix: `producer_state` must distinguish "matched in canonical" from "matched in a store that is
not canonical".** ⚠️ **This defect was found because a brief asserted the wrong shape and the agent
checked** — it is not visible from the intake row alone.

#### CDX-82 · When the producer is absent, the evidence string is byte-identical across rows for different wines

🔴 **P1.** Sylvain Cathiard's two rows differ in `label` (`Les Dames Huguette` /
`Aux Thorey`), `appellation`, `rank` (null / `Premier Cru`) and price ($330 / $1,300) — and their
`evidence` arrays are **byte-identical**: *"canonical 384 生産者に一致・別名・近似いずれも無し"*.
🔴 **Because the producer never resolves, the matcher never evaluates the cuvée, so the fact that
these are two different wines is erased from the evidence entirely.** ⚠️ **A reviewer triaging by
evidence string cannot tell a $1,300 premier cru from a $330 regional wine.** Related: canonical
holds **zero** `Hautes Côtes de Nuits` records — a whole appellation class is missing, so promoting
that row has no structural precedent. **Fix: emit row-distinguishing evidence even when the parent
is unresolved.** ⚠️ **The `384` denominator is still being emitted unfixed in Batch 21 — `CDX-69`
is now three batches old.**

#### CDX-83 · A producer's primary material is served from its *former* parent's infrastructure

⚠️ **P2, and it defeats a plausible ingestion rule.** William Fèvre's official fiches and bottle
images are still generated on demand by **`api-vins.bouchard-pereetfils.com`** and an S3 bucket
(`bpfbdd`) belonging to the **previous** owner's group, while the estate itself was retired into
`lafite.com` between 2025-06-24 and 2025-08-17 and `williamfevre.fr` now 301s there. 🔴 **Any
crawler or provenance check that gates on "the URL host matches the producer's domain" cannot reach
this producer's primary material at all.** ⚠️ **Related and separately measured: `lafite.com`'s
`robots.txt` carries an empty `Disallow:` (all-allow) while the Akamai edge 403s any non-browser
user-agent — including on `robots.txt` itself.** **Fix: provenance must record the retrieved host
*and* the producer relationship, not infer one from the other.**

#### CDX-84 · The `appellation_display` type error is introduced downstream of intake, which stored the value correctly

⚠️ **P2, and it narrows where to look.** Pommery's row has `appellation` empty and
`appellation_display = "Brut"` — a **statutory dosage category** sitting in an appellation field,
while `style` **already holds `brut`**. 🔴 **Intake is not the culprit: `inventory.json` stores
`Brut` correctly in a dedicated `classification_text` field.** The mistyping appears only once
`_parts` is built. ⚠️ **So `CDX-73`'s "read `source_section`" recipe applies here on the
*appellation* axis** — the AOC is in `source_section` and nothing reads it. **Fix is scoped to the
`_parts` builder, not to intake.**

### Batch 22 — new entries

#### 🔴🔴 CDX-78 · **MECHANISM CORRECTED — the cause is `grep`'s binary-file detection, not latin-1**

🔴🔴 **P0, and this supersedes the mechanism stated when `CDX-78` was filed in Batch 21. The
*corrective* stands unchanged; the *explanation* was wrong, and the wrong explanation is dangerous
because it implies the wrong fix.** Reproduced independently by **three Batch 22 agents** on
**three registers**. Measured on the 25,445-row HVE annuaire:

| Command | Result |
|---|---|
| `grep -i "<name>"` | exit 1, **no output** |
| 🔴 **`grep -c ""`** — a pure line count, i.e. the prescribed positive control | 🔴 **exit 1, no output** |
| `LC_ALL=C grep …` | no change |
| `grep -ac ""` | `25446` — agrees **exactly** with Python's latin-1 decode |

🔴 **The file contains ZERO NUL bytes.** One agent narrowed the trigger to the invalid-UTF-8 byte
`0xE9` at **offset 43 — inside the header line** (`Région`). 🔴🔴 **The consequence is the reason
this is P0: `grep` classifies the file as binary and suppresses *all* output, so the positive
control is nullified by the same defect it exists to detect.** The operator sees "claim absent,
control absent" and concludes the register is unreachable. ⚠️ **A latin-1 framing suggests
"add an encoding flag"; the actual rule is `-a`, or better, do not use `grep` on registers at all.**
**Standing corrective: decode registers explicitly in Python. Never grep a downloaded register.**

#### 🔴 CDX-85 · A second register false-negative mechanism, immune to `grep -a` and to `CDX-78`'s fix

🔴 **P0. Reproduced on two producers, and unlike `CDX-78` it survives correct decoding entirely,
because the failure is server-side.** Registers keyed on **name** miss producers filed under a
different registered or trade name — **and a trade-name positive control fails identically.**
Measured: Agence Bio `?nom=conseillante` → **0**, while `?nom=heritiers nicolas` → **1** and
`?siret=…` → **1** (control `?nom=yquem` → 2). Independently: `?nom=coche` returns **27 rows and
omits the known-certified `DOMAINE COCHE FABIEN`**, which `?siret=` returns reliably.
🔴 **Together with Batch 21's Cathiard instance — where `?nom=cathiard` returned the *Bordeaux*
family and would have attached Smith Haut Lafitte's certification to a Burgundy producer — the
name axis is now wrong in three distinct ways: missing, mis-attributing, and silently partial.**
**Fix: query certification registers by SIRET/SIREN. Name queries are not evidence of absence.**

#### 🔴🔴 CDX-86 · The COLA label-image endpoint serves the *previous* request's image within a session — a false-**positive** mirror of `CDX-78`

🔴🔴 **P0, and it is the more dangerous of the pair.** Measured: **7 distinct `filename` values
returned 7 byte-identical streams** (md5 `68cc…`, 32,334 B), **all HTTP 200 with the correct
Content-Type**. Re-fetching with **one fresh session per image** returned **5 distinct images**.
🔴 **`CDX-78` fabricates absence; this fabricates evidence — and neither is visible from status
codes, content-type or body length.** ⚠️ **This matters beyond COLA: label images are the
project's decisive route for `_parts.label` classification, and a silently duplicated image would
make a producer's label template look uniform when it is not.** ✅ **Did not reproduce for a later
agent the same day (three images, three distinct md5s, fresh cookie jar each)** — so it is
intermittent, exactly like `CDX-46`, and must be defended against rather than probed for.
**Fix: one session per image, and checksum every image before reasoning from it.**

#### 🔴 CDX-87 · An ambiguous token-set match is stamped `exact`, and the losing candidate holds the right record

🔴🔴 **P0 — this is the `CDX-60`/`CDX-72` escalation chain reaching the producer axis, and it is
the highest-value single finding of Batch 22.** OBP row `f92114c5cf` prints the bare string
**`Leroy`**. The matcher resolved it to **`Domaine Leroy`**, stamped `producer_state: exact`,
searched that producer's **7** cuvées, found no `Fixin`, and emitted `unresolved` / confidence
**0.0**. 🔴 **But canonical holds `leroy-fixin-2009` — `producer: "Maison Leroy"`, `name: "Fixin"`,
`vintage: "2009"` — matching on appellation AND vintage.** ⚠️ **Both resolutions are valid under
the same rule: `'Leroy' ≡ 'Domaine Leroy'` and `'Leroy' ≡ 'Maison Leroy'` are equally supported.
Two candidates existed, one was chosen silently, and `exact` was printed for a choice that was a
coin-flip.** 🔴 **Research has since established that Domaine Leroy did not bottle a Fixin at all
— the producer's own published holdings lists for 2005 and 2014 bracket the 2009 vintage and
neither contains Fixin or Brochon — so the matcher picked the one entity that could not be right.**
**Fix: when >1 producer satisfies the match rule, the state must not be `exact`, and the evidence
must name every candidate.** Related and independently found: `'Coche-Dury' ≡ 'Domaine Coche-Dury'`
is **prefix-stripped containment, not token-set equality** as the evidence string claims — it
survives only because `coche` happens to be unique across the 383 producers.

#### 🔴 CDX-88 · `_collision_risk` does not consult the count of same-name candidates

🔴 **P1, and it is the field that should have caught `CDX-87`.** Row `f92114c5cf` carries
`_collision_risk: "LOW"` while canonical holds **three** producers whose names contain `Leroy`
(`Domaine Leroy`, `Maison Leroy`, and the unrelated Champagne grower `Rémi Leroy`). Independently
measured on Jamet: `_collision_risk: "LOW"` against **three real Ampuis growers** sharing the
surname. 🔴 **The field appears to score canonical-internal collision only and to ignore both
same-name candidate counts and real-world homonyms — so it is reliably lowest exactly where
`CDX-43` is worst.** **Fix: derive it from the candidate set the matcher actually considered.**

#### ⚠️ CDX-89 · `appellation` is stored as the cuvée, so a downstream consumer sees a cuvée named after an appellation

⚠️ **P1, found independently on two producers in one batch.** For Coche-Dury the single string
`Meursault` is held simultaneously in `_parts.appellation`, `appellation_display`, `printed_rest`,
`normalized_cuvee`, `proposed_canonical_cuvee` **and** canonical's `name`. La Conseillante is the
same shape with `Pomerol`. 🔴 **Anything reading `normalized_cuvee` is told this producer makes a
cuvée called Meursault.** ⚠️ **Related canonical defect on the same producer:
`coche-dury-corton-charlemagne` carries `appellation_id: appellation:meursault` — a different
grand cru AOC filed under Meursault.** **Fix belongs with `CDX-84`'s `_parts` builder.**

#### ⚠️ CDX-90 · `absent` and `unresolved` are the same state, and Closing Mode needs them separated

⚠️ **P1.** Opus One's row has `producer_state: exact`, a cuvée that is **provably nonexistent** —
the winery's own TTB filings leave field 7 `FANCIFUL NAME` blank on both brands — and yet reads
`cuvee_state: unresolved` / confidence `0.0`. 🔴 **A finished row that proved absence is
indistinguishable from a row nothing has touched.** ⚠️ **This is a reporting defect under
`D-2026-08-07-01` specifically: Closing Mode's metric is unfinished work, and this field cannot
express "finished, and the answer is nothing".**

#### ⚠️ CDX-91 · Producer-level shell creation is inconsistent, and unresolved rows can reach no shell at all

⚠️ **P2, two measurements.** ① Of **224 `(brand, menu)` pairs, 120 have a producer shell**:
`inline_producer` → **64/64**, `producer_heading` → **56 yes / 104 no**. 🔴 **Same section, same
layout, opposite outcome: Rieussec has a producer shell, Opus One does not; Dunn has one, Harlan
does not.** ② `shells.json` (1,047 shells) references **620 distinct source lines out of 768
inventory rows**, and **line 936 has no shell at any level** while 925/926/929/933/941 do.
**Fix: state the rule, then enforce it — currently neither is true.**

#### ⚠️ CDX-92 · `D-2026-08-08-03` is insufficient in three separate ways, all measured this batch

⚠️ **P1 — this is a *method* defect, filed here because the fix is a check, not a judgement.**
The standing rule is "read the AOC name inside the PDF body". Batch 22 broke it three ways:
🔴 **① Multi-AOC bundles.** A BO-AGRI document carried **Pomerol on page 1** but held **five
appellations across 88 pages** (Quarts de Chaume, Bourgogne, Jurançon, Saint-Julien) — and `file`
misreported it as **3 pages**. ⚠️ **② The strengthened test false-positives.** "The AOC name set is
singular" fails on legitimate documents, because *déclassement* / *repli* / transitional clauses
name other AOCs by design (Bourgogne, Hautes Côtes de Nuits and Hautes Côtes de Beaune all appear
lawfully inside the Fixin CDC). 🔴 **③ Version correctness is a separate axis entirely.** Two
retrieved CDCs were **`procédure nationale d'opposition` non-final drafts** printing old and new
values side by side (`40 50 hl/ha`), and **`pdftotext` cannot render the strikethrough that
distinguishes them** — so both agents correctly quoted **no yield figure at all**. Also measured:
two appellations' CDCs sharing file type, page count, *arrêté* date **and** BO publication date,
separable only by body text. **Fix: test the name declared under `I.-Nom de l'appellation`, and
test homologation status independently of appellation identity.**

#### 🔴 CDX-93 · Fabricated "official" producer websites — a new species of `CDX-43`, and it targets exactly this project's thinnest producers

🔴🔴 **P0 for research integrity, and it is not a matcher defect — it is a source-authenticity
defect that `D-2026-08-05-09`'s gate does not catch.** Two independent instances in one batch:
① **`ulysse-colin.com`** (one letter off) served a polished site titled **"Official Website"**,
AI-generated, since taken down — apex now **HTTP 451**, `www` shows a Lovable Trust & Safety
notice. Wayback shows the domain blank in 2024 and 2025, so it was **built and killed recently**.
② **`domaine-leroy.fr`** (registered 2025-05-02) and **`maison-leroy.com`** (2024-05-18) serve
polished Leroy-branded bilingual sites that are Lovable-generated, sharing **the same Google
Analytics ID `G-0YVWCL4LGE` across two *different legal entities***, the same favicon, the same
IP, `@lovable_dev` meta left in place, and **zero SIREN and zero mentions légales across 911 KB of
JS** — while the family's own 26-year-old Gandi domains sit parked. 🔒 **No content from any of
these was used as evidence anywhere.** 🔴 **The testable rule: producers with no institution
publishing for them are exactly the ones whose information vacuum gets filled by fabricated
sources — so this project's thinnest dossiers sit in its most contaminated search space.**
⚠️ **Did not reproduce on Coche-Dury** (squatting and a parking page, but no fabrication), so it
is a tendency, not a law. **Fix: the authenticity gate must require a register identifier
(SIREN/mentions légales), not merely a plausible domain and title.**

#### ⚠️ CDX-94 · TTB `class/type` is unusable as style evidence, and a third COLA failure state exists

⚠️ **P2, but it closes off a route that looks authoritative.** ① **Miscoding is endemic and
bidirectional**: Opus One's own dry red filings are coded **`88 DESSERT/PORT/SHERRY/(COOKING)
WINE`** (17 of 30 `OPUS ONE` rows; positive control `DOMINUS` 13 of 18), while Coche-Dury's white
`LES ROUGEOTS` is filed as **both `81 WHITE` and `80 RED`** and a `MEURSAULT ROUGE` is filed as
`81 WHITE`. 🔴 **This is a registry-wide data-entry habit, not a producer-specific error.**
② 🔴 **A third COLA state, distinct from open and challenged**: COLAs `14163003000019` / `…021`
**appear in the results list but return "Unable to process request" on detail**. **"Detail
unavailable" is not "not registered"** — the same discipline `CDX-46` already requires.

#### ⚠️ CDX-95 · NAF-code filtering drops real producers while returning same-name decoys

⚠️ **P2, and it inverts the intended effect of the filter.** `GAEC JAMET` — the actual Côte-Rôtie
producer — is registered under **`01.24Z` (pome and stone fruit)**, so the standard `01.21Z`
(grape-growing) query **omits it** while returning `CHRISTIAN JAMET` and `VIGNOBLE JEAN-LUC JAMET`,
both real but both the wrong entity. Only full address matching recovered the target.
⚠️ **Related, same axis:** register **blank fields are not evidence of absence** — HVE's
`Site internet` column mixes blank / `--` / URL, and Jamet is blank while having a live site.

#### ⚠️ CDX-96 · Canonical id-scheme and name-field inconsistencies within a single producer

⚠️ **P2, cosmetic individually, corrosive in aggregate.** ① **Id scheme splits inside one
producer**: `collin-les-enfers-2014` and `collin-les-maillons` versus
`ulysse-collin-maillons-blanc-de-noirs`, while the producer id is uniformly
`producer:ulysse-collin`. ② **`coche-dury-perrieres` stores its name with literal double-quote
characters** — `"\"Les Perrières\""` — unlike both its siblings. ③ 🔴 **The containment-uniqueness
alias rule breaks for siblings sharing a prefix**: `Les Maillons` is contained in **two** canonical
names, so the rule that correctly resolved `Les Enfers` would be ambiguous on the sibling. **Not
triggered this run — it is latent, and it will fire the first time that bottle appears on a menu.**

#### ✅ CDX-15 · `producer_carried`母数 measured — the Batch 21 framing was too narrow

✅ **Measured, not a new defect: 77 canonical records have `producer == name` — France 73 / USA 4**
(`opus-one`, `quintessa`, `promontory`, `harlan-estate`). 🔴 **Batch 21 named this shape
"Bordeaux-type"; it is general.** ⚠️ **But severity is not uniform, and that is the useful half:
Opus One's second wine is `Overture`, which does not carry the producer name, so the ambiguity
nearly closes — whereas La Conseillante is the worst instance yet found, because its range is only
two wines, both AOC Pomerol, both with a 2017, so *nothing* can be excluded, and the two technical
sheets share an identical footer.**

## Batch 25 additions — `CDX-147` … `CDX-160` (`D-2026-08-08-19`)

> 🔴🔴 **Read `CDX-147` and `CDX-148` first, and read them together: the `CDX-135`/`CDX-136` pair
> is not an A. Margaine peculiarity — it reproduced exactly on a second producer, and a third
> producer showed two *further* fields carrying the menu string verbatim.** The cheapest fix in
> this file just became the best-evidenced one.
> 🔴🔴 **Then read `CDX-152`. A brief written by the orchestrator specified an invalid legal test,
> and the agent refused it before executing.** The control-discipline lesson of `D-2026-08-08-15`
> now has a second half: **the instruction can be the thing that is wrong**, and it fails in the
> same direction — a confident, publishable inversion of the truth.
> ⚠️ **`CDX-150` and `CDX-151` are the two `exact` / `confidence 1.0` rows of this batch. Neither
> is a mismatch. Both are correct matches sitting on wrong content**, which is the fourth
> consecutive batch in which `confidence 1.0` carried no information about correctness.

#### 🔴🔴 CDX-147 · `CDX-135` / `CDX-136` reproduce **exactly** on a second producer — same section, same subset, same opposite-reason pair

🔴🔴 **P0. This is the highest-value entry of the batch, and it costs nothing new to fix.**
H. Goutorbe's two OBP rows sit in `source_section` **`SPÉCIAL CLUB`**, print `Grand Cru Brut`,
carry `_parts.label: null`, and return `unresolved` / `0.0` with `producer_state: exact`.
Canonical holds exactly one record for the producer: `goutorbe-special-club-2012`, whose
**`classification` is `"Grand Cru Brut Special Club"` — the printed menu string is its verbatim
first three words.**
🔴 **The 2012 row exists in canonical and was missed. The 2015 row is genuinely absent.**
**Identical `match_state`, opposite correct handling — exactly A. Margaine's shape (`CDX-136`),
on a producer researched eight days later by a different agent.**
✅ **Consequence: the 17 unexamined `special club` records are no longer a hypothetical blast
radius. Two of two producers whose rows land in that section exhibit the defect.**
🔴 **Any bulk pass keyed on `match_state` alone still produces one duplicate and one wrongly-new
record from each such pair.**

#### 🔴🔴 CDX-148 · The same defect on **two more fields**, on a producer in a different country

🔴🔴 **P0, and it widens `CDX-135` from one field to a family.** Domaine Mie Ikeno's two rows are
`unresolved` / `0.0`; **both have a matching canonical record, and neither is absent.**
- `mie-ikeno-chardonnay-2020` matches on **`classification: "Yamanashi Chardonnay"`** — *verbatim*
  the printed menu string.
- `mie-ikeno-merlot-2020` matches on **`subregion: "Yamanashi Merlot"`** — *verbatim* the printed
  menu string, in a **place** field.

🔴 **The matcher compared the appellation token `yamanashi` and lost both.** The evidence string
reads 「'Domaine Mie Ikeno' の canonical キュヴェ 2 件に一致無し: 'yamanashi'」 — i.e. it had the two
correct records in hand and rejected them.
⚠️ **Neither of these `classification` values is a classification, and `subregion` is not a wine
name: Japan has no AOC-equivalent, so the only defensible values are 日本ワイン or empty.**
🔴 **So `CDX-135`'s fix must read `classification` *and* `subregion`, not `classification` alone.**

#### 🔴 CDX-149 · `source_section` **does not exist in canonical** — 0 of 928 records

🔴 **P1, and it constrains the `CDX-135` fix.** Measured across the whole export: **no canonical
record carries a `source_section` field.** The field exists only on the intake side.
✅ **Therefore the join can only be menu-`source_section` → canonical-`classification` /
`subregion` / `name`; a symmetric field match is not available and must not be designed for.**
✅ **Useful in the other direction too**: it is what proved Alex Moreau's two rows genuinely
absent rather than `CDX-136`-shaped, without a canonical write.

#### 🔴🔴 CDX-150 · A correct `exact` / `1.0` match carrying prose about a **different appellation, colour, grape and vintage**

🔴🔴 **P0, floor-facing.** `leprince-garenne-2022` is a **2022 white Puligny-Montrachet Premier
Cru** record whose `description` and `description_en` are about **Volnay, Pinot Noir, and 2020** —
「ヴォルネーはコート・ド・ボーヌを代表するピノ・ノワールのアペラシオン…2020年の豊かな成熟度。」 /
*"Volnay is Côte de Beaune's premier red appellation… Rich 2020 vintage."* — and are
**byte-identical to the Volnay record's prose.** The matcher returned `exact` / `confidence 1.0`.
🔴 **Wrong on all four axes, in customer-facing text, under a perfect score.** `CDX-146`'s shape,
worse instance: `CDX-146` cited another producer's cuvée name inside otherwise-correct prose;
this is the whole description belonging to a different wine.
⚠️ **Same batch, same shape, third instance:** `petitot-nsg-2022` carries the **2020** vintage's
prose byte-identical to the 2020 record's, and `mie-ikeno-merlot-2020` carries the **Chardonnay's**
prose byte-identical. 🔴 **Three of six producers. This is not an outlier class.**

#### 🔴🔴 CDX-151 · The menu is wrong and canonical is right — `Volnay Premier Cru` vs `Volnay Village`

🔴🔴 **P0, floor-facing, and the first entry in this file where the *menu* is the defective side.**
Row `069d96a016` prints `Volnay Premier Cru` ($340); canonical's `leprince-volnay-2020` says
`classification: "Volnay Village"`; the matcher returned **`exact` / `1.0`** because it compares
the cuvée name `Volnay` and **never reads `classification`** — the `CDX-135` mechanism producing a
**wrong perfect score** rather than a miss.
🏛 **Settled from the homologated cahier des charges (arrêté 20 fév 2026): its 28 premier cru
climats include *neither* lieu-dit the producer names** (`Les Grands Champs` appears in the 2010
PNO version only as a partial constituent of the 1er cru `Les Mitans`; `Les Vaux` is absent from
the Volnay CDC entirely). ✅ **Live positive control: the same producer prints
`BEAUNE 1ER CRU LES CENT VIGNES` on another fiche and plain `VOLNAY` on this one.**
🔴 **A $340 row is presenting a village wine as premier cru** — the `CDX-26` harm shape, reached
from the opposite direction.

#### 🔴🔴 CDX-152 · **The brief specified an invalid legal test, and executing it as written would have inverted the truth**

🔴🔴 **P1 for method, and it extends `D-2026-08-08-15` from controls to *instructions*.** The
Phase 25 brief for a Champagne producer instructed the agent to test the menu's `Grand Cru` by
checking whether the **commune of the producer's registered siège** appears in the 17 grand cru
communes. 🔴 **The cahier des charges keys the mention to the *harvest*, not the domicile:**
`pour les vins issus de raisins récoltés sur le territoire des communes suivantes`.
**Crété Chamberlin's siège is Moussy, which is in neither the 17 nor the 42 — and a Moussy house
bottling grand-cru-sourced Chardonnay as `Grand Cru` is entirely legal.**
✅ **The agent identified the flaw and refused the test before executing it.**
🔴 **The failure would have read "the menu is wrong" — `CDX-132`'s inversion, reached by
*reasoning* rather than by extraction, and therefore invisible to every extraction control.**
✅ **Corrective: a brief's stated test is evidence like any other and must be checked against the
source text before it is run.**

#### 🔴 CDX-153 · The **diacritic** sibling of `CDX-132` — the law spells it `Ay`, everyone else writes `Aÿ`

🔴 **P1.** The AOC Champagne cahier des charges spells the commune **`Ay`**. The producer, the
🏢 Club and canonical all write **`Aÿ`**, which returns **0 raw hits in both versions of the
document**. 🔴 **Searching the law with the spelling everyone else uses yields "Aÿ is not a grand
cru" — the exact inverse of the truth**, precisely as the hyphen-whitespace bug did for
`Villers-aux-Nœuds`. ✅ **`CDX-132`'s corrective must normalise diacritics as well as hyphens.**
⚠️ **Related, and a separate trap: `Aÿ-Champagne` ≠ `Ay`.** The modern commune (INSEE `51030`)
absorbed two former communes; the law grants grand cru to `Ay` only, while `Bisseuil` and
`Mareuil-sur-Ay` sit in the premier cru clause. **Matching on the modern commune name over-grants
grand cru.**

#### 🔴🔴 CDX-154 · TTB COLA has a **third** silence, and the absence of the challenge string proves nothing

🔴🔴 **P1 for method, and it is the mirror of `CDX-133`.** `CDX-133` established that differing
md5s do not prove the search ran. **This batch establishes the converse and then breaks it too:**
- **Form A** (H. Goutorbe): three distinct queries returned HTTP 200, **no** `Your support ID is:`,
  and **byte-identical bodies (39,233 B, same md5)** reading `Please enter at least one search
  criterion.` 🔴 **Identical md5 = the query was never read.**
- **Form B** (Crété Chamberlin): **neither** `Your support ID is:` (0) **nor** `Please enter at
  least one search criterion.` (0) — and the search still never ran. The only discriminator that
  worked was **the positive control returning a byte-identical md5**
  (`7b4d20759d67d61beb26f457bbed087f`, the same value measured in the Batch 23 Brochet run).

🔴 **Consequence: the discriminator must be a *positive* signal — a result table or a result
count. No absence of any marker string may be read as "the search ran and returned nothing."**
✅ **`CDX-46`'s standing rule holds: report "unretrieved", never "unregistered".**
⚠️ **COLA was unusable for five of six producers this batch** — and for Alex Moreau it was the
single route that would have settled both headline `❓`s at once.

#### 🔴 CDX-155 · A producer's **root URL can be dead while the site is alive one path deeper** — and the institutional link points at the dead root

🔴 **P1, and it is the mirror of `D-2026-08-08-13`'s error.** Domaine Petitot's `/` returns
**HTTP 500, 1,458 B, Laravel `Whoops, looks like something went wrong.`**, while `/fr` returns
200 / 41,592 B, `/en` returns 200 / 37,651 B and ten further sub-paths all return 200.
**Negative control `/zzz-nonexistent` = 404 / 1,482 B, so 500 ≠ 404 body.** Archive brackets it:
the root captures `20230726215949` and `20250315034102` carry the **same digest** — broken for
≥ 3 years. 🔴 **The 🏢 BIVB fiche's outbound link points at exactly that broken root.**
⚠️ **And the remedy inverts**: Crété Chamberlin's root is alive while `/fr` and `/en` are 404
(2,206 B), and Frédéric Leprince's root is French while `/fr/` is a 404 — **there only
`robots.txt`'s `Sitemap:` line was a reliable route.**
✅ **Never conclude "site dead" from `/` alone, and never from the institutional link alone.
Try both directions plus the sitemap.**

#### 🔴 CDX-156 · `robots.txt` itself is not reliably `robots.txt` — three hosts returned HTML pages with HTTP 200

🔴 **P1.** `palmares.concours-general-agricole.fr/robots.txt` returns **HTTP 200 with 2,544 B of
Nuxt SPA HTML**; `wine.or.jp/robots.txt` returns **HTTP 200 with the site homepage (20,989 B)**.
🔴 **A fetch that checks only the status parses a web page as a retrieval policy — and reading
`200` as "permitted" is exactly backwards from a compliance standpoint.**
✅ **Check the body for `User-agent:` before treating a response as a policy file.**
⚠️ Related, same batch: `champagne.fr/sitemap_index.xml` **404 = 140,942 B** against the valid
`sitemap.xml` at **685 B** — `CDX-139` reproduced at a **206×** ratio.

#### 🔴🔴 CDX-157 · An INAO / BO-Agri document can be a **valid PDF of the wrong appellation**, and version-newer can be information-poorer

🔴🔴 **P1, and it makes `CDX-145` sharper.** Three distinct forms measured this batch:
- **`extranet.inao.gouv.fr/fichier/PNOCDC-<AOC>.pdf` is not a uniform pattern.**
  `PNOCDC-Chassagne-Montrachet.pdf` = the full 18-page CDC (500,694 B). `PNOCDC-Bourgogne.pdf` =
  a **valid PDF, 241,758 B, `file` says PDF — whose body is a 2-page *extrait* containing only
  another appellation's commune list.** `PNOCDC-Puligny…` returned **6,905 B of HTML** at HTTP 200.
- 🔴🔴 **A BO-Agri `document_administratif` UUID is a *multi-AOC bundle*** — one contained 7 AOCs,
  opened with Bordeaux Supérieur, and its **first `LISTE DES CLIMATS` belonged to Mercurey.**
  ⚠️ **`D-2026-08-08-03` said to confirm the AOC in the body; this narrows it: confirming from the
  document's *head* is insufficient — you must locate the section offset.**
- 🔴🔴 **Two official versions of the same AOC give opposite answers.** "Is `Les Grands Champs`
  premier cru?" → 2010 PNO: 1 hit, as a partial lieu-dit; 2026 homologué: 0 hits.
  **Newer is not better; the older version carried more information.**

#### 🔴 CDX-158 · `annuaire-entreprises.data.gouv.fr` **slugs weld one entity's enseigne onto another's SIREN**

🔴 **P1, on a `.gouv.fr` host, on a dossier's central identity question.** SIREN `420075160`
(`ALEX MOREAU`, active, `01.21Z`) is published under the slug
**`alex-moreau-domaine-bernard-moreau-et-fils-420075160`**, attaching the enseigne of the
**closed** SIREN `443328042` to the **active** one. 🔴 **The authoritative INSEE avis de situation
for `42007516000028` has no `Enseigne` field at all**, the API returns `liste_enseignes: null` /
`nom_commercial: null` for both établissements, and `q=domaine bernard moreau et fils` does **not**
return `420075160`. ⚠️ **The page body is unreadable — HTTP 200 / 212 B / 1 character of text, and
two different slugs return byte-identical content.** ✅ **Never cite a data.gouv slug as evidence
of a trade name.** `CDX-140` (slug staleness) reaching a public register.

#### 🔴 CDX-159 · `CDX-141` narrows again: **both** documented closure fields can be `None` on a closed entity

🔴 **P1.** `CDX-141` established that `recherche-entreprises` list results return
`date_cessation: None` for closed entities and that the closure date lives in the individual
record's `date_fermeture`. 🔴 **`CHAMBERLIN DAMBRON` is `etat: C` with its siège `etat: F`, and
`date_cessation` *and* `date_fermeture` are both `None` — the documented fallback also fails.**
⚠️ **Two further register traps measured the same batch:** an entity can be
`etat_administratif: A` with **`nombre_etablissements_ouverts: 0`** and its only SIRET closed in
1994 (so "still trading" read off the list is wrong); and `recherche-entreprises` can report
`qualite: "Président de SAS"` while INSEE's avis de situation reports **`5499 — SARL`** for the
same SIREN.
✅ **Positive, and cheap:** `CDX-129` fired cleanly three times this batch — H. Goutorbe's
eponymous entity closed **2009-02-01**, three years *before* its 2012 harvest; the entity bearing
the `Bernard Moreau et Fils` enseigne closed **2023-05-02**, before the 2023 harvest; and
Leprince's EI closed **2023-01-01**.

#### ⚠️ CDX-160 · Institutional and producer directory endpoints that **ignore the query and return 200**

⚠️ **P2, but it silently manufactures absence.** The BIVB directory POST search returned HTTP 200
with bodies of **112,507 B (target)** and **112,508 B (known-good control `petitot`)** in which
**neither name appears** — the shape of COLA's "enter at least one search criterion", on a
different institution. **Per `CDX-111` this must be reported as *unretrieved*, not absent.**
⚠️ **Related: BIVB fiche slugs are decorative** — four different slugs, including a positive
control, returned **identical 111,772 B**; identity lives only in the base64 `args`.
⚠️ **And the `Site internet` column of the 🏛 HVE annuaire — introduced this batch as the strongest
domain-derivation route, since it is a public register naming the producer's site — is dirty:**
the live control `SAS T.P.A.` prints **`www.lOUIsjadot.com`**, mixed case mid-word. **A lead, not
a literal string.**

### Evidence added to existing entries

- **`CDX-45`** — fired **once in six** (Frédéric Leprince, 1 declined URL: Instagram). 🔴 **Léclapart's
  shape confirmed by measurement rather than by inference: the producer's site froze in April 2021 and
  `/actualites/` is empty, so Instagram is the only live producer voice, and both unresolved questions
  most plausibly live only there.** **Rate now 11 of 38.** 🔴🔴 **A second, separable ToS question is
  now measured rather than argued:** that site's mentions légales forbids reproduction *"totale ou
  partielle… par quelque procédé que ce soit"* while its `robots.txt` permits every path fetched.
  **Counterfactual measured by the agent: honouring it strictly drops the dossier from 79% to ~45%.**
  **For Akio.**
- **`CDX-69`** — **383 re-confirmed by six more independent agents; intake still prints `384`. Seven
  batches unfixed.** All six dossiers print the disavowal.
- **`CDX-125`** — **name permutation 0/10 on one producer, 0/7 on another; cumulative 0/33.**
  🔴 **Two new failure modes: it returned *real, unrelated businesses*** (a graphic designer at
  `alexmoreau.fr`, an architecture practice at `bernardmoreau.fr`) **that a careless probe would have
  written up as the producer**; and **it cannot generate a domain that expands an initial into a first
  name** (`H. Goutorbe` → `champagne-henri-goutorbe.com`).
  ✅ **`CDX-134`'s email-domain route also failed twice** (a `wanadoo.fr` address; and a producer whose
  mentions légales carries **another producer's domain**, `www.domainephilippeviet.fr`, via
  agency-template bleed on a WordPress multisite). ✅ **What worked: institutional outbound links, the
  HVE annuaire's site column, `schema.org` address ↔ RNE siège convergence, and the producer's own PDF
  fiche.**
- **`CDX-138`** — **two more certifications dated *after* their menu vintages**: H. Goutorbe HVE
  **2024-07-01** (9–12 years after), Crété Chamberlin HVE **2023-06-02** (10 years after the 2013,
  4 after the 2019). **Neither may be attached to those bottles.** ⚠️ Also: `est_bio: False` in RNE is
  a **weak** negative — usable only with a live positive control on the same endpoint, and Agence Bio
  was **DNS-dead** for one producer, so scope and dates were unretrieved, not absent.
- **`CDX-140`** — reproduced on the **producer's own fiche boilerplate across *cuvées*, not only
  across vintages**; on a `.gouv.fr` slug (`CDX-158`); and inverted, as **staleness masquerading as
  contradiction** — a producer's `lutte raisonnée depuis plus de 15 ans` against BIVB's "more than 20
  years", where the producer's page is **byte-identical to its 2021-12-02 capture**. ⚠️ **Also: a Wix
  site's `schema.org` metadata disagreed with its own rendered page** (two different phone numbers).
- **`CDX-146`** — **three further instances in one batch** (see `CDX-150`).
- **`CDX-87`** — live, unresolved, and now measured: canonical holds **only** `Bernard Moreau et Fils`
  while the menu carries a `Bourgogne` blanc from **each** Moreau. 🔴 **`Moreau` alone must never
  become an alias or normalisation key** — 5 registered `Moreau` entities in 21190, 6 more in the BIVB
  directory, and `Moreau-Courtin` inside canonical's Marie-Courtin prose.
- **`CDX-98`** — reproduced: the HVE CSV fails `utf-8` at **byte 43**; explicit `latin-1` +
  `csv.DictReader` yields 25,329 rows. **Never grep it.**
- **`CDX-111`** — three new registers where **absence carries no signal**: Biodyvin-style member lists,
  the BIVB POST search (`CDX-160`), and the NTA manufacturing-licence list, **which begins in 平成26年
  while the winery in question was licensed ~2011** — a live control (74 山梨 cells) over a register
  with a **coverage floor**.
- **`CDX-142` / `CDX-143` / `CDX-126`** — a producer domain returned **HTTP 200 with 11,179 B and 59
  characters of body text**; another read `- SITE EN COURS DE CRÉATION -` **unchanged from 2022-01-11
  to today**, with an age gate and a contact form. ⚠️ **A third type of thin voice: not "never spoke"
  (Brochet) and not "declined" (Léclapart) — the voice has a venue and has said nothing.**
- **New, Japan-specific, and reusable** (recorded in the dossier's `## Japanese Control Set`):
  🔴 **`nta.go.jp` splits charset *within* the same host** — the GI 生産基準 is UTF-8 and 告示第18号 is
  **Shift_JIS**, so host-level decode guessing produces full mojibake and the `CDX-132` failure shape.
  🔴 **法人番号指定年月日 `平成27年10月5日` is the system's launch date**, stamped on every pre-existing
  entity — **the Japanese `CDX-137`**. 🔴 **NTA serves the 令和7年 licence workbook as `r01.xlsx`,
  colliding with 令和元年's `r01.xlsx`** — filename-keyed caching silently drops a year.
  🔴 **A producer's own `sitemap.xml` (44 URLs, every `lastmod` frozen at 2018-06-11) omitted the two
  pages carrying this batch's single largest correction** — sitemap-driven enumeration would have
  missed them; homepage `href` enumeration caught them.
  🔴 **A Japanese login shell is the COLA support-ID mirror**: HTTP 200, 555 B, a per-request
  `ssl_tempid` making md5 differ on every fetch for identical content; the discriminator is the body
  string 「ログインをした後に利用可能です。」

## Batch 24 — pre-research documentation of `CDX-130` (documentation only)

> **Written 2026-08-08, before the Batch 24 Burguet dossier was researched, on Akio's explicit
> instruction: *"Before Burguet: document the existing `CDX-130` finding only. Do not implement.
> Do not modify canonical. Do not modify matcher."*** **This section adds no new investigation and
> no new entry number.** It records the state `CDX-130` is in at the moment Burguet is written, so
> that the dossier cannot later be read as having silently resolved it.

**Status: open, unworked, and deliberately not acted on.** The finding as filed
(see `CDX-130` below, Batch 23) stands unchanged and unrevised:

| | Measured value, unchanged |
|---|---|
| **OBP rows** | `obp-beverage-2026-08:27fc5c2455` (2005, $1,400) and `obp-beverage-2026-08:d2b7001157` (2006, $1,000), both `FRANCE \| RED > BURGUNDY`, both `Chambertin-Clos-de-Bèze Grand Cru` |
| **Menu producer string** | `Jean-Luc & Eric Burguet` |
| **Emitted result** | `producer_state: unresolved` / `match_state: unresolved` / `confidence: 0.0`, evidence string *"canonical 384 生産者に一致・別名・近似いずれも無し"* on **both** rows |
| **Canonical reality** | `burguet-clos-de-beze-2005` and `burguet-clos-de-beze-2006` **exist**, filed under `producer: "Alain Burguet"`, agreeing on appellation and on vintage |
| **The whole of the miss** | the generation of the family: `{jean, luc, eric, burguet}` ∌ `{alain, burguet}` |
| ⚠️ **Also wrong in the same evidence string** | `384` — the measured producer cardinality is **383** (`CDX-69`), five batches unfixed |

🔴 **This is a *certain* match reported as absent**, and it is the twin of `CDX-87` (a coin-flip
stamped `exact`). Both follow from treating a producer name as an unordered token bag.

🔒 **What Batch 24 does *not* do, by instruction:** it does not repair the matcher, does not write
to canonical, does not adjudicate `REGISTER.md`, and does not treat `Alain Burguet` and
`Jean-Luc & Éric Burguet` as established to be the same bottler. 🔴 **The registry fact recorded in
Batch 23 remains the boundary: `SARL DU DOMAINE ALAIN BURGUET` (SIREN `394303770`, NAF `46.34Z`,
created 1994) establishes that a négoce bottling was legally *possible* and nothing whatever about
what happened.** **The Batch 24 dossier is written on evidence gathered independently of canonical;
where it cannot reach an answer it says so rather than borrowing canonical's.**

## Batch 24 additions — `CDX-132` … `CDX-146` (`D-2026-08-08-16`)

> 🔴🔴 **Read `CDX-132`, `CDX-133` and `CDX-139` first, and read them as one statement:
> *every control this workstream relies on failed silently at least once in this batch, and three
> of them failed in the direction that produces a confident, wrong, publishable conclusion.***
> Batch 23 said `HTTP 200` proves nothing. Batch 24 says **the positive control proves nothing
> either, unless it is taken with the same parameters as the query and verified to return.**
> ⚠️ **`CDX-135` and `CDX-136` are the `label=null` / `CDX-130` family gaining their sharpest
> instances**, and `CDX-136` is the cheapest fix in this file: the answer is already in canonical.

#### 🔴🔴 CDX-132 · **PDF text extraction injects whitespace around hyphens** — and it inverts the conclusion

🔴🔴 **P1, and it is the most dangerous entry added since `CDX-30`, because the failure mode is not
a gap — it is a *false negative that reads as a finding*.** Searching the BO-AGRI cahier des charges
for `Villers-aux-Nœuds` (md5 `9d1de818f35d26df8681556b62844d16`) returns **0 hits**; the actual
extracted string is **`Villers -aux-Nœuds`**. `Viller s-Marmery` is broken the same way in the same
document, **and a second agent hit it independently on the same PDF one wave later.**
🔴 **Stopping there yields "the menu's `Premier Cru` is wrong" — the exact opposite of the truth.**
Both producers are in fact premier cru, confirmed after normalisation.
🔴 **Second form, worse:** a self-rolled extractor **totalled on a CID-font PDF and returned 0 hits
for the word `Champagne` itself**. ✅ **Corrective, cheap and now procedure: normalise `\s*-\s*`
before matching commune / climat names, use `pdftotext -layout`, and carry a positive control that
must appear in the document** (`Champagne` → 28 of 29 pages).

#### 🔴🔴 CDX-133 · The COLA challenge discriminator is the **body string**, not the md5 — *and this entry corrects a finding made earlier in the same batch*

🔴 **P1 for method.** The first Batch 24 agent measured 7 COLA queries plus a positive control all
returning **identical md5 / identical byte count** and correctly concluded **the search never ran**.
🔴 **It then generalised, and the generalisation is false.** Three later agents measured md5s that
were **all different** (46,460 / 45,004 / 49,324 B; and 4-way and 5-way variants) and **every one of
them was a CAPTCHA challenge** — because the interstitial embeds a per-request `support ID`, so
**the md5s cannot help but differ.**
✅ **The correct test is to read the body for `Your support ID is:` / `Please enable JavaScript`.**
**Record all three: md5, byte count, and the body string.** ⚠️ **Both failure modes are real; only
the "identical md5" one is diagnostic, and only in one direction.**

#### 🔴🔴 CDX-134 · A probe result is not a producer verdict until the **TLD** is settled — and "decoy" and "former residence" are different things

🔴🔴 **P1, and it retroactively corrects `D-2026-08-08-13`.** Batch 23 measured
`domainealainburguet.**com**` at 3 URLs on a single day over a Gandi parking page and concluded
**"the site never existed."** 🔴 **The site exists: `domainealainburguet.**fr`, AFNIC-registered
2016-09-21, CDX 38 URLs, six live cuvée pages.** ✅ **The route that found it is general and cheap:
the 🏢 BIVB fiche's archived body prints `contact@domainealainburguet.fr` — the *email address's*
domain.** **Directories are to be read for email domains, not only for outbound links.**
⚠️ **A. Margaine adds the distinction that `CDX-103` was missing: `champagne-margaine.com` is
DNS-dead while `champagnemargaine.com` is live — but the dead one is *also the producer's own*,
self-identified in its archived mentions légales. A dead namesake domain may be a decoy
(`CDX-103`) or a former residence. They are told apart by mentions légales, not by liveness.**
🔴 **Domain guessing is now 0 for 23** (`CDX-125` 0/11, Léclapart 0/12) — and Marcel Juge could not
be probed at all: the syndicat directory's 66 emails and 55 outbound links contain **zero** `juge`.

#### 🔴🔴 CDX-135 · `_parts.label = null` has a **third** meaning: the cuvée name was promoted into `source_section`

🔴🔴 **P1, and it is the axis `CDX-62` has been asking for.** Two meanings were measured before
(Dunn: no cuvée exists; Denis Bachelet: a cuvée exists and was not printed). **A. Margaine is
neither.** Both rows sit in `FRANCE | SPARKLING > CHAMPAGNE | **SPÉCIAL CLUB**`, print
`Premier Cru Brut` with `label: null` — and canonical's `classification` for the matching record is
**`"Premier Cru Brut Special Club"`**, which *contains the menu string as a subset*. 🔴 **The cuvée
name is on the row; it is in the section header.** ⚠️ **`Spécial Club` is not decoration: it is
🏢 Club Trésors de Champagne's collective brand, with a mandated bottle shape, membership, and a
per-vintage tasting agrément** — 🏢 the Club names `A. Margaine` in
*"22 Clubmen ont tiré le millésime « Spécial Club » 2014"*. 🔴 **The matcher reads neither
`source_section` nor canonical's `classification`.** ✅ **Cheapest possible fix in this file's
history: two fields it already has in memory.**

#### 🔴🔴 CDX-136 · `CDX-130` recurs at A. Margaine — and two `unresolved` rows in one section have **different causes**

🔴🔴 **P0, same shape as `CDX-130`, same conclusion: the answer is already in canonical.**
`margaine-special-club-2014` **exists**, matching on producer and vintage exactly, and the 2014 OBP
row `05f71d36ed` is nevertheless emitted `unresolved` / `0.0`.
🔴 **The 2018 row `67ed46dc62` is *also* `unresolved` / `0.0` — but that one is correct: 2018 is
genuinely absent from canonical.** ⚠️ **So the two rows are indistinguishable in the output and opposite in fact.**
🔴 **Consequence, stated plainly: any bulk pass keyed on `match_state` will simultaneously create a
duplicate (2014) and a wrongly-new record (2018) from the same two-row section.** **Blast radius:
canonical holds 17 `special club` records, unexamined.**

#### 🔴 CDX-137 · Agence Bio: the **siège** SIRET returns 0 while an **établissement** SIRET hits, and `datePremierEngagement` outlives its holder by 21 years

🔴 **P1, and it invalidates every "not certified" this project has written from a single SIRET.**
Measured on David Léclapart: SIRET `…0021` (siège) → **0 records**; SIRET `…0013` (établissement)
→ **1 record**, `ARRETEE 2022-03-28`. 🔴 **Query every SIRET the register lists, not the siège.**
⚠️ **Separately: the current SAS was created 2020-12-18 and carries
`datePremierEngagement 1999-03-18`** — the organic history is *inherited across the legal
succession*, which is the mirror image of `CDX-129` (where the entity changed and the dates did
**not** carry). 🔴 **Both directions occur; neither may be assumed.**

#### 🔴 CDX-138 · Certification must be held as **institution × period**, because the institution itself changes — and the institutions rewrite their own history

🔴 **P1. It supersedes the "scope + date range + entity" formulation of `CDX-76`/`CDX-90` with a
fourth axis.** Léclapart appears in 📄 Demeter France **2016-04-14 → 2020-12-04**, then joins
**Biodyvin in 2021**. **A producer-level biodynamic boolean is wrong in every year.**
🔴 **And the institutional record is not stable:** the ACB fiche's `First certified organic harvest`
changed **`2001` → `2000`** between captures, and 🏢 BIVB's Burguet entry went
**`en bio` (2021-10-16) → `lutte raisonnée` (2022-11-28) → neither term at all** in today's English
rendering. ✅ **Useful inversion: the archived *institutional fiche diff* is itself primary evidence
for `Farming`** — the strongest new evidence route this batch.
⚠️ **Two negative-evidence traps attached: Biodyvin's archived member lists carry no member names
after 2018** (positive controls Fleury and Leflaive both return 0), so those pages cannot support an
absence claim; and **Demeter France has no `CDX-114`-style product list** (`wp-json/wp/v2/produits`
returns 5 categories), so the route that settled Beaurenard's colour question does not generalise.

#### 🔴 CDX-139 · An institutional **404 is larger than the valid page**, and other controls that fail silently

🔴 **P1 for method — the direct sequel to `CDX-106`.** `clubtresorsdechampagne.com/membres/` returns
**HTTP 404 with a body of 229,988 B**, against a valid page's **228,633 B**. 🔴 **Neither status code
nor byte count discriminates.** The working route is `sitemap_index.xml` → `membre-sitemap.xml`.
**Two more in the same family, both measured this batch:**
- 🔴 **A control taken with different parameters than the query is not a control.** Agence Bio
  queried by **SIREN (9 digits)** returns 0; the control had been taken with `departement=`, so the
  0 read as absence. ✅ **Take the control with the identical parameter (`siret=`).**
- 🔴 **`LEFLAIVE` is dead as an HVE positive control** (0 rows). ✅ **Live control: `SAS T.P.A.`
  (`www.louisjadot.com`), plus the 5 Gevrey-Chambertin commune holdings.**
⚠️ **`CDX-111` said do not report absence when the control fails. This says: first prove the control
is alive, with the query's own parameters.**

#### 🔴 CDX-140 · Institutional **URL slugs and tasting notes are stale**, so neither carries a vintage

🔴 **P2, but it silently fabricates vintages.** 🏢 Club Trésors' product URL
`/produit/a-margaine-special-club-2013-bouteille/` has a body reading **`Millésime 2016`**.
🔴 **A vintage may never be read from a URL.** ⚠️ **And the Club's 2016 tasting note is
word-for-word identical to the one its 📄 previous site attached to 2011** — so an institutional
tasting note is not vintage-specific evidence either. ⚠️ **The producer side is no better:
A. Margaine's own Spécial Club page is frozen at `Millesime 2011` across all 12 captures from
2016-05-25 to 2024-09-13 — eight years.**

#### 🔴 CDX-141 · `recherche-entreprises` list results return `date_cessation: None` for **closed** entities

🔴 **P1, narrow and completely mechanical.** `?q=juge&code_postal=07130` returns `MARCEL JUGE` with
`date_cessation: None`; the individual record `?q=324296920` carries
**`date_fermeture: 2017-12-31`**. 🔴 **Reading only the list yields "closure date unknown" — or
worse, "still active".** ✅ **Always resolve the SIREN individually before asserting a lifespan.**
**This is the field `CDX-129` depends on**, so every generational finding is exposed to it.

#### 🔴 CDX-142 · A parked domain serves `robots.txt` **and** `llms.txt` while impersonating an institution

🔴 **P1, and it is `CDX-126` evolved.** `www.vinsrhone.com/robots.txt` returns HTTP 200 with
`Allow: /`, an `LLM-Policy` line and a `Sitemap` — **and `/llms.txt`'s body is a GoDaddy
for-sale notice.** 🔴 **The real Inter Rhône domain is hyphenated: `vins-rhone.com`**, obtained from
the 🏢 syndicat's outbound link. ⚠️ **A domain that publishes AI-agent policy files now reads as a
*stronger* authenticity signal than one that does not — this instance inverts that.**

#### 🔴 CDX-143 · A "live" official site whose entire body is sealed inside an HTML comment

🔴 **P1.** `champagne-suenen.fr` returns HTTP 200 / 7,929 B and looks alive. **Its content sections
are all inside `<!-- … -->`**, and naive tag-stripping leaves fragments like `Philosophie -->` that
read as real text. ✅ **Replace `<!--` / `-->` with whitespace before extracting and measure the
text length: 546 characters against 18,037 in the archived original.** ✅ **The live md5 matching
the 2023/2024 archive md5 is what bracketed the shell date** — the site froze between 2022-01-24
and 2023-01-01 and has not changed in three and a half years.

#### 🔴🔴 CDX-144 · The menu's "vintage" may be a **base year**, not a millésime

🔴🔴 **P1, and it is a *canonical-write* hazard rather than a matching hazard.** OBP prints
`Suenen 'C+C' 2015`. ✅ The producer's own fiche reads
**`Vin de base 2015 associé à des vins de réserve de 2013 et 2014`** — 🔴 **the wine is legally
non-vintage.** ⚠️ **`vintage_state: unresolved` is right by accident**: the matcher failed to find
`C+C` at all, not because it understood the year. 🔴 **Writing `2015` into canonical would fix a
false fact that the producer's own material contradicts.** **A. Margaine carries the same hazard in
triplicate: `2018` means the Spécial Club millésime, Le Brut's reserve component year, and Cuvée M's
base year — three meanings, one producer.**

#### 🔴 CDX-145 · INAO's own product pages carry **dead relative links**, and guessed filenames all return 200

🔴 **P2, mechanical.** The relative link inside INAO's Cornas product page
(`../../repository/editeur/pdf/PNOVITI2008/CDCCornas.pdf`) returns **HTTP 404 as 49,833 B of HTML**
(`file` reports HTML). Separately, **five guessed INAO filenames all returned HTTP 200 with HTML**
(6,899–6,914 B). ✅ **The only working route is the BO-Agri bundle reached from the INAO product
page** (Cornas: 11-page PDF, md5 `5895f5f…`). ⚠️ **Reinforces `D-2026-08-08-03`: read the AOC name
in the body — the Burguet bundle's first page is Clairette du Languedoc.**

#### 🔴 CDX-146 · Canonical prose that cites a **different producer's cuvée** as this producer's vineyard

🔴 **P1, `CDX-105` shape with a new severity.** `juge-cornas-2015`'s vineyard is given as
「シュマン・ドゥ・シャン」in Japanese and **`"Chaillot"`** in English — 🔴 **the two disagree, and
`Chaillot` is the cuvée name of `allemand-chaillot-*` (Thierry Allemand) inside the same canonical
file.** `aging 18 months` and `points 93/91` are likewise unsourced. ⚠️ **The reference itself
resolves, so this is not `CDX-124`; the record exists and its contents are borrowed.**

### Batch 24 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| 🔴🔴 **`D-2026-08-08-13` / the probe** | 🔴🔴 **Falsified as a *rejection* instrument by the cleanest possible test.** Batch 23 deselected **Emmanuel Brochet (3 URLs)** and **Jean-Luc & Éric Burguet (3 URLs)**; Akio approved both for Batch 24; **both cleared the bar — 72% and 76%.** 🔴 **The probe ranks *recoverability of the producer's own voice*. It does not predict the *dossier ceiling*, because 🏛 registry, 🏛 INAO and 🏢 institutional layers are not correlated with it.** ⚠️ **And the losing measurement was itself wrong in one of the two cases (`CDX-134`: the domain was `.fr`).** ✅ **Keep the probe for ordering work; do not use it to refuse work.** |
| 🔴🔴 **`CDX-130`** | 🔒 **Documented only, before Burguet was researched, on Akio's explicit instruction — no implementation, no canonical write, no matcher change** (see the Batch 24 pre-research section above, commit `341d825`). ✅ **The dossier was then written on independently gathered evidence and does *not* assert that `Alain Burguet` and `Jean-Luc & Éric Burguet` are the same bottler.** 🔴 **The central question — whether the 2005/2006 Clos-de-Bèze is a domaine or a négoce bottling — remains `❓`, because COLA was challenged again.** 🔴 **`CDX-136` is the same defect recurring on a different producer in the same batch.** |
| 🔴🔴 **`CDX-45`** | ⚠️ **Fired only once in six, and in a new shape: the declined layer was the producer's *only* signature layer.** **David Léclapart has no website at all** (12 candidate domains, 0 URLs; contact is the ISP address `david.leclapart@free.fr`), and 🏢 Biodyvin lists **Instagram and Facebook as the official contact** — both declined → **2 URLs, and with them `L'Artiste`'s cépage, both cuvées' printed dosage wording, and the 2012/2015 harvest accounts.** 🔴 **This is the Ulysse Collin shape (total, not partial) reached by a different route: not a restrictive ToS on a rich site, but a producer whose whole voice lives on platforms the rules decline.** Marcel Juge: `www.sommpicks.com` names `User-agent: ClaudeBot / Disallow: /` → 2–3 URLs declined, **and their absence is the direct cause of the unresolved `label=null` reading.** ✅ **Four clean negatives: Brochet, Burguet, Suenen and A. Margaine — all permit retrieval; Suenen's mentions légales restricts commercial use and modification, not retrieval.** 🔴 **Rate now 10 of 32. Akio's ruling remains outstanding.** |
| 🔴 **`CDX-46`** | 🔴 **Challenged in 5 of 6, and open in none** — the worst run yet recorded, against Batch 23's 1-open / 4-challenged. Support IDs recorded (`5964387807083668552`, `…568`, among others); positive control `www.ttb.gov` → **200 / 118,518 B** in every session. 🔴 **`CDX-133` is the important half: three agents nearly reported "the search ran" from differing md5s.** 🔴 **Concentrated measured cost, and it is the same cost every time: the exact printed label string, the RM/NM number, and the applicant name.** ⚠️ **For Marcel Juge the applicant name was the one route that could have named who actually bottled the 2014/2015** — 🔒 recorded as **not retrieved**, never *not registered*. **`>15-year ranges are silently discarded behind HTTP 200`** (Brochet). |
| 🔴 **`CDX-103` / `CDX-125`** | 🔴🔴 **The prescribed corrective — "confirm by address" — was measured to fail.** The Brochet decoy `champagne-brochet.com` sits at `12 rue de Villers aux Noeuds, **51500** ECUEIL`: **(a) the same postcode as the target, (b) the target's commune name inside its own street string, (c) Écueil is itself premier cru, so its `1er Cru` claim is equally valid.** ✅ **Only the commune field and the cuvée names discriminated.** 🔴 **And Batch 23's own correction was misattributed: that domain is `Louis Brochet`, not `Brochet-Hervieux` (0 occurrences of `Hervieux` in the body); `BROCHET-HERVIEUX` SIREN `420667156` is a *third* real legal person.** 🔴 **Domain guessing is 0 for 23 across three batches.** |
| ⚠️ **`CDX-123`** | ✅ **First instance where the *cause* of an opt-in absence was recovered, which is what makes the absence safe to write about.** Suenen is absent from the Comité Champagne directory **because the producer publishes `Le domaine ne reçoit pas pour visite et dégustation`** — the directory is a visitor register, and non-reception is the reason. ⚠️ **Still no signal about the wine.** |
| ⚠️ **`CDX-62`** | 🔴 **The axis now has three values, not two** (`CDX-135`): no cuvée exists · a cuvée exists unprinted · **the cuvée name is carried by `source_section`**. ⚠️ **Marcel Juge is a suspected fourth-shape instance — a producer said to distinguish bottlings by capsule colour and one or two letters — but it is recorded as `❓`, because the two sources that would have settled it were the declined ones.** |
| 🔴 **`CDX-129`** | ✅ **Cleared cleanly on three of six** (Suenen's `SUENEN-PERSON` SIREN `489960799` covers 2015). 🔴 **Marcel Juge is the sharpest measurement yet, and it goes *against* the expected direction: `MARCEL JUGE` (EI, SIREN `324296920`, Cornas) ran `1982-04-08 → 2017-12-31`, so both menu vintages fall **inside** the entity's life — the "wine made after the domaine dissolved" reading is false on the register.** ⚠️ **But registered existence is not cultivation**, no successor or négoce entity exists (NAF `11.02A` × `juge` = 0; none of Cornas's 61 `01.21Z` holdings carries the name), and who bottled 2014/2015 is **unretrieved**. 🔴 **`CDX-137` adds the mirror case: succession that *does* carry the certification history.** |
| 🔴 **`CDX-41` / `CDX-69`** | 🔴 **`383` re-confirmed independently by all six agents; the intake template still emits `384` unfixed. Six batches old.** ✅ **All six Batch 24 dossiers print the disavowal and quote 383.** |
| 🔴 **`CDX-105`** | 🔴 **Fired on 4 of 6, and `CDX-146` is a new severity — canonical prose citing *another producer's* cuvée.** Also: Suenen's canonical "organic / natural wine" text contradicts the producer's own explicit statement of non-certification **and** `datePremierEngagement 2016-08-30`, which does not reach the 2015 harvest; `36+ months sur lie` and `points 94` unsourced; the producer's seat given as Oiry when the register says **Cramant**. Léclapart's canonical asserts Demeter certification **in the present tense**, supportable for a 2015 bottle and false today. |

## Batch 23 additions — `CDX-97` … `CDX-131` (`D-2026-08-08-11`)

> 🔴 **Read `CDX-97`, `CDX-101`, `CDX-124` and `CDX-130` first.** They are one family: **the matcher
> loses a real canonical record because the *string* it was given differs from the *string* the
> record was filed under** — by a brand prefix, by one grapheme, by a generation of the family, or
> by nothing at all. `CDX-87` named the coin-flip; these four measure the misses.

#### 🔴 CDX-97 · Registry brand-string search is **not substring matching**, and the two result sets are disjoint

🔴 **P1, and it is `CDX-87` reproduced inside a *federal* registry.** TTB COLA: `Brand Name = CHAMPY`
returns **102 records**; `MAISON CHAMPY` returns **279**; 🔴 **the two sets do not intersect.**
Querying only the OBP's printed string (`Champy`) loses the 279 side — **which is exactly where both
OBP wines' COLAs live.** **Fix is procedural and cheap: always query the bare 商号 *plus* the
`Maison` / `Domaine` / given-name variants, and union the results.** Untested but presumed general
across every registry with a "brand" field.

#### 🔴 CDX-98 · Public-CSV row counts are **not a stable positive control**

🔴 **P1 for method, because it invalidates the control this project has been quoting for two
batches.** The **same file** (HVE annuaire, md5 `19eb9c2c…`) yields **25,446 / 25,331 / 25,330 rows**
via `splitlines()` / `split('\r\n')` / `csv.reader` — **116 bare `LF`s sit inside quoted fields.**
Measured independently and identically by two Batch 23 agents. 🔴 **Extends `D-2026-08-08-10`:
"read it in Python" is not sufficient — CSV needs a CSV parser.** ✅ Batch 22's `25,329` was right;
the naive re-read was wrong. **Whoever quotes a row count must name the parser that produced it.**

#### ⚠️ CDX-99 · `file` reports `0 pages` for a valid PDF that extracts fully

⚠️ **P2, and it strengthens an existing caution.** The Chablis Grand Cru cahier des charges
(md5 `3d894dd1…`) is reported by `file` as **0 pages** while `pdftotext` extracts the whole
document. **Page count is not an identifier and not a validity check** — the same conclusion
`D-2026-08-08-03` reached from the opposite direction.

#### 🔴 CDX-100 · Structural BO-AGRI decoy for **commune-named AOCs** — it hits most of Burgundy

🔴 **P1 for Research method.** Searching for the **Chassagne-Montrachet** CDC returns
**`COTEAUX BOURGUIGNONS`**, because Chassagne appears in *other* AOCs' `aire de proximité immédiate`
lists. 🔴 **Every Burgundian AOC named after a commune is exposed to this**, so it will recur on
most of the remaining Côte d'Or pool. ⚠️ **The Chassagne CDC was ultimately *not retrieved*** —
INAO `produit` and `search` both 404. **Recorded as not-retrieved, never as not-published.**

#### 🔴 CDX-101 · A **single-grapheme** difference produces `unresolved` / `0.0` with **no near-miss recorded**

🔴 **P0-adjacent, and the cleanest measured miss in the project.** OBP row `ff6a27c59a` scores
`0.0` / `unresolved` against canonical `laval-les-hautes-chevres-2017`, which agrees on **producer,
vintage 2017, rank, dosage and colour**. 🔴 **The only difference is `Hauts` vs `Hautes`.**
`vintage_state` also collapses to `unresolved` although canonical holds the 2017.
✅ **Positive control: Brochet's `Les Hauts Meuniers` passes the same containment rule at 0.9.**
🔴 **The defect that matters most is not the miss — it is that no near-miss is emitted at all**, so
the row is indistinguishable from a producer that genuinely has no canonical counterpart.
⚠️ **Note for whoever fixes it: the producer and canonical both write `Les Hautes Chèvres`; the OBP
prints `Les Hauts Chèvres`. Here the menu is the defective side** — which the standing caution
says must never be assumed.

#### 🔴 CDX-102 · `_parts.appellation_display` carries the **dosage term** on sparkling rows

🔴 **P1, localised.** All three Champagne rows examined have `_parts.appellation = ""` with
`appellation_display` holding the **EU dosage term** (`Brut Nature`, `Extra Brut`) and `style`
holding the same string. The wines are AOC Champagne; the appellation is simply absent.
✅ **Positive control localising the defect: the shell built from the same source line keeps
`classification_text: "Premier Cru Brut Nature"` correctly** — so the bug is in the **OBP intake
`_parts` normaliser only**, not downstream. ⚠️ **Distinct from `CDX-89`** (appellation stored as
cuvée); this is a different slot taking a different wrong value.

#### 🔴 CDX-103 · Archive Step-0 **same-surname trap** — the probe returned a *different real producer* as the best candidate

🔴 **P1 for Research method, and it is not `CDX-93`** — nothing was fabricated; the site is real and
its data are good. `champagne-brochet.com` scored **312 archived URLs with 20 cuvée technical PDFs**,
the strongest candidate for Emmanuel Brochet. 🔴 **It is Brochet-Hervieux of Écueil**, a different
house (`Dizygotes` / `Héritage` / `Signature` / `HBH 1er Cru 2008`). **Rule: attribution is
confirmed by cuvée names and address, never by the domain string.** See `D-2026-08-08-13`.

#### ⚠️ CDX-104 · **Name-label cross-swap between INSEE and Agence Bio** on the same operator

⚠️ **P2, visible only because the lookup was SIRET-keyed.** `numeroBio 47891` → SIRET
`88535717800015` labelled **`GEORGES LAVAL`** (INSEE enseigne: `EARL GEORGES LAVAL`);
`numeroBio 149948` → ceased SIRET `39962814800021` labelled **`EARL GEORGES LAVAL`** (INSEE:
`VINCENT LAVAL`, EI, closed 2020-05-31). 🔴 **The two registers apply the two names to opposite
entities.** ✅ `CDX-85`'s SIRET rule is what made this legible at all.

#### 🔴 CDX-105 · Canonical asserts a **certification that no layer supports**

🔴 **P1, and it is a factual defect in canonical rather than a matching one.** All three Georges
Laval canonical records assert **"Biodynamic farming (Demeter certified)"**. Agence Bio shows
**Ecocert / AB only**; the words *biodynamie* and *Demeter* occur **zero times** across 12 live
pages, 4 archived old-domain pages and the 2009 PDF. 🔴 **A staff member reading canonical would say
something the producer has never said.** ⚠️ **Companion measurement, same batch, opposite sign:**
Biodyvin lists Beaurenard as a member (`Code Adhérent 255`) with **`Date d'entrée` and
`Label Biodyvin` both blank**, while the positive control (Domaine d'Ouréa) fills them — see
`CDX-115`. **Membership is not a label, and canonical currently cannot express the difference.**

#### 🔴 CDX-106 · **HTTP 200 as a false success signal** — challenge and SPA shells return 200, including for paths that do not exist

🔴 **P1, and it is the `CDX-78` shape at the network layer: the health check reports success.**
`ttbonline.gov`, `egov.sos.state.or.us` and `organic.ams.usda.gov/integrity/api/*` all return
**HTTP 200 carrying a challenge interstitial or an empty SPA shell** — **including for deliberately
nonexistent paths**, so a 404 control cannot distinguish them either. 🔴 **Any status-code-based
liveness check on these hosts is worthless.** **Fix: assert on body content or a known-present
string, never on the status code.**

#### 🔴 CDX-107 · `_parts.appellation` preserves a **typo in the normalisation key**, so two rows of the same producer can never join

🔴 **P1.** The menu prints the AVA two ways in one section pair — `Eola-Amita Hills` (white row) and
`Eola-Amity Hills` (red row). The normaliser preserves the typo **in the key**: `"eola amita hills"`.
🔴 **The two rows can therefore never join on appellation.** ⚠️ **And `_collision_risk` cannot detect
it, because that measure only looks at *cross-producer* collision, never at *self-join* failure.**

#### ⚠️ CDX-108 · `appellation_display` retains the varietal while `appellation` strips it

⚠️ **P2, needs triage against `CDX-89`.** `appellation_display` holds
`"Eola-Amity Hills Pinot Noir"` — appellation and grape concatenated — while the normalised
`appellation` strips the grape. **The two fields disagree about what an appellation is.**

#### 🔴 CDX-109 · Producer-level shells inherit **wine-scope** strings, and `rs:pro:` prefixes two different levels

🔴 **P1, structural.** ① `rs:pro:29a0c0fe5ebbca3e` is a **producer** shell carrying
`"Eola-Amita Hills Chardonnay"` — a wine-scope, typo'd string promoted to producer scope.
② 🔴 **`rs:pro:` prefixes both `level: producer` and `level: product`**, so the id alone does not
say what tier it is; observed independently on three Batch 23 producers.
③ Beaurenard: **one product shell `rs:pro:83b6b35dba37bdac` carries both OBP rows**, so the shell
hierarchy **collapses colour** — red and white survive only inside the release's `source_lines`.
④ Georges Laval: **the producer-level shell appears to be missing entirely** (product + release
only, against three tiers for Jamet). 🔴 **Shell generation is not uniform** — extends `CDX-91`.

#### ⚠️ CDX-110 · An authoritative registry with a **wrong field**

⚠️ **P2, but it defeats the authenticity gate if trusted.** Demeter's BFDI record
`us-0000000126` (Antica Terra) lists the homepage as **`keelerestatevineyard.com`** — a *different*
Amity producer. **A registry-published URL is not an authenticity credential.**

#### 🔴 CDX-111 · **A broken registry is not an empty registry** — and here the positive control itself failed

🔴 **P1 for method.** ROC's certified-operator directory CSV **404s**, and known certificate holders
are absent from what does load. 🔴 **The positive control failed, so *no* null result is claimable
from that source.** ⚠️ **This is the correct handling of the `CDX-78` lesson generalised: when the
control does not pass, you may not report an absence at all** — not even a hedged one.

#### ⚠️ CDX-112 · `CDX-85` refined — **which** name works is unpredictable, so the rule is not "`?nom=` is broken"

⚠️ **P2, a correction to an existing entry rather than a new defect.** Agence Bio
`?nom=beaurenard` → **correct**, `nbTotal 1`. `?nom=coulon` → **28 rows, none of them the domaine**,
with `SAS CHAMPAGNE ROGER COULON` ranked second. 🔴 **The rule should read: query by SIRET *because
you cannot predict which name will work*, not because name search is uniformly broken.**

#### 🔴 CDX-113 · `CDX-92` frequency trap — in a multi-AOC bundle the **target AOC is the least frequent name**

🔴 **P1 for Research method.** The Châteauneuf-du-Pape CDC arrived as a **58-page, five-AOC bundle**
(CdP pp. 1–11, Gros Plant 12–, Muscadet 24–, Saint-Bris 36–, Tavel 47–). Quoted-name frequency:
`Tavel` 15, `Muscadet` 14, `Saint-Bris` 9, 🔴 **`Châteauneuf-du-Pape` 5 — last.** Page footers reset
`1/11` → `1/12`. 🔴 **Document-wide name frequency selects the wrong AOC. Only per-page header-line
scanning works.** ⚠️ **Two of six Batch 23 dossiers hit a bundle or a decoy; treat it as the norm.**

#### ✅ CDX-114 · New route — **certifier product lists** carry colour × AOC × cuvée × vintage range

✅ **Not a defect: a capability, and it settled the batch's hardest row question.** Demeter France
publishes, per certified operator, a list of *products* — `Vin blanc Châteauneuf-du-Pape
"Boisrenard" 2015 à 2025` and `Vin rouge châteauneuf-du-pape "le boisrenard" 2012 à 2023` (15 items
for `SCEA PAUL COULON`). 🔴 **This is a producer-independent confirmation of a cuvée's existence,
colour and vintage span — the only such route the project has found outside COLA.**
⚠️ **Limits: no certificate dates or numbers, and the URL slugs are not unique per legal entity**
(`domaine-de-beaurenard` = SAS FAMILLE COULON, `-2` = SCEA PAUL COULON).

#### ⚠️ CDX-115 · Biodyvin **empty-field semantics** — membership listed, label unreadable

⚠️ **P2.** Beaurenard appears with `Code Adhérent 255` but **`Date d'entrée au sein du SIVCBD` and
`Label Biodyvin` are both blank**, while the positive control (Domaine d'Ouréa) shows
`2021` / `En conversion`. 🔴 **Membership ≠ label, and for this operator neither is readable.**
Do not infer certification from a directory listing. Related: `CDX-105`.

#### 🔴 CDX-116 · `source_quality_flags: ["section_colour_conflict"]` is a **false positive**, and it fires on only one row of the pair

🔴 **P1.** Beaurenard's `Le Boisrenard` appears once in the WHITE section (2022) and once in the RED
(2021). ✅ **Both are real and distinct products** — confirmed by the producer's own per-vintage
pages, by Demeter's product list (`CDX-114`) and by archived filenames back to **2004**. 🔴 **The
flag asserts a defect where the menu is correct**, and it is set on the white row only.
🔴 **The real risk is the inverse of the flagged one: the two labels are typographically identical**
— only the **capsule colour** (red vs gold) and the **neck-collar year** distinguish them, so the
`_parts.label` string `Le Boisrenard` genuinely cannot resolve colour on its own.

#### 🔴 CDX-117 · Machine-translated multilingual producer sites **destroy facts** and translate URL slugs

🔴 **P1 for Research method.** On the producer's own domain, `négociant éleveur` renders as
**`stockbreeder`** in the machine-translated layer — the single term the whole dossier turned on.
🔴 **The translation also rewrites URL slugs, which silently breaks CDX searches** keyed to the
original-language path. **Prefer the original-language tree; treat translated pages as a separate,
lower layer.**

#### 🔴 CDX-118 · The **bottling mention identifies the bottler, not the fruit source**

🔴 **P1, and it retires a heuristic this project has leaned on.** `mis en bouteille à la propriété`
vs `mis en bouteille par …` was the assumed discriminator for domaine-vs-négoce. Measured against
four label images: Pascal Jolivet's **`LE GRAND CHEMARIN`** — a plot from the original 1993 estate
purchase, 100% owned — still prints `Maison Pascal Jolivet, Chemin de Chavignol`, and **none of the
four prints `à la propriété`.** ✅ **What works instead: Agence Bio's `activites` field**, which
separates `Production` from `Préparation` at the *entity* level (`MAISON` SAS 11.02B holds only
`Préparation`+`Exportation`; `SCEV PASCAL JOLIVET` 01.21Z holds `Production`).

#### 🔴 CDX-119 · The **current CDC homologation date is not the version that governed a vintage**

🔴 **P1 for Research method, measured three-deep.** Pouilly-Fumé needed **three** CDC versions: the
2022 harvest → arrêté **2 Sept 2022**; the 2024 harvest → arrêté **14 June 2023**; the current text
(**13 Dec 2024**) governs **neither**. 🔴 **A substantive clause changed across them — `élevage sur
lies fines` became obligatory only in 2023, so it did not apply to the 2022 Indigène.**
⚠️ **The 2023 text also carried a *suspensive* EU-approval clause**, so its own in-force date is not
its arrêté date. **Never cite the current CDC for a past vintage.**

#### ✅ CDX-120 · The `📄` Archive layer has a **second use**: dating which side of a live contradiction is stale

✅ **Not a defect — a technique, and it bears directly on the unruled Archive question.** Where a
producer's live site contradicts itself (`12 mois` vs `9 mois` élevage), the archive establishes
**which statement is the older one**. 🔴 **A CDX-index-only stance cannot do this** — the index shows
*that* a 2013 PDF existed, not *what it said*. Recorded as measured cost against that stance in
`D-2026-08-08-12`.

#### ⚠️ CDX-121 · Producer domains split **by hyphen and by generation** — probe both forms

⚠️ **P2, cheap to fix in procedure.** `pascal-jolivet.com` and the unhyphenated form are different
generations of the same house's web presence; **the older one held the decisive 2013 PDFs.**
Likewise a domaine's historic domain often sits under the **father's** name
(`domainealainburguet.com`, not a Jean-Luc/Éric form). **Enumerate hyphen variants and prior
generations' given names.**

#### ⚠️ CDX-122 · A `vins-<region>.com` domain can be a **co-op**, not the interprofession

⚠️ **P2, an authenticity-gate item for the 🏢 layer.** The obvious regional domain resolved to a
**cooperative**, not the syndicat or the interprofessional body. **Confirm the institutional layer's
identity the same way the producer layer's is confirmed** — the `🏢` symbol currently asserts an
authority that was never checked.

#### 🔴 CDX-123 · **Certification absence requires the register's population coverage rate**

🔴 **P1, and it weakens every "not certified" statement this project has made from HVE.** The HVE
annuaire is **opt-out**, and HVE covers only **~29% of Sancerre**. 🔴 **So "absent from the HVE
annuaire" supports "not listed", not "not certified".** **Rule: an absence claim from a voluntary
register must state the register's coverage of the relevant population and be corroborated by a
second source.** ⚠️ **Contrast the enumerable registers** — BIVB's 1,167 fiches, the Comité
Champagne's 540 entries — where absence is only meaningful once you know **what kind of list it is**
(the Comité Champagne directory turned out to be **opt-in oenotourism**: Bérêche, Vilmart and
Egly-Ouriet are all absent from it, so **its absences carry no signal at all**).

#### 🔴🔴 CDX-124 · **Dangling canonical reference** — `producer_state: exact` and `confidence: 0.9` pointing at a producer canonical does not contain

🔴🔴 **P0. This is strictly worse than Jamet's clean `canonical: {}`.** `producer:pascal-jolivet` is
written into **`mapping.json` (2 rows), `shells.json` (4 shells) and tenant `t-btg` (2 rows, with
`producer_state: exact` and `confidence: 0.9`)** — while canonical contains **zero** records
matching `jolivet`. 🔴 **A downstream consumer following that id gets nothing, and the confidence
score says it should have got something.** ⚠️ **Compounding it, the evidence string
`canonical の 'X' はキュヴェ 0 件` cannot distinguish "the producer exists with 0 cuvées" from "the
producer does not exist"** — the two states that most need distinguishing. Related: `CDX-90`.

#### ✅ CDX-125 · Domain **guessing** is near-worthless for thin producers; the institutional directory's outbound link is the finder

✅ **Method, measured: 0 for 11.** Every guessed domain for the Côte-de-Nuits pair missed; the
working URL came from the 🏢 BIVB fiche's outbound link, first try. 🔴 **Generalises `CDX-103` from
"the probe can return the wrong producer" to "the probe can return no producer at all."**
**Derive candidate domains from the registry's declared website field, from RDAP, and from
institutional directories — not from name permutation.**

#### 🔴 CDX-126 · A **parked domain** is a third state, distinct from "no domain" and from "live site"

🔴 **P1 for the probe procedure.** `domainealainburguet.com` returns **HTTP 200 with a correct
Content-Type** (a 2,396-byte Gandi parking page) **and gets archived**, so a count-only CDX probe
reads it as signal. 🔴 **Probe bodies, not counts.** ⚠️ Same family as `CDX-106`: 200 means nothing.

#### ✅ CDX-127 · When live and archived text are identical, the archive's contribution is **the date**

✅ **Method.** All three archived Tremblay pages were byte-equivalent in text to today's. 🔴 **The
archive layer contributed no content and everything that mattered: the 2020-08-04 capture proves
the two cuvées existed *between* the 2018 and 2020 harvests.** ⚠️ **A CDX-index-only stance would
have kept this**, which is the opposite of `CDX-120` — see `D-2026-08-08-12` for why the two
together mean the stance cannot be evaluated before the probe.

#### ⚠️ CDX-128 · A cuvée name that is **also a registered legal entity name**

⚠️ **P2, and it is a new cross-link route rather than only a hazard.** `LES CABOTTES` is
simultaneously an **EARL (SIREN 893652065)** and a **Chambolle cuvée**. 🔴 **Name-keyed registry
search on a cuvée string can therefore return a real company** — and, used deliberately, a
registry hit on a cuvée name can confirm the cuvée. Same family as `CDX-43` (`Jamet` is a surname,
a lieu-dit and a commune).

#### 🔴🔴 CDX-129 · **Registry generational-succession seam** — the vintage was made by an entity that no longer exists

🔴🔴 **P0 for Research method; it has now fired twice in one batch.** Georges Laval: the **2017**
harvest was made under **SIREN `399628148` (`VINCENT LAVAL`, EI, 1995-01-02 → 2020-05-31)**, not
under today's `EARL GEORGES LAVAL` (`885357178`, created **2020-06-01**). Burguet: `ALAIN BURGUET`
(EI, état C, activity ended **2004-12-31**) → `DOMAINE ALAIN BURGUET` (EARL, created
**2005-01-01**) — 🔴 **the 2005 vintage sits exactly on the seam.** **Rule: for any vintage, find the
entity that existed *at that harvest*. A lookup keyed to the current entity misses it silently, and
every certification date attached to the current entity is then attached to the wrong company.**

#### 🔴🔴 CDX-130 · **Canonical has the answer and the matcher missed it** — generational renaming

🔴🔴 **P0, and it is `CDX-87`'s twin: same defect, opposite failure.** Both OBP Burguet rows
(`d2b7001157` 2006, `27fc5c2455` 2005) emit *"no match, no alias, no approximation"* — yet canonical
holds **`burguet-clos-de-beze-2005` and `burguet-clos-de-beze-2006` under `producer: "Alain Burguet"`,
matching on appellation and vintage exactly.** 🔴 **The miss is purely the generation of the family:
`{jean, luc, eric, burguet}` ∌ `{alain, burguet}`.** ⚠️ **`CDX-87` was a coin-flip stamped `exact`;
this is a certain match reported as absent. Both come from treating a producer name as a token bag.**
🔒 **Left unresolved and unwritten** — the registry shows `SARL DU DOMAINE ALAIN BURGUET` (`46.34Z`
négoce, created 1994), which establishes only that a négoce bottling was **legally possible**,
nothing about what happened. **Do not let this become an assumption when Burguet is written.**

#### ⚠️ CDX-131 · `Les Murgers` vs `Aux Murgers` — an **unmade normalisation decision**

⚠️ **P2, but it must be *decided* rather than defaulted.** The statutory climat (INAO + BIVB) is
**`Aux Murgers`**; the producer's label and the menu both write **`Les Murgers`**. 🔴 **Either
normalisation drops matches on the other side.** The same split recurs at
`Les Beaumonts` / `Les Beaux Monts`. ✅ **Note the menu is *not* the defective side here — it is
faithfully copying the label**, which is the standing caution in action.

### Batch 23 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| 🔴🔴 **`CDX-45`** | 🔴🔴 **Promoted from an edge case to a *ceiling* — see `D-2026-08-08-12`.** **Antica Terra: `robots.txt` permits all but `/wp-admin/`; the ToS forbids automated retrieval** (*"Systematically retrieve data… to create or compile… a database"*; *"any spider, robot… scraper"*) → **253 URLs declined** (15 wine + 238 page) → 🔴 **66%, the batch's only sub-bar dossier**, with `Winemaking` 5% / `Style` 0% / `History` 15% against `Identity` 95% / `Location` 90% / `Farming` 85%. ✅ **The useful refinement: a ToS takes the producer's *subjectivity*, not the producer's *facts* — `Farming` was first scored 10% as ToS-lost and then recovered to 85% from certification registries alone. Estimated ceiling for a ToS-blocked producer: ~65–70%, i.e. permanently at the bar.** ✅ **Five clean negatives this batch** — Champy (a *reproduction* restriction in mentions légales, not a retrieval prohibition; measured cost **zero**), Georges Laval (**no ToS page exists** across 11 pages + 10 posts), Beaurenard (reproduction clause only), Pascal Jolivet (CGV 404s; only `Photographies : tous droits réservés`), Cécile Tremblay (**mentions légales is identity disclosure only — no reproduction clause at all**). 🔴 **Rate now 8 of 26. Akio's ruling remains outstanding and is now the single highest-value one open.** |
| 🔴 **`CDX-46`** | **Open once, challenged four times, same day, six agents — `D-2026-08-08-07`'s session scoping confirmed a third time.** ✅ **Champy: fully open on every action**, and it produced the batch's only label image. 🔴 **Antica Terra, Georges Laval, Pascal Jolivet, Cécile Tremblay: F5/BIG-IP TSPD challenge**, support IDs recorded where offered (`5964387807088978411`, `5964387807083496136`); Georges Laval's `publicFormDisplay` additionally presented a **CAPTCHA image**, not bypassed. ⚠️ **Positive control `www.ttb.gov` → HTTP 200 / 118,518 B in every session, challenged or not.** 🔴 **Measured cost is concentrated and consistent: the exact printed label string, existence confirmation for a specific vintage, ABV, importer — and for Champagne the RM number**, which is the same total loss Ulysse Collin took in Batch 22. 🔴 **For Burguet's 2005/2006 COLA was the *only* route that could have reached the vintages at all** (`D-2026-08-08-02`: approval-to-vintage lag runs to at least 11 years, so date filtering is invalid). 🔒 **Nothing bypassed; every instance recorded as *not retrieved*, never *not registered*.** |
| ✅ **`CDX-86`** | ✅ **Did not reproduce — and the discipline it prescribes was followed rather than tested.** Only **one** label image was fetched session-first (`preuses_front.jpg`, 29,739 B, md5 `2660ac201758b01a6690752c86cb2f44`), so the replay failure mode could not apply. Four further label images were taken from a **producer's own site** (four distinct md5s) and two from Beaurenard (distinct md5s, no replay). 🔴 **Measured cost of the one-image-per-session rule: `Chablis_FL.JPG` on COLA `25171001000018` — the OBP wine's own label — went unread**, and settling both Champy rows by label now needs ≥2 further sessions. **The rule is correct and it is expensive; that trade should be stated when it is next quoted.** |
| 🔴 **`CDX-76` / `CDX-90`** | 🔴 **Fired in 4 of 6, and for the first time in *both* directions.** ⚠️ **A false alarm:** Georges Laval's `dateArret 2022-11-22` looks like a lapse but is a **same-day entity-name transfer** — the successor record carries the same `datePremierEngagement 1995-03-15`, so the 2017 harvest is inside the window. 🔴 **Two genuine misses:** Pascal Jolivet holds **two** dates under one house — SCEV `2018-06-28` (`Production`, covers both harvests) and Maison `2023-01-24` (`Préparation`, **does not reach the 2022**), with `mixite: "Oui"`; and Antica Terra's USDA NOP `8150026808` is **effective 2025-05-08, CROPS scope only**, so **both** menu vintages predate it and **no registry shows a HANDLING/Winery scope at all** — 🔴 **the wine can never be labelled organic or biodynamic regardless of the vineyard's status.** ✅ **One clean pass:** Cécile Tremblay, Ecocert `2005-08-04`, `dateArret: null`. 🔴 **The fix must carry scope *and* a date range *and* the entity the date belongs to** — three axes, not one flag. |
| 🔴 **`CDX-43`** | 🔴 **Fired on 5 of 6, and it now has an institutional-layer form.** Champy: **1,232 registry hits**, wine namesakes in the Marne and at Brochon, **a second BIVB fiche `champy-boris-nantoux`**, and a Champagne grower `SCEV POMPON CHAMPY` in the HVE annuaire. Jolivet: collides twice on "Pouilly" (`FLAVIEN JOLIVET` at Pouilly-sur-Loire; `JACQUES JOLIVET` at Chaintré/Pouilly-Fuissé — 🔴 **and canonical's only 7 `pouilly` records are all Pouilly-Fuissé**), plus `SCEV LAURE JOLIVET` in the same hamlet with the same organic date. Tremblay: canonical holds `Bessin-Tremblay`, BIVB's 1,167 fiches hold **3 Tremblays**, HVE holds a Loire `SCEA TREMBLAY` — 🔴 **only the token `cecile` prevented the collision.** Beaurenard: `FAMILLE COULON` SAS (SIREN 831204318) sells a **different** `"famille coulon"` Châteauneuf-du-Pape. 🔴 **The batch's namesake decoys also include two non-wine businesses** (`burguet.fr` = wood panels; `burguet.com` = Spanish furniture). |
| 🔴 **`CDX-30`** | 🔴 **Producer-vs-institution contradiction, on the batch's own axis.** The 🏢 Pouilly syndicat writes **`On renonce au négoce.`** while ✅ the producer writes **`environ 80% … les autres 20% étant achetés auprès de partenaires vignerons`**. ⚠️ The syndicat also gives a 1993 Pouilly *`association entre Pascal Jolivet et Patrice Moreux`* — 🔴 **and `Patrice Moreux` is registered in the RNE as an unlimited-liability partner of the SCEV**, so the institutional claim is partly corroborated by the register and partly contradicted by the producer. 🔒 **Both preserved; not resolved.** Also: Jolivet's live site contradicts **itself** on élevage (`12 mois` vs `9 mois`), datable only via the archive (`CDX-120`). |
| ✅ **`CDX-9`** | ✅ **Investor-side disclosure pierced producer silence for the second time** (after Opus One). Houlihan Lokey DEF 14A, **2024-07-26**: *"Antica Terra Winery, which is approximately **14% indirectly owned by Mr. [Scott J.] Adelson**, our Chief Executive Officer"*, $251,267 paid. ⚠️ **Its absence from the 2023 / 2025 / 2026 proxies is the $120k related-party disclosure threshold, not divestment** — recorded, not inferred. 🔴 **A US-only layer with no French equivalent; worth querying for every US producer.** Separately, Champy's 2016 AdVini integration was corroborated 🏛-side by `LECCIA ANTOINE` (b. 1966-06) being Président de SAS of `CHAMPY` **and** Gérant of `ADVINI PATRIMOINE`, plus RDAP `maisonchampy.com` **2016-12-23**. 🔒 **Shareholding is not public and was not inferred.** |
| 🔴 **`CDX-41` / `CDX-69`** | 🔴 **`383` re-confirmed independently by all six agents; the intake template still emits `384` unfixed. Five batches old.** ✅ **All six Batch 23 dossiers print the disavowal and quote 383.** |

### Batch 22 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| 🔴 **`CDX-46`** | **Measured open once and challenged three times, same day, four agents — the exact inverse pairing of Batch 21 and an independent confirmation of `D-2026-08-08-07`.** ✅ **Opus One: fully open.** Search form, POST search, **`viewColaDetails.do?action=publicFormDisplay` reached on 6 COLAs** — 🔴 **the endpoint Batch 21 recorded as never reached** — plus label-image bodies; 30 records returned. ✅ **Coche-Dury: fully open**, 416 hits (1999–2013) and 630 (2012–2026) on `%COCHE%`. 🔴 **Jamet, Ulysse Collin, La Conseillante, Leroy: F5/BIG-IP TSPD interstitial** at `publicSearchColasBasic.do` (44,499–46,754 B; support ID `5964387807085465673` recorded on one). ⚠️ **Positive control `www.ttb.gov` → HTTP 200 / 118,519 B in every session, challenged or not.** 🔒 **Nothing solved, nothing bypassed; every instance recorded as *not retrieved*.** 🔴 **"Open" generalises no better than "closed" — the two Batch 22 dossiers that got label images are the two whose sessions happened to be open, and that is luck, not method** |
| 🔴🔴 **`CDX-45`** | 🔴🔴 **The worst-case cost is now measured, and it is total rather than partial.** **Ulysse Collin: 9 URLs declined, zero requests issued — and there is no alternative route at all.** The RM number, the label photograph, the disgorgement date and every historical year exist **only** in the declined layer. ⚠️ **Contrast Bollinger (21 of 153 pages) and Rieussec (partial): those had substitutes; this had none, and the dossier is sub-bar partly because of it.** 🔴 **Opus One is the second total instance**: `robots.txt` fully permissive (`Disallow:` empty, `Crawl-delay: 10`) but the ToS forbids automated capture, so **zero body pages were fetched** — including `/opus-one-2022-domestic/` and `/vintage-notes/`, i.e. **the exact 2022 data the dossier needed**; the ✅ producer-authored layer is empty. ⚠️ **New adjacent shape, not `CDX-45` itself: `bpdr.com` names `User-agent: ClaudeBot` / `Disallow: /` in robots.txt** — robots being the *stricter* instrument, the inverse of every prior instance. ✅ **Three clean negatives: Jamet, La Conseillante, Coche-Dury and Leroy encountered no restrictive ToS.** 🔴 **Rate now 7 of 20, still ~1 in 3. Akio's ruling remains outstanding — and Batch 22 opened a second, narrower question underneath it (see `CURRENT_STATE.md`)** |
| **`CDX-76`** | 🔴 **The sharpest instance yet, and it defeats both answers rather than one.** La Conseillante's Agence Bio record: **engagement `2017-08-01` → `arrêt 2018-08-11`, `etatCertification: ARRETEE`**. 🔴 **The 2017 harvest (5–29 Sept) falls *inside* the window — but it was conversion year 1 and the conversion was abandoned, so "it is organic" and "it is not organic" are *both* false about this bottle.** ⚠️ **A boolean certification flag cannot represent this state at all; even a validity date-range would return the wrong answer.** Also measured: Leroy's `datePremierEngagement` **Domaine 1995-03-15 vs Maison 2012-12-07** with `mixite: "Oui"` — 🔴 **so a 2009 Maison Leroy bottle cannot be called organic, and the two entities' dates differ by 17 years under one surname**; Jamet's HVE certification is **`14/05/2025`**, postdating the 2023 bottle; and Coche-Dury's HVE annuaire lookup returned **HTTP 404**, recorded as *not retrieved*, never *not registered* |
| **`CDX-43`** | 🔴 **Fired on 5 of 6 again, and produced the new fabricated-site species now filed as `CDX-93`.** Register-level instances: **`GAEC JAMET` vs `CHRISTIAN JAMET` vs `VIGNOBLE JEAN-LUC JAMET`**, all real Ampuis growers (see `CDX-95`); **`Rémi Leroy`**, an unrelated Champagne grower holding 2 canonical records under the same surname as the batch's central identity question; **`Coche-Bizouard` / `Fabien Coche` / `Julien Coche`** in Meursault, with `DOMAINE COCHE FABIEN` demonstrably certified while the subject producer is not. ⚠️ **`Jamet` is simultaneously a surname, a lieu-dit and a commune name — the Rieussec shape recurring** |
| **`CDX-30`** | ⚠️ **Producer self-contradiction measured inside primary material on two producers.** La Conseillante's own publications carry a **3-way conflict on vineyard area, a 2-way conflict on vine age and a 2-way conflict on production volume**, and its second wine appears under **three spellings** (the label reads `Duo` + `DE CONSEILLANTE`). Jamet publishes **no hectare figure anywhere** — producer, register or Inter Rhône. 🔴 **Both were preserved as conflicts rather than resolved** |
| **`CDX-9`** | ✅ **Ownership closed from an audited filing rather than a presidency chain — the strongest instance the project has.** 🏢 **Constellation/RMC 10-K FY2004: *"The Opus One joint venture is a general partnership, of which the Company has a 50% general partnership interest"*, with both vehicles named (`Robert Mondavi Investments`, `B.Ph.R. (California), Inc.`) via the *Third Restatement of Joint Venture Agreement… dated January 1, 1991*.** ⚠️ **Rieussec left share `unconfirmed`; here it is a number in an audited document.** 🔴 **Unresolved inside the issuer's own disclosure: `Opus One Winery LLC / Delaware` appears in Exhibit 21.1 FY2012–FY2021 then is absent FY2022–FY2026 (5 consecutive years, measured), while a 2026-02-12 8-K Ex-10.2 treats it as live with a `board of managers` and a defined term `Mondavi Director`. Recorded, not resolved.** Separately, Leroy's registers corroborate the producer's own claim from an independent layer: **`TAKASHIMAYA (FRANCE) S A` is a registered Administrateur of `LEROY S A`**, and **`BIZE (LEROY) MARCELLE` is a registered `associé indéfiniment responsable` of DRC**. 🔒 **Share proportions are not public and were not inferred** |
| **`CDX-41` / `CDX-69`** | 🔴 **`383` re-confirmed independently by all six agents; the intake template still emits `384` unfixed. Four batches old.** ✅ **All six Batch 22 dossiers print the disavowal in the preamble and quote 383** |

### Batch 21 — evidence added to existing entries

| Entry | Evidence added |
|---|---|
| 🔴🔴 **`CDX-46`** | **Three distinct behaviours measured on ONE day across five agents, and `D-2026-08-08-02`'s action axis does not survive it.** ① **HTTP 000 / `Recv failure: Connection reset by peer`** on *every* action including `publicFormDisplay`, TLS handshake succeeding, **no CAPTCHA ever presented** — 2 agents (Hudson: 5 attempts × 2 hosts; Cathiard: all 5 actions). ② **HTTP 200 carrying an F5/BIG-IP TSPD interstitial with embedded image+audio CAPTCHA**, 43,690–49,754 B — 3 agents (Zind-Humbrecht support IDs `5964387807086337755`/`…93026506`; Fèvre on all three actions; Pommery `…86419675`/`…84870041`). 🔴 **On Rieussec even the base landing page `publicSearchColasBasic.do` was challenged**, so "the basic search is open" did **not** hold today. ⚠️ **Positive controls in the same sessions: `www.ttb.gov` 200 throughout — the failure is `ttbonline.gov`-specific, not network.** 🔴 **Restate as *session-scoped*: the action axis is real but not the only axis, and no state may be inherited in either direction.** 🔒 **Nothing solved, nothing bypassed; every instance recorded as *not retrieved*, never *not registered*.** **Measured cost this batch: Pommery's CIVC professional number is unknown, so the dossier says "large négociant house" and never "NM"** |
| **`CDX-76`** | 🔴 **Fired in 4 of 6 producers — its widest confirmation yet, and every instance is a *temporal* miss rather than a scope miss.** Zind-Humbrecht: biodynamics trialled 1997, converted 1998, Biodyvin from 1998, Agence Bio `dateEngagement` 1999-01-01 — **all after the 1995 harvest**, and the house states the mention appears on bottles only **from 2007**; Biodyvin's own certificate is scoped *per harvest* ("pour sa Récolte 2024"). Rieussec: Agence Bio `datePremierEngagement` **2021-08-13**, HVE certified **2024-07-10**, B Corp Dec 2023 — **all post-date the 2020 bottle**. William Fèvre: `mixite: "Oui"`, first engagement **2020-07-08**, bought fruit, and **no AB/EU leaf on the label** (read at 2× from the producer's own 2350×5928 image). Pommery: 🏢 the URD splits organic (Provence/Camargue/Portugal) from HVE+VDC (Champagne); **Champagne is 288 ha with 8 ha organic and 0 in conversion**; `POMMERY` SAS returns Agence Bio `nbTotal 0` against **three sibling SIRETs each returning 1**. 🔴 **A producer-level certification flag is wrong on all four in the same direction — it would claim certification for bottles predating it.** **The fix needs a validity *date range*, not only a scope** |
| **`CDX-43`** | 🔴 **Fired on 5 of 6, and one instance makes the register itself the trap.** 🔴🔴 **Agence Bio searched by name for `cathiard` returns exactly one record — `D.CATHIARD` / Martillac, i.e. the *Bordeaux* family — while the Vosne domaine's own SIRET returns `nbTotal: 0`** (control `?nom=leflaive` → 4). **Name-matching would attach Smith Haut Lafitte's organic certification to a Burgundy producer that does not hold it.** Scale elsewhere: **14 `Humbrecht` legal persons** under NAF 01.21Z (7 in Gueberschwihr alone); **7 active `Fèvre` growers** around Chablis plus 4 further `WILLIAM FEVRE`-named companies still controlled by the Fèvre family, and Chile's `williamfevre.cl` registered to `Exportadora San Luis S.A.`; **21 `Rieussec` entities under 01.21Z with only one in the Gironde**, while `rieussec.fr` is **the town hall of the commune of Rieussec (34220, Hérault)** and `EARL DOMAINE DE RIEUSSEC` (Minervois) is *also* in the HVE annuaire. ✅ **One clean negative: Pommery does not fire** — NAF `11.02A` + `pommery` returns exactly 2 legal persons, both group; the mustard brand has **0** legal persons under `10.84Z` and sits inside `LES ASSAISONNEMENTS BRIARDS`. **It collides in search, not in the register** |
| **`CDX-5` / `CDX-71`** | 🔴 **Dosage wrong for a SIXTH consecutive Champagne producer — and Batch 19's FR/EN hypothesis gets a clean NEGATIVE.** Pommery's producer figure is **10 g/L**; canonical says **8**. ⚠️ **The FR and EN brand pages agree numerically on every value tested** (`40 villages` / `40 selected villages`, `6 mois` / `six months`) **and neither publishes a dosage at all** — the 10 g/L is published **only by the group's Japanese subsidiary**, and canonical matches none of the three languages. 🔴 **So `CDX-71`'s "list producers whose FR and EN disagree" recipe would not surface this one either. Third mechanism, same symptom** (after Bollinger's EN-page and Leclerc Briant's canonical-internal). ✅ **Counter-instance on a different field: William Fèvre's FR and EN fiches DO disagree, and the EN hides the fact that matters** — FR *«sélection de 37 hectares parmi nos meilleurs **approvisionnements en raisins**»* vs EN **`DOMAIN SURFACE: 37 hectares`**. **Bought fruit reads as estate vineyard.** 🔴 **`CDX-71` is therefore right about the mechanism and wrong to expect it on `dosage` specifically** |
| **`CDX-30`** | ⚠️ **Two more producer-side self-contradictions, one of which defeats the authenticity gate.** Zind-Humbrecht's own CGV prints **two different RCS numbers**, and the header's — `RCS de COLMAR n° 435 580 477` — resolves in the register to **M. CHAPOUTIER, Tain-l'Hermitage**; the footer's `353 397 136` is correct. 🔴 **`D-2026-08-05-09`'s gate passes only if you read the footer**; it was confirmed independently via RDAP. Hudson: the tech-sheet **filename** says `EstateChardonnay` while the **visible title** says `2021 Chardonnay`. Pommery: the collaboration site ships a literal **`XXXXXXXXXX` placeholder** in the rosé's production-method field, and `champagnepommery.com` returns **HTTP 500 on 14 of 18** cuvée URLs |
| **`CDX-45`** | ⚠️ **Recurred at 2 of 6 — the rate is stable at ~1 in 3 across four batches, now 5 of 14.** William Fèvre / `lafite.com`: `robots.txt` permits, ToS forbids reproduction → the EN/ES/ZH mirrors (15 URLs) were **not fetched**; the decisive FR/EN gap was caught by another route, so the measured cost was translation-diff verification only. Pommery: the DE brand site and **458 of 461 press releases** not fetched → **the FR/EN test had no third language**. Hudson is a **weak, undecidable instance worth recording separately**: `robots.txt` allows everything, the archived store ToU forbids reproduction — 🔴 **but that ToU belongs to a now-dead host and the live site's privacy policy is unfilled Lorem ipsum, so *which* ToS is in force is itself undetermined.** ✅ **Two clean negatives: Cathiard (no estate site exists, so no ToS and no `robots.txt` — zero pages foregone) and Zind-Humbrecht (the CGV clause is trademark/label-image, not database extraction).** 🔒 **All quoted as data; no legal interpretation performed anywhere.** 🔴 **Akio's ruling remains outstanding** |
| **`CDX-40` / `CDX-39`** | ✅ **A clean negative worth recording, because the natural inference was wrong.** Cathiard's sole officer is **`CATHIARD, SEBASTIEN JULIEN` (b.1984)** and Sylvain is not an officer — **but the legal name `DOMAINE SYLVAIN CATHIARD ET FILS` (SIREN `497497719`) is unchanged and active**, so the canonical producer string `Sylvain Cathiard` **remains supportable**. 🔴 **"The domaine renamed itself to Sébastien" is NOT supported by the register.** `GFA FAMILLE CATHIARD` carries both generations, establishing family and nothing more. ⚠️ **Also: `SYLVAIN CATHIARD` SIREN `340405091` exists under NAF `68.20B` (real estate) and is not the bottler** |
| **`CDX-9`** | ✅ **Ownership chains closed in the register on two producers, and both stop short of shareholding.** 🔴 **William Fèvre, 4 levels:** `WILLIAM FEVRE` SIREN `379093016` ← `ALPHA URSAE` `954030458` ← `DBR (LAFITE) DOMAINES & CHÂTEAUX` `805105194` ← `LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)` `308382928`, with DBR's own statement *«Reprise… en janvier 2024»* and the estate's archived footer flipping from `Maisons & Domaines Henriot` (2022-08) to DBR (2024-12). **Rieussec, 3 levels** onto the same two DBR entities. ⚠️ **Both are chains of *presidency*, not proof of shareholding — the Bollinger discipline was applied and "unconfirmed" was written rather than inferred.** ⚠️ **Fèvre's 1998 `rachat` buyer is unevidenced and was not asserted** |
| **`CDX-77`** | 🔴 **Sharpened by an inverse instance.** Zind-Humbrecht's **1995** is absent from the producer's own catalogue on **six independent routes** — full catalogue enumeration (**730 products / 20 pages / vintages 1996–2024, zero 1995**), a nav facet with the same range, category id 32 returning **404** between 31=1998 and 33=1997, a product-id sweep showing no orphan, and **6,461 Archive CDX rows containing no 1995 URL** — with the 1996 and 1997 Clos Jebsal SGN present as controls. ⚠️ **This is `CDX-77` at the *old* end of the range rather than the new end**, and it is the stronger evidential shape: **the producer publishes a complete vintage list, so the gap is measurable rather than inferred.** 🔴 **Neighbouring vintages were NOT substituted, and the 1996/1997 figures show why that would have been actively wrong (acidity 7.6 vs 4.7, alcohol 10.0 vs 14.1)** |
| **`CDX-15`** | ✅ **`Proprietary Blend` tested on its own label and resolved as the Ridge Geyserville shape — measured, not transferred.** Hudson's own field says **`Bordeaux Blend`**, its prose says "Bordeaux-style blend", and **`proprietary` occurs 0 times across 26 pages**. 🔴 **The same-vintage producer page gives 58 % Merlot / 28 % CS / 14 % CF — below 27 CFR §4.23(b)'s 75 % floor, so a varietal designation was NOT legally available** (2018 at 60 % and 2019 at 64 % agree). ⚠️ **A retailer claim of 84 % Merlot for the 2020 would have flipped this to the Dominus shape; it was isolated to `IMPORTER_urls_not_ingested.txt` and not fetched.** **Hudson is now a content-confirmed member of the 12-row / 8-producer set** |
| **`CDX-41` / `CDX-69`** | 🔴 **`383` re-confirmed independently by all six agents; the intake template still emits `384` unfixed. Three batches old** |

## Standing cautions for whoever writes this code

1. 🔴 **The menu is not reliably the defective side.** Four counter-examples: Billecart's `Le Réserve`
   **is** the house's current name; Montelena's rows reproduce the label **more faithfully than
   `montelena.com` does**; INAO and BIVB print `La Pièce sous le Bois` with lowercase *sous* and OBP
   matches them exactly while **canonical alone** capitalises it; Montelena's `Calistoga` subregion is
   label-backed. There is also one clean menu defect (OBP misspells `Theirry Allemand` on four rows).
   **Pattern existence is not evidence that a given row is another instance.**
2. ⚠️ **The vintage field, the `'NV'` bucket, and the label-null rows are three separate migrations.**
   Any single pass over "the vintage field" destroys data in at least one of them.
3. ⚠️ **`_sources/` is gitignored and stays that way** (`D-2026-08-05-02`). Provenance lives as URLs
   in each dossier's `## Sources`.
4. ⚠️ **78 rows await a physical label.** They do **not** block Research Layer completion
   (`D-2026-08-06-05` criterion 2 asks for a *producer*), and they must not be auto-resolved.
   39 of them ask a single question — grand vin, second wine, or third — and the distinguishing
   string appears **0 times in 704 rows at both layers** for all 13 second-wine names.

## Last Updated

2026-08-08 — **Batch 25 additions appended** (`CDX-147` … `CDX-160`, with evidence added to
`CDX-45`, `-69`, `-87`, `-98`, `-111`, `-125`, `-126`, `-134`, `-138`, `-140`, `-142`, `-143`
and `-146`), under `D-2026-08-08-19`. 🔴🔴 **Batch 25's headline is that the cheapest fix in this
file is now the best-evidenced one.** `CDX-135`/`CDX-136` were recorded from a single producer;
this batch reproduced them **exactly** on a second (`CDX-147`) and found the same mechanism on
**two further fields** on a third, in another country (`CDX-148`) — while `CDX-149` establishes
that `source_section` **does not exist in canonical at all**, which constrains the fix and, in the
other direction, is what proved a third producer's rows genuinely absent. 🔴🔴 **The method finding
is `CDX-152`: the orchestrator's own brief specified an invalid legal test — commune-of-domicile
for a `Grand Cru` mention, where the cahier des charges keys it to the harvest — and the agent
refused it before executing. `D-2026-08-08-15` said prove the control is alive; this adds that the
*instruction* can be the defective thing, and it fails in the same direction: a confident,
publishable inversion of the truth.** 🔴 **`CDX-151` is the first entry in this file where the
*menu* is the defective side** — a $340 row printing `Volnay Premier Cru` for a village wine,
settled from the homologated CDC, while canonical was right and the matcher still returned
`exact` / `1.0`. **Fourth consecutive batch in which `confidence 1.0` carried no information about
correctness.** **No new investigation was performed to write this section; `CDX-1` was not
investigated further, Matcher V2 was not begun and Shape C was not begun.** Earlier:
2026-08-08 — **Batch 23 additions appended** (`CDX-97` … `CDX-131`, with evidence added to
`CDX-45`, `-46`, `-86`, `-76`/`-90`, `-43`, `-30`, `-9`, `-41`/`-69`), under `D-2026-08-08-11`.
🔴🔴 **Batch 23's headline is that four new entries are one defect: the matcher loses a real
canonical record because the string it was given differs from the string the record was filed
under** — by a brand prefix (`CDX-97`: COLA `CHAMPY` → 102 and `MAISON CHAMPY` → 279, **disjoint**),
by **one grapheme** (`CDX-101`: `Hauts` vs `Hautes`, `0.0` against a record agreeing on producer,
vintage, rank, dosage and colour, **with no near-miss emitted**), by a **family generation**
(`CDX-130`: canonical **holds** `burguet-clos-de-beze-2005` and `-2006` under `Alain Burguet` while
both rows report "no match, no alias, no approximation"), or by **nothing at all** (`CDX-124`:
`producer:pascal-jolivet` written into mapping, shells and tenant `t-btg` with
`producer_state: exact` and `confidence: 0.9`, against **zero** canonical records).
🔴 **`CDX-87` named the coin-flip; these four measure the misses, and `CDX-130` is the one that
should be fixed first because the correct answer is already in the database.**
🔴 **`CDX-98` corrects `D-2026-08-08-10` a second time**: "read it in Python" is not sufficient —
the same HVE file yields **25,446 / 25,331 / 25,330** rows via `splitlines()` / `split('\r\n')` /
`csv.reader` (**116 bare `LF`s inside quoted fields**), so **CSV needs a CSV parser and every quoted
row count must name it.** 🔴 **`CDX-106` and `CDX-126` extend the same lesson to the network layer:
HTTP 200 is returned by challenge shells, empty SPA shells and parked domains alike, including for
paths that do not exist** — and 🔴 **`CDX-111` states the discipline that follows: when the positive
control itself fails, no absence may be reported at all.** 🔴 **`CDX-129` fired twice and invalidates
registry lookups keyed to today's entity — the 2017 and the 2005 vintages were each made by a
company that no longer exists.** Earlier:
2026-08-08 — **Batch 22 additions appended** (`CDX-85` … `CDX-96`, plus a **mechanism correction to
`CDX-78`** and evidence added to `CDX-46`, `-45`, `-76`, `-43`, `-30`, `-9`, `-15`, `-41`/`-69`),
under `D-2026-08-08-08`. 🔴🔴 **Batch 22's headline is that `CDX-78`'s stated cause was wrong.**
The corrective — never grep a register — stands, but the mechanism is **`grep`'s binary-file
detection, not latin-1**, confirmed on three registers by three agents and narrowed to a single
invalid-UTF-8 byte **in the header line**. 🔴 **The reason it matters: `grep -c ""`, the prescribed
positive control, is suppressed by the same defect, so the control cannot detect the failure it
exists to detect.** 🔴🔴 **And `CDX-86` is its mirror — the COLA image endpoint served one image
under seven filenames, all HTTP 200 — so this file now records a mechanism that fabricates absence
and a mechanism that fabricates evidence, neither visible from status codes.** 🔴 **`CDX-87` is the
highest-value data finding: an ambiguous producer match stamped `exact`, where the losing candidate
held the record that matched on appellation and vintage.** **No new investigation was performed to
write this section; no CODEX item was worked, and no dossier was revisited.** Earlier the same day:
2026-08-08 — **Batch 21 additions appended** (`CDX-78` … `CDX-84`, plus evidence added to
`CDX-46`, `-76`, `-43`, `-5`/`-71`, `-30`, `-45`, `-40`/`-39`, `-9`, `-77`, `-15`, `-41`/`-69`),
under `D-2026-08-08-06`. 🔴🔴 **`CDX-78` is the first entry in this file that invalidates the
project's own verification method rather than a data value** — a latin-1 official register makes
`grep` return a false negative **and makes the positive control fail identically**, so the operator
cannot tell "absent" from "unreadable". 🔴 **`CDX-46` is restated as *session-scoped*: five agents
measured three distinct behaviours in one day, and on one producer even the base landing page was
challenged, so `D-2026-08-08-02`'s action axis is real but is not the only axis.** 🔴 **`CDX-80` is
a modelling defect the intake had already flagged `_collision_risk: HIGH` — canonical stores a
*product name* in the `producer` field, so a Champagne house has no producer entity at all.**
**No new investigation was performed to write this section; no engineering finding was investigated,
Matcher V2 was not begun, Shape C was not begun and canonical was not written to.** Earlier the
same day:
2026-08-08 — **Batch 20 additions appended** (`CDX-72` … `CDX-77`, plus evidence added to
`CDX-46`, `-45`, `-64`, `-62`, `-5`/`-71`, `-65`, `-6`/`-58`, `-9`, `-40`), under
`D-2026-08-08-05`. 🔴🔴 **Batch 20 closes the escalation chain rather than extending it.** Batches
15→19 pushed the problem steadily upstream (stored values → the producer's own material → producer
identity → the importer's back label → the matcher's comparison). **Batch 20 finds the two sides of
that comparison are one rule**: `CDX-60`'s false `exact` and `CDX-72`'s wrong-reasoned `unresolved`
both come from a containment rule that **takes `_parts.label` as its input**, so a `null` label
cannot enter the branch — and `CDX-73` shows the missing information was **never lost**, only
parsed into `source_section`, a field nothing reads. 🔴 **`CDX-73` is therefore the first entry in
this file that is fully solvable from data already in the row.** ⚠️ **`CDX-76` is the second
customer-facing-harm entry after `CDX-26`**, and the first where the producer's own page invites
the error. ✅ **`CDX-46` recorded its first clean negative in four batches — do not generalise
"always challenged".** 🔴 **`CDX-45` is unchanged and still needs an Akio ruling, now at 3 of 8.**
**No new investigation was performed to write this section; `CDX-1` was not investigated further,
Matcher V2 was not begun and Shape C was not begun.** Earlier:
2026-08-08 — **Batch 19 additions appended** (`CDX-60` … `CDX-71`, plus evidence added to `CDX-9`,
`-12`, `-15`/`3f-10`, `-23`, `-27`, `-31`, `-40`, `-41`, `-45`, `-46`, `-51`, `-55`, `-57`, `-59`),
under Phase 19 Closing Mode. 🔴🔴 **Batch 19 moves the problem to the matcher's own comparison.**
Batch 15 found canonical's **values** wrong on rows the pipeline calls correct; Batch 16 found the
**producer's own material** self-contradictory; Batch 17 found canonical wrong about **who the
producer is**; Batch 18 traced a customer-facing error to the **importer's physical back label**.
**Batch 19 finds the defect inside the comparison**: `CDX-60` — a `confidence 1.0` `exact` produced
by **token-subset containment that discards the token defining the AOC** (`Côte de Nuits` ≡
`Côte de Nuits-Villages`, where 🏛 no AOC named `Côte de Nuits` exists) — and `CDX-61`, in which the
**same producer's other row, of identical shape, was called `unresolved` on an evidence string that
is factually false.** 🔴 **Consequence for anyone building an automated pass: `match_state` and
`confidence` carry no information about which of two identically-shaped rows was judged correctly,
so neither can gate one. Third consecutive batch in which `confidence 1.0` / `exact` was wrong.**
⚠️ **`CDX-62` is the cheapest high-value item here** — one batch measured both meanings of
`_parts.label = null` (Dunn: no cuvée exists; Denis Bachelet: a cuvée exists and was not printed),
and `label_state` is the axis Closing Mode needs to count what is actually solvable.
🔴 **`CDX-45` remains the one outstanding Akio ruling**, now with a measured price: Bollinger was
researched from **21 of 153 pages**. Earlier:
2026-08-07 — **Batch 18 additions appended** (`CDX-48` … `CDX-59`, plus evidence added to `CDX-5`,
`-9`, `-12`, `-23`, `-15`/`3f-10`, `-30`, `-31`, `-41`, `-45`, `-46`, `-47` and the `label=null`
family), under Phase 18 Closing Mode. 🔴🔴 **Batch 18 does not move the problem upstream again — it
turns the problem on this file.** `CDX-46` declared TTB COLA a closed evidence class on **three
independent confirmations**. **Two of four Batch 18 agents walked straight into it with no challenge**,
and part of the original wall was a **malformed request** (`CDX-48`). The label evidence retrieved
that way is what **carried two producers over the bar that this project had predicted would fail**,
and it is what let `CDX-49` trace a customer-facing canonical error to **the importer's physical back
label** — closing the importer-contamination chain end to end for the first time. 🔴 **The corrective
is cheap and is now policy (`D-2026-08-07-04`): re-probe every route a brief declares closed, once per
batch. "Three agents confirmed it" is the strongest negative evidence this workstream produces, and it
was still wrong.** **No new investigation was performed to write this section; `CDX-1` was not
investigated further, Matcher V2 was not begun and Shape C was not begun.** Earlier:
2026-08-07 — **Batch 17 additions appended** (`CDX-38` … `CDX-47`, plus evidence added to `CDX-12`,
`-15`, `-23`, `-33` and the `label=null` family), under Phase 17 Closing Mode. 🔴🔴 **Batch 17 moves
the problem upstream a third time — to the field every other check is keyed on.** Batch 15 found
canonical's **values** wrong on rows the pipeline calls correct; Batch 16 found the **producer's own
material** self-contradictory; **Batch 17 finds canonical's *identity of the producer* wrong.**
**Three of six producers carry a canonical producer string with no evidence path in any producer,
registry or certification source — and `CDX-39` is an outright fabrication**, `Louis Liger-Belair`,
disproved three ways, currently holding two bottles ($540) under an unrelated famous domaine's name
at `confidence 0.0`. 🔴 **`CDX-38` names the third defect shape** — a *source-string-orphaned record*,
neither gap nor conflict, with a cheap canonical-wide detection recipe. 🔴 **`CDX-41` corrects
`CDX-6`: the non-bottle population is 328/928 (35.3%), not ~130 — an undercount of ~2.5×.**
⚠️ **`CDX-47` narrows rather than widens `CDX-30`** — two new forms, but a clean negative on Joseph
Phelps proves **it is not a base rate**. 🔴 **`CDX-45` needs an Akio ruling, not code** (a ToS
stricter than `robots.txt`). **No new investigation was performed to write this section; `CDX-1` was
not investigated further, Matcher V2 was not begun and Shape C was not begun.** Earlier:
2026-08-06 — **Batch 16 additions appended** (`CDX-30` … `CDX-37`, plus evidence added to `CDX-17`,
`-18`, `-19`, `-20`, `-21`, `-23`, `-24`, `-26`, `-28`, `-29` and the `label=null` family), under
`D-2026-08-06-11`. 🔴 **Batch 16 moves the problem one layer upstream again.** Batch 15's serious
findings were defects in **canonical** on rows the pipeline calls correct. **`CDX-30` is a defect in
the producers' own official material** — the layer every dossier and every verification treats as
ground truth. It is invisible to "verify canonical against the producer", because the producer does
not hold one answer: **Darioush's own fact-sheet PDFs carry hidden layers holding a different wine's
data**, so text extraction returns `100% Merlot` where the visible face reads `84% Merlot + 16%
Malbec`. 🔴 **`CDX-31` is the first entry created by a policy rather than a bug** —
`D-2026-08-06-12` made `robots.txt` binding, and the cost was one dossier at ~55% with zero
producer-domain sources. **No new investigation was performed to write this section; `CDX-1` was not
investigated further and Shape C was not begun.** Earlier the same day:
2026-08-06 — **Batch 15 additions appended** (`CDX-26` … `CDX-29` plus unnumbered shapes), under
`D-2026-08-06-09`. 🔴 **Batch 15 changes what this file is for.** Every prior entry describes a
defect on a row the pipeline had already flagged. **`CDX-26`, `CDX-27` and `CDX-28` are defects on
rows the pipeline reports as correct** — `exact` / `confidence 1.0` and `alias` / `0.9` — so no
check that trusts `match_state` or `confidence` will ever surface them. `CDX-26` is the first
finding with **direct customer-facing harm** (a $280 village wine presenting as Premier Cru).
**No new investigation was performed to write this section; `CDX-1` was not investigated further and
Shape C was not begun.** Earlier the same day: Batch 14 additions appended; file created under
`D-2026-08-06-06`.
