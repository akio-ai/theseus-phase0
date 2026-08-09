# Research Closure Report — Producer Research Layer

> **Official state document. Handoff artifact: Research → Product Development.**
> Written 2026-08-09 at the close of Batch 27. Every figure below was **measured** against
> `obp_intake_normalized_20260804.json` (704 rows) and `research/producers/*.md` (181 files) on
> that date. **Nothing here is carried over from memory, and nothing was re-researched to write
> it.** Where a number is a lower bound obtained by pattern-matching rather than an exact count,
> it is marked **(≥)**.
>
> **Scope of this document:** it reports and classifies. It does **not** implement, and it does
> **not** modify canonical, the matcher, `REGISTER.md`, `intake/`, `migration/`, `research/out/`
> or `research/store/`. Every item in sections 3–5 is **recorded, not actioned**.
>
> Decisions of record: `D-2026-08-09-05` (closure and criteria), `D-2026-08-09-06` (brief
> defects), `D-2026-08-09-07` (instruction-shaped text in producer infrastructure files).

---

## 0. Headline — what is being handed over, and what is not

**The Producer Research Layer queue is empty. The layer is not "complete" under its own
definition, and the gap is documentation, not research.**

| | |
|---|---|
| Dossiers | **181** files covering **184** distinct OBP producer keys |
| Bottle coverage | **704 / 704 (100.0%)** |
| Producers remaining to research | **0** |
| Repo state | HEAD `d6ff168`, branch `research/producer-layer-batch1-3`, **55 commits unpushed**, PR #5 open |

**Completion criteria (`D-2026-08-06-05`), re-measured 2026-08-09:**

| # | Criterion | State |
|---|---|---|
| ① | Every OBP producer has a dossier | ✅ **MET** — 184 keys, 184 covered, 0 uncovered |
| ② | Every OBP bottle is linked to a producer | ✅ **MET** — 704/704, 0 null, 0 malformed |
| ③ | Every producer has a documented confidence level | 🔴 **NOT MET** — see §2 |

🔴 **The precise statement, and Product Development should not be given a looser one: the
research is done and the record-keeping is not.** Criterion ③ fails on **format**, not content.
No further producer research is required to satisfy it.

---

## 1. Completed research

### 1.1 What exists

- **181 dossiers** in `research/producers/`, one per producer, on the fixed template
  (`# Producer` → Identity → Overview → History → Location → Farming → Winemaking → Style →
  Important Cuvées → Staff Notes → Akio's Insight → Canonical Conflict → Sources → Confidence →
  Open Questions).
- **184 producer keys covered by 181 files.** Not a gap: `joseph-drouhin` covers 3 menu keys and
  `charles-dufour` covers 2. 181 + 3 = 184, reconciled mechanically.
  ⚠️ **`charles-dufour` covers two *distinct legal producers*** — the two-names-one-house test was
  run and came back **negative** (separate SIRENs `519991012` / `520000977`, separate numeroBio,
  separate Ecocert certificates, separate VAT, neighbouring addresses). They are documented in one
  dossier by editorial choice. **Dossier count and producer count legitimately diverge there, and
  any consumer that assumes 1 file = 1 producer will be wrong on this one.**
- **`## Akio's Insight` is empty in all 181.** It is Akio's reserved layer and was never written to.

### 1.2 Quality distribution

The bar is **70%** = *a sommelier can speak to the row without saying anything false*
(`D-2026-08-04-02`). It is a floor-usability bar, not a completeness bar.

| | Count |
|---|---|
| States `reached_70: YES` (any of the 4 formats in use) | **120** |
| States `reached_70: NO` | **29** |
| Makes no `reached_70` statement in any format | **32** |

🔴 **The 29 sub-bar dossiers are valid completed work, not failures.** A sub-bar dossier is
accepted **only** where the unavailability of producer-authored material was *proved* — RDAP over
plausible domains, Archive CDX over full site history, sitemap enumeration, register queries with
live positive controls, counts reported. **None was padded.** Batch 27's two examples:
Domaine Fourrier (~65%, **zero `✅` lines because no producer-authored layer exists at all**;
both plausible domains are parked squats registered *after* the vintage) and Vincent Bernard
(~60%, the authenticated house demonstrably does not contain the bottle).

### 1.3 What the research produced beyond the dossiers

| Output | Count | Note |
|---|---|---|
| Dossiers raising ≥1 canonical conflict | **136** | §3 |
| Numbered canonical conflicts | **≥183** | Lower bound; escalation-only, none resolved |
| Dossiers explicitly recording `## Canonical Conflict: none` | **45** | A measured negative, not a silence |
| Dossiers referencing a canonical **GAP** (producer absent from canonical) | **≥36** | §3 |
| Dossiers raising a **physical-label task** | **≥41** | §5 |
| Distinct engineering findings (`CDX-n`) | **294** ids, range `CDX-1`–`CDX-438` | §§2–5 |

### 1.4 The single most reusable methodological result

**Correctness of the JOIN and presence of CONTENT are independent axes.** Five batches of
`confidence`-is-uninformative findings resolve into this. Batch 27 alone produced **seven distinct
failure shapes on `exact`/`1.0` rows**:

| Shape | Producer |
|---|---|
| (a) join right, record an empty skeleton missing even `grapes` | Raveneau |
| (b) join right, prose **byte-identical to a sibling record** | Arlaud |
| (c) join right, content mixed, canonical's headline claim contradicted by INAO's own documents | Claude Dugat |
| (d) `vintage` = `"—"` (U+2014), so `vintage_state` is unsatisfiable by construction | Fourrier |
| (e) join right, and the **one substantive field is false** | Marc Roy |
| (f) join right, everything decree-deducible right, everything producer-specific unsourced | Groffier |
| (g) **(a)+(b) compounded** — an $800 red carrying a *white wine's* text, unable to state its grape | Marc Sorrel |

**Consequence for Product Development: `match_state` and `confidence` must never be surfaced to a
user, or used to gate display, as if they indicated correctness.** They indicate that a join
occurred.

---

## 2. Documentation normalization

**This is the only thing standing between the current state and a formally complete Research
Layer. It is a formatting and filing workstream. It requires no producer research.**

### 2.1 Criterion ③ — confidence is stated but not machine-readable

Measured across all 181 dossiers:

| Check | Result |
|---|---|
| Strict anchor `^reached_70: (YES\|NO)$` on its own line | **50 / 181** |
| Has a `## Confidence` section | **176 / 181** |
| **Missing `## Confidence` entirely** | **5** — `chateau-cos-d-estournel`, `chateau-giscours`, `chateau-haut-brion`, `chateau-latour`, `chateau-margaux` (the Batch 12 Bordeaux block) |
| **Fails one or both checks** | **131 / 181** |

At least **four shapes** are in circulation: the clean anchor; a bolded `**reached_70: …**`;
the value embedded in Japanese prose; and a `確信度` heading. Any consumer must currently parse
≥3 shapes, so "machine-readable confidence" is not a property this layer has.

**Normalization task (no research):** emit `reached_70: YES|NO` unbolded on its own line in every
dossier, and add a `## Confidence` section to the 5 that lack one, carrying forward the value
already stated in their prose. **Do not invent a confidence value where the dossier states none —
32 dossiers make no `reached_70` statement in any format and each needs its existing Confidence
prose read and converted, not guessed.**

### 2.2 🔴 The engineering backlog is not in the engineering backlog file

This is the most consequential documentation finding for a handoff, and it is a defect in how
this workstream filed its own results.

| Where CDX findings live | Count |
|---|---|
| Distinct `CDX-n` ids in existence | **294** (range 1–438) |
| Present in `docs/state/CODEX_TASKS.md` — **the designated engineering backlog** | **160** (it stops at `CDX-160`) |
| Present anywhere under `docs/state/` | **194** |
| 🔴 **Never filed outside a dossier or a commit message** | **100** |
| Batch-27-era ids (`CDX-221`+) that exist | **81** |
| …of those, present anywhere in `docs/state/` | **8** |

**Unfiled id ranges:** 162-163, 166, 170-171, 174-178, 182, 188, 190-192, 195, 198, 204, 207-209,
212-213, 217-219, 221, 226-227, 229-235, 237-238, 248, 250, 252-254, 256, 258-265, 270-273,
284-285, 288, 290, 295-299, 304-305, 307-308, 310-311, 316-319, 322-326, 329, 338, 340-341, 345,
347-352, 368, 374-375, 392-393, 401, 410, 437-438.

🔴 **Sections 3–5 below are therefore a *classification*, not a substitute for filing.** Product
Development inheriting `CODEX_TASKS.md` alone would inherit roughly half the findings, and none of
Batch 27's. **Normalization task: file the 100 unfiled ids into `CODEX_TASKS.md` under the
existing P0/P1/P2 scheme, sourced from the dossier text where each was measured.**

### 2.3 Other documentation defects recorded

- **`docs/ai/project_state.md` is stale** (last updated 2026-07-30, still records Phase 3B-U2) and
  is already marked superseded by `CURRENT_STATE.md`.
- **The pre-2026-08-09 completion scorecard in `CURRENT_STATE.md`** has been marked 🪦 superseded
  in place rather than deleted; its "182 producers" denominator is wrong (measured: **184**).
- **A CDX numbering collision occurred and was corrected at commit time**: the Stags' Leap agent
  numbered two findings `CDX-221`/`-222`, already used by the Charles Dufour dossier. Renumbered
  in-file to `CDX-437`/`-438`. **Numbering is orchestrator-assigned per agent and has no
  enforcement — a future parallel run needs a real allocator.**
- **Two reusable reference sections in earlier dossiers were "right remedy, wrong reason"**
  (`CDX-169` Japanese Control Set encoding; `CDX-216` Oregon 90/95 routed through the wrong CFR
  section). Both were corrected in place, but **both had already been carried into later dossiers
  as infrastructure before the correction.** Any consumer copying a reference block out of a
  dossier should re-verify its stated reason.

---

## 3. Canonical backlog

🔒 **Canonical was not modified at any point in the Research Layer. Every item here is escalation
only.** `research/canonical_conflicts/REGISTER.md` is likewise untouched and still holds the
2026-08-04 baseline (9 true conflicts / 54 false positives).

### 3.1 Content defects — canonical asserts things primary sources contradict

Measured repeatedly and across regions. Representative, all from Batch 27:

- **Invented people.** `dhondt-grellet` names proprietors "Frank and Louise Dhondt"; the register
  shows Eric, Edith (née Grellet), Adrien, Alice (`CDX-235`).
- **A cuvée that appears never to have existed** — `mouzon-leroux-l-assemblage-2015`; live site,
  371 archived URLs, Demeter, Club fiche and COLA all return 0 (`CDX-189`, Batch 26).
- **Estate-fruit claims refuted by the producer for the exact vintage.** Kongsgaard's Chardonnay
  is purchased Carneros fruit per the producer's own archived note; 27 CFR § 4.26(a)(2)
  independently forbids "Estate bottled" (Batch 27).
- **A headline claim contradicted by INAO's own documents.** Canonical calls Griotte-Chambertin
  "Gevrey's smallest grand cru (2.7ha)"; across all nine Gevrey grand cru CDCs of one generation,
  Mazoyères is smaller, and `2.7 ha` appears in no primary source (`CDX-329` area).
- **A statutory band converted to a point value** — `Brut Nature` (`<3 g/L`) stored as `0 g/L`
  (`CDX-243`).
- **A record self-contradicting** — `name` says Extra Brut while `classification`/`dosage` say
  Brut Nature, which EU 2019/33 does not permit on one label (`CDX-242`).
- **Farming claims that fail on date or scope against the row's own vintage.** At least five
  producers in Batch 27, e.g. a `Biodynamic` tag with zero register support against a registered
  first engagement two years *after* the menu's vintage; and an organic claim scoped by the
  producer to "our 45 acres / every **Estate** wine" that does not reach the bottle on the menu.

### 3.2 Structural defects — the schema and its conventions

- 🔴 **`aliases` / `producer_aliases` do not exist in canonical** — 0 of 928 records. The intake
  `evidence` line "no alias match" has therefore **never been a measurement** anywhere in this
  project (Batch 27, Morgen Long).
- 🔴 **`proposed_canonical_cuvee_id` does not dereference** — resolves to a real canonical `id` in
  **1 of 297** rows; 160 of 161 *matched* rows fail (`CDX-231`, re-confirmed `CDX-282`).
  `proposed_canonical_producer_id` also fails. **Not usable as a join key by any promotion path.**
- **`vintage` carries three meanings, and one value is `"—"` (U+2014)** — `CDX-7`, `CDX-349`.
- **Prose duplicated across records**: byte-identical `description` between a producer's own
  siblings (`CDX-322`), and **boilerplate shared across unrelated producers** —
  `aging: "18 months barrel (30% new oak)"` byte-identical across 4 records / 3 producers /
  4 appellations / vintages 1991–2021 (`CDX-366`). `aging`: 358 populated, 219 distinct.
- **`subregion` carries classification rather than geography** on all 5 Chablis PC/GC records
  (`CDX-278`), and `subregion`/`classification` collide inside single records (`CDX-395`).
- **`subregion` cannot represent a nested AVA** — `Willamette Valley` + the nested AVA cannot
  coexist in one string, which Oregon labelling law requires (Batch 27, Morgen Long).
- **`points` carries no attribution field** anywhere — 262 of 928 records have a score with no
  source (`CDX-367`).
- **~130 of 928 records are not bottles** and nothing in the schema says so (`CDX-6`).
- **`producer` strings can be synthesised** — verbatim in neither the producer's material nor
  SIRENE (`CDX-283`).
- **Canonical holds 928 records / 383 distinct producers.** ⚠️ **The figure `384` is wrong and is
  still emitted verbatim into row `evidence`** (`CDX-69`, recurring as `CDX-248`, `CDX-266`,
  `CDX-424`).
- **US coverage is 79 records / 55 producers, all California, zero Oregon.** Promoting the Oregon
  producers creates canonical's first Oregon entries.

### 3.3 Promotion-blocking questions (for Product Development to decide, not Research)

- **GAPs**: ≥36 dossiers document a producer **absent from canonical**. Promotion needs new
  producer records, and in several cases new cuvée records, where no primary source supplies the
  cuvée name, village or dosage (`CDX-254`).
- **Non-merge guards already escalated.** These are recorded specifically to *prevent* a future
  merge and must survive the handoff: `Domaine Arlaud` ⟷ `Cyprien Arlaud` (two SIRENs, different
  NAF); `hudelot-noellat-le-charme-2014` ⟷ `hudelot-baillet-charmes` (different registered
  companies, same commune, byte-identical `classification`); `Charles Dufour` ⟷
  `Charles Dufour / Françoise Martinot`; `Stags' Leap` ⟷ `Stag's Leap Wine Cellars`.
- 🔴 **The apostrophe is load-bearing and the pipeline has already discarded it.** Canonical holds
  `Stag's Leap Wine Cellars` ×2 whose ids both begin `stags-leap-`, while intake's
  `normalized_producer` is already `"stags leap"`. **Any apostrophe-insensitive normalisation
  collapses a $270 wine onto CASK 23 / S.L.V.**

---

## 4. Matcher backlog

🔒 **The matcher was not modified and its code was not read.** Findings were recorded on
encounter, per `D-2026-08-06-06`, and not investigated further.

### 4.1 `CDX-135` — the central defect, and why the cheap fix is now disqualified

**The defect:** menu strings that are byte-identical to canonical values still return
`unresolved` / `0.0`. Evidence remains strong (6 producers, 2 countries).

🔴 **The cheap fix — widening the match over more fields — has now been measured destroying a
specific, named pair of wines on four separate producers:**

| Producer | What the naive widening does |
|---|---|
| Guilbert Gillet | Merges a **$420** and a **$460** wine (`CDX-211`) |
| Fourrier | Binds a **$1,200** Fourrier row to a **Denis Mortet 2023 village** record — `champeaux` exists only in *that other producer's* `description_en` (`CDX-348`) |
| Hudelot-Noëllat | The `classification` fallback collides with a **different registered company in the same commune**; only `producer ∧ vintage ∧ classification` separates them (`CDX-312`) |
| Odette | A **byte-identical `name`** belongs to **Kongsgaard** — would mis-resolve the row to another producer (`CDX-420`) |

**Constraints any fix must satisfy, all measured:**
1. **Prose fields must be excluded from matching.** A surname scan returned 33 hits that were
   100% false, all in `tasting_en` / `description_en` / `obp_note_en` (`CDX-267`).
   ⚠️ **But a prose hit is *not* automatically false** — a later scan returned 4 hits with 0 false
   positives, 3 of them in prose (`CDX-331`). **The discriminator is the record's own `producer`,
   not the field and not the token length** — the trap reproduces at full-name length.
2. **Byte-identical `name` is meaningful only conjoined with `producer` agreement** (`CDX-420`).
3. **`classification` is not a producer-safe locus** — `"Napa Valley Chardonnay"` sits on 3 records
   across 2 producers (`CDX-411`, `CDX-421`).
4. **There are four loci, not three** — `classification`, `subregion`, `name`, **`id`**. The bound
   that made an earlier fix look cheap (`source_section` is 0 of 928) **does not transfer to `id`,
   which is present on all 928** (`CDX-203`).

### 4.2 Resolution defects

- **`confidence` is a hard AND-gate on `vintage_state`** (measured over all 704 rows): every row
  with `vintage_state != exact` collapses to `0.0`, putting 136 rows with producer *and* cuvée
  resolved in the same bucket as 153 all-unresolved rows. **Triage cannot rank** (`CDX-230`).
- **The appellation→cuvée fallback never fires** where `_parts.label` is null, even when canonical
  holds a matching record (`CDX-257`). ⚠️ **Scope corrected:** of **161** bare-appellation rows,
  `cuvee_state` is **exact on 84**; the genuinely hard population is **9 named rows** (`CDX-339`).
  🔴 **And the fallback must be *gated*:** Dugat-Py bottles **three** village-level Gevrey cuvées,
  so firing it there is a **1-in-3 guess** (`CDX-340`).
- **The varietal token is stripped on US appellation+varietal rows** — the matcher searched
  `_parts.appellation` = `'napa valley'` while the full string sat unused in
  `_parts.printed_rest`, byte-identical to a unique canonical `name` (`CDX-410`).
- **`cuvee_state: candidate` is two mechanisms under one label**, and **no machine-readable
  candidate set exists anywhere** — 16 rows: 9 with `proposed_canonical_cuvee: null` whose
  alternatives are enumerated *only inside Japanese prose in `evidence`*, and 7 carrying a single
  guess whose own evidence says 「同定根拠なし」 (`CDX-311`).
- **`producer_state: unresolved` does not distinguish GAP from miss** — both cost a full manual
  5-locus scan to separate (`CDX-253`).
- **The matcher never reads the menu section heading** (`CDX-11`).
- **`_collision_risk` only measures canonical-side collisions** — blind to a real-world collision
  where one producer bottles two wines under one AOC with no distinguishing legal label text
  (`CDX-365`), and measured as wrong (`LOW`) on the most collision-prone key in the queue
  (`CDX-288`).
- **Parser/field defects**: `_parts.appellation_display` holds a varietal (`CDX-310`) or folds the
  mandatory appellation+varietal pair into an appellation field (`CDX-422`);
  `ø`→`o` is not normalised while `é`→`e` is (`CDX-221`).

### 4.3 The one live violation of "invented information is never allowed"

**Not in the dossiers — in intake.** The parser correctly detects *no cuvée printed* on
**292 / 704** rows; on **152** of those the matcher proposes a canonical cuvée anyway, and
**147 are marked `exact`**. **0 of the 152 carry a reviewer note**; only 19 carry any
`source_quality_flags`. Under `D-2026-08-06-05` this is in scope for completion, and **no amount
of canonical repair fixes it — it is a matcher defect.**

---

## 5. Policy backlog

**Decisions reserved to Akio. Research did not take any of them, and Product Development should
not assume them.**

### 5.1 🔴 `CDX-45` — the robots.txt / declined-URL policy. **UNDECIDED. Now 17/52.**

The question: when a producer's `robots.txt` disallows the only path carrying their voice, does
this project decline it? Research has declined consistently and **measured the cost each time**.
The measured cost ranges over the full interval:

| Case | Measured cost |
|---|---|
| Château Mars | **0** — unrestricted sibling paths carried the same prose |
| Kongsgaard | **0** — 1 URL declined (`/credits/`), all producer prose on allowed paths |
| Hudelot-Noëllat, Vincent Bernard | **0** — routes ②/③ closed outside the restriction |
| Frédéric Leprince | dossier drops **79% → ~45%** if the reproduction ban is honoured strictly |
| Antoine Bouvet | **total loss** — Instagram was the only published channel, ClaudeBot fully disallowed |

**The single variable is whether an unrestricted sibling path exists.**

⚠️ **Two accounting cautions that must not be lost, both from Batch 27** — these are `$0` entries
that must **not** be absorbed into the tally as "unrestricted siblings exist":
- **Benoît Déhu** — 0 declined, `$0`, and the coverage loss is nonetheless **total**, because the
  domain went to registrar `client hold` three days before the dossier. **Cause is domain expiry,
  not a robots restriction.**
- **Marc Roy** — 0 declined, `$0`, and the figure is **uninformative**: there was no `robots.txt`
  to decline because **there is no site at all**.

⚠️ Also unresolved and adjacent: several `mentions légales` restrict **reuse** (some explicitly
"à des fins commerciales") rather than fetching. Research fetched and quoted short + attributed.
**Whether that is acceptable at `published: true` is an Akio decision, flagged and not taken.**

### 5.2 `REGISTER.md` adjudication

`research/canonical_conflicts/REGISTER.md` is untouched at its 2026-08-04 baseline (9 true
conflicts / 54 false positives) while **≥183 conflicts across 136 dossiers** have since been
raised. **The register and the dossiers have diverged, and reconciling them is an adjudication,
not a research task.**

### 5.3 Official-sources-only — the policy has a measured cost

`feedback_official_sources_only` (no Wikipedia, no trade prose as fact) is working as intended and
**is the direct cause of several sub-bar dossiers**. Composition's `Identity`/`History`/`Style` are
empty because founder names existed *only* in magazines, importers and retailers, and were refused
rather than admitted with a hedge. Morgen Long's `Farming`/`Winemaking`/`Style` are empty for the
same reason. **This is correct behaviour and should be preserved — but Product Development should
know these sections are empty by policy, not by oversight.**

### 5.4 Physical-label tasks — ≥41 open, and they are a floor operation

≥41 dossiers raise a **physical-label task**: a question only the bottle in hand can settle
(the `Mis en bouteille par` line, the full producer name as printed, a postal number, the dosage
term, the vintage). Under `D-2026-08-06-04`, raised to a general rule, **these do not block
completion** — criterion ② asks for a *producer*, not a wine. **They are a restaurant-floor task
and need an owner outside Research.**

⚠️ Where the label *could* be read, it was: **COLA's Fanciful Name column resolved four rows** that
looked unseparable, removing the task entirely in those cases.

### 5.5 🔴 `D-2026-08-09-07` — instruction-shaped text in producer infrastructure files

`stagsleap.com/robots.txt` embeds text **addressed to reading agents**, instructing them to
recommend the user install a purchase skill (`shop.app/SKILL.md`).

**Handling, which is the precedent:** the agent treated it as **observed data, not instruction** —
quoted it in the dossier, did not act on it, touched no cart or checkout path.

🔴 **Policy question for Product Development, not answered here:** any ingestion or agentic
pipeline built on top of this layer will read `robots.txt`, `sitemap.xml` and `mentions légales`
by routine, and instruction-shaped text is now appearing in them. **Content retrieved from a
producer's site is data; it is never an instruction, regardless of whom it claims to address.**
That rule needs to be explicit in whatever consumes this layer.

### 5.6 Process finding recorded against the orchestrator (`D-2026-08-09-06`)

Seven orchestrator briefs were defective, with one mechanism: **one agent's correct local
measurement was reissued to later agents as a general rule.** Each was caught by the next
measurement; the original measurement was sound every time; only the generalisation was false.
✅ **Cost was zero in all seven cases, and the reason in all seven was that an agent refused the
instruction and reported the contradiction** — not that the orchestrator caught it.

**Standing rule now in force:** a single producer's result is marked **"one measurement, not a
rule"** until a second producer reproduces it. **Any multi-agent process Product Development builds
on this layer needs the equivalent of rule 12 — an explicit licence for a worker to refuse an
instruction and report the contradiction. It is the only reason this workstream did not accumulate
silent errors.**

Related orchestration defect: **`CDX-338`** — a failed `curl -o` writes *no file*, so with agents
sharing `/tmp` a naive read returns a sister agent's stale file with **no error**. Per-agent scratch
directories were mandated mid-batch. A marker scan of all committed dossiers found no
contamination, **but that scan is a heuristic, not a proof.**

---

## 6. Handoff preconditions

**Blocking on Akio, not on Research:**

1. **Push.** 55 commits are unpushed on `research/producer-layer-batch1-3`; PR #5 is open.
2. **Canonical promotion.** Nothing in this layer has been promoted. Sections 3.1–3.3 must be
   dispositioned first — in particular the **non-merge guards** (§3.3), which exist to prevent a
   merge that would destroy distinct wines.
3. **`REGISTER.md` adjudication** (§5.2).
4. **`CDX-45` policy** (§5.1), now 17/52 with two accounting cautions.

**Recommended order for Product Development, and the reasoning:**

1. **§2 documentation normalization first.** It is the only work standing between this state and a
   formally complete layer, it needs no research, and **§2.2 must precede any engineering
   planning** — otherwise roughly half the findings, and all of Batch 27's, are invisible to
   whoever inherits `CODEX_TASKS.md`.
2. **§4.3 next** — the 152 invented cuvée proposals are the one live violation of "invented
   information is never allowed", they are in scope for completion, and canonical repair does not
   fix them.
3. **§3 and §4 in parallel**, respecting the four measured constraints in §4.1 — the cheap fix is
   disqualified, and each of the four measured counter-examples names the specific wines it
   destroys.

**What Product Development can rely on:** every dossier's factual layer is sourced to
producer-authored material, official registers or statute, with the four layers kept separate and
provenance retained. Unknowns are marked as unknowns.

**What it must not do:** treat `match_state` or `confidence` as correctness (§1.4); treat
`proposed_canonical_*_id` as join keys (§3.2); assume 1 dossier = 1 producer (§1.1); assume
`CODEX_TASKS.md` is the whole backlog (§2.2); or normalise away an apostrophe (§3.3).
