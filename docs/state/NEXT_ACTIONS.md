# Next Actions

> **Official state document.** Written 2026-08-05 from verified repository state.
> Ordered by what unblocks the most work, not by effort.
> Companion to [`CURRENT_STATE.md`](CURRENT_STATE.md) and [`DECISIONS.md`](DECISIONS.md).

## Legend

**🔴 Blocked on Akio** — execution cannot proceed without a decision.
**🟡 Ready** — authorized, can start immediately.
**⚪ Deferred** — deliberately not started; do not pick up without instruction.

---

## 0. ✅ Batch 26 — 10 of 10 written, **9 of 10 cleared**. The largest batch of the workstream; `CDX-135` stops being cheap, and a brief written here was defective for the second batch running.

**The tenth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), run under
**`D-2026-08-09-01`: Research completion overrides every other objective**, not to be paused for
CODEX findings, canonical or matcher questions, Restaurant Beta, architecture or policy work.
**Parameters changed: 4 concurrent agents (was 2), Opus / Medium, continuous execution queue rather
than waves.** Selection order unchanged; **bottle count permanently ignored** (`D-2026-08-08-04`);
**never reject a producer on probe results** (`D-2026-08-08-14`/`-18`). **No cache existed for any
of the ten.**

Coverage **665 → 678 / 704 (94.5% → 96.3%)** across **156 dossiers**. Remaining: **26 producers /
26 bottles**. 🔴 **Binding producer criterion: 156 / 182 = 85.7%** (was 80.2%). **Divergence now
10.6 pt, down from 14.3.** ✅ Dossier count verified against the pre-batch tree: 146 → 156.

✅ **Cleared: 9.** Gatinois 88% · Mouzon-Leroux 88% · Jean Velut 88% · Aruga 84% · Château Mars 82% ·
Cédric Bouchard 80% · Guilbert Gillet 77% · Antoine Bouvet 76% · Marie-Noëlle Ledru 71%.
🔴 **Sub-bar: 1.** Composition 41% — **absence proved positively at every US register with a live
control on each; nothing padded.**
⚠️ **Batch 25 predicted ~4 of 6 and warned the remaining pool was weighted toward producers who
publish nothing. The pool assessment was right again — four of the ten had an empty `✅` layer, and
all four cleared — and the prediction was wrong for the fourth batch running.**

⚠️ **Interrupted once by a monthly spend limit, which killed four agents at once.** The four
dossiers already on disk survived and were committed; the four killed agents had written nothing.
**The Batch 20 lesson held exactly: a stop loses the agents' final report, not the writing.**

### 🔴 The findings that should shape Phase 27

🔴🔴 **① `CDX-135` is no longer the cheapest fix in `CODEX_TASKS.md`, and Phase 27 must stop
describing it that way** (`D-2026-08-09-03`). It is still the best-evidenced — **six producers,
two countries**, and `ledru-grand-cru-2015.classification` is **byte-identical** to the printed menu
string while the matcher returns `unresolved` / `0.0`. **But `CDX-203` finds a fourth locus, the
record's `id`, and `CDX-149`'s cheap bound does not transfer** — `source_section` is on 0 of 928
records, `id` is on **all 928**. **And `CDX-211` shows one producer carrying the defect and its exact
mirror at once**: a false *miss* on one row, a false *join* on its sibling, where canonical's only
`Planchots` occurrence sits inside `winemaking_en` describing a different wine. 🔴 **The naive
full-text widening would merge a $420 and a $460 wine. Prose fields must be excluded.** 🔒 Deferral
stands.

🔴🔴 **② Check a brief's own stated tests against the source text before running them — this is now
twice-measured, and both instances were the orchestrator's own** (`D-2026-08-09-02`). `CDX-186`:
the Phase 26 brief asserted the Champagne CDC never enumerates communes; it does, in `II b)`. One
agent refused the test and reported the contradiction, which is the correct outcome. ⚠️ **`CDX-196`:
the correction was itself over-stated — `II b)` enumerates *and* section `IV` delegates to the loi du
6 mai 1919, so the claim is decidable only per-section.** **`CDX-165` must be retracted as
half-right, not as false.**

🔴🔴 **③ Run the COLA positive control every single session, and never generalise a lifting**
(`D-2026-08-09-04`). The recipe is complete and correct — `?action=search`,
`productOrFancifulName` + `productNameSearchType` in `{B,F,E}`, ≤15-year window — **and it is not
sufficient**: `CDX-214` hit a support-ID challenge and `CDX-215` an **F5 Shape image CAPTCHA** under
it, controls equally blocked, neither reporting absence. **Five silent-failure shapes, no negative
marker discriminating among them.**

⚠️ **④ Prove every facet you filter on is real, on every host** (`CDX-199`, `CDX-197`). Agence Bio
returns its **entire 137,025-record corpus** on an unrecognised facet; `recherche-entreprises`
returns a clean `total_results: 0` on a wrong `code_commune`; COLA returns the unfiltered `140344`
on a wrong field name. **A count is not proof a filter ran; a zero is not absence until the facet is
proven to exist.** This is the most portable result of the batch.

🔴 **⑤ Re-verify reusable reference sections this workstream wrote.** Two were right in their remedy
and wrong in their stated reason, and both had already been carried forward into later dossiers:
`CDX-169` (the Japanese Control Set's encoding claim — both NTA pages are Shift_JIS) and `CDX-216`
(`antica-terra.md`'s federal route to Oregon's 90/95 thresholds — the route is state law via OLCC).

⚠️ **⑥ `CDX-45` fired twice in ten and priced out oppositely** — Château Mars **zero** (an
unrestricted sibling path existed), Antoine Bouvet **total** (Instagram was the only channel).
**Three priced data points now exist and they differ on exactly one variable. Rate 13 of 48.**

### Phase 27 recommendation

🔴 **`CDX-45` and its derived Archive/ToS question remain the highest-value open ruling — now ten
batches outstanding, and the three priced instances suggest the ruling could be narrowed rather than
answered in full: the cost is zero whenever an unrestricted sibling path exists.**
Next: ① **stop calling `CDX-135` cheap**; if it is ever implemented, exclude prose fields and treat
`id` as a locus ② **run the COLA control every session** ③ **prove facets before trusting counts or
zeros** ④ re-verify the two corrected reference sections before reusing them ⑤ **the 17 unexamined
`special club` records now also need a membership *window*, not a roster check** (`CDX-187`).

**Remaining: 26 producers / 26 bottles.** ⚠️ **Expect ~7 of 10 at this batch's rate.** The remaining
pool is weighted toward producers with no first-party layer, which four of this batch's ten had —
**and all four cleared, carried by register and statute.** ⚠️ **The one sub-bar dossier was the one
producer that no register could tie to a legal entity at all; that is the profile to watch, not
producer size or fame.**

---

## 0a. ✅ Batch 25 — 6 of 6 written, 🔴 **6 of 6 cleared**. The first clean sweep of the Closing Mode; the cheapest fix in `CODEX_TASKS.md` stops being single-sourced, and a brief written here was itself a defect.

**The ninth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), run under
**`D-2026-08-08-17`: Akio authorised Phase 25 with Research as the only execution priority, and
deferred `CDX-45`, `CDX-135`/`CDX-136` and the Restaurant Beta trigger by name.** Selection order
unchanged — ① producer-authored evidence ② former first-party archive availability ③ institutional
publisher availability ④ profile mixing ⑤ producer completion — with **bottle count permanently
ignored** (`D-2026-08-08-04`) and the **archive probe used for ordering only** (`D-2026-08-08-14`).
**2 concurrent agents, Opus / Medium, three waves. No cache existed for any of the six.**

Coverage **653 → 665 / 704 (92.8% → 94.5%)** across **146 dossiers**. Remaining: **36 producers /
39 bottles**. 🔴 **Binding producer criterion: 146 / 182 = 80.2%** (was 76.9%). **Divergence between
the two numbers is now 14.3 pt, down from 15.9.**

✅ **Cleared: 6 — the first time in Closing Mode.** Domaine Mie Ikeno 88% / High ·
Domaine Petitot 87% / High · H. Goutorbe 85% / High · Frédéric Leprince 79% / Medium-High ·
Alex Moreau 72% / Medium-High · Crété Chamberlin 71% / Medium-Low.
🔴 **Sub-bar: none.** ⚠️ **Batch 24 predicted ~4 of 6 and warned that the remaining pool is weighted
toward producers who publish nothing. The pool assessment was right — two of the six had effectively
no producer voice — and the prediction was still wrong, for the third batch running.**

🔴 **Both numbers now exceed 80%.** The Restaurant Beta trigger asks for "Research over 80%"; bottle
coverage passed it long ago and **the binding producer criterion has now passed it too**, so the
question of *which* number was meant — open eight batches — **no longer has to be answered to know
the trigger condition is met.** ⚠️ **Recorded only. Akio deferred the trigger by name in
`D-2026-08-08-17`, and Beta planning has not been started.**

### 🔴 The findings that should shape Phase 26

🔴🔴 **① `CDX-135` / `CDX-136` are not an A. Margaine peculiarity, and the cheapest fix in
`CODEX_TASKS.md` is now the best-evidenced one** (`CDX-147`, `CDX-148`, `CDX-149`). **H. Goutorbe
reproduces the pair exactly** — two rows in `source_section` `SPÉCIAL CLUB`, printing
`Grand Cru Brut` with `label: null`, against canonical's
`classification: "Grand Cru Brut Special Club"`, which contains the printed string as its verbatim
first three words. 🔴 **The 2012 row exists in canonical and was missed; the 2015 row is genuinely
absent — identical `match_state`, opposite correct handling, exactly A. Margaine's shape, found by a
different agent eight days later.** **Two of two producers whose rows land in a section-shaped menu
exhibit the defect, so the 17 unexamined `special club` records are no longer hypothetical.**
🔴 **And the mechanism is wider than one field**: Domaine Mie Ikeno's two rows both have matching
canonical records — one matches on **`classification`** and the other on **`subregion`**, each
carrying the printed menu string *verbatim*, while the matcher compared the appellation token
`yamanashi` and rejected both. ✅ **`CDX-149` bounds the fix cheaply: `source_section` exists on
0 of 928 canonical records**, so the join can only run menu-side → canonical
`classification` / `subregion` / `name` — and that same measurement is what proved a third
producer's rows *genuinely* absent without touching canonical.

🔴🔴 **② The brief was the defect** (`CDX-152`). `D-2026-08-08-15` established that every control
must be proven alive; **this batch adds that the instruction itself can be the thing that is wrong,
and that it fails in the same direction.** The Phase 25 brief for a Champagne producer specified
testing the menu's `Grand Cru` against **the commune of the registered siège**. 🔴 **The cahier des
charges keys the mention to the *harvest*** — `pour les vins issus de raisins récoltés sur le
territoire des communes suivantes` — **and a Moussy house bottling grand-cru-sourced Chardonnay as
`Grand Cru` is entirely legal.** ✅ **The agent identified the flaw and refused the test before
running it.** 🔴 **Executed as written it would have produced "the menu is wrong" — `CDX-132`'s
inversion, reached by *reasoning* rather than extraction, and therefore invisible to every
extraction control this workstream has built.** ⚠️ **A separate, real diacritic instance of the same
family also landed** (`CDX-153`): the law spells the commune `Ay`, the producer, the Club and
canonical all write `Aÿ`, and `Aÿ` returns **0 raw hits in both versions of the document**.

🔴🔴 **③ Two `exact` / `confidence 1.0` rows, neither a mismatch, both wrong underneath — and one of
them makes the *menu* the defective side for the first time** (`CDX-150`, `CDX-151`).
`leprince-garenne-2022` is a **2022 white Puligny-Montrachet Premier Cru** record whose description
is about **Volnay, Pinot Noir and 2020**, byte-identical to the Volnay record's prose: wrong on all
four axes, in floor-facing text, under a perfect score. **Three of six producers carried
prose belonging to a different wine** (Petitot's 2022 record holds the 2020's; Mie Ikeno's Merlot
holds the Chardonnay's) — **`CDX-146` is not an outlier class.**
🔴 **And `CDX-151` inverts the usual direction: the menu prints `Volnay Premier Cru` on a $340 row
for a wine the homologated CDC places at village level.** Neither lieu-dit the producer names is
among the appellation's 28 premier cru climats; canonical's `Volnay Village` is right; the matcher
returned `exact` / `1.0` because it compares the cuvée name and never reads `classification`.
**Fourth consecutive batch in which `confidence 1.0` carried no information about correctness.**

🔴 **④ The probe's ordering-only status is confirmed by a second independent batch**
(`D-2026-08-08-18`). **Crété Chamberlin's domain was registered 2020-12-03, after both menu
vintages — the probe does not bracket them at all — and the dossier cleared at 71%.**
**Alex Moreau's producer voice measured 0 recoverable URLs with all three permitted derivation
routes closed, and cleared at 72%** on the register, the cahier des charges and the "do not say"
list, with `Winemaking` 15% and `Style` **0%**, unpadded. 🔴 **None of the remaining 36 may be
written off on probe volume.** ⚠️ **Two derived cautions:** a probe run against `/` alone is unsafe
— one producer's root returned HTTP 500 for three years while `/fr` and `/en` served 40 KB, **and
the institutional link pointed at the broken root**, while another producer inverts it with a live
root and 404 language paths (`CDX-155`); and **name-permutation domain derivation is now 0 of 33
and has twice returned real, unrelated businesses** — a graphic designer and an architecture
practice — **that a careless probe would have written up as the producer** (`CDX-125`).

⚠️ **⑤ A third type of thin voice, and it is the one the predictor does not cover.** Brochet never
spoke; Léclapart's voice was declined; **Crété Chamberlin's site is live, has an age gate and a
contact form, and has read `- SITE EN COURS DE CRÉATION -` unchanged from 2022-01-11 to today.**
🔴 **The voice has a venue and has said nothing.** `Winemaking` and `Style` at 5% each, Brochet's
shape, cleared at 71% on 🏛 Location 95% and Staff Notes 90%.

🔴 **⑥ `CDX-45` fired once in six, and this time the ToS half was measured rather than argued.**
Frédéric Leprince: **1 declined URL** (Instagram), and the cost is demonstrable rather than inferred
— **the producer's site froze in April 2021 and `/actualites/` is empty, so Instagram is the only
live producer voice**, and both of the dossier's unresolved questions most plausibly live only
there. **Rate now 11 of 38.** 🔴🔴 **A separable second question is now quantified: that site's
mentions légales forbids reproduction *"totale ou partielle… par quelque procédé que ce soit"* while
its `robots.txt` permits every path fetched. The agent measured the counterfactual — honouring it
strictly drops the dossier from 79% to ~45%.** ⚠️ **Recorded, not adopted. Akio's ruling.**

⚠️ **⑦ The register keeps closing identities the trade has not, and it keeps needing more than one
field to do it.** `CDX-129` fired **three times cleanly**: H. Goutorbe's eponymous entity closed
**2009-02-01**, three years before its 2012 harvest; the entity bearing the `Bernard Moreau et Fils`
enseigne closed **2023-05-02**, before the 2023 harvest; Leprince's EI closed **2023-01-01**.
🔴 **But `CDX-159` narrows `CDX-141` again — both documented closure fields can be `None` on a
closed entity**, an "active" entity can have **zero open establishments**, and two official
endpoints disagreed on the legal form of the same SIREN. ✅ **The Alex Moreau identity question was
settled entirely on register fields — two SIRENs, two NAF codes, one gérant, the same two addresses
in the same order — without asserting kinship, renaming or a split**, which is the Burguet
precedent holding.

🔴 **⑧ First Japanese producer, and the control set is a reusable deliverable.** Domaine Mie Ikeno's
dossier carries a `## Japanese Control Set` section mapping the French layers onto NTA licence
lists, the GI「山梨」notification, the fruit-wine labelling standard, 法人番号, organic JAS and the
prefectural union — **for Aruga and Château Mars, both still in the queue.** 🔴 **Its single largest
finding is floor-facing: canonical's 「海外への輸出は行われない」 is false, and would print
"never exported" on a New York wine list** — the producer publishes a restaurant list naming nine
New York restaurants as of 2024-12-01.

### Phase 26 recommendation

🔴 **`CDX-45` and its derived Archive/ToS question remain the highest-value open ruling — now nine
batches outstanding, and for the first time the ToS half carries a measured price on a single
dossier (79% → ~45%).** Next: ① **`CDX-135`/`CDX-136` are now evidenced on three producers across
two countries and bounded by `CDX-149`** — the deferral is Akio's and stands, but each further batch
adds to the blast radius ② keep the probe to **ordering only**, and never run it against `/` alone
③ **check a brief's own stated tests against the source text before running them** (`CDX-152`)
④ for any `exact` / `1.0` row, **read the record's prose against its own appellation, colour, grape
and vintage** before trusting it.
**Candidates, all 1–2 bottles and bottle count irrelevant:** Guilbert Gillet · Antoine Bouvet ·
Composition · Marie-Noëlle Ledru · Gatinois · Mouzon-Leroux · Jean Velut · Cédric Bouchard ·
Aruga · Château Mars.
⚠️ **Expect ~4 of 6.** This is the third consecutive batch to make that prediction and the third to
be wrong — but the reason to keep making it has strengthened, not weakened: **two of Batch 25's six
had effectively no producer voice and cleared only because 🏛 registry and law carried them, and the
remaining 36 are weighted toward exactly that profile.** ⚠️ **Aruga and Château Mars should be run
while the Japanese control set is fresh.**

---

## 0b. ✅ Batch 24 — 6 of 6 written, **5 of 6 cleared**. The two producers the probe had refused both cleared, and every control this workstream relies on failed at least once.

**The eighth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), run on
Akio's Phase 24 selection order — ① official producer-authored evidence ② former first-party archive
availability ③ institutional publisher availability ④ profile mixing ⑤ producer completion — with
**bottle count permanently ignored** (`D-2026-08-08-04`). **2 concurrent agents, Opus / Medium,
three waves. No cache existed for any of the six.**

Coverage **641 → 653 / 704 (91.1% → 92.8%)** across **140 dossiers**. Remaining: **42 producers /
51 bottles**. 🔴 **Binding producer criterion: 140 / 182 = 76.9%** (was 73.6%). **Divergence between
the two numbers is now 15.9 pt, down from 17.5.**

✅ **Cleared: 5.** Suenen 86% / High · A. Margaine 84% / High · David Léclapart 78% / Medium-High ·
Jean-Luc & Éric Burguet 76% / Medium · Emmanuel Brochet 72% / Medium-Low.
🔴 **Sub-bar: 1.** Marcel Juge 66% / Medium — **and, unlike Antica Terra, nothing was declined:
the producer's first-party layer has never existed at all.**

🔒 **Before Burguet was researched, `CDX-130` was documented only, on Akio's explicit instruction —
no implementation, no canonical write, no matcher change** (commit `341d825`; see the Batch 24
pre-research section of [`CODEX_TASKS.md`](CODEX_TASKS.md)). **The dossier was written on
independently gathered evidence and does not assert that `Alain Burguet` and
`Jean-Luc & Éric Burguet` are the same bottler.**

### 🔴 The findings that should shape Phase 25

🔴🔴 **① The archive probe ranks work; it does not refuse work** (`D-2026-08-08-14`, narrowing
`D-2026-08-08-13`). Batch 23 deselected exactly two producers, both at **3 recoverable first-party
URLs**, and predicted they could not be reached. **Both cleared: Brochet 72%, Burguet 76%.** Brochet
did it on 🏛 CDC + registry with `Winemaking` and `Style` at **5% each**; Burguet on the registry
seam plus 🏢 BIVB. 🔴 **The probe measures the recoverability of the producer's *voice*; it does not
measure the *ceiling*, because the registry, INAO and institutional layers are largely uncorrelated
with it.** ⚠️ **And one of the two losing measurements was simply wrong** — Burguet's site exists at
`domainealainburguet.**fr**` (38 URLs, six live cuvée pages); Batch 23 measured the `.com`, a 2025
Gandi parking page (`CDX-134`). ✅ **The route that found it generalises: the 🏢 BIVB fiche's
archived body prints `contact@domainealainburguet.fr` — read directories for *email domains*, not
only for outbound links.** 🔴 **Consequence for the remaining 42: none may be written off on probe
volume. A low probe answers *how expensive*, not *whether*.**

🔴🔴 **② Every control this workstream relies on failed at least once, and three failed in the
direction that yields a confident wrong answer** (`D-2026-08-08-15`). **PDF extraction injects
whitespace into hyphens** — searching a cahier des charges for `Villers-aux-Nœuds` returns **0**
because the text reads `Villers -aux-Nœuds`, and stopping there produces 🔴 **"the menu's
`Premier Cru` is wrong", the exact inverse of the truth. Two agents hit it on the same document, and
a self-rolled extractor separately returned 0 hits for the word `Champagne` itself on a CID-font
PDF** (`CDX-132`). **COLA md5 comparison is not a discriminator** — the interstitial embeds a
per-request support ID, so identical challenges necessarily differ; the test is the body string
`Your support ID is:` (`CDX-133`, which corrects a finding made earlier in the same batch).
**Agence Bio returns 0 on the siège SIRET and 1 on the établissement SIRET** (`CDX-137`), **and a
control taken with `departement=` cannot support an absence found with `siret=`**. **`LEFLAIVE` is
dead as an HVE control.** **An institutional 404 came back at 229,988 B against a valid page's
228,633 B** — neither status nor size discriminates (`CDX-139`). ✅ **`CDX-111` said do not report
absence when the control fails; this batch adds: first prove the control is alive, using the query's
own parameters.**

🔴🔴 **③ `label = null` has a third meaning, and it is the cheapest fix in `CODEX_TASKS.md`**
(`CDX-135` / `CDX-136`). A. Margaine's two rows print `Premier Cru Brut` with `label: null` in the
section `SPÉCIAL CLUB` — 🔴 **the cuvée name is not missing, it was promoted into `source_section`**,
and canonical's `classification` for the matching record reads **`"Premier Cru Brut Special Club"`**,
containing the menu string as a subset. **The matcher reads neither field.** 🔴 **Worse, the two
rows in that one section are `unresolved` for *opposite* reasons: `margaine-special-club-2014`
exists in canonical and was missed (`CDX-130`'s shape, recurring), while 2018 is genuinely absent.
Any bulk pass keyed on `match_state` would create a duplicate and a wrongly-new record from the same
two rows.** **Blast radius: 17 unexamined `special club` records.** ✅ 🏢 **Club Trésors de
Champagne names A. Margaine directly** — *"22 Clubmen ont tiré le millésime « Spécial Club » 2014"* —
so the 2014 row's existence is settled from an institutional primary source.

🔴 **④ `CDX-45` fired once in six, and in its most total form yet.** **David Léclapart has no
website** (12 candidate domains, 0 URLs; the contact is an ISP address), and 🏢 Biodyvin lists
**Instagram and Facebook as the official contact** — declined, taking with them `L'Artiste`'s cépage,
both cuvées' printed dosage wording and the 2012/2015 harvest accounts. 🔴 **This is the Ulysse
Collin shape by a new route: not a restrictive ToS on a rich site, but a producer whose entire voice
lives on platforms the rules decline.** Marcel Juge lost 2–3 URLs to a `ClaudeBot / Disallow: /`,
and **their absence is the direct cause of an unresolved `label=null` reading.** 🔴 **Rate now
10 of 32; Akio's ruling remains the single highest-value one open.**

⚠️ **⑤ Certification needs a fourth axis: the institution itself changes** (`CDX-138`). Léclapart is
📄 Demeter-listed 2016-04-14 → 2020-12-04, then **joins Biodyvin in 2021** — a producer-level
boolean is wrong in every year. 🔴 **And the institutions rewrite their own history**: an ACB fiche's
`First certified organic harvest` moved `2001` → `2000`, and 🏢 BIVB's Burguet entry went `en bio`
→ `lutte raisonnée` → neither. ✅ **The inversion is the useful part — the archived institutional
fiche *diff* is itself primary evidence for `Farming`.** ⚠️ **Two attached traps: Biodyvin's
archived member lists carry no names after 2018 (positive controls return 0), and Demeter France has
no `CDX-114`-style product list, so Batch 23's colour-settling route does not generalise.**

🔴 **⑥ Two canonical-write hazards that no matching fix would catch.** **A menu "vintage" may be a
base year** — Suenen's own fiche reads `Vin de base 2015 associé à des vins de réserve de 2013 et
2014`, so `C+C 2015` is legally **non-vintage**, and writing `2015` would fix a false fact
(`CDX-144`; A. Margaine carries three meanings of `2018` at once). **And canonical prose can cite
another producer's cuvée** — `juge-cornas-2015` gives its vineyard as 「シュマン・ドゥ・シャン」in
Japanese and `"Chaillot"` in English, and `Chaillot` is **Thierry Allemand's** cuvée inside the same
file (`CDX-146`).

⚠️ **⑦ Marcel Juge is the batch's only sub-bar dossier, and the register closed the identity that
the wine trade has not.** 🏛 `MARCEL JUGE` (EI, SIREN `324296920`, Cornas) ran **1982-04-08 →
2017-12-31**, so **both menu vintages fall inside the entity's life** — the "wine made after the
domaine dissolved" reading is false on the register. ⚠️ **But registered existence is not
cultivation**; no successor or négoce entity exists; and **who bottled the 2014/2015 is unretrieved,
not unregistered** (COLA challenged). 🔴 **`Farming` 55% and `Important Cuvées` 60% are the ceiling,
both from the same cause, and nothing was padded to hide it.**

### Phase 25 recommendation

🔴 **The one Akio ruling that has now been outstanding for eight batches — `CDX-45` and its derived
Archive question — is still the highest-value open item, and Batch 24 made it sharper rather than
easier**: the declined layer was a producer's *only* voice for the first time on a producer who has
no website at all. Next: ① **stop using probe volume as a refusal** (`D-2026-08-08-14`) ② put
`D-2026-08-08-15`'s control discipline in every brief ③ read directories for **email domains** and
settle the **TLD** before any probe verdict ④ for any section-shaped menu (`SPÉCIAL CLUB` and
anything like it), check canonical's `classification` before calling a row unresolved.
**Candidates, all 1–2 bottles and bottle count irrelevant:** H. Goutorbe · Guilbert Gillet ·
Frédéric Leprince · Alex Moreau · Domaine Petitot · Crété Chamberlin · Antoine Bouvet ·
Domaine Mie Ikeno.
⚠️ **Expect ~4 of 6.** Batch 23 warned against carrying 5-of-6 forward and Batch 24 delivered 5 of 6
anyway — but **both batches' clears came with a widening gap between the top and bottom dossier
(86% vs 66% here), and the remaining pool is weighted toward producers who publish nothing.**

---

## 0c. ✅ Batch 23 — 6 of 6 written, **5 of 6 cleared**. The best rate of the Closing Mode; the archive probe becomes a selection instrument and the predictor gains a third term.

**The seventh batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), run on
Akio's Phase 23 selection order — ① official producer-authored evidence ② former first-party archive
availability ③ institutional publisher availability ④ profile mixing ⑤ producer completion — with
**bottle count permanently ignored** (`D-2026-08-08-04`). **2 concurrent agents, Opus / Medium,
three waves. No cache existed for any of the six.**

Coverage **629 → 641 / 704 (89.3% → 91.1%)** across **134 dossiers**. Remaining: **48 producers /
63 bottles**. 🔴 **Binding producer criterion: 134 / 182 = 73.6%** (was 70.3%).

✅ **Cleared: 5.** Beaurenard 88% / High · Champy 86% / High · Pascal Jolivet 86% / Medium-High ·
Cécile Tremblay 84% / Medium · Georges Laval 79% / Medium.
🔴 **Sub-bar: 1.** Antica Terra 66% / Medium — **and the cap is not a research failure**; see ② below.

🔴 **Unwritten and carried forward: Emmanuel Brochet and Jean-Luc & Éric Burguet**, both by probe
(`D-2026-08-08-13`), not by any failure or budget stop.

⚠️ **Batch 22 predicted ~4 of 6 for this batch and explicitly warned against carrying La
Conseillante's 88% forward as a baseline. The batch delivered 5 of 6 and equalled the 88%** — the
prediction was pessimistic because it was still using the *old* predictor.

### 🔴 The findings that should shape Phase 24

🔴🔴 **① The Internet Archive probe is now a *selection* instrument, not a research step**
(`D-2026-08-08-13`), and it decided both of Akio's paired slots by margins that were not close.
**Georges Laval beat Emmanuel Brochet 742 recoverable first-party URLs to 3.** **Cécile Tremblay
beat Jean-Luc & Éric Burguet 32 to 3** — and the decisive fact is not the count but that Tremblay's
**2020-08-04 capture already carries both menu cuvées**, bracketing the 2018 and 2020 harvests,
while Burguet's domain was **registered 19–20 years after** its 2005/2006 bottles and its host is a
**Gandi parking page**: the site never existed. 🔴 **Apply the probe to the vintages on the menu,
not to the producer in the abstract** — 🏢 BIVB carries a fiche for *both*, so institutional coverage
would have called it a tie. ✅ **Phase 24 action: keep the probe as step 0 of *selection*, and record
its numbers in the dossier header whichever way it comes out.**
⚠️ **Two traps, both now procedure.** `CDX-103`: a name-shaped probe returned
`champagne-brochet.com` (**312 URLs, 20 cuvée technical PDFs**) as the strongest Brochet candidate —
🔴 **it is Brochet-Hervieux of Écueil, a different real producer.** `CDX-125`: **domain guessing went
0 for 11**; the working URL came from the 🏢 BIVB fiche's outbound link, first try. **Confirm
attribution by cuvée names and address; derive candidate domains from directories and RDAP, never
from name permutation.** `CDX-126`: **a parked domain returns HTTP 200 and gets archived** — probe
bodies, not counts.

🔴🔴 **② The predictor needs a third term, and it is the one Akio has not ruled on**
(`D-2026-08-08-12`). Antica Terra satisfies `D-2026-08-08-09` emphatically — **1,364 archived URLs,
2001-03-06 → 2026-07-23, 1,116 × HTTP 200, 118 captures in 2022 and 68 in 2023, both menu vintages
straddled** — and landed **sub-bar at 66%** because its **ToS forbids automated retrieval while
`robots.txt` permits it**, costing **253 declined URLs**. 🔴 **The predictor is *did a voice speak* ×
*is it recoverable* × **is recovery permitted***. ✅ **The refinement worth quoting when the ruling
is made: a ToS takes the producer's *subjectivity* — cellar practice, self-described style,
narrative — but not the producer's *facts*, because the facts are usually already registered by
someone else.** The agent scored `Farming` at 10% as ToS-lost and then **recovered it to 85% from
certification registries alone**; the shortfall is `Winemaking` 5%, `Style` 0%, `History` 15%.
🔴 **Estimated ceiling for a ToS-blocked producer: ~65–70% — permanently at the bar.** ⚠️ **So "the
ToS does not forbid automated retrieval" is a *de facto* selection criterion. It is recorded, not
adopted** — adopting it silently shrinks the remaining pool, which is Akio's call.

⚠️ **③ The derived Archive-vs-ToS question converged — and the convergence was measured to be wrong
in both directions.** Batch 22 saw four agents take four positions; Batch 23 saw three take the same
**middle** position (use the **CDX index only**; fetch **no archived page bodies**), two of them at
**zero** measured cost. 🔴 **But Pascal Jolivet measured a real loss** — index-only would not have
resolved a live self-contradiction (`12 mois` vs `9 mois` élevage), since metadata shows *that* a
2013 PDF existed, not *what it said* (`CDX-120`) — **while Cécile Tremblay measured the opposite**:
the archived pages were textually **identical** to today's, so the archive's whole contribution was
**the date**, which is the straddle proof, and index-only would have kept it (`CDX-127`).
🔴 **Cheap for confirming existence, expensive for recovering content — and which a dossier needs
is not knowable before the probe. This ruling is now the single highest-value one open.**

🔴🔴 **④ Four faces of one defect, and together they are the batch's highest-value data finding: the
matcher loses a real canonical record because the string it was given differs from the string the
record was filed under.** `CDX-101` — **one grapheme** (`Hauts` vs `Hautes`) → `unresolved` / `0.0`
against a record agreeing on producer, vintage, rank, dosage **and** colour, **with no near-miss
emitted at all**. `CDX-130` — 🔴 **canonical holds `burguet-clos-de-beze-2005` and `-2006` under
`Alain Burguet`, matching appellation and vintage exactly, while both OBP rows report "no match, no
alias, no approximation"**; the miss is purely a family generation. `CDX-124` — 🔴🔴 **a dangling
reference with a high score: `producer:pascal-jolivet` is written into `mapping.json`, `shells.json`
and tenant `t-btg` with `producer_state: exact` and `confidence: 0.9`, and canonical has zero
matching records.** `CDX-97` — 🔴 **TTB COLA brand search is not substring matching**
(`CHAMPY` → 102, `MAISON CHAMPY` → 279, **disjoint**), so the printed string alone loses the side
both OBP wines live on. ⚠️ **`CDX-87` named the coin-flip; these four measure the misses.**

🔴 **⑤ A third consecutive batch has found a hole in this project's own verification method, and it
corrects the previous correction.** `CDX-98`: **public-CSV row counts are not a stable positive
control** — the *same* HVE file yields **25,446 / 25,331 / 25,330** rows via `splitlines()` /
`split('\r\n')` / `csv.reader`, because **116 bare `LF`s sit inside quoted fields**; measured
identically by two agents. 🔴 **`D-2026-08-08-10` must be read as "decode in Python **with a CSV
parser**", and any quoted row count must name the parser.** 🔴 **`CDX-106` is the same shape one
layer down**: `ttbonline.gov`, `egov.sos.state.or.us` and the USDA INTEGRITY API return **HTTP 200
carrying challenge or SPA shells, including for paths that do not exist**. 🔴 **`CDX-111` states the
discipline: when the positive control itself fails, no absence may be reported at all.**
✅ **Phase 24 briefs must carry all three.**

🔴 **⑥ `CDX-129` fired twice and it invalidates registry lookups keyed to today's entity: the
vintage was made by a company that no longer exists.** Georges Laval's **2017** was made under
`VINCENT LAVAL` (EI, closed 2020-05-31), not today's `EARL GEORGES LAVAL` (created 2020-06-01);
Burguet's **2005** sits exactly on the seam between `ALAIN BURGUET` (ended 2004-12-31) and
`DOMAINE ALAIN BURGUET` (created 2005-01-01). 🔴 **Every certification date otherwise attaches to
the wrong company.** ⚠️ **Companion: `CDX-123` — an absence from a *voluntary* register is not an
absence of certification.** HVE is opt-out and covers **~29% of Sancerre**; the Comité Champagne
directory is **opt-in oenotourism** (Bérêche, Vilmart and Egly-Ouriet all absent), so its absences
carry **no signal at all**. ✅ **Phase 24 briefs must require the register's population coverage
before any "not certified" statement.**

🔴 **⑦ The `CDX-87` négociant/domaine axis resolves, but the expected instrument fails.**
`CDX-118`: **the bottling mention identifies the bottler, not the fruit source** — Jolivet's
100%-estate `LE GRAND CHEMARIN` still prints `Maison Pascal Jolivet`, and none of four labels prints
`à la propriété`. ✅ **What worked instead: Agence Bio's `activites` field**, which separates
`Production` from `Préparation` at entity level; and Champy's négoce SAS turns out to be **itself
the sole gérant of the domaine entity**. ✅ **Phase 24 action: for any négociant-shaped producer,
query the `activites` field before reading a single label.**

⚠️ **⑧ Two menu rows that looked like errors were adjudicated in opposite directions, and one
intake flag is a false positive.** `CDX-116`: **Beaurenard bottles `Le Boisrenard` in both colours
and the menu is correct** — so `source_quality_flags: ["section_colour_conflict"]` is wrong, and it
fires on only one row of the pair. 🔴 **The real risk is the inverse: the two labels are
typographically identical; only the capsule colour and the neck-collar year differ.** `CDX-131`:
Tremblay's ranks are both correct, but the statutory climat is **`Aux Murgers`** while producer and
menu both write **`Les Murgers`** — **an unmade normalisation decision, not a menu error.**
⚠️ **Both reinforce the standing caution: the menu is not reliably the defective side.**

**Filed `CDX-97` … `CDX-131`**, with evidence added to `CDX-45`, `-46`, `-86`, `-76`/`-90`, `-43`,
`-30`, `-9`, `-41`/`-69`. ✅ **`CDX-86` did not reproduce, but its cost is measured**: one COLA label
image only, so `Chablis_FL.JPG` on COLA `25171001000018` — the OBP wine's own label — went unread.
🔴 **COLA was open once and challenged four times on the same day across six agents** — a third
independent confirmation of `D-2026-08-08-07`.

---

## 0b. (Historical) Batch 22 — 6 of 6 written, 4 of 6 cleared. The producer criterion crosses 70% and the quality predictor is corrected.

**The sixth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), run under
`D-2026-08-08-04`'s selection rule with **bottle count not a criterion**: **Opus One, Château La
Conseillante, Ulysse Collin, Jamet, Leroy, Domaine Coche-Dury**. **2 concurrent agents, Opus /
Medium. No cache existed for any of the six.** ⚠️ **The permitted substitution of Clinet or Cédric
Bouchard was evaluated and declined** — same institutional profile as candidates already listed,
so neither was materially stronger.

Coverage **623 → 629 / 704 (88.5% → 89.3%)** across **128 dossiers**. Remaining: **54 producers /
75 bottles**. 🔴 **Binding producer criterion: 128 / 182 (70.3%) — across 70% for the first time.**

✅ **Cleared: 4.** La Conseillante ~88%, Opus One ~78%, Jamet ~78%, Leroy ~78%.
🔴 **Sub-bar: 2.** Coche-Dury ~65% / Medium, Ulysse Collin ~52% / Low-Medium — **absence proved
positively at every layer, not padded.**

⚠️ **The batch predicted ~4 of 6 in advance and delivered exactly 4 — by the wrong mechanism.**

### 🔴 The findings that should shape Phase 23

🔴🔴 **① The quality predictor is wrong and the corrected version is cheap to apply**
(`D-2026-08-08-09`). **All three of the batch's institutionally-silent producers were identified
correctly as silent — and one of them cleared at 78%.** BIVB's sitemap holds **4,194 URLs with 0
for Leroy**, and lists **1,167 winegrower fiches including 53 in Meursault with Coche-Dury absent**;
that is enumeration, not inference. What separated them: **Leroy's own former site published
complete holdings with parcel areas in a 2005 and a 2014 version, still recoverable** — and those
two lists **bracket the 2009 vintage**, which is what closed the dossier's central question.
🔴 **Restated: not "does an institution publish for them" but "has a verifiable first-party
publication ever existed". A voice that was put down can be recovered; a voice never raised
cannot.** ✅ **Phase 23 action: before selecting any silent producer, check the Internet Archive for
a former first-party domain. It is the single best available forecast of whether the dossier will
clear, and it costs one lookup.**

🔴🔴 **② The second consecutive batch to find a hole in this project's own verification method —
and this time it corrects the previous one.** `D-2026-08-08-10`: **`CDX-78`'s corrective stands;
its stated mechanism is withdrawn.** The cause is **`grep`'s binary-file detection, not latin-1** —
three agents, three registers, **zero NUL bytes**, trigger narrowed to `0xE9` at **offset 43 in the
header line**. 🔴 **`grep -c ""`, the prescribed positive control, is suppressed by the same defect,
so it cannot detect the failure it exists to detect.** ⚠️ **Every Phase 23 brief must say "decode
registers in Python; never grep them", and must not repeat the latin-1 explanation** — that framing
suggests adding an encoding flag and continuing to use `grep`, which does not work.

🔴🔴 **③ Its mirror, found the same day, and it strikes the batch's most-used technique.**
`CDX-86`: **the COLA label-image endpoint served one image under seven filenames** — 7
byte-identical streams, all HTTP 200, correct Content-Type; one fresh session per image returned 5
distinct images. 🔴 **`CDX-78` fabricates absence, `CDX-86` fabricates evidence, and neither is
visible from status codes, content-type or body length.** ⚠️ **Label images are the decisive route
for `_parts.label` classification. Phase 23 briefs must require one session per image and a
checksum before any label is reasoned from.** ✅ **It did not reproduce for a later agent the same
day — so it is intermittent like `CDX-46` and must be defended against, not probed for.**

🔴🔴 **④ `CDX-87` — the escalation chain reaches the producer axis, and it is the highest-value data
finding of the batch.** OBP prints `Leroy`; the matcher chose `Domaine Leroy`, stamped
`producer_state: exact`, searched its 7 cuvées and emitted `unresolved` / `0.0` — **while
`leroy-fixin-2009` sat in canonical under `Maison Leroy`, matching on appellation and vintage.**
⚠️ **Both resolutions satisfy the same rule. Two candidates existed, one was chosen silently, and
`exact` was printed for a coin-flip.** 🔴 **Research closed it: Domaine Leroy did not bottle a Fixin
at all, so the matcher picked the one entity that could not be right.** ⚠️ **And `_collision_risk`
said `LOW` while three same-surname producers sat in canonical (`CDX-88`) — the field that should
have caught this is lowest exactly where `CDX-43` is worst.**

🔴 **⑤ A source-authenticity threat that the existing gate does not catch** (`CDX-93`).
**Fabricated AI-generated "official" producer sites**: `ulysse-colin.com` (one letter off, titled
*"Official Website"*, now **HTTP 451** after a takedown, blank on Wayback in 2024 and 2025 — built
and killed recently); `domaine-leroy.fr` and `maison-leroy.com` sharing **one Google Analytics ID
across two different legal entities**, same favicon, same IP, `@lovable_dev` meta left in, **zero
SIREN and zero mentions légales across 911 KB of JS**, while the family's 26-year-old Gandi domains
sit parked. 🔒 **No content from any of them was used anywhere.** 🔴 **The rule: producers with no
institution publishing for them are exactly the ones whose vacuum gets filled by fabrication — the
thinnest dossiers sit in the most contaminated search space.** ⚠️ **Did not reproduce on Coche-Dury
(squatting, no fabrication), so it is a tendency, not a law.** ✅ **Phase 23 action: `D-2026-08-05-09`'s
authenticity gate must require a register identifier (SIREN / mentions légales), not a plausible
domain and title.**

⚠️ **⑥ `D-2026-08-08-03` is insufficient in three ways, all measured** (`CDX-92`). A BO-AGRI
document held **Pomerol on page 1 but five appellations across 88 pages**, with `file` misreporting
it as 3. The strengthened "AOC name set is singular" test **false-positives**, because
*déclassement* / *repli* clauses lawfully name other AOCs. And **version correctness is a separate
axis**: two retrieved CDCs were **non-final `procédure nationale d'opposition` drafts** printing old
and new values side by side (`40 50 hl/ha`), with **`pdftotext` unable to render the strikethrough**
— both agents correctly quoted **no yield figure at all**. ✅ **Phase 23 briefs: test the name under
`I.-Nom de l'appellation`, and test homologation status separately from appellation identity.**

### 🔴🔴 THE RULINGS OUTSTANDING FROM AKIO — `CDX-45` now at 7 of 20, and it has grown a second question

**`CDX-45`.** 🔴🔴 **The worst case is now measured and it is total, not partial — twice in one
batch.** **Ulysse Collin: 9 URLs declined, zero requests issued, no alternative route exists** — RM
number, label photograph, disgorgement date and every historical year live only in the declined
layer, and the dossier is sub-bar partly because of it. **Opus One: `robots.txt` fully permissive
(`Disallow:` empty, `Crawl-delay: 10`), ToS forbids automated capture → zero body pages fetched,
including `/opus-one-2022-domestic/` and `/vintage-notes/`, i.e. exactly the 2022 data needed.**
⚠️ **New adjacent shape: `bpdr.com` names `User-agent: ClaudeBot` / `Disallow: /` — robots being the
*stricter* instrument, inverting every prior instance.** ✅ **Four clean negatives (Jamet,
La Conseillante, Coche-Dury, Leroy).** 🔒 **All quoted as data; no legal interpretation anywhere.**

🔴🔴 **NEW, and it needs a ruling as much as the parent: may the 📄 Internet-Archive layer be used
when the live site's ToS forbids reproduction?** ⚠️ **Four agents took four positions in one
batch** — Opus One **declined the archive entirely** (an archive of the same content carries the
same restriction) and lost its whole ✅ layer as a result; Ulysse Collin took an **explicit middle
position** (archive only to restore the producer's *own* domains); Leroy **used it fully**, after
enumerating all 139 archived URLs and establishing the old site **had no ToS page at all**;
Coche-Dury found the question **never arose**. 🔴 **Batch 21's Rieussec drew much of its
Farming/Winemaking/Style depth from that layer.** 🔴 **The dossiers are not applying one rule, and
`D-2026-08-08-09` makes this decisive rather than academic: the corrected predictor says the archive
is where a silent producer's recoverable voice lives, so this ruling now directly determines how
many of the remaining 54 producers can clear.**

### Recommended Phase 23 — Archive-check first, then institutional coverage

**54 producers / 75 bottles remain.** Selection stays **① institutional evidence availability
② official producer-authored evidence ③ profile mixing ④ producer completion**, bottle count
ignored — **but add a zeroth cheap step: check the Internet Archive for a former first-party
domain** (`D-2026-08-08-09`).

**A profile-mixed six worth considering:**
**Champy** (Beaune — one of the oldest négociant houses in Burgundy, with a long institutional and
publishing trail, and it tests the négociant/domaine axis that `CDX-87` just opened) +
**Georges Laval** or **Emmanuel Brochet** (Champagne growers — ⚠️ **name the expected failure in
advance, and run the Archive check on both before choosing**) + **Antica Terra** (Oregon — extends
the small US set beyond Napa, where this project has no queryable certification register at all,
a gap Opus One surfaced and which affects every US dossier) + **Beaurenard**
(Châteauneuf-du-Pape — keeps the Rhône momentum from Jamet and adds a second southern-Rhône AOC) +
**Pascal Jolivet** (Loire — a region this project has barely touched) + **Cécile Tremblay** or
**Jean-Luc & Eric Burguet** (Burgundy — profile balance).

⚠️ **Expect ~4/6 again, and say so.** 🔴 **Do NOT carry La Conseillante's 88% forward as a
baseline** — it was produced by a producer that publishes a full technical sheet for the exact
vintage on the menu, which is the rarest condition in the remaining pool.

⚠️ **Before launching:** re-probe COLA **per session and per action** (open twice, challenged four
times, one day — assume nothing); **decode registers in Python, never grep, and do not repeat the
latin-1 explanation** (`D-2026-08-08-10`); **query certification registers by SIRET, not by name**
(`CDX-85`); **one session per label image with a checksum** (`CDX-86`); **read the AOC name under
`I.-Nom de l'appellation` and check homologation status separately** (`CDX-92`); **require a SIREN
before trusting any producer domain** (`CDX-93`); and **use the label-template control first** for
any `label = null` row — it settled all six classifications this batch.

📈 **Bottle coverage 89.3%; binding producer criterion 70.3%** — an **19.0-point gap, narrowing for
the fifth consecutive batch.** 🔴🔴 **The Restaurant Beta trigger question is unchanged and
still unanswered, but the two figures are now 70.3% and 89.3% — the bottle basis has exceeded 80%
for the tenth batch running while the binding one has only just passed 70%.**
Under `D-2026-08-06-05` only the producer criterion is binding. ⚠️ **This still needs one sentence
from Akio, and it has been carried unanswered for six batches.**

---

## 0a. ✅ (Historical) Batch 21 — 6 of 6 written, 5 of 6 cleared. The interrupted batch is finished and the 1-bottle-tail test is measured.

**The fifth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged). Phase 21
**resumed Batch 20's selection without redesigning it** — **Hudson, Sylvain Cathiard, Domaine
Zind-Humbrecht, Domaine William Fèvre** — and added **two from the 1-bottle tail** under
`D-2026-08-08-04`: **Pommery** and **Château Rieussec**, both chosen because an institution
publishes on their behalf. **2 concurrent agents, Opus / Medium. No cache existed for any of the six.**

Coverage **615 → 623 / 704 (87.4% → 88.5%)** across **122 dossiers**. Remaining: **60 producers /
81 bottles**. Binding producer criterion: **122 / 182 (67.0%)**.

✅ **Cleared: 5.** Zind-Humbrecht ~86%, Pommery ~86%, Hudson ~84%, William Fèvre ~84%, Rieussec ~82%
— all Medium-High.
🔴 **Sub-bar: 1.** Sylvain Cathiard ~52% / Medium — **absence proved on three routes with positive
controls, not padded.**

### 🔴 The findings that should shape Phase 22

🔴🔴 **① The batch's most important finding is a hole in this project's own verification method.**
Every absence claim here is licensed by a **positive control**. `CDX-78`: **a latin-1 official
register defeats the claim and the control at once.** `grep -i "rieussec"` over the 25,445-row HVE
annuaire returns **exit 1**; Python's `csv` with explicit latin-1 returns **two rows**.
`grep -c "sauternes\|fargues"` returns **0** where **34 rows** exist. 🔴 **The operator sees "claim
absent, control absent" and concludes the register is unreachable — or runs a pure-ASCII control,
watches it succeed, and trusts an accented negative.** ⚠️ **Forward-binding; it does not assert any
earlier finding is wrong. But every Phase 22 brief must require explicit decoding of downloaded
registers, and no register file may be grepped as bytes.**

🔴🔴 **② The 1-bottle-tail test is measured, and `D-2026-08-08-04` is vindicated.** That decision
retired the bottle-count tier ordering **on an argument**; Batch 20 never reached the measurement.
**Batch 21: all four 1-bottle producers cleared at 82–86%, and the only sub-bar dossier holds two
bottles.** 🔴 **The tail is not shallower. Source depth tracks institutional coverage, not bottle
count.** ✅ **Phase 22 should stop treating the tail as a risk and select purely on institutional
coverage** — 39 of the 60 remaining producers (65%) live there.

✅ **③ The corrected heuristic held on its first real test, and the failure names itself.** Both
producers chosen *because* an institution publishes for them cleared; 🔴 **the single failure is the
single producer for whom nobody publishes — Sylvain Cathiard, a famous and expensive Vosne-Romanée
domaine.** ⚠️ **Size and prestige predicted nothing.** ⚠️ **Two confirmations is not a law, and the
next batch should still name its expected failure in advance.**

🔴 **④ `CDX-46` is restated as *session-scoped* (`D-2026-08-08-07`), and this is the third
consecutive restatement.** Five agents, one day, **three distinct behaviours**: connection reset
with no challenge (2), HTTP 200 + F5/BIG-IP CAPTCHA interstitial (3), and 🔴 **on Rieussec the base
landing page itself was challenged**, so `D-2026-08-08-02`'s "the basic search is open" did not
hold. **Controls: `www.ttb.gov` returned 200 throughout.** 🔒 Nothing solved, nothing bypassed.
**Measured cost: Pommery's CIVC professional number is unknown, so that dossier never says `NM`.**

🔴 **⑤ Two modelling defects worth a CTO's attention before Matcher V2 is scoped.** `CDX-80`:
canonical stores the **product name** `Y by Yoshiki × Pommery` in the `producer` field, so a
Champagne house has **no producer entity at all** — and 🔴 **the intake row already carries
`_collision_risk: HIGH` naming the exact consequence.** `CDX-79`: the `label` state enum needs
`overloaded` (Alsace) and `producer_carried` (Bordeaux) — **exact mirrors, found independently in
one batch** — plus `present_and_correct`, because the four-way split applies only when `label` is
null and no consumer knows that.

✅ **⑥ A cheap technique was confirmed three times and should become standard.** The `label = null`
classification was settled on Hudson and Rieussec by **finding a control inside the producer's own
label template** — a sibling cuvée that prints a cuvée line where the subject leaves it blank.
🔴 **Far cheaper than Dunn's route, which needed 164,431 characters of estate prose. Put it in the
Phase 22 brief as the default test.**

### 🔴🔴 THE RULING OUTSTANDING FROM AKIO — unchanged, now at 5 of 14

**`CDX-45`.** Recurred twice this batch: William Fèvre (`lafite.com` — `robots.txt` permits, ToS
forbids reproduction → 15 mirror URLs not fetched) and Pommery (DE site and **458 of 461 press
releases** not fetched → **the FR/EN test had no third language**). ⚠️ **Hudson is a new,
*undecidable* variant worth Akio's attention specifically:** `robots.txt` allows everything, the
archived store ToU forbids reproduction — 🔴 **but that ToU belongs to a now-dead host and the live
site's privacy policy is unfilled Lorem ipsum, so which ToS is in force cannot be determined at
all.** ✅ **Two clean negatives (Cathiard has no site and therefore no ToS; Zind-Humbrecht's clause
is trademark/label-image, not database extraction).** 🔒 **Everything quoted as data; no legal
interpretation performed anywhere.** **The rate is stable at ~1 in 3.**

### Recommended Phase 22 — select purely on institutional coverage; ignore the tier split

**60 producers / 81 bottles remain — 21 hold two bottles, 39 hold one.** 🔴 **Batch 21 removed the
last reason to distinguish them.** Selection should be **① institutional coverage ② profile mixing
③ producer completion**, exactly as `D-2026-08-08-04` states, with bottle count ignored outright.

**A profile-mixed six worth considering, chosen for institutional publishers rather than size:**
**Opus One** (a joint venture whose parent files with the SEC — the strongest remaining 🏢 layer,
and it is one of the 8 producers in the measured `Proprietary Blend` set, so it extends a recorded
finding) + **Château La Conseillante** or **Clinet** (Pomerol — appellation body plus, for
La Conseillante, substantial estate publishing) + **Pommery's counterweight in Champagne**, e.g.
**Ulysse Collin** or **Cédric Bouchard** (⚠️ **named in advance as the expected failures** — both
are growers with thin institutional coverage) + **Jamet** (Côte-Rôtie — adds the Rhône, which this
project has barely touched: only Chave, Allemand and Gonon) + **Domaine Leroy** or **Coche-Dury**
(⚠️ **famous, expensive, and famously silent — the Cathiard profile again; include one deliberately
so the prediction stays honest**).

⚠️ **Expect ~4/6, and say so plainly.** 🔴 **Do NOT carry Batch 21's 5/6 forward as a baseline** —
it was produced by a selection deliberately weighted toward institutional publishers, and the
remaining pool is thinner in exactly that respect.

⚠️ **Before launching:** re-probe COLA **per session and per action** (three states in one day —
assume none); **decode registers explicitly rather than grepping them** (`CDX-78`); **read the AOC
name inside every INAO PDF body** (`D-2026-08-08-03` — it caught a **26-byte** Sauternes/Barsac
decoy and 3 of 4 wrong-appellation Chablis PDFs this batch); and **use the label-template control
first** for any `label = null` row.

🔴 **One Phase 22 candidate carried over deliberately.** The Sauternes cahier §X states *"11 premiers
crus et 15 seconds crus"*, answering **Open Question 7 in the completed `chateau-d-yquem.md`**
(that estate's own site says twelve). 🔒 **Not acted on** — Closing Policy limits revisiting a
completed dossier to new **producer-authored** evidence, and this is institutional. **Akio's call
whether institutional evidence should also reopen a closed dossier.**

📈 **Bottle coverage 88.5%; binding producer criterion 67.0% — a 21.5-point gap, narrowing for the
fourth consecutive batch.** 🔴 **The Restaurant Beta trigger question is UNCHANGED and still
unanswered**: Akio has stated that Research >80% triggers parallel Restaurant Beta Planning, but
**which figure that refers to remains unconfirmed and planning has NOT been started.** Under
`D-2026-08-06-05` only the producer criterion is binding. ⚠️ **Both figures now exceed 80% on the
bottle basis for the ninth batch running while the binding one does not — this still needs one
sentence from Akio.**

---

## 0a. ⚠️ (Historical) Batch 20 — 2 of 6 written, 🔴 both cleared. Stopped by a spend limit, not by a finding.

**The fourth batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged), and the
**first under the new selection rule** (`D-2026-08-08-04`: Akio retired the bottle-count tier
ordering; selection is **official-source availability × profile mixing × producer completion**, and
bottle count is no longer a criterion). Six producers were selected — **Leclerc Briant, Marc
Hébrart, Hudson, Sylvain Cathiard, Domaine Zind-Humbrecht, Domaine William Fèvre** — at **2
concurrent agents**, Opus / Medium. **No cache existed for any of them.**

🔴 **Both wave-1 agents terminated on a monthly spend limit. Waves 2 and 3 never launched. The stop
has no research cause and says nothing about the four unwritten producers.**

Coverage **611 → 615 / 704 (86.8% → 87.4%)** across **116 dossiers**. Remaining: **66 producers /
89 bottles**. Binding producer criterion: **116 / 182 (63.7%)**.

✅ **Cleared: 2 of 2 written.** Leclerc Briant ~88% / Medium-High, Marc Hébrart ~76% / Medium-High.
🔴 **Sub-bar: 0.**

✅ **The dossiers survived the stop — and that is a refinement of the Batch 9 / Batch 13 lesson.**
Both files were **complete on disk** (101,639 B and 74,176 B, all fourteen headings present and in
order) when the agents died mid-verification. 🔴 **The old lesson was "a mid-batch stop loses the
writing, not the research." Batch 20 shows what is actually lost is the agents' final report** —
reconstructed by reading the dossiers, at a cost of a few reads and **zero re-research**.

### 🔴 The findings that should shape Phase 21

🔴🔴 **① The escalation chain closes: the false `exact` and the wrong-reasoned `unresolved` are one
rule, and the missing information was never lost.** Batches 15→19 pushed the problem upstream five
times (stored values → the producer's own material → producer identity → the importer's back label
→ the matcher's comparison). **Batch 20 finds the far side of that comparison.** Leclerc Briant
row 2 is `unresolved` / `0.0` on the evidence *"canonical キュヴェ 8 件に一致無し"* — but 🔍 **token
`brut` is contained in 6 of those 8 names.** The rule (containment **and** unique) rejected
correctly; **the evidence stated the wrong reason.** 🔴 **"No match" tells a reviewer to suspect a
canonical gap; "not unique" tells them to find a disambiguator — and the disambiguator was in the
same row, as the section heading `ROSÉ`.** → `CDX-72`. 🔴🔴 **And the cause is shared with
`CDX-60`: the containment rule takes `_parts.label` as its input, so a `null` label cannot enter
the branch at all.** Both failures are the same rule seen from opposite sides.

🔴🔴 **② A third variant of `label = null` — and it is the only one that is fully solvable.**
Hébrart's two rows print `Premier Cru Brut` with `label = null` under the section
`… > CHAMPAGNE | SPÉCIAL CLUB`. **`Spécial Club` is the cuvée identity** — a collective designation
of the Club Trésors de Champagne with per-vintage blind approval, and 🏛 **not an AOC term**
(`club` = 0 occurrences in the 28-page cahier des charges). 🔴 **Where `absent` (Dunn) and
`unprinted` (Denis Bachelet) are unrecoverable from the row, `section_carried` is 100% recoverable:
the information was parsed into `source_section`, a field nothing reads.** → `CDX-73`, extending
`CDX-62` to `absent | unprinted | section_carried | unknown`. ⚠️ **Two independent instances in one
batch** — Leclerc Briant's colour is likewise carried only by its `ROSÉ` heading.

🔴🔴 **③ Certification is granted per cuvée and stored per producer, and the gap is customer-facing.**
Leclerc Briant is organic at producer level on 🏛 three concordant routes with positive controls
(Agence Bio `numeroBio 115094`, Ecocert's own certificate registry, the physical label). 🔴 **But
Demeter is per cuvée and per year**: the Demeter France register lists **11 named cuvée+year items**,
the house's own fiches mark **7 of 19**, and **both OBP wines are `Certifié bio` only** — no Demeter
mark on fiche or label; Biodyvin membership negative on a full 224-name roster with an 11-house
control. 🔴 **A producer-level "biodynamic" flag would make a sommelier say something false about
these two specific bottles.** ⚠️ **The house's own page invites the error** (*"l'ensemble du vignoble
Maison est certifié bio et biodynamie"*) while the next paragraph explains why it does not reach
these wines — **bought fruit, "certifiés bio ou en conversion."** Not a contradiction; a different
subject. → `CDX-76`, the second customer-facing-harm entry after `CDX-26`.

🔴 **④ A canonical cuvée name contains a word that exists nowhere — and the match still verifies.**
`Biodynamique` occurs **0 times** in the house's 26 FR pages (39,781 chars), **0 times** across all
91 `LECLERC BRIANT` TTB COLA fanciful names, and **0 times** on four physically-read labels. The
matcher excuses it as *"canonical merely carries style words"* — **true for `Brut`, false for
`Biodynamique`.** 🔴 **A synthesised canonical name still produces a *supported* containment match:
`match_state` being right does not validate the name it matched to.** → `CDX-74`.

🔴 **⑤ The menu's `Brut` is not a menu defect — the house printed it, and the name has moved four
times in five years.** Two independent routes agree (📄 Archive captures of the house's own
`Les Classiques` list, 🏛 COLA `FANCIFUL NAME`): `Brut Réserve` → `Réserve Brut` → `Réserve Extra
Brut`, and `Brut Rosé` → `Rosé Extra Brut`. ⚠️ **Two 2019 front labels confirm it on one template:
cuvée name on one line, `BRUT` on the next.** 🔴 **Without a cuvée-name-over-time axis, every rename
becomes a false gap.** → `CDX-65`. **And a surrogate key exists here in plain text** — the back
label prints harvest year, tirage month, disgorgement month, dosage and lot code, on captures seven
years apart. 🔴 **Stronger than the Krug iD, which needs a lookup — but not applicable to these two
rows, because the menu prints no year.** → `CDX-75`.

🔴 **⑥ Two evidence strings were checked and came out opposite ways.** Hébrart's *"canonical
キュヴェ 4 件"* is **true** (counted independently). Leclerc Briant's *"8 件に一致無し"* is
**misleading** (⑤ above). ⚠️ **`CDX-69`'s lesson holds: verify the denominator AND the claim.**

### ⚠️ The prediction was wrong, and the correction matters more than the miss

**This document predicted ~4/6 and named Hébrart as *"the grower counterweight … the profile that
fails."* Only two were written — but 🔴 Hébrart cleared.** 🔴 **The reason falsifies part of the
heuristic: Hébrart has no website at all, and cleared anyway, because a trade association publishes
on its behalf** — and because **one bottle photograph the association hosts** settled the legal
entity, the RM status, the `Premier Cru` label legality, the spelling question and the identity of
both OBP rows. ⚠️ **"Small grower" is therefore not the predictor. "No institution publishes on
their behalf" is.** Barthod and Denis Bachelet failed in Batch 19 because **nobody** spoke for them,
not because they were small. 🔴 **Profile mixing survives as the selection lever, but Phase 21 must
key it on institutional coverage — appellation body, growers' association, importer, certifier —
rather than on producer size.** ⚠️ **A 2-of-6 sample proves nothing about the rate; do not claim
6/6-equivalent performance from it.**

### 🔴🔴 THE RULING OUTSTANDING FROM AKIO

**`CDX-45` — unchanged, now at 3 of 8 across three batches, with a second measured coverage cost.**
Leclerc Briant reproduced the Bollinger shape exactly: `robots.txt` present (HTTP 200, 106 B) with
**0 `Disallow` lines**, while `/fr/legal/` §4 invokes CPI L.342-1 to **"interdit l'extraction … de
la totalité ou d'une partie substantielle du contenu."** 🔒 **Quoted as data, no legal
interpretation performed, not acted on in either direction.** ⚠️ **Conservative measures were taken
in place of a ruling: the ~26-page EN mirror was not fetched, no long quotations, every negative
count scoped to the 27 pages retrieved.** 🔴 **And here the denominator cannot even be stated —
`sitemap.xml` returns HTTP 500, so "27 of N" has no N.** **`D-2026-08-06-12` still does not reach a
ToS stricter than the machine-readable directive.**

✅ **One thing improved without a ruling: `CDX-46` recorded its first clean negative in four
batches.** `action=publicFormDisplay` returned **HTTP 200 with the complete form 6/6** on Leclerc
Briant, plus **7 label images** — no CAPTCHA, no bot check. 🔴 **Batch 19's 3/3 challenge must not
be generalised to "always challenged": the behaviour varies by session, not only by action.**
🔒 **No challenge was encountered and none was solved or bypassed.**

### Recommended Phase 21 — finish the batch that was interrupted, unchanged

**The four unwritten producers carry forward exactly as selected: Hudson, Sylvain Cathiard, Domaine
Zind-Humbrecht, Domaine William Fèvre.** 🔴 **Nothing was learned that changes the selection** — the
stop was financial. **No research was performed on any of the four, so there is no cache and no
partial state to resume from; they start clean.**

🔴 **The 1-bottle-tail test is still unmeasured and remains the batch's real deliverable.**
`D-2026-08-08-04` retired the tier ordering on the strength of an argument, not a measurement:
**43 of the then-68 remaining producers hold one bottle**, and nothing is yet known about their
source depth. **Zind-Humbrecht and William Fèvre exist in the selection to measure it.** Until they
are written, the new rule is reasoned but untested.

**Two producers may be added to refill the batch to six, selected on institutional coverage per the
correction above** — i.e. prefer producers with an appellation body, growers' association, certifier
or importer publishing on their behalf, and draw **both** from the 1-bottle tail, since that is
where the unmeasured risk sits.

⚠️ **Expect the failures to come from producers with no institutional publisher, not from small
ones.** 🔴 **Do not carry Batch 20's 2-of-2 forward as a baseline — the sample is too small to
mean anything.**

⚠️ **Before launching: re-probe COLA `action=publicFormDisplay` again** (it was open this batch and
challenged the last one — assume neither), and **read the AOC name inside any INAO PDF body**
(`D-2026-08-08-03`), which matters for Cathiard's Nuits-Saint-Georges and Fèvre's Chablis.

📈 **Bottle coverage 87.4%; binding producer criterion 63.7% — a 23.7-point gap, narrowing for the
third consecutive batch.** 🔴 **The Restaurant Beta trigger question is UNCHANGED and still
unanswered**: Akio has stated that Research >80% triggers parallel Restaurant Beta Planning, but
**which figure that refers to remains unconfirmed and planning has NOT been started.**

---

## 0a. ✅ (Historical) Batch 19 is closed — 6 of 6 written, 4 of 6 cleared. The prediction was right, in advance.

**The third batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged): the objective
is **minimising unfinished producers**, and bottle coverage is informational only. Six producers —
**Bollinger + Bérêche et Fils** (the Champagne pair, researched together), **Colgin, Dunn
Vineyards, Domaine Ghislaine Barthod, Domaine Denis Bachelet** — at **2 concurrent agents**,
Opus / Medium. **No cache existed for any of the six.** Coverage **599 → 611 / 704 (85.1% → 86.8%)**
across **114 dossiers**. Remaining: **68 producers / 93 bottles**. Binding producer criterion:
**114 / 182 (62.6%)**.

✅ **Cleared: 4.** Bollinger ~84% / High, Colgin ~78% / Medium-High, Dunn ~76% / Medium-High,
Bérêche et Fils ~74% / Medium-High.
🔴 **Sub-bar: 2.** Denis Bachelet ~55% / Low-Medium, Ghislaine Barthod ~45% / Low-Medium — **both
absences proved, neither padded.** Barthod's `✅` **and** `📄` layers are both **empty**, on seven
routes each with a positive control.

✅ **This document predicted ~4/6 and named the two small Burgundy domaines as "the profile that
fails, included deliberately so the prediction stays honest." It cleared exactly 4/6 and the two
failures were exactly those two producers.** 🔴 **Batch 18's 6/6 was correctly not carried forward
as a baseline.** **Profile mixing predicted both the rate and the identity of the failures — that
is now three confirmations, and it is the selection lever to keep using.**

### 🔴 The findings that should shape Phase 20

🔴🔴 **① The wrong `exact` is now traced to the matcher's comparison, not to the stored data — and
the same producer proves it twice, in opposite directions.** Denis Bachelet row 1 (`confidence 1.0`,
all four states `exact`) matched menu `Côte de Nuits` to canonical `Côte de Nuits-Villages` by
**token-subset containment**, dropping the token that defines the AOC. 🏛 The statute admits **five
communes only** and one alternative name; **no AOC called "Côte de Nuits" exists.** Row 2, the
*same shape* (printed ⊂ canonical `name`), was called `unresolved` — **and its evidence string
"canonical キュヴェ 2 件に一致無し" is factually false.** 🔴 **Consequence for method: `match_state`
and `confidence` carry no information about which of two identically-shaped rows was judged
correctly. Third consecutive batch where `confidence 1.0` / `exact` was wrong (15, 18, 19).**
⚠️ **Note what the dossier did NOT claim** — Gevrey is in the AOC's *aire de proximité immédiate*,
so the canonical record may still be right. **The claim is that nothing supports the `exact`.**

🔴🔴 **② `CDX-46` is *action-scoped*, and the cost is now itemised.** Browser: COLA's basic search
and `publicDisplaySearchBasic` are **fully open** (961 records read on one producer; Colgin pulled
38 records and 6 label images, all SHA-256-distinct under per-certificate isolation).
🔴 **`action=publicFormDisplay` — the only path to label images — was challenged 3/3**, and the
Barthod agent hit an image CAPTCHA **in an ordinary browser too.** **Batch totals: `curl` 0/5,
browser 1 of 3. Nothing bypassed.** ⚠️ **This refines `D-2026-08-07-04`, it does not overturn it.**
🔴 **And it is the batch's binding cost: both sub-bar dossiers are sub-bar because no physical label
could be read. For a producer that publishes nothing, the label is the whole dossier.**
🔴 **Also: the approval-to-vintage lag was measured at 11 years, not the 3–7 currently recorded.**

🔴 **③ `_parts.label = null` means two different things, and one batch measured both.** Dunn: **no
cuvée exists** (the estate's own "two labels" sentence in two captures seven years apart;
`cuvée` = 0 across 164,431 chars; control — when Dunn has a cuvée it names it). Denis Bachelet: **a
cuvée exists and was not printed** (`Vieilles Vignes`). 🔴 **Making cuvée nullable is correct but
insufficient — `label_state: absent | unprinted | unknown` is the distinction Closing Mode needs**,
because it separates a row that is solvable from one that is nonexistent.

⚠️ **④ Two long-standing rules acquired counter-examples. Neither should be dropped; both need a
tie-break.** "Always take the French" — **Bérêche's French pages carry the house's own typo**
(`Bérèche`) while the **label** and EN `<title>` read `Bérêche`; **the label decides, not the
language.** And "the Ark precedent" **inverts** on Dunn: Hundred Acre's label printed only
`NAPA VALLEY`, while Dunn states its Howell label prints **both** names and its Napa label only one.
🔴 **Verify per producer; a precedent is a hypothesis, not a default.**

⚠️ **⑤ `CDX-45` held at 2 of 6 — the rate is stable at ~1 in 3 across two batches — and the price
is now a number.** Bollinger is the purest form: **no `robots.txt` at all** (404, zero
machine-readable limits) plus a database *sui generis* clause in the CGU. 🔴 **The agent fetched
21 of 153 FR pages, so every negative count in that dossier is scoped to 21 pages, not the site.**
**That is the concrete cost of the missing ruling, and it is now measurable rather than estimated.**

### 🔴🔴 THE RULINGS OUTSTANDING FROM AKIO

**`CDX-45` — unchanged, now with two batches of rate data (2 of 6, twice) and a measured coverage
cost (Bollinger: 21 of 153 pages fetched).** `D-2026-08-06-12` makes a `robots.txt` `Disallow`
binding and says nothing about a ToS stricter than the machine-readable directive. In all four
instances the text was quoted as data and never acted on, and **no legal interpretation was
performed.** ⚠️ **The Chiquet precedent prices the strict reading at roughly one dossier at ~55%.**

### Recommended Phase 20 — 🔴 the selection rule needs one change, and this is the batch to make it

**Selection stays on `D-2026-08-07-02`'s priority order — producer completion > official-source
availability > existing cache > profile mixing > restaurant value > bottle coverage — but the
*tier ordering* underneath it should now be dropped.** 🔴 **Measured tier split of the remaining 68:
25 producers hold 2 bottles (50), and 43 hold 1 bottle (43).** **The 1-bottle tail is now 63% of
unfinished producers**, and under Closing Mode a 1-bottle producer is worth **exactly as much as a
2-bottle one** — the binding criterion counts producers. 🔴 **Continuing to drain the 2-bottle tier
first is value-ordering by another name, and it now conflicts with the binding metric.**
**Recommendation: select Phase 20 on official-source availability × profile mixing alone, drawing
freely from both tiers.**

**A profile-mixed six worth considering, chosen for source availability, not for bottle count:**
**Leclerc Briant** and **Marc Hébrart** (Champagne — Leclerc Briant is certified biodynamic and
publishes substantially, the profile that clears; Hébrart is the grower counterweight)
+ **Hudson** and **Sylvain Cathiard** (New World / Burgundy) + two drawn from the **1-bottle tail**
to test whether it behaves any differently from the 2-bottle tier — **that test is itself the
deliverable**, because 43 of the 68 remaining producers live there and nothing is yet known about
their source depth.

⚠️ **Expect ~4/6 again, and say so plainly.** The profile mix above carries two small growers.
🔴 **Do not treat Batch 19's accurate prediction as licence to predict less carefully** — it was
right because the two failures were named in advance and the batch was built to test that naming.

⚠️ **Before launching, re-probe COLA's `action=publicFormDisplay` specifically** (not just the basic
search — they behave differently), and **check any Burgundy INAO PDF's body for the AOC name**, not
just that it is a PDF: a valid 120-page PDF of five unrelated AOCs was served from all three
Chambolle-Musigny product pages, and `file` reports it as a PDF.

📈 **Bottle coverage is 86.8%; the binding producer criterion is 62.6% — the two diverge by 24.2
points, narrowing for the second consecutive batch.** 🔴 **The Restaurant Beta trigger question is
UNCHANGED and still unanswered**: Akio has stated that Research >80% triggers parallel Restaurant
Beta Planning, but **which figure that refers to remains unconfirmed and planning has NOT been
started.** Under `D-2026-08-06-05` only the producer criterion is binding. **This still needs one
sentence from Akio.**

---

## 0b. ✅ (Historical) Batch 18 is closed — 6 of 6 written, 🔴 6 of 6 cleared the bar. A first at this tier.

**The second batch under Research Layer Closing Mode** (`D-2026-08-07-01`, unchanged): the objective
is **minimising unfinished producers**, and bottle coverage is informational only. Six producers —
**Pascal Cotat + François Cotat** (run as **one research unit producing two dossiers**, never split),
**Kistler Vineyards, Soter, Philipponnat, Domaine Hubert Lamy** — at **2 concurrent agents**,
Opus / Medium. **No cache existed for any of the six.** Coverage **587 → 599 / 704 (83.4% → 85.1%)**
across **108 dossiers**. Remaining: **74 producers / 105 bottles**. Binding producer criterion:
**108 / 182 (59.3%)**.

✅ **Cleared: 6.** Philipponnat ~88% / High, Soter ~84% / High, Domaine Hubert Lamy ~84% / High,
Pascal Cotat ~80% / Medium-High, François Cotat ~78% / Medium-High, Kistler Vineyards ~78% /
Medium-High.
🔴 **Sub-bar: 0 — the first batch in the project's history with no sub-bar dossier at the 2-bottle
tier**, and the fifth ever after Batches 4, 10, 12 and 14, all of which ran richer tiers.

⚠️ **This document predicted ~4/6 and named the Cotat pair as "deliberately drawn from the profile
that fails." Both Cotats cleared. Read the reason before treating 6/6 as a new baseline** — the
prediction method was sound and **one of its inputs was false** (see ① below). **Profile mixing was
applied** (Loire ×2 / New World ×2 / Champagne ×1 / Burgundy ×1) and remains the right lever, but it
is **not** what produced this result.

### 🔴 The findings that should shape Phase 19

🔴🔴 **① A closed evidence class was open, and closing it had a measured price.** Batch 17 recorded
`CDX-46` — TTB COLA is CAPTCHA-gated — on **three independent confirmations**, and the Phase 18 brief
inherited it as fact. In Batch 18, **two of four agents that tried got straight in with no challenge**
(6 certificates + 10 label images including **the exact 2024 menu vintages**; **603 records** for
another producer) while **two hit a genuine Imperva CAPTCHA and correctly refused to bypass it.**
Part of Batch 17's wall was a **malformed request**: date range ≤15 years; `receivedCodeArray` /
`classTypeDesired` must be **POSTed** or the form **silently re-renders**; and ⚠️ **attachments exist
only under `action=publicFormDisplay`**, so the basic detail page **falsely reads as "no label
images."** 🔴 **`CDX-46` is now restated as *intermittent*, probed per run** (`D-2026-08-07-04`).
🔴 **Consequence for method, and it is the batch's real lesson: "three agents confirmed it" is the
strongest negative evidence this workstream generates, and it was still wrong. Re-probe every route a
brief declares closed, once per batch. It is cheap, and it is what carried the Cotat pair.**
⚠️ **Two hazards bind whenever the route is used** — the attachment endpoint **returns the session's
last-viewed COLA's file regardless of filename** (one producer's request returned another producer's
label: a live **misattribution** risk, defeated by per-certificate session isolation), and COLA's own
values carry errors (a Sancerre filed `origin = 50 ITALY`; dry whites filed as dessert and as **red**;
a brand filed `HUBERY LAMY`; **approval dates lag label vintages by 3–7 years**).

🔴🔴 **② The importer-contamination chain was closed end to end for the first time.** Canonical's
`lamy-concis-du-champs-2021` presents a **$580 village wine as Premier Cru** at `confidence 1.0` —
and the **importer's physical US back label** (COLA `15041001000094`) says `1ER CRU`, while the
domaine's own front label says village. Batch 15 showed importer prose winning inside canonical;
**Batch 18 produced the artefact.** 🔴 **This is the strongest argument yet for a provenance +
source-layer field on canonical records**, which remains absent. ⚠️ **And the temptation is real: the
Cotat importer pages contained every fact both Cotat dossiers record as unknown, and were refused.**

🔴 **③ The menu is the defective side twice, and the producer's own label settled both.** Kistler
row 1 (`Russian River Valley` where the estate says **Sonoma Coast**, in overlapping AVAs) and
Philipponnat row 2 (`Grand Cru` where INAO says Mareuil-sur-Aÿ is **Premier Cru only**). ⚠️ **Neither
side of the menu↔canonical pair is reliably the correct one. Only the label and the statute decide.**

⚠️ **④ `CDX-45` is producer-specific, not boilerplate — 2 of 6.** Soter recurs (ToS forbids scraping,
`robots.txt` allows all); **Kistler and Philipponnat are clean negatives** and Hubert Lamy has **no ToS
at all**. 🔴 **Akio's ruling is still required**, but the cost estimate should be built on ~1 in 3, not
on "it will recur everywhere."

### 🔴🔴 THE RULING STILL OUTSTANDING FROM AKIO — unchanged, now with a measured recurrence rate

**`CDX-45`: a producer whose Terms of Service forbid data mining while its `robots.txt` allows
everything.** `D-2026-08-06-12` makes a `robots.txt` `Disallow` binding and says nothing about a ToS
stricter than the machine-readable directive. In both instances the text was quoted as data and never
acted on. ⚠️ **The Chiquet precedent prices the strict reading at roughly one dossier at ~55%.**

### Recommended Phase 19

**Selection stays on `D-2026-08-07-02`'s stated priority** — producer completion > official-source
availability > existing cache > profile mixing > restaurant value > bottle coverage. Six producers,
2 concurrent, Opus / Medium. ⚠️ **The 2-bottle tier still has depth (74 producers / 105 bottles), so
Phase 19 does not yet face the 1-bottle tail.**

**A profile-mixed six worth considering:** **Bollinger** and **Bérêche et Fils** (Champagne — Bollinger
publishes substantial technical material and is a large house, the profile that clears; Bérêche is the
grower counterweight) + **Colgin** and **Dunn** (New World, the profile that clears) + **Domaine
Ghislaine Barthod** and **Domaine Denis Bachelet** (small Burgundy — the profile that fails, included
deliberately so the prediction stays honest).

🔴 **Dunn is specifically owed a look for a structural reason, not for its $1,105.** Both its rows
carry `_parts.label = null` and print an appellation (`Napa Valley` / `Howell Mountain`) where a cuvée
belongs — the shape Batch 14 identified as **one defect with three faces**. It also has **no sitemap at
any standard path**, so it will test the absence-proof routes rather than the tech-sheet route.
⚠️ **Check `Denis Bachelet` against the existing `domaine-bachelet-monnot` dossier before launching** —
same surname, different domaine, and `CDX-43` has now fired on three consecutive batches.

⚠️ **Expect ~4/6, and say so plainly.** Two of the six above are small Burgundy. 🔴 **Do not carry
Batch 18's 6/6 forward as a baseline** — it was produced by reopening a route, not by a repeatable
improvement in method. **What *is* repeatable is the corrective: probe every "closed" route once per
batch.**

📈 **Bottle coverage is 85.1%; the binding producer criterion is 59.3% — the two diverge by 25.8
points, narrowing for the first time.** 🔴 **The Restaurant Beta trigger question is UNCHANGED and
still unanswered**: Akio has stated that Research >80% triggers parallel Restaurant Beta Planning, but
**which figure that refers to remains unconfirmed and planning has NOT been started.** Under
`D-2026-08-06-05` only the producer criterion is binding. **This still needs one sentence from Akio.**

---

## 0a. ✅ (Historical) Batch 17 is closed — 6 of 6 written, 5 of 6 cleared the bar. Closing Mode is working.

**The first batch under Research Layer Closing Mode** (`D-2026-08-07-01`): the objective is no longer
bottle coverage but **minimising unfinished producers at the established standard.** Six 2-bottle
producers — **Domaine du Comte Liger-Bélair, Louis Liger Leblanc, Domaine Georges & Christophe
Roumier, Château Cheval Blanc, FUTO, Joseph Phelps** — at **2 concurrent agents**, Opus / Medium.
**No cache existed for any of the six.** Coverage **575 → 587 / 704 (81.7% → 83.4%)** across **102
dossiers**. Remaining: **80 producers / 117 bottles**. Binding producer criterion: **102 / 182
(56.0%)**.

✅ **Cleared: 5.** Cheval Blanc ~88% / High, Joseph Phelps ~86% / High, Roumier ~85% / High, Comte
Liger-Bélair ~82% / High, FUTO ~78% / Medium-High.
🔴 **Sub-bar: 1.** Louis Liger Leblanc ~48% / Medium-Low — **absence proved on five register paths,
each with a positive control. Not padded.**

✅ **5/6 is the best clear rate since Batch 14, against this document's own standing warning that a
value-ordered 2-bottle batch should be expected to clear at ~2/6.** The lever was the one Batch 16
identified: **profiles were mixed deliberately** (Burgundy ×3 / Bordeaux ×1 / New World ×2) rather
than drawn off the top of the value list. **That prediction method is now confirmed twice and should
be used to shape Phase 18.**

### 🔴 The findings that should shape Phase 18

🔴🔴 **① The problem has moved upstream a third time — to the field every other check is keyed on.**
Batch 15 = canonical's **values** wrong on rows the pipeline calls correct. Batch 16 = the
**producer's own material** self-contradictory. **Batch 17 = canonical is wrong about *who the
producer is*.** Three of six producers carry a canonical producer string with **no evidence path in
any producer, registry or certification source** (`CDX-40`), and **one is fabricated outright**
(`CDX-39`): `Louis Liger-Belair`, disproved three ways, currently holding **two bottles / $540 under
an unrelated famous domaine's name** at `confidence 0.0`. 🔴 **Consequence for method: verifying
values against the producer presumes you have the right producer. That presumption is now measured
at 3 failures in 6.** `CDX-38` names the shape — a *source-string-orphaned record*, neither gap nor
conflict — and gives a **cheap canonical-wide detection recipe** that needs no research.

🔴 **② A surname is not a producer key, and neither is a domain.** `CDX-43`: **`domaine-roumier.fr`
belongs to Domaine *Laurent* Roumier**, not to the subject of the OBP rows — **the most natural
search string returns the wrong producer.** Scale measured: **11 `Roumier` entities, 6 wine producers
in one village, 3 on one street**; **8 `Liger-Belair` legal persons.** And Comte Liger-Bélair's
website is **published by a different legal person than the one that makes the wine** (négoce SAS vs
viticulture SCEA). **Only the legal operator separates them.**

⚠️ **③ `CDX-30` narrows rather than widens — it is not a base rate.** Two new forms appeared (Cheval
Blanc: undated pages contradicting dated ones, root cause = **no basis year**; FUTO: **the producer
deleted its own primary data**, loss along the time axis of one URL). But **Joseph Phelps is a clean
negative** — extraction and visible-face rendering agree exactly. ✅ **Test it per producer; do not
assume it.** ⚠️ And the statutory layer is not exempt: **INAO's own Saint-Émilion cahier des charges
cites the wrong SIQO.**

🔴 **④ A whole evidence class is closed. TTB COLA is CAPTCHA-gated**, confirmed by **three
independent agents** (`CDX-46`), with CA SOS at 403 and CA ABC unreachable. The measured cost: FUTO's
**legal entity, permit number and premises address are all unknown.** **No agent bypassed it**;
everything was recorded as *not retrieved*, never *not registered*. **Any Phase 18 producer needing
label verification from COLA should be expected to fail that route** — budget the estate's own bottle
shots instead.

### 🔴🔴 ONE RULING REQUIRED FROM AKIO — it did not exist before Batch 17

**`CDX-45`: Joseph Phelps's `/terms/` forbids "data mining, robots" while its `robots.txt` allows
everything** with `Crawl-delay: 10` (honoured). **`D-2026-08-06-12` makes a `robots.txt` `Disallow`
binding and says nothing about a ToS stricter than the machine-readable directive.** The text was
quoted as data and never acted on. ⚠️ **This is boilerplate on many estate sites, so it will recur —
and the Chiquet precedent shows the cost of the strict reading is roughly one dossier at ~55%.**

### Recommended Phase 18

**Selection stays on `D-2026-08-07-02`'s stated priority, with profile mixing as the explicit lever**
(confirmed twice now). Six producers, 2 concurrent, Opus / Medium.

🔴 **`Pascal Cotat` + `François Cotat` are owed and must run as a pair, never split** — deferred from
Phase 17 on availability and value, but the surname distinction has to be drawn **once, with both
sets of evidence in hand** (the `CDX-34` / `CDX-43` lesson, now twice reinforced).

**A profile-mixed six worth considering:** the **Cotat pair** (Sancerre, low availability — expect
sub-bar, accept it) + **Kistler Vineyards** and **Soter** or **Dunn** (New World, the profile that
clears) + **Philipponnat** (Champagne, publishes technical material, `Clos des Goisses`) +
**Domaine Hubert Lamy** ($3,780, publishes haute-densité data). ⚠️ **Expect ~4/6, not 5/6** — the
Cotat pair is deliberately drawn from the profile that fails.

⚠️ **Remaining tier note:** 80 producers / 117 bottles. **The 2-bottle tier still has depth**, so
Phase 19 will not yet face the 1-bottle tail; the tie-break in `D-2026-08-07-02` holds unchanged.

📈 **Bottle coverage is 83.4%; the binding producer criterion is 56.0% — the two still diverge by 27
points.** 🔴 **The Restaurant Beta trigger question is UNCHANGED and still unanswered**: Akio has
stated that Research >80% triggers parallel Restaurant Beta Planning, but **which figure that refers
to remains unconfirmed and planning has NOT been started.** Under `D-2026-08-06-05` only the producer
criterion is binding. **This still needs one sentence from Akio.**

---

## 0a. ✅ (Historical) Batch 16 is closed — 6 of 6 written, 4 of 6 cleared the bar, all four High.

**The 3-bottle tier's last six**, approved explicitly by Akio (`D-2026-08-06-11`): **René Geoffroy,
Paul Pillot, Gaston Chiquet, Darioush, Eyrie Vineyards, Kazumi**. Run at **2 concurrent agents**,
Opus / Medium effort. **No cache existed for any of the six** — all were full research passes.
Coverage **557 → 575 / 704 (79.1% → 81.7%)** across **96 dossiers**. Remaining: **86 producers /
129 bottles**. Binding producer criterion: **96 / 182 (52.7%)**.

✅ **Cleared: 4.** Kazumi ~86% / High, René Geoffroy ~86% / High, Darioush ~85% / High,
Eyrie Vineyards ~80% / High.
🔴 **Sub-bar: 2.** Gaston Chiquet ~55% / Low-Medium, Paul Pillot ~52% / Low-Medium — **different
causes, and neither was padded.**

✅ **This document predicted "a similar or worse clear rate than Batch 15". That was wrong** — 2/6
became 4/6. **The driver is producer profile, not method**: three of the four that cleared are New
World estates publishing per-vintage technical sheets, the same profile that carried Batches 9, 10
and 14. **The warning about grower Champagne and small Burgundy was correct** — both sub-bar dossiers
came from that half. Full detail in `CURRENT_STATE.md` §"Batch 16 notes".

✅ **Both of Batch 15's escalated rulings are now closed by Akio** — `D-2026-08-06-12` (producer
`robots.txt` `Disallow` is binding) and `D-2026-08-06-13` (a founder's social feed is supporting
context only). 🔴 **No Akio ruling is outstanding on the Research Layer.**

### 🔴 The findings that should shape Phase 17

🔴🔴 **① The producer's own domain is not a single source of truth.** Batch 15 showed canonical can
be wrong on rows the pipeline calls correct. **Batch 16 goes one layer upstream: four of six
producers contradict *themselves* in their own official material.** The sharpest case is
**Darioush** — its fact-sheet PDFs carry **hidden layers holding a different wine's data**, so text
extraction of the Merlot sheet returns `100% Merlot` where **the visible face reads 84% Merlot +
16% Malbec**. Geoffroy carries **7 internal contradictions**; Eyrie's link text names a **retired
cuvée** the PDF does not use; Kazumi serves a **2022 bottle shot on the 2023 page**. Filed as
`CDX-30`. 🔴 **Consequence for method: "verify canonical against the producer" is no longer
sufficient on its own** — a value needs a *retrieval path*, and canonical still has no
provenance-URL + retrieval-date field.

🔴 **② `D-2026-08-06-12` has a measurable price, and Phase 17 will pay it again.** Chiquet's
`Disallow: /` cost a dossier: **zero `✅` sources, ~55%**, while 35 PDFs — including the Spécial Club
fiches techniques and an HVE certificate — were **visible by URL metadata alone**. ~86 producers
remain and some fraction will carry the same directive. **Execution's recommendation, recorded and
not acted on: approach blocked estates directly for materials rather than relax the ruling.**

⚠️ **③ The absence route is now strong enough that a sub-bar dossier is still worth having.**
Chiquet reached the floor-relevant answers **without reading a single producer page** — 🏛 proving
cadastrally that `Vauzelle Terme` is in **Aÿ** (DGFiP commune `51030`, IGN parcel `510300000B1780`,
7,550 m²), and 🏛 that the menu's **Grand Cru / Premier Cru split is legally correct** because the
INAO mention attaches to the **harvest commune, not the producer's address**. **Positive controls
are now standard and they caught a live producer falsehood**: Darioush's blanket "all sites are Fish
Friendly Farming" is **refuted by the FFF register in both directions**.

### Recommended Phase 17

🔴 **The 3-bottle tier is exhausted. Every remaining producer holds 2 bottles or fewer**, so
**selection by restaurant value stops separating candidates** — the tie-break must be **stated
explicitly in the brief** rather than left implicit. This document flagged that this moment was
coming at Kazumi ($605); it has now arrived in full.

**The 2-bottle tier by restaurant value** (from `coverage.py`): **Sylvain Cathiard, Suenen, Soter,
Philipponnat, Pascal Jolivet, Pascal Cotat, Marcel Juge, Marc Hébrart, Louis Liger-Belair,
Leclerc Briant, Kistler Vineyards, Joseph Phelps, Domaine du Comte Liger-Bélair, Domaine Hubert Lamy,
Georges Laval, Emmanuel Brochet, François Cotat, Dunn, Futo, Hudson …** — 86 producers, 129 bottles.

⚠️ **Two selection cautions, from measured Batch 16 outcomes.**
1. 🔴 **Profile predicts the clear rate better than value does.** New World estates with per-vintage
   tech sheets cleared at 3/3 in this batch; grower Champagne and small Burgundy produced both
   failures. **A batch drawn purely from the top of the value list would be Champagne-and-Burgundy
   heavy and should be expected to clear at ~2/6.** Mixing profiles deliberately is the lever.
2. ⚠️ **`Cotat` appears twice (Pascal and François)** — the **same surname-collision shape** as the
   four Chassagne Pillots (`CDX-34`). **Research them in the same batch, or neither**, so the
   distinction is drawn once with both sets of evidence in hand.

📈 **Bottle coverage has crossed 80% (81.7%).** 🔴 **The binding producer criterion is 52.7% — the
two now diverge by 29 points.** Akio has stated that Research >80% triggers parallel **Restaurant
Beta Planning**. ⚠️ **Which figure that trigger refers to is still unconfirmed, and planning has NOT
been started.** Under `D-2026-08-06-05` only the producer criterion is binding. **This needs one
sentence from Akio before the trigger is treated as fired.**

---

## 0a. ⚠️ (Historical) Batch 15 is closed — 6 of 6 written, but only 2 of 6 cleared the bar.

**Six 3-bottle producers, approved explicitly by Akio** (`D-2026-08-06-09`): **Eric Rodez,
Lignier-Michelot, Pierre Gonon, Maison Chanterêves, Ultramarine, Robert Moncuit**. Run at
**2 concurrent agents**, Medium effort. **No cache existed for any of the six** — all were full
research passes. Coverage **539 → 557 / 704 (76.6% → 79.1%)** across **90 dossiers**. Remaining:
**92 producers / 147 bottles**. Binding producer criterion: **90 / 182 (49.5%)**.

🔴 **Cleared: 2.** Eric Rodez ~72% / Medium-High, Lignier-Michelot ~72% / Medium-High.
🔴 **Sub-bar: 4.** Pierre Gonon ~55% / Medium, Robert Moncuit ~55% / Medium, Ultramarine ~45% / Low,
Maison Chanterêves ~40% / Low.

**This is the first batch since 11 to miss the bar, and the first ever to miss by a majority — and
it is the correct result.** In every case the absence of producer-authored material was **proved**,
not assumed: RDAP over every plausible domain, Internet Archive CDX across full site history,
sitemap enumeration, and explicit `✅` / `📄` source counts. **Nothing was padded.** Under the Phase
15 execution policy a sub-bar dossier is valid when producer-authored material is demonstrably
unavailable. Full detail in `CURRENT_STATE.md` §"Batch 15 notes".

### 🔴 The finding that should shape Phase 16

🔴🔴 **`match_state` is orthogonal to correctness, and the *resolved* rows are the dangerous ones.**
Half this batch's rows arrived already resolved — **Chanterêves 3× `exact` / `confidence 1.0`**,
**Moncuit 3× `alias` / `0.9`** — and **canonical was wrong on two of them**. The `evidence` array
checks only token-set equality and vintage existence; **nothing validates whether the stored value
is lawful**. `confidence 1.0` means *canonical was matched*, **not** *canonical is correct*.

**The concrete harm is customer-facing.** Canonical's `chantereves-godeaux-2022` stores
`subregion = "Savigny-lès-Beaune Premier Cru"` while its own `classification` says village level.
🏛 INAO lists **`Petits Godeaux`** in the Savigny premier-cru table, and the 🏛 DGFiP cadastre for
commune **21590** holds **`LES GODEAUX` and `PETIT GODEAUX` as two distinct lieux-dits**. **The menu
is right and canonical is wrong: a $280 village wine presents to a guest as Premier Cru.**

🔴 **And the second harm is provenance.** Moncuit's canonical body text maps **verbatim** onto the US
importer **Grand Cru Selections** and **contradicts the estate's own archived material** (canonical:
350L oak, full malo; the estate: `cuves inox thermo-régulées`, dosages 12 / 4 / 8 g/L, barrels never
mentioned). **Canonical has no provenance or source-layer field**, so importer marketing copy and
producer statement carry equal weight — and the importer won.

⚠️ **Corollary: the measured conflict rate is a FLOOR.** Gonon's canonical record asserts
`aging: "18 months barrel"`, `grapes: ["Syrah 100%"]` and a "quartzite" terroir **with no verifiable
source and no producer counterpart to contradict it**. Every `CDX-5` found to date was detectable
*because* a producer statement disagreed. **That is a sampling bias, not an estimate.**

### 🔴🔴 TWO RULINGS REQUIRED FROM AKIO BEFORE PHASE 16 BRIEFS ARE WRITTEN

1. 🔴 **Producer `robots.txt` that disallows AI agents by name.** Ultramarine's `robots.txt`
   (Cloudflare Managed) **disallows ClaudeBot and GPTBot** and declares
   `Content-Signal: search=yes, ai-train=no, use=reference`. The agent logged it as **data**, stayed
   within reference scope and did **no bulk transcription** — but **the `Disallow` directive was not
   honoured**. First occurrence in the Research Layer; ~92 producers remain and some fraction will
   carry the same directive. **Ruling needed:** honour `Disallow` and mark the producer
   *unreachable*, or treat `Content-Signal: use=reference` as governing. **Not decided
   unilaterally.**
2. ⚠️ **Does a founder's social feed count as producer-authored material?** Tomoko Kuriyama's X
   account (~7.9K posts) is the single highest-value route to lift Chanterêves out of Low, and it is
   **JS-gated rather than absent**. Same question will recur for other small producers who have
   abandoned their websites in favour of social accounts. **Not pursued pending a ruling.**

### Recommended Phase 16

**The 3-bottle tier has exactly six producers left, and the 2-bottle tier begins immediately after.**
By restaurant value: **René Geoffroy** ($1,015), **Paul Pillot** ($1,015), **Gaston Chiquet** ($945),
**Darioush** ($930), **Eyrie Vineyards** ($805), **Kazumi** ($605).

⚠️ **Expect a similar or worse clear rate than Batch 15.** Three of the six are grower Champagne
(Geoffroy, Chiquet) or a small Burgundy domaine (Pillot) — the profile that produced four sub-bar
dossiers this batch. **No cache exists for any of the six.** Two are unusual and worth flagging in
advance: **Darioush** is the producer whose `'Signature,'` rows collide with Chappellet's designation
(the producer-scope label-token problem recorded in the Chappellet dossier), and **Kazumi** is the
lowest-value producer in the tier at $605 — the point at which selection-by-value stops separating
candidates and the tie-break should be stated explicitly.

📈 **Bottle coverage crosses 80% mid-Batch-16** (it is 79.1% now; ~7 bottles short). 🔴 **The
producer criterion will still be near half (~53%).** Akio has stated that Research >80% triggers
parallel **Restaurant Beta Planning** — **confirm which of the two figures is meant** before that
trigger fires, because they differ by ~27 points and only the producer criterion is binding under
`D-2026-08-06-05`.

---

## 0a. ✅ (Historical) Batch 14 — closed, 6 of 6. Batch 13's remainder is done.

**Batch 14 ran the four producers Batch 13 had left, plus two added on restaurant value**
(`D-2026-08-06-07`): **Dom Pérignon, Turley, Dominus Estate, Chappellet, Château-Figeac,
Promontory**. Coverage **521 → 539 / 704 (74.0% → 76.6%)** across **84 dossiers**.
Remaining: **98 producers / 165 bottles**. Binding producer criterion: **84 / 182 (46.2%)**.

**All six cleared the bar** — Chappellet ~85% (High), Turley ~80% (High), Dominus ~80%
(Medium-High), Promontory ~80% (Medium-High), Dom Pérignon ~78% (Medium-High), Figeac ~75%
(Medium-High). **Zero sub-bar dossiers**, the fourth such batch after 4, 10 and 12. Run at
**3 concurrent agents** throughout, per `D-2026-08-06-06` §4.

✅ **The Batch 9 precedent held a third time and is now a measured pattern, not a prediction.**
Dom Pérignon (28 MB / 449 files) and Turley (2.4 MB / 14 files) were written from their existing
caches with **no research sweep**. Turley is the sharper case: `page_trade-assets.html`, already on
disk, held the URLs of the official tech-sheet PDFs for the **exact 2023 vintages on the menu**.
**A spend-limit stop costs the writing pass, not the research.** Four new caches were built
(`dominus-estate` 131 files / 54 MB, `chappellet` 85 / 13 MB, `chateau-figeac` 74, `promontory` 51)
so the same is true next time.

### 🔴 The finding that should shape Phase 15

🔴🔴 **The `label = null` handling produces two opposite failures, and Batch 14 caught the second
one.** Batch 12 measured the matcher **over-proposing** on `label = null` rows — 152 rows given a
cuvée anyway, 147 marked `exact`, always the grand vin. **Promontory is the inverse.** Canonical's
record has `producer == name == "Promontory"` (the `CDX-18` collision), so producer agreement alone
collapses the candidate set to **exactly one correct record** — and the matcher still returned
`cuvee: null` / `unresolved` / `confidence 0.0` on all three rows. **Same input condition, opposite
outcome.** Dom Pérignon is a third variant: `_parts` correctly yields `label: null` / `style: brut`,
yet `normalized_cuvee` becomes `"Brut"` and the matcher then searches canonical cuvées for a
**style token**. 🔴 **These are one defect with three faces, not three defects — and no amount of
canonical repair addresses any of them.**

### Findings banked from Batch 14

1. 🔴 **The inverse-of-`CDX-1` shape is confirmed a second time, and worse than at Krug.**
   Dom Pérignon's intake evidence claims *"canonical キュヴェ **2 件**"*; canonical holds **15**,
   including `dom-perignon-2015`, `dom-perignon-2013` and `dom-perignon-p2-2003` — **the
   exactly-right target for every one of the three rows.** All three sit at `unresolved` /
   `confidence 0.0`. ⚠️ **This is not a gap and the remedy is the opposite one: treating it as a
   gap would create duplicates.** ✅ Counter-case in the same batch — Dominus' *"1 件"* claim was
   verified **true**, so the evidence string is not uniformly wrong and must be checked per producer.
2. ✅🔴 **`3f-10` now has four independent confirmations, and each arrived by a different route.**
   Ridge (`ESTATE` is a real front-label designation the winery defines) → Turley (`'Estate,'` sits
   in the same quoted vineyard-name slot as `"HAYNE VINEYARD"`; the label prints `TURLEY ESTATE`) →
   Chappellet (`Signature` **is** the official product name, made permanent in 1984, but **the word
   is not printed on the label** — what is printed is Donn Chappellet's gold autograph) → Dominus
   (`Proprietary Blend` **is** a `CDX-15` instance, but for the **inverse reason** from Ridge: at
   95/95/87% Cabernet a varietal designation **would** have been lawful under 27 CFR §4.23(b), and
   the estate simply declines to name the grape; Ridge Geyserville at 71/19/8/2 legally could not).
   🔴 **Pattern existence remains no evidence at all. Test every row on its own label.**
3. 🔴 **Three of the six rows-groups were deliberately left unresolved, and that is the correct
   output.** Dominus (Napanook and Dominus **both** print `napa valley red wine` **and**
   `estate bottled`, same vineyard, same appellation, same harvest dates), Figeac (Petit-Figeac
   2018 / La Grange Neuve de Figeac 2009 sit in the same AOC), Promontory (`CDX-15` left undecided
   because the front label has not been read). ⚠️ **In each case circumstantial evidence pointed at
   the grand vin and was refused as circumstantial.** This is the Batch 12 defect being avoided by
   hand — which is precisely why the fix has to move into the matcher.
4. ✅ **Batch 12's second-wine measurement replicated exactly.** `Petit-Figeac`, `Petit Figeac` and
   `Grange Neuve` return **0 hits across all 704 rows at both layers** — as all 13 Bordeaux
   second-wine names did. And `_parts.label` is `null` on **60 of 60** rows in
   `FRANCE | RED > BORDEAUX`: **section-wide structure, not row defects.**
5. 🔴 **Statutory questions were settled by enumerating the statute, not by assertion.**
   `Pritchard Hill` is **not an AVA** — the string `Pritchard` appears **0 times** across all
   **288 sections of 27 CFR Part 9**, enumerated mechanically from the eCFR title-27 structure API.
   Figeac's 2022 promotion to `Premier Grand Cru Classé "A"` **cannot be backdated**: *arrêté du
   15 décembre 2022* art. 2 applies *«à compter de la récolte 2022»*, so **none of the 2018 / 2010 /
   2009 bottles can carry it** — and four different official wordings of the rank were recorded
   (Légifrance / INAO / ODG / the estate), which is `CDX-25` holding.
   ⚠️ **This brief supplied two wrong CFR citations** (St. Helena and Howell Mountain) and the agent
   caught both against eCFR — §9.149 and §9.94, not §9.150 and §9.36. **Verify, do not inherit.**
6. 🔴 **A new canonical vocabulary gap, larger than a missing producer.** `Zinfandel` appears in
   **zero `grapes` arrays across all 928 records.** Promoting Turley means adding a **grape
   category**, not a producer — the same shape as `CDX-17`'s missing Oregon.
7. 🔴 **Producer-published data is not automatically reliable, and two producers proved it
   differently.** Chappellet's own product pages carry **wrong-vintage prose** — the 2022 Signature
   page's growing-season text describes **2020**, the 2022 Pritchard Hill page describes **2019** and
   quotes a 2019 review. **Any pipeline scraping product pages instead of the wine-notes PDFs
   ingests wrong-vintage facts as truth.** Separately, Dominus' own tech sheets **duplicate figures
   across different wines** (`DOM_2020` and `NK_2020` both 1,600 cases; `NK_2021` and `Othello-2021`
   both 3,000), so tech-sheet ingestion needs a cross-wine duplicate check.
8. ⚠️ **Load-bearing negatives, stated in neither direction.** Dom Pérignon: Agence Bio
   `datePremierEngagement 2020-10-15`, registered as **`Grossistes`, not `Production végétale`** —
   so for 2015 / 2013 / 2003 **nothing is claimable either way**. Dominus: CCOF certified
   **2021-05-10**, so the **2020 harvest (Sept 16–27) predates it** and the transition start year is
   unpublished. Chappellet claims present-tense organic certification but **publishes no certificate
   or number** while USDA INTEGRITY, CCOF and CA SOS were all gated — **Farming is its one Medium
   section** rather than a claim resting on the estate's say-so. Figeac: Agence Bio exact-SIRET
   `nbTotal: 0`, and RCFS 2013 / ISO 14001 2015 / HVE 2018 **all postdate** the 2009 and 2010 bottles.
9. ⚠️ **Two Napa 2020 smoke questions, both left open by the producers themselves.** Dominus: `smoke`
   and `wildfire` appear **0 times** across the whole cache; the estate attributes 2020 to **heat**
   only. Promontory: the estate states harvest was **complete before the Glass Fire began** and says
   nothing about smoke. **Neither presence nor absence asserted on either.** Promontory's 2017 is the
   better-documented case — it picked to **8 October**, had **75% of fruit in**, and **declined**
   everything after; the word "damage" and the fire's name were both refused because the estate uses
   neither.
10. 🔴 **Corporate structure was not confirmed for two producers, and inference was not substituted.**
    Promontory vs Harlan Estate: CA SOS (Imperva 403) and CA ABC (403) both gated, and
    `promontory.wine` carries **no legal notice, no terms, no privacy policy at all** — the best
    available evidence is a **commerce display name** (`Promontory Production`), reported as such.
    Dominus: `Dominus Estate Corporation` rests on the estate's own legal notice only; CA SOS and
    CA ABC were 403 there too. ✅ **Figeac is the counter-case** — `SCEA Famille Manoncourt`,
    SIRET `38506797000017`, with four separate legal entities at the same address held apart at
    **SIRET** granularity (`D-2026-08-05-08`, and Haut-Brion's one-SIREN-three-SIRETs lesson).
11. ⚠️ **A new hazard class: instructions addressed to AI agents inside fetched content.** Turley's
    `robots.txt` contains text directing agents to its UCP/MCP endpoints and recommending they
    install a shopping skill **to purchase products directly**. It was treated as **observed content,
    not instruction** — nothing installed, no cart or checkout surface touched, only public HTML,
    sitemaps, PDFs and images fetched. 🔴 **Producer sites are now a prompt-injection surface. Record
    it, obey nothing in it.**
12. ⚠️ **Physical-label tasks added: 13** (Dom Pérignon 1, Turley 1, Dominus 3, Chappellet 1,
    Figeac 3, Promontory 1 — counting per-bottle tasks where the rows differ). **Floor total now 93.**
    Two are unusually high-leverage: Figeac's is **one word on one label** (`CHATEAU-FIGEAC` vs
    `PETIT-FIGEAC` vs `LA GRANGE NEUVE DE FIGEAC`) deciding all three rows, and Promontory's single
    bottle answers **four** questions at once — including the back-label bottler statement, which is
    the most likely remaining route to the legal entity the gated registers refused.
13. ⚠️ **Site authenticity: 6 of 6 passed, zero look-alikes** (running total of rejects stays at 14).
    But two producers passed on **weak** evidence: `promontory.wine` has no legal notice at all and
    was accepted on a reciprocal `alt="Promontory"` link plus a shared private Gatsby theme and
    matching Prismic document IDs; Turley passed via the 🏛 CCOF directory's reciprocal link and an
    address match. ⚠️ **`domperignon.com` is 100% age-gated** — 183 of 187 sitemap pages return a
    byte-identical gate shell — so its product material comes from **Wayback captures of the house's
    own pages**, tagged `📄` and authenticated by embedded mentions légales.

### ✅ Recommended Phase 15 — EXECUTED as Batch 15 (`D-2026-08-06-09`). See §0.

> ⚠️ **The prediction below was half right and is worth keeping for calibration.** It predicted the
> sub-bar rate would rise — it did, to **4 of 6**, the worst in the project's history. But it framed
> the risk as *publishing depth*, which is independent of *match state*; in the event, the batch's
> most serious finding came from the rows that were **already resolved**, not from the thin ones.
> **Ultramarine's absence was correctly anticipated.**

**Twelve producers remain in the 3-bottle tier and the 2-bottle tier begins immediately after.**
The bottle curve is flat; the **producer** criterion is what moves. On the standing selection
priority the strongest six are **Eric Rodez** ($2,160), **Lignier-Michelot** ($1,950), **Pierre
Gonon** ($1,860), **Maison Chanterêves** ($1,800), **Ultramarine** ($1,560) and **Robert Moncuit**
($1,255) — five of six are grower Champagne or Burgundy/Rhône domaines, i.e. **the Roulot / Niellon
publishing profile**, so expect the sub-bar rate to rise for the first time since Batch 11.
⚠️ **Ultramarine in particular** is a very small California producer and may have no site at all;
prove the absence rather than padding. **No cache exists for any of the twelve.**

---

## 0b. 🗄️ Superseded — Batch 13's stop point (kept for the resume precedent)

**Stopped 2026-08-06 by a monthly spend limit, not by a finding.** Commit `ebb65cb`.
**All four producers listed below were completed in Batch 14** (`D-2026-08-06-07`).
Coverage **515 → 521 / 704 (73.2% → 74.0%)**; dossiers **76 → 78**; producer criterion
**76/182 → 78/182 (41.8% → 42.9%)**. Remaining: **104 producers / 183 bottles**.

Batch 13 is the first batch run under `D-2026-08-06-06` — 3 concurrent agents, defects recorded
in one line and filed to [`CODEX_TASKS.md`](CODEX_TASKS.md), never investigated.

| Producer | State | Cache | Resume cost |
|---|---|---|---|
| **Krug** | ✅ `reached_70: YES (~86%)` / High | 15 MB | — |
| **Ridge Vineyards** | ✅ `reached_70: YES (~85%)` / High | 9.1 MB | — |
| **Dom Pérignon** | 🔴 no dossier | **28 MB / 449 files** — legal notice, INAO CDC PDF, TTB, Agence Bio, Biodyvin, Demeter, LVMH, Wayback | **writing pass only** |
| **Turley** | 🔴 no dossier | **2.4 MB / 14 files** — site, sitemaps, robots, legal/terms (authenticity check underway) | **writing pass + a research sweep** |
| **Dominus Estate** | 🔴 no dossier | **none** — died before its first fetch | full |
| **Chappellet** | ⚪ not started | — | full |

✅ **The Batch 9 precedent holds again and is now confirmed twice: a spend-limit stop costs the
writing pass, not the research.** Dom Pérignon in particular is nearly a pure writing task — its
cache already contains the authenticity evidence, the statutory sources and the archive captures.
**Do not re-run its research sweep. Leave the caches byte-intact and write from them**, filling only
genuine gaps, exactly as Batch 9 did for Hundred Acre / Abreu / Bergström.

⚠️ **`research/producers/_sources/` is gitignored** (`D-2026-08-05-02`), so these caches exist **only
in this working copy**. They are not recoverable from git if deleted.

**Resume order**: Dom Pérignon (cheapest, highest ready-state) → Turley → Dominus Estate →
Chappellet.

### Findings already banked from the two that closed

1. 🔴 **A new matcher shape, and it is the inverse of `CDX-1`: the candidate set handed to the
   matcher is smaller than canonical.** Krug's intake evidence asserts *"'Krug' の canonical キュヴェ
   **2 件**"*; canonical actually holds **13** records with `producer == "Krug"`, **including
   `krug-grande-cuvee-171` / `-172` / `-173` with the correct base years already stored.** All three
   OBP rows therefore sit at `cuvee_state: unresolved` / `confidence 0.0` **against records that
   exist and are correct**. `CDX-1` is an override on *absent* evidence; this is a failure to see
   evidence that is present. Filed under `### Batch 13 additions`; not investigated further.
2. ✅ **`CDX-8`'s missing surrogate key already exists physically.** Krug publishes the **Krug iD**,
   *"un code à six chiffres apposé sur la contre-étiquette de chaque bouteille"*, since 2011 — and
   states the Édition number *"corresponds to the number of years in the House of Krug the founder's
   dream has been re-created"*, assigned from 2016 and printed on the label. Base vintages settled
   from the house's own Champagne Notes: **173 = 2017, 172 = 2016, 171 = 2015**. Any `V-1`
   adjudication now has a producer-authored identifier to point at.
3. 🔴 **`CDX-5` held again — 7 of 21 verifiable stored claims fail, and the failures are in *typed*
   fields.** Krug canonical asserts `dosage: "6 g/L"` where the house publishes **no dosage figure at
   all** (`g/L` = 0 hits); `No MLF` where the house says malolactic *"n'est pas provoquée. Toutefois,
   si celle-ci se produit naturellement, elle n'est pas interrompue"*; `minimum 6 years on lees`
   against the house's `sept années au minimum`; `45 lieux-dits` (0 hits); `9–11°C` against the
   official `9 et 12°C`; `Pinot Meunier` where both the house and INAO write `Meunier`. **Base years,
   grape splits, wine counts and oldest-reserve years all passed** — the failures cluster in exactly
   the fields floor staff quote.
4. ✅🔴 **`NEXT_ACTIONS.md` §3f-10 is confirmed by a worked example — pattern existence is not
   evidence.** Three Ridge rows looked like `CDX-15` "category word printed as a cuvée name"
   candidates. **Only one is.** Ridge publishes its own label grammar: **`ESTATE` is a real
   front-label designation the winery itself defines** (100% owned/leased land, same AVA as the
   winery), and **Ridge added `VINEYARD` to the Geyserville front label at the 2024 vintage
   specifically**, in its own words *"to differentiate the historic Geyserville Vineyard from the town
   of Geyserville"* — so on that row **the menu is the accurate side**. Only `Proprietary Blend`
   (absent from label and site; 71/19/8/2, no variety ≥75%) is an instance.
5. ⚠️ **A disambiguation trap on Ridge row 1.** Ridge ships **two** 2023 Santa Cruz Mountains
   Cabernets — `Estate Cabernet Sauvignon` (estate fruit, "Organically Grown") and a **revived**
   `Santa Cruz Mountains Cabernet Sauvignon` (purchased fruit, **no** organic claim). The menu string
   contains both names; **only the word `Estate` separates them.** Blend is **exactly 75% CS** —
   27 CFR §4.23(b) met at the threshold, with no margin.
6. ⚠️ **Krug's farming is a load-bearing negative.** The house **never** says organic or biodynamic
   (0 hits for `biodynam` / `agriculture biologique` / `Demeter` / `Ecocert` / `HVE` / `Terra Vitis`);
   its own term is `viticulture durable`. Agence Bio returns an **exact-SIRET positive** on the MHCS
   siège — but scoped `Préparation / Distribution / Importation` with **no `Production`**, engaged
   **2022-07-02**, i.e. *after* all three base harvests. **Nothing may be said in either direction.**
   Ridge is the opposite case and unusually strong: **USDA NOP certificate `23-0793`**, initial
   effective **2011-09-03**, certifier Organic Certifiers, hosted on the producer's own domain —
   **all three OBP vintages verified inside the certified window, per bottle.**
7. ⚠️ **Two physical-label tasks added (floor total now 80).** Krug: `Brut` appears **0 times** across
   every official page and the 172 Champagne Notes while OBP prints it — **explicitly not called a
   menu defect**, because the label's statutory sugar declaration is unverified. Ridge: no back label
   obtained, and Ridge's back label is this producer's signature artefact (ingredient list since 2011)
   — needed for the SO₂ wording, `ESTATE BOTTLED` presence, and the allergen statement.
8. ⚠️ **TTB COLA was CAPTCHA-gated again** (`bobcmn` / `TSPD_101`). Recorded as gated; **no bypass
   attempted**; not treated as evidence of absence. Availability remains unstable, as in Batches 9–10.

---

## 1. ✅ Batch 12 is closed — 8 of 8. The Bordeaux block is done.

**Batch 12 ran the Bordeaux block as one dedicated batch**, which is what §2 below had proposed and
held pending instruction since Batch 5. Coverage **468 → 515 / 704 bottles (66.5% → 73.2%)** across
**76 dossiers**. Remaining: **106 producers / 189 bottles**. The **+47-bottle estimate was exact**.

**All eight cleared the bar and all eight are Confidence High** — Margaux, d'Yquem, Mouton
Rothschild, Latour, Haut-Brion, Giscours, Cos d'Estournel ~88%, Palmer ~85%. Second batch since
Batch 4 with no sub-bar dossier; **largest single-batch gain since Batch 5**.

⚙️ **Run at 8 concurrent agents, up from Batches 10–11's maximum of 2.** One producer per agent, no
shared state, no cross-reading. It held: no contamination, and **three agents independently
converged on the same pipeline defect from three different angles** — corroboration a serial run
could not have produced. **Higher parallelism is validated for independent producer research.**

### 🔴 The finding that should change what runs next

**It is a pipeline defect, not a data defect, and it is the first one this workstream has found that
no amount of canonical repair can fix.**

The OBP Bordeaux section prints the **appellation** where other sections print a cuvée. The intake
parser detects this correctly — `_parts.label` is `null` on **69 of 69** Bordeaux rows and **292 of
704** corpus-wide. **Then the matcher proposes a cuvée anyway, on 152 of those rows, and marks 147
of them `cuvee_state: exact`** — a 96.7% unhedged override, with `source_quality_flags` empty on
every affected row so nothing warns a reviewer.

🔴 **And the proposed cuvée is the grand vin.** Giscours' `normalized_cuvee` is `Margaux`; its
`proposed_canonical_cuvee` is **`Château Giscours`**. **The matcher silently resolves
grand-vin-versus-second-wine in favour of the grand vin, on zero evidence** — for rows where every
château in the block bottles a second wine in the same appellation at a fraction of the price.
Two estates make it acute: **Latour's third wine is `Le Pauillac de Château Latour`** (the cuvée
name *is* the appellation, and the château states it was made for restaurants first) and
**Margaux's third wine is `Margaux du Château Margaux`.**

Consequences worth stating where match states are consumed:

- **`exact` is not a stronger identification than `unresolved` here.** All six Haut-Brion rows are
  `producer_state: exact` **and** `cuvee_state: exact`; only `vintage_state` differs. The two rows at
  `confidence 1.0` matched their cuvée on the **same false token-set claim** as the four
  `unresolved` ones.
- **The store layer then collapses the rows into one shell keyed without vintage**, destroying price
  and vintage: Haut-Brion **$14,940 in one shell**; Yquem **six vintages and three prices in one**;
  Cos **merges a WHITE $680 and a RED $900 and discards the $900**. 141 of 1047 shells are
  multi-line. Fifth-plus instance of the intake↔store divergence, and the first where the discarded
  axis had **already been flagged upstream**.

### ✅ Next — decided. Research runs to completion; engineering defects go to Codex

🔴 **`D-2026-08-06-06` (2026-08-06, Akio) closes the three-way choice below.** **Producer Research
continues and is the highest priority.** It does **not** pause for matcher work, canonical cleanup or
repository-wide investigation. **Shape B and Shape C are deferred.** Every pipeline, matcher, mapping
and canonical defect not required to finish the dossier in hand is now filed in
[`CODEX_TASKS.md`](CODEX_TASKS.md) — **25 tasks, all already measured** — and research neither studies
them further nor waits on them.

Two operating changes come with it: **concurrency is capped at 3 agents (prefer 2–3)**, reversing
`D-2026-08-06-03`'s figure of 8; and **the per-batch approval gate is lifted** for research itself.
Canonical writes, `REGISTER.md` adjudication, remote git operations and raising concurrency above 3
still require Akio.

**Selection is now driven by producer count, not bottle count.** Under `D-2026-08-06-05` criterion 1
the binding number is **76 / 182 producers (41.8%)**, and a 1-bottle producer closes it exactly as
much as a 3-bottle one.

*The three options are retained below because the reasoning is still the record of why Shape C was
the strongest alternative.*

**Every remaining producer holds 3 bottles or fewer.** A 6-producer batch is **12–18 bottles**
against Batch 12's 47. The curve is now flat by arithmetic. Three options ~~and which one runs is
Akio's call~~ — **decided: option 3**:

1. 🔴 **Shape C is now clearly the highest-value shape, and Batch 12 supplied two cheap,
   measurement-first targets.** (a) The **label-null override** above — 152 rows, already measured,
   needs a decision not a study. (b) **~130 of 928 canonical records (~14%) are not bottles**:
   61 encoding the 1855 classification table (5/14/14/10/18 — the exact official structure), **37
   whose provenance is a third-party critic's reference book** and which carry `type: "Wine"`,
   `color`, `obp_format`, `glassware` and `food_pairings` — **schema-indistinguishable from a
   sellable bottle** — and 35 holding a region or appellation in the `producer` field. **These are
   load-bearing, not inert**: `haut-brion-1855` is a `vintage: "—"` shell that serves as the `_stub`
   supplying cuvée facts to the four vintages that have no record.
2. **`Krug` and `Dom Pérignon`** (3 bottles each) are the *centres* of `V-1` and `V-3`. Worth more
   than 6 bottles if register adjudication is the goal.
3. **A conventional 6-producer batch** from the 3-bottle tier — Ultramarine, Turley, Robert Moncuit,
   Ridge, René Geoffroy, Promontory, Pierre Gonon, Paul Pillot and others. Lowest value per agent-hour
   of the three, but it is the only option that moves the coverage number.

### ⚙️ Workflow fixes Batch 12 earned

1. 🔴 **The batch brief must state the intake artifact's absolute path.** It lives **outside the
   repo** at `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json` (704 rows, the
   `coverage.py` source). **Four of eight agents independently reported the intake flags and match
   states as non-existent**, each having defaulted to the store layer's separate `flags` field
   inside the repo. All four were corrected; the fault was the briefing's, not theirs.
2. **The `source_quality_flags` vocabulary is real** — 11 tokens over 704 rows. Two are nearly
   Batch 12's alone: **all 6 `format_in_name` rows are d'Yquem**, **2 of 3 `section_colour_conflict`
   rows are Cos d'Estournel**. Quote it rather than re-deriving it.
3. 🔴 **Never assert a candidate official domain in a brief.** Batch 11 caught the orchestrator
   supplying `vilmart.fr`; Batch 12 found a worse shape — **`mouton-rothschild.com` redirects to
   `chateau-darmailhac.com`, a sibling château owned by the same group.** Genuine owner, wrong
   estate, and it would have passed a naive authenticity check.
4. 🔴 **`D-2026-08-05-08` needs restating at SIRET granularity.** `Château Haut-Brion`,
   `La Mission Haut-Brion` and `La Tour Haut-Brion` are **three SIRETs of one SIREN** (`572179026`).
   **SIREN separation fails**, though it works for Quintus and Les Carmes.
5. ⚠️ **The §2c INAO trap corrupts enumerations, not just numerals.** The in-force AOC Margaux CDC
   (homologué 2023-03-31, JORF 2023-04-05) lists **four** communes; the five-commune reading is a
   **PNO strikethrough extraction artifact** — the deleted `Cantenac` survives text extraction, and
   🏛 `geo.api.gouv.fr/communes/33091` now returns **404**.

---

## 1b. ✅ Batch 11 (closed — 6 of 6)

**Batch 10 closed at D-2026-08-05-15; Batch 11 ran and closed at D-2026-08-06-01**, at a maximum of
**2 concurrent agents** throughout, on the six producers proposed here.

Coverage now **468 / 704 bottles (66.5%)** across **68 dossiers**. Remaining: **114 producers /
236 bottles**. The **+24-bottle estimate was exact.**

**Four cleared the bar** — Vilmart & Cie ~85% (High), Anne et Hervé Sigaut ~78% (Medium-High),
Henri Giraud ~76% (Medium), Alvina Pernot ~74% (Medium). **Two are deliberately below it and marked
`awaiting material from the team`** — René & Vincent Dauvissat ~64%, Thierry Allemand ~62%.

✅ **The risk warning written here before the batch was correct, and is now measured.** These six
were flagged as carrying the Roulot / Niellon profile; the batch produced the **first sub-bar
dossiers since Batch 8** — but **two of six, not all six**. The yield held exactly as projected
while the quality dropped. That is the trade the warning described, and it priced correctly.

🔴 **The finding that should change planning: `awaiting material from the team` is too coarse a
status.** Batch 11 found **four new distinct "producer publishes nothing" shapes** on top of Batch
8's three, and they require **different remedies**:

| Shape | Producer | Remedy |
|---|---|---|
| Publishing stopped, site still live (8 pages, 0 fiches) | Henri Giraud | **archive recovery** — worked, and is why the dossier reached 76% |
| Site frozen at vintage 2019; OBP rows are 2022/2023 | Sigaut | **archive gives nothing** — needs the domaine |
| Domain owned but never published (9-byte body) | Alvina Pernot | **procurement only** |
| Domain never registered at all | Thierry Allemand | **procurement only** |
| Agence Bio `Site Officiel` whose `url` is an empty string | Dauvissat | **procurement only** |

→ **Giraud's and Sigaut's material once existed and was published; Dauvissat's and Allemand's never
did.** The first group is recoverable by execution; the second is not. **Shape B's row list should
be re-cut on this axis** rather than on current score.

### 🔴 Next — the 4-bottle tier is now fully exhausted

**Every remaining producer holds 3 bottles or fewer** — Ultramarine, Turley, Robert Moncuit, Ridge
Vineyards, René Geoffroy, Promontory, Pierre Gonon, Paul Pillot, Maison Chanterêves,
Lignier-Michelot, **Krug**, Kazumi, Gaston Chiquet, Figeac, Eyrie Vineyards, Eric Rodez,
Dominus Estate, **Dom Pérignon**, Darioush, Chappellet, and others.

⚠️ **A 6-producer batch from here is 12–18 bottles at best**, against Batch 11's 24 and Batch 5's
44 — and Batch 11 has now demonstrated that the sub-bar rate rises as the tier thins. Three
observations bear on the choice:

1. 🔴 **Canonical's stored values now fail for 13 of 14 producers examined**, and Batch 11 showed
   the failure is **three distinct modes** — *contradicted*, *unsourced*, and *absent as key* — all
   three present inside a single producer. ⚠️ **The one exception sharpens the case rather than
   softening it**: Alvina Pernot's four records are **bare shells** (8 fields absent *as keys*)
   while every row reads `match_state = exact` at `confidence 1.0`. **Shape C remains the
   highest-value shape**, and its first step is measurement, which is cheap.
2. **`Krug` and `Dom Pérignon` sit in the 3-bottle tier and are the *centres* of `V-1` and `V-3`.**
   Researching them would feed the largest unadjudicated register questions directly — worth more
   than their 6 bottles suggest, if register adjudication is the goal. 🔴 **Batch 11 raised the
   stakes on `V-1`**: `allemand-chaillot-nv` proves the 88 `'NV'` records measured in
   `D-2026-08-05-12` are **not** a homogeneous "legitimate non-vintage Champagne" class.
3. 🔴 **Nine look-alike domains were rejected in this batch alone — more than the previous five
   batches combined — and one of them was supplied in the briefing.** `D-2026-08-05-09` must run
   even when the domain looks obvious. This is a standing cost on every future batch and should be
   budgeted as one.

**Which shape to run is Akio's call. Nothing auto-advances.**

### Shape B — repair batch (+0 bottles, lifts 6–8 existing dossiers)

**Ten dossiers now sit below the bar.** Batch 8 added two, and both are **permanently blocked by
absence of any producer-authored text** — no amount of browser rendering will fix them:

| Dossier | Current | Blocker | Fix |
|---|---|---|---|
| **Henri Giraud** | ~76% | 🔴 **house stopped publishing**; all substance recovered from archived own-pages | **archive work** — the route is proven and cheap; highest value in the set |
| **Gosset** | ~35% | cuvée pages JS-rendered | **browser rendering** — still strong value |
| **Mayacamas** | 70%+ | `trade_assets` blocked to scripts | browser rendering → per-vintage data, 6 bottles |
| **DuMOL** | ~45% | two `/about/` sub-pages unread | fetch two pages |
| **Domaine Laroche** | 70%+ | history page JS-rendered | browser rendering |
| **Michel Niellon** | ~60% | 🔴 **no site exists**; Instagram is the only channel | render Instagram captions; query the syndicat |
| **Domaine Roulot** | ~60% | 🔴 **no site exists** (OVH placeholder) | **procurement only** — domaine-authored sheet |
| **Anne et Hervé Sigaut** | ~78% | 🔴 site **frozen at vintage 2019**; OBP rows are 2022/2023 | **procurement only** — archive holds nothing later |
| **René & Vincent Dauvissat** | ~64% | 🔴 **never published**; Agence Bio `Site Officiel` url is an empty string | **procurement only** |
| **Thierry Allemand** | ~62% | 🔴 **no domain has ever been registered** (RDAP 404 / AFNIC NOT_FOUND / Wayback empty) | **procurement only** |
| **Alvina Pernot** | ~74% | 🔴 domain **owned but never published** (9-byte body) | **procurement only** |
| Ganevat / Comtes Lafon / Ramonet / PY Colin-Morey / Caroline Morey / Pierre Girardin | 25–55% | same | **procurement only** |

🔴 **Shape B is now mostly a procurement task, not a research task.** Only the **top five** rows are
recoverable by execution — and 🔴 **Batch 11 changed the axis this table should be cut on.** The
question is not "how low is the score" but **"did the producer's material ever exist in public?"**
Henri Giraud's did and was recovered from archived own-pages; Sigaut's did but stops at 2019;
Dauvissat's, Allemand's and Alvina Pernot's never existed at all. **Score does not predict
recoverability.** **Which shape to run is Akio's call.**

### Shape C — data-integrity sweep (+0 bottles, unblocks the matcher) — 🔴 **now the best-value shape**

Batch 8 surfaced two defects whose **true scope is unknown** and which are cheap to measure:
1. 🔴 **Unsourced and contradicted values in canonical — 13 of 14 producers examined have failed.**
   🔴 **Batch 11 established that this is three distinct failure modes, not one, and found all three
   inside a single producer** (Thierry Allemand): **contradicted** (`vintage: NV` on a Cornas; a
   `Biodynamic` tag against **no certification of any kind**; a Chaillot-subject `description`
   **byte-identical across all five records including both Reynard ones** — the Roederer duplication
   shape recurring in a second producer), **unsourced** (`aging`, `winemaking`, `tasting`,
   `points: 95`, `drinking_window`, vine ages), and **absent as key** (`grapes` missing on both
   Reynard records though present and INAO-correct on the Chaillot ones; `obp_note` present **only**
   on the impossible NV record and absent from all four rows actually on the menu).
   ⚠️ **The one producer that did not fail is the sharpest datapoint**: Alvina Pernot's four records
   are **bare shells** — 8 fields absent *as keys*, so verification was unexecutable on 10 of 10
   fields — **while all four rows read `match_state = exact` at `confidence 1.0`.** **A sweep must
   count empty records as well as wrong ones.**
   What Batch 8 recorded as "unsourced prose in `obp_note`" is broader than that. Batch 10 found the
   same defect in **typed structured fields** — `grapes`, `dosage`, `aging`, `founded_year` — with
   **19 contradicted items across Billecart-Salmon's four records** and **a single false
   `house_style` string duplicated verbatim across all 16 Louis Roederer records**, asserting a
   Demeter certification the producer does not hold and a rosé method the producer explicitly does
   not use. Also found: an **invented parcel name** ("Mont Blanche", Billecart) and **critic scores
   that exist in no official source** (Roederer 96–98 pts, Bachelet-Monnot Vinous).
   **Nobody knows how many records are affected — and the failure rate on every producer actually
   checked is 100%.** Measurement first; `sweep_integrity.py` is the precedent for doing it as a
   read-only, checked-in script.
2. ✅ **The `S-2` quote-mark sweep is done** — `research/canonical_conflicts/sweep_integrity.py`.
   **175 records, not 9.** See §3d-2. What remains is adjudication, not measurement.

✅ **Bordeaux is no longer excluded — it was Batch 12** (Margaux 8, Haut-Brion 6, Latour 6, Mouton
Rothschild 6, Giscours 6, d'Yquem 6, Palmer 5, Cos d'Estournel 4 — **47 bottles, all delivered**).
🔴 **It was the last large block.** Everything outstanding is now 3 bottles per producer or fewer.

## 2. ✅ Bordeaux batch — DONE (Batch 12, 8 producers / 47 bottles)

*Superseded. Retained for the reasoning, which was correct and is now confirmed.*

This section stood from Batch 5 to Batch 11 as **⚪ proposed, explicitly not started**, on the
grounds that Bordeaux grands vins print only the appellation and require `facts.subregion` matching,
so they are more efficient as one dedicated batch than folded into a Burgundy batch one at a time.

✅ **Both halves of that judgement held.** Run as one batch of 8 it produced **+47 bottles at a flat
per-producer cost** and all eight at High confidence. And the appellation-only problem was **not**
`facts.subregion` matching as predicted — it is a **matcher override** (§1), which only became
visible because eight producers with the same row shape were examined together. A one-at-a-time
approach would have surfaced it as eight unrelated oddities.

## 3. 🔴 Review PR #5

`research/producer-layer-batch1-3` is pushed; **PR #5** is open against `main`
(https://github.com/akio-ai/theseus-phase0/pull/5). It carries the Research Layer, the conflict
register, the t-01 workspace, `docs/state/`, and the Batch 4 dossiers.

One sub-decision remains open:

- **Should `research/producers/_sources/` enter history?** It is currently gitignored (the cache is
  several hundred MB of third-party HTML/PDF; one file alone is 76MB). Provenance is preserved as
  URLs in each dossier's `## Sources`.
  → See [`DECISIONS.md`](DECISIONS.md) D-2026-08-05-02. Reversing this later is cheap;
  reversing the opposite choice requires history rewriting.

## 3c. 🔴 Questions raised by Batches 5–7 that research cannot answer

1. 🔴 **Six dossiers are `awaiting material from the team`** — Ganevat (~55%), Comtes Lafon (~45%),
   Ramonet (~35%), Pierre-Yves Colin-Morey (~30%), Caroline Morey (~30%), Pierre Girardin (~25%),
   plus Selosse (~60%) and DuMOL (~45%) partially. **All need an importer technical sheet or a
   working producer site.** This is a procurement task, not a research task.
2. 🔴 **Domaine d'Eugénie's three OBP white bottles cannot be attributed.** The official wine list
   is 11 wines, all Pinot Noir; the estate page claims holdings in Chassagne-Montrachet and
   Meursault but publishes no white cuvées. **Needs a physical label check before canonical
   registration.**
3. 🔴 **Article and colour normalisation in the matcher** — Ramonet stalls at `candidate` on
   canonical `Le Montrachet Grand Cru` vs menu `Montrachet Grand Cru` (leading article) and on
   `Chassagne-Montrachet Blanc` vs `Chassagne-Montrachet` (colour word in the name). The first is
   the same family as Batch 4's `Clos de Roi` / `Clos du Roi`; the second is solvable from the OBP
   section. **Matcher fix, not a canonical addition.**
4. 🔴 **Accent variants split one cuvée into two canonical records** — Gosset carries both
   `Célébris …` and `Celebris Vintage`, which is what stalls the two OBP Celebris rows. Same shape
   as **C-1**.
5. 🔴 **Quote marks are embedded in 9 canonical cuvée names** across Batches 5–7 (7 double-quoted,
   2 single-quoted). **A sweep of all 781 cuvées should establish the true count** before anyone
   decides how to fix it. Recorded under **S-2**.
6. 🔴 **Disgorgement date is an identifier for Selosse** — the menu prints `(disgorged 2025)` on
   five bottles and lists `Initial` twice at different prices. Canonical vintages are all `nv` and
   carry no date, so `cuvée × NV` cannot separate them. Same shape as **V-1** (Krug édition) and
   **V-4** (Prévost lot).
7. **Site authenticity is now a standing pre-check.** Four sites in Batches 6–7 looked like the
   producer and were not (a self-declared fan page, a domain-for-sale page, a wedding photographer,
   a Marseille photographer). Verify by legal notice, disclaimer text, reciprocal link from the
   owner or appellation body, or an address matching a public register — before using any content.

## 3d. 🔴 Questions raised by Batch 8 that research cannot answer

1. 🔴 **Two new conflict IDs are proposed and unadjudicated — `REGISTER.md` was not written to.**
   **`C-6`** (colour-axis mis-assignment: a ROSÉ-section row proposed against a Blanc de Blancs
   record, because canonical holds only one `Comtes de Champagne` cuvée) and **`P-8`**
   (`founded_year = 1734` for Taittinger has no basis on the official site; the house's own origin
   is **1932**). Both are High confidence. **Accept, reject or renumber.**
2. 🔴 **Three shapes were deliberately left unnumbered** because they fit no existing family:
   (a) **geographic granularity** — `climat + sub-parcel` (`Les Chaumées, Clos de la Truffière`)
   cannot be expressed by a one-string cuvée model; akin to `V-3` but on a different axis;
   (b) **a non-year sentinel** — `roulot-perrieres` holds `vintage = '—'` (U+2014), which is neither
   `V-1`/`V-4` (meaningful release identifiers) nor `S-2`; (c) **classification drift inside one
   cuvée** — `folatieres-2022` says `Puligny-Montrachet Premier Cru`, `folatieres-2023` says
   `Puligny-Montrachet 1er Cru`.

   ✅ **The sweep requested under (b) has now been run** —
   `research/canonical_conflicts/sweep_integrity.py`, measurement only, register untouched.
   **Both defects are an order of magnitude larger than the estimates they came from:**

   | | Prior estimate | **Measured** | Share of canonical |
   |---|---|---|---|
   | **`S-2`** embedded quote marks in cuvée names | 9 (Batch 7) | **175** | **18.9%** |
   | **`vintage = '—'`** em-dash sentinel | 1 (Batch 8) | **328**, across **182 producers** | **35.3%** |

   The Batch 7 figure of 9 was a *sample* of the producers then researched, not a count. The sweep
   also separates **78 records whose names contain a legitimate French elision**
   (`L'Esprit`, `Réserve de l'Abbaye`) — **these are correct and must not be swept up in any fix.**

   🔴 **The vintage field is carrying three different meanings at once**, which is the real finding:
   `'—'` (a true null, 328), `'NV'` (legitimate for non-vintage Champagne, 88), and **24 records
   encoding a base year inside the vintage string — in five mutually incompatible notations**:
   `NV · based on 2006`, `NV (Base: 2018)`, `NV · 2022 Base`, `NV (LC21)`, and `NV（2022）`
   (full-width parentheses). That last group is family **`V-1`**, not a sentinel. **Any migration
   must treat the three cases separately**; a single "fix the vintage field" pass would destroy the
   Krug base-year data. This materially raises the priority of the `V-1`/`V-3` adjudication.
3. 🔴 **Unsourced canonical prose is reaching floor-facing copy, and the scope is unmeasured.**
   Verifying the Coulée de Serrant record against official sources found `extended aging` **wrong**
   (official élevage is 6–8 months), a `classification` carrying the **superseded** appellation name,
   a `subregion` flattening three AOCs, and a market-price claim with no basis. Bachelet-Monnot
   carries a **Vinous score inside `obp_note`**. **This is a canonical-quality question, not a
   research one** — and it is the highest-severity finding of the batch, because this text is what
   staff read.
4. 🔴 **The intake file and the store-layer mapping disagree on what is resolved.** Bachelet-Monnot
   is `match_state = exact` on all five rows in `obp_intake_normalized_20260804.json`, but
   `research/out/t-01/mapping.json` binds only the three 1er Crus to `canonical_release` — the two
   village Pulignys fall to a `research_shell` **despite their canonical records existing**. Reads
   as a wiring gap. **Until adjudicated, "resolved" counts must state which artifact they came from.**
5. 🔴 **Four rows now need a physical label** — no online source can settle them:
   `Clos de la Maltroie` (Niellon; **supported by no source at all** — INAO and the domaine both
   write `La Maltroie`), `Clos de` vs `Clos des Bouchères` (Roulot; INAO records neither, only
   `Les Bouchères`), `La Coulée de Serrant` vs the menu's `Clos de la Coulée de Serrant` (the latter
   **appears nowhere on the domaine's site**), and Taittinger row 5 (Rosé 2012 vs BdB 2012 — both
   genuinely exist; only the menu's section heading distinguishes them).
6. 🔴 **The OBP menu misstates the appellation on three Coulée de Serrant bottles** ($500 / $400 /
   $600 print `Savennières`; they are **AOC Coulée de Serrant**). Triple-sourced. **Menu-side
   correction, not a canonical edit.**
7. **`Les Champs Gains` needs an explicit alias, not a normalisation rule.** INAO writes
   `Les Champs gain` (singular, lowercase `g`), the syndicat writes `Le Champgains`, the menu writes
   `Les Champs Gains` — **three variants, and a plural difference no rule bridges.**
8. **Article normalisation must not be applied blindly.** Meursault's own 1er cru list is internally
   inconsistent — INAO writes `Les Bouchères` **with** an article and `Perrières` **without** one —
   so a blanket `de`/`des`/`Les` rule would introduce errors. Any fix must diff against the INAO
   list per appellation. This qualifies the request in §3c-3 and §3b-2.

## 3e. 🔴 Questions added by the Batch 9 resume (research cannot answer these)

1. 🔴 **`CAT-1`…`CAT-9` are still only proposals.** Batch 9 cited **`CAT-3 brand_axis`** for Hundred
   Acre rather than opening a number — correctly, but that means the brand-axis shape now has
   **three instances** (Harlan/The Mascot, Hundred Acre/Fortunate Son/Summer Dreams, and the
   existing `P-6`/`P-7`) and **still no accepted class**. **Adjudicate the §D categories.**
2. 🔴 **A new shape: attribute provenance — unnumbered.** Canonical gives the Hundred Acre `Ark` a
   `subregion` of `Napa Valley — Howell Mountain`. Both TTB COLAs and the approved front label
   declare **`NAPA VALLEY`**, and the string `Howell` appears in **no** producer source and in
   **none** of 105 TTB records. Every existing family (`P-*` entity, `C-*` naming, `V-*` layer,
   `S-*` schema, `CAT-*`) describes a *structural* defect; this is a **factually unsourced attribute**
   sitting in a structurally valid record. **Does it get a number?**
3. 🔴 **Canonical `region` has no Oregon.** All 79 USA canonical records are `region='California'`.
   Bergström cannot be promoted without a vocabulary decision, and every future Pacific-Northwest
   producer hits the same wall. **Vocabulary question — CTO/Akio.**
4. **Two producers are canonical *gaps*, not conflicts** — Abreu and Bergström are absent entirely,
   and for Abreu so are all six vineyard names (`Madrona`, `Thorevilos`, `Posadas`, `Cappella`,
   `Rothwell`, `Tilting` — zero hits each). No register class covers "producer not present."
   **Confirm that gaps stay out of the register** rather than being forced into it.
5. 🔴 **`Cabernet Sauvignon` is a menu-side classification for Abreu.** The producer's word for these
   wines is `single-site Cabernet blends`; `Cabernet Sauvignon` appears **zero times** across all
   seven official wine pages, and the winemaker rejects varietal percentages. Under 27 CFR §4.23(b)
   the designation needs ≥75%. **Fourth instance** after Harlan, Mayacamas, Grgich. Recommendation
   is to hold `grapes` empty — **not executed.**
6. 🔴 **Three more rows need a physical label**, bringing the floor total to **eight**:
   **Hundred Acre `'Ark'` 2022** (printed appellation; decides item 2 above — no 2022 COLA exists),
   **Abreu** (label brand form, cuvée name, type designation — **one photo of a 2019 and a 2021,
   front and back, settles three escalations at once**), and **Bergström row 5** (`Dundee Hills Pinot
   Noir`, $440, printed with **no cuvée name at all**; four independent lines point to
   `Bergström Vineyard Pinot Noir` but **indication is not a source**, so it was left unresolved).
7. **Abreu's 2021 has no official corroboration.** The producer's site documents only `2019`. Three
   OBP rows are 2021. Not an error — a silence. Recorded, not resolved.
8. ⚠️ **TTB COLA availability is unstable.** It was **CAPTCHA-gated** for Harlan and Abreu but
   **fully open** for Hundred Acre (105 records) and Bergström (108) in the same batch. Execution
   **declined to bypass the challenge** in both gated cases. Plan around intermittent access; do not
   treat a gated result as evidence of absence.

## 3f. 🔴 Questions raised by Batch 10 (research cannot answer these)

1. 🔴 **Canonical's stored values are wrong in a way that is now measurable and is not confined to
   prose.** See §Shape C above — this is the batch's highest-severity finding, and it is
   floor-facing. **Adjudication needed on whether a sweep is authorised**, and separately on whether
   "attribute value contradicts producer-official source" gets a register class. Batch 9 left an
   **attribute-provenance** shape unnumbered for exactly this reason; Batch 10 turns one instance
   into a pattern.
2. 🔴 **`C-6`'s premise needs splitting, and Roederer is the proof.** The intake `evidence` string is
   **byte-identical across all four Roederer rows including the ROSÉ one** — **the matcher never
   reads the menu section heading.** Canonical is *not* missing the colour axis for Roederer (four
   Cristal cuvées; `cristal-rose-2014` exists and is correct) or for Billecart-Salmon (four records,
   prestige white and rosé already split). **Both are counter-examples to `C-6` as written.**
   Canonical structure and matcher input are two different defects, and **fixing canonical alone
   does not fix the row.** Accept, reject or **restate** `C-6`.
3. 🔴 **`V-1` is worse than recorded, and the fix everyone assumes is impossible.** Grand Siècle's
   three base vintages **overlap between itérations** (2008/2007 in both Nº25 and Nº26; 2012 in both
   Nº26 and Nº27), so **`base_year` does not work as a surrogate key — there is no correct value for
   the `vintage` field.** A "fix the vintage field" migration **has nothing to write** here.
   Additionally, **adding Grand Siècle Nº27 under the present schema makes `(cuvée, vintage="NV")`
   non-unique inside canonical** — the schema blocks its own gap fill. A re-measurement of the
   current export found **26 records / 7 notations** against the register's 24 / 5. **This raises
   the priority of `V-1`/`V-3` adjudication above everything else in the register.**
4. ⚠️ **A normalisation rule for Grand Siècle would collide with Krug.** `Grande Cuvée` — the string
   the OBP menu prints for Laurent-Perrier — **is Krug's cuvée name.** Any rule mapping the menu's
   `Grande Cuvée No. 26` onto the official `Itération Nº26` hits the producer at the centre of
   `V-1`. **Do not write that rule without adjudicating `V-1` first.**
5. 🔴 **`V-2` is undercounted and `V-3` needs a third key.** Four Roederer magnum records exist,
   **three with no standard-bottle sibling**, and format is **double-encoded** in `name` *and* in the
   existing `obp_format` field. Grand Siècle `Les Réserves` releases the **same itération number
   twice** as undisgorged magnums — identity requires **itération × format × disgorgement state**.
6. ✅🔴 **`P-2` is answered on the facts, and its recorded impact is wrong.** Agence Bio
   `numeroBio 44958` carries **one SIRET `449 670 702 00025`** bearing both
   `SARL CHAMPAGNE MOUSSÉ FILS` and `SARL FAMILLE MOUSSÉ`, gérant Cédric Moussé — **one house, two
   names**, which is the official confirmation `P-2` asked for. But the register's stated impact of
   **3 bottles is measured as 1**: canonical holds only `mousse-fortes-terres-2018`, so a merge
   resolves 2018 alone. **`P-2` = 1 entity-split + 2 vintage gaps.** Merging remains CTO's call and
   **was not executed**; `REGISTER.md` was not written to.
7. 🔴 **Four new shapes, deliberately left unnumbered.**
   (a) **Superseded cuvée name during a rename** — Billecart's `Brut Réserve`→`Le Réserve` and
   `Brut Rosé`→`Le Rosé` are in progress; the old name survives in the site's URL slugs, `<title>`
   tags and a 2023 TTB approval, and canonical has no way to hold both.
   (b) **Brand axis *inside* the cuvée string** — Olivier Leflaive's `Récolte du Domaine`
   distinguishes estate from bought fruit at identical producer, appellation and vintage (8 cuvées
   in 2023). **Harder than `P-6`/`P-7` or Harlan/Mascot: there is no separate entity to point at.**
   Cited to the still-unadjudicated proposed `CAT-3`, which names this producer verbatim.
   (c) **Over-splitting a product name that legitimately contains its appellation** — the matcher
   decomposes `Napa Valley Chardonnay` into appellation + varietal with `label=null`. **The inverse
   of `C-4`.**
   (d) **A cross-producer collective designation embedded in a cuvée name** — canonical writes
   `Special Club` for Moussé, but `club`/`spécial`/`special` occur **0 times** in 69,221 characters
   of the producer's official site and `mousse` occurs **0 times** in the Club Trésors de Champagne
   roster of 25 members. **Does a collective designation belong in a name string at all?**
8. 🔴 **`D-2026-08-05-08`'s failure condition is live, not historical.** Of the **16 canonical
   records matching `leflaive`, 7 are Domaine Leflaive, 0 are Olivier Leflaive, and 9 match only
   because "Leflaive" appears in *other producers'* description / `obp_note` / tasting prose**
   (Mortet, d'Auvenay, Lafon ×2, La Pierre Ronde ×2, Sauzet ×2, Ramonet). 🏛 **Four distinct SIRENs
   are confirmed.** Any future name-matching work must treat this as a worked example.
9. ⚠️ **The gap / unreachable distinction is load-bearing and nearly cost a duplicate.**
   Laurent-Perrier row 2 looks like a gap and is not: `laurent-perrier-grand-siecle-26` **exists and
   is unreachable**, because the identifier is spelled three ways. **Confirm the standing rule that
   true gaps stay out of the register — and that "unreachable" is a different thing.**
10. 🔴 **The menu is not reliably the defective side.** Three counter-examples in one batch, and the
    "menu prints a category word as a cuvée name" pattern **did not recur**: Billecart's
    `Le Réserve` is the producer's own current name; Montelena's rows print the producer's actual
    product names and reproduce the label's gold banner **more faithfully than `montelena.com`
    does**; and Montelena's canonical `subregion = "Napa Valley — Calistoga"` **is** label-backed
    (Calistoga 27 CFR §9.209 inside Napa Valley §9.23; T.D. TTB-83, 74 FR 64612). **Pattern
    existence is not evidence.** Worth stating as a standing caution before the next batch.
11. **Ten more rows need a physical label**, bringing the floor total to **eighteen** — Moussé ×3
    (does the bottle bear `Spécial Club`; the legally mandatory **RM/NM/RC matriculation code**,
    absent from the site; three unconfirmed vintages), Roederer ×1 (the ROSÉ-section 2014 — both
    `Cristal 2014` and `Cristal Rosé 2014` exist officially), Billecart ×1 (`Brut Rosé` vs `Le Rosé`
    and `Brut` vs `Extra Brut`), Laurent-Perrier ×1 (`Itération Nº27/Nº26` vs `Grande Cuvée
    No. 27/26` — the only evidence separating a menu typo from a market-specific label),
    Montelena ×1 (back label: `ESTATE BOTTLED` per 27 CFR §4.26 — the front label does not carry
    it), Olivier Leflaive ×3 (which of **two** Bâtard-Montrachet 2023 — `Grand Cru` and `Grand Cru -
    Récolte du Domaine` both exist; Meursault 2023 bare vs 5 lieu-dits; whether `Récolte du Domaine`
    appears on the bottle at all).
12. ⚠️ **Two operational facts to carry forward.** The **INAO filename trap fired again** —
    `PNOCDC-Pernand-Vergelesses.pdf` and `PNOCDC-Batard-Montrachet.pdf` return **HTTP 200 with
    HTML**; the working forms are `PNOCDCPernand-Vergelesses.pdf` / `PNOCDCBatard-Montrachet.pdf`.
    And **TTB COLA was CAPTCHA-gated for Montelena while fully open for Billecart in the same
    batch** — the challenge was **not bypassed**. Availability remains unstable; **a gated result is
    not evidence of absence.**
13. ⚠️ **A config leak worth reporting to Roederer, not acting on.** `louis-roederer.com`'s own
    `/fr/sitemap.xml` emits **148 `<loc>` entries pointing at a staging host**
    (`roederer-site.pp.mzrn.net`). **A leak on the genuine site, not an impostor.** Nothing was
    fetched from it.

## 3g. 🔴 Questions raised by Batch 11 (research cannot answer these)

1. 🔴 **`D-2026-08-05-12`'s reading of `'NV'` needs restating per appellation.** That sweep measured
   **88 `'NV'` records** and held them **legitimate for non-vintage Champagne**. `allemand-chaillot-nv`
   is a **Cornas**: the INAO CDC reserves the appellation for *vins tranquilles rouges*, records
   *"Pas de disposition particulière"* for complementary geographic mentions, and anchors the claim
   regime to the `déclaration de récolte`. **A non-vintage Cornas cannot exist**, so the 88 are not
   a homogeneous legitimate class. 🔴 **This matters because the three-meanings finding
   (`'—'` = null 328 / `'NV'` = legitimate 88 / base-year-in-string 24) is the stated basis for
   treating any vintage migration as three separate cases** — and one of the three buckets is now
   known to be mixed. **Re-partition before anyone designs that migration.**
2. 🔴 **`allemand-chaillot-nv` is a distinct record, not a phantom, and it names its own cause.** It
   uniquely carries **`dosage: "N/A — Still Wine"` — a Champagne field on a Rhône record** —
   alongside `vintage: "NV"`, plus three divergences from its four siblings (`name` embeds the
   appellation, `subregion` `Cornas — Northern Rhône` vs `Cornas`, `classification` `Cornas AOC` vs
   `Cornas`). **It is template-derived.** The `"Chaillot" Cornas` name shape is the **inverse of
   `C-4`** (Batch 10's Montelena `Napa Valley Chardonnay`). **Does the template provenance get a
   class of its own, or is it absorbed?** No number opened.
3. 🔴 **Blanket article/accent normalisation is now refuted by a worked counter-example, not merely
   cautioned against.** Dauvissat's `La Forest` occurs **0 times** in either INAO Chablis cahier;
   the legal forms are `Forêts` / `Les Forêts` (umbrella `Montmains`), and BIVB prints a third form,
   `Forêt`. 🔴 **`La Forêt` and `Sur la Forêt` genuinely exist under a *different* umbrella
   (`Vau Ligneau`), so naive normalisation lands `La Forest` on the wrong vineyard.** This requires
   an **explicit alias** (Batch 8 `Les Champs Gains` precedent), not a rule. **This should close
   §3c-3 / §3b-2 as "rule" proposals.** Related standing catch: **`Les Clos` is the only one of the
   seven Chablis Grand Cru climats carrying an article — do not strip it.**
4. 🔴 **`S-2`'s invisibility is now demonstrated, and it explains the 175.** The matcher's own
   `evidence` strings read `'La Garenne' ≡ '"La Garenne"'` at **`confidence: 1.0`** — **the quote
   marks are invisible to matching**, so *"it matches, therefore the record is healthy"* fails for
   this whole family. Thierry Allemand shows the corruption rendered **two different ways within
   four rows of one producer** (Reynard propagates the quotes into `proposed_canonical_cuvee`;
   Chaillot normalises them away). **Non-deterministic handling of the same defect.** Evidence
   added; **no new number.**
5. 🔴 **A new shape, unnumbered: a canonical record that is *empty* rather than *wrong*.** All four
   Alvina Pernot records lack `grapes`, `aging`, `founded_year`, `description`, `obp_note`,
   `winemaking`, `tasting` and `points` **as keys** — so field-verification was unexecutable on 10
   of 10 fields — **while every row reads `match_state = exact` at `confidence 1.0` against a
   $360 / $640 / $720 / $720 lineup.** Distinct from a missing record (a gap) and from a wrong
   value. **Does "structurally valid but contentless" get a class?**
6. 🔴 **`match_state = exact` is repeatedly under-specified rather than correct — three independent
   instances.** (a) Sigaut row 1 binds a $240 village Chambolle to a cuvée id carrying **no
   lieu-dit**, while the domaine bottles **three** village-level Chambolles — a `C-4`-shaped sink.
   (b) Henri Giraud row 1 is `exact` at `confidence 1.0` while the **menu says `Brut Nature`,
   canonical says `Brut`, and the house says neither** — **the dosage axis is not compared at all.**
   (c) Vilmart inverts it: the **only** row intake marked resolved (`Coeur de Cuvée 2016`) is the
   **only** row that could not be confirmed officially, while the `unresolved` 2017 has a full
   fiche. → 🔴 **`match_state` measures canonical agreement, not existence, and `confidence: 1.0`
   does not mean the row is settled.** This should be stated wherever match states are consumed.
7. 🔴 **A cross-producer binding hazard, `P-1`-shaped, twice.** `arlaud-les-sentiers-2021` is the
   **same climat under a different producer** as Sigaut row 4; `raveneau-montee-de-tonnerre-2021` is
   the **same climat and the same vintage** as Dauvissat row 3. **A producer-relaxing matcher would
   bind both rows to the wrong estate.** Confirm the standing rule that producer identity is never
   relaxed — and note this is why Dauvissat row 3 is a **producer-level** gap, not a cuvée-level one.
8. 🔴 **`D-2026-08-05-08` fired in five of six producers, at a scale not seen before.** **Eleven
   distinct registered `Dauvissat` entities** — and **`Dauvissat-Camus` is the land-holding GFA, not
   a wine brand**; **three Vilmart entities in one village**; a separate **`DOMAINE ELISA SIGAUT`**
   (SIREN 917436057) in Chambolle; a separate **`THEO ALLEMAND`** sole trader at the **same address
   and NAF** as Thierry Allemand. 🔴 **New: Agence Bio's own search API returns `LALLEMAND` entries
   for a `nom=allemand` query** — so **only an exact-SIRET negative counts as a proved negative**,
   and any name-based register query is unsafe. Worth writing into the workflow as a rule.
9. 🔴 **The temporal certification trap now has three instances and should become a standing
   check.** A current certification says nothing about a bottle whose vintage predates it.
   Moussé (Batch 10), **Henri Giraud** (`etatProduction: C2`, second conversion year — both OBP
   vintages predate the cycle, so **neither "organic" nor "no organic registration" may be said**),
   and **Dauvissat** (`datePremierEngagement 2021-04-27`, scope `Agriculteur (production végétale)`
   — **farming only, not winemaking**; 2019 predates it entirely, 2021 is conversion year one).
   🔴 Separately: **Thierry Allemand holds no certification of any kind** — proved three ways
   (exact-SIRET ×3 → `nbTotal: 0`; the **Biodyvin 2025 list, 224 names, fully resolving**, with no
   `ALLEMAND` and no `CORNAS`; and **Demeter France's 2024 CDC p.16 making organic certification a
   `condition préalable`**, so Demeter is structurally impossible) — **which contradicts canonical's
   `Biodynamic` tag outright.**
10. 🔴 **A fourth counter-example to "the menu is the defective side" — and the first clean case
    where the menu *is*.** Counter-example: INAO ×2 and BIVB all print `La Pièce sous le Bois` with
    **lowercase *sous***; OBP matches them exactly; **canonical alone** writes
    `"La Pièce Sous le Bois"`. Genuine menu defect: **OBP misspells `Theirry Allemand` on all four
    Rhône rows**, against INSEE/Sirene's `THIERRY ALLEMAND` (SIREN 432434637). ⚠️ **Both directions
    now have worked examples — the caution is about not assuming, not about never blaming the menu.**
11. 🔴 **`Les Blanches Voies` is a parcel name printed as a cuvée name — a new menu-side shape.**
    Vilmart's own bottle shots read `BLANC DE BLANCS 2011 / LES BLANCHES VOIES` and
    `BLANC DE NOIRS 2017 / LES BLANCHES VOIES`; the house calls these *"quatre cuvées millésimées"*
    and **no NV Blanc de Blancs exists in the range**, while the menu prints the row `NV`. The house
    **never writes "Extra Brut" anywhere** (0 hits across all HTML + 12 fiches). Adjacent to `C-4`
    but **distinct from the "category word as cuvée name" family** — that is a *category*; this is a
    *sub-line*. **Routed to a physical-label task rather than declared a menu defect.** Unnumbered.
12. ✅ **Cadastral evidence resolved a below-INAO-granularity case that Batch 8 could not.**
    `Chaillot` and `Reynard` occur **0 times** in the Cornas cahier — Batch 8's Niellon `Truffière`
    shape — but **DGFiP/Etalab confirms both as real cadastral lieux-dits of commune 07070**
    (~17.8 ha and ~23.7 ha, abutting), and **CDC XII.2°a) explicitly permits a smaller unit on the
    label if it is a lieu-dit cadastré on the harvest declaration.** **Cornas has a general legal
    pathway that Chassagne lacks**, and no premier cru or climat system at all. → **The Niellon
    question should be re-asked per appellation rather than treated as one model gap.**
13. ⚠️ **Two operational facts that will recur.** (a) **A third INAO filename convention exists** —
    🔴 **`PNO<year>AOP<Name>.pdf`** (`PNO2023AOPCornas.pdf`), alongside `PNOCDCChablisGrandCru.pdf`
    (fully concatenated; every hyphenated Grand Cru variant is a decoy) and
    `PNOCDC-Chambolle-Musigny.pdf` (**hyphen after `PNOCDC`**). Wrong guesses returned **HTTP 200
    with HTML** — 7 of 9 for Dauvissat, 9 of 9 for Allemand. (b) 🔴 **Several of these are
    opposition-procedure (PNO) drafts whose extracted text merges struck-through old values with new
    ones** (`40 50 hl`, `171 180 g`, `20092021`, `115160 hectares`) — **found independently by three
    agents. Bare number extraction would silently quote superseded figures.** No yield or sugar
    figure was quoted where the pair was ambiguous.
14. 🔴 **Twenty-one more rows need a physical label, bringing the floor total to thirty-nine.** The
    load-bearing ones: **Thierry Allemand's sulfites declaration** (the single most-asked question
    about $1,600–$2,600 bottles — **no producer source exists for any of 1998 / 1999 / 2001 / 2006,
    and third-party accounts disagree, so no claim was made in either direction**); **Henri Giraud
    row 4's "2022"** — whether it is a `MILLÉSIME` or an **MV-style base year**, which **alone
    decides `V-1` vs an ordinary vintage**; and **Alvina Pernot's `mis en bouteille` wording**, the
    only thing that can settle whether `AP WINES SAS` (**NAF `46.90Z` — non-specialised wholesale,
    not `01.21Z` viticulture**) is domaine or négoce. ⚠️ **Several settle multiple escalations per
    photo.**

## 3h. 🔴 Questions raised by Batch 12 (research cannot answer these)

1. 🔴🔴 **The label-null override is the highest-severity item this workstream has produced, and it
   is already measured.** 152 intake rows carry a `proposed_canonical_cuvee` where the parser
   recorded `_parts.label: null`; **147 are `cuvee_state: exact`**; `source_quality_flags` is empty
   on all of them. **For Bordeaux the proposed cuvée is the grand vin**, so the matcher is resolving
   a grand-vin/second-wine question — a price difference of roughly 4× to 10× — **on no evidence**.
   **This needs a decision, not a study**: suppress the proposal when `_parts.label` is null, or
   emit it at `candidate` with a flag. **Not executed.**
2. 🔴 **`C-6`'s premise split, now with the decisive evidence.** Batch 10 showed canonical structure
   and matcher input are two different defects. Batch 12 shows a **third layer**: parser detect →
   matcher override → store collapse. **Fixing canonical cannot fix these rows.** Accept, reject or
   restate `C-6` — and note the Palmer distinction, that `C-6` describes evidence carrying **no**
   information while this is evidence carrying **false** information.
3. 🔴 **Does "a canonical record that is not a bottle" get a class?** ~130 of 928 records (~14%) in
   three disjoint populations: **61** encoding the 1855 classification table, **37** whose
   provenance is a third-party critic's reference book (34 `Vintage Reference — Parker's Bordeaux`
   with `producer: "Bordeaux"` and real year values), **35** holding a region or appellation in
   `producer`. 🔴 **They carry `type: "Wine"`, `color`, `obp_format`, `glassware`, `serving_temp`
   and `food_pairings` — nothing in the schema distinguishes them from a sellable bottle**, and
   `haut-brion-1855` proves they are load-bearing (`_stub` source for four vintages with no record).
   Related to Batch 11's template-derived `allemand-chaillot-nv` and Batch 9's attribute-provenance
   shape. **Unnumbered. Does it absorb into `S-*`, or open a class?**
4. 🔴 **A new failure direction: typed field and prose contradict each other inside one record, and
   the prose is right.** `mouton-rothschild-1855` stores `aging: 24 months` while its own `obp_note`
   says ~20 months — matching the château's *"about twenty months"*. **This inverts Batch 10**, and
   means a "trust typed, drop prose" migration **would make this record worse**. Unnumbered.
5. 🔴 **Three statutory impossibilities sitting in canonical.** (a) `yquem-ygrec-2017.classification
   = "Sauternes — Dry White"` — AOC Sauternes requires **≥45 g/L** and the château's own Y sheet says
   **7 g/L**; the same record's JA and EN notes **describe two different wines**. (b)
   `haut-brion-1855.classification = "1855 **Médoc** Classification"` — Haut-Brion is in the Graves,
   falsified on three layers, and **the record contradicts its own `description`**. (c) The two
   WHITE Cos d'Estournel rows print `Saint-Estèphe`, which 🏛 the INAO CDC reserves *« aux vins
   tranquilles rouges »*. **All three are floor-facing.**
6. 🔴 **`P-9` proposed** — the classification string is a three-way split: the classifying body says
   `Premier Cru`, the producer's own pages say `Premier Grand Cru Classé` / `Premier grand cru
   classé`, canonical holds two further variants, **and the front label prints no classification at
   all** (verified on Mouton 1996, 2001, 2019). 🏛 The 1855 rank is **not in the AOC Pauillac CDC**;
   the legal basis is **Décret du 19 août 1921 art. 13 3° b)**, which permits **both** forms.
   **So no single string is "correct" — accept, reject or renumber.**
7. 🔴 **`D-2026-08-05-08` must be restated at SIRET granularity.** `Château Haut-Brion`,
   `La Mission Haut-Brion` and `La Tour Haut-Brion` are **three SIRETs of one SIREN**. Measured
   false-positive rates on naive substring matching: **Margaux 53 hits, precision 1/53**; Cos
   **80% false**; Giscours **87.5% false**, with a new variant — **the producer name is also a
   street name** (`ROUTE DE GISCOURS`), polluting the company register itself. 🔴 **And canonical's
   own id scheme carries the defect**: `latour-blagny-2019` and two siblings are **Louis Latour**,
   sharing the `latour-` prefix with Château Latour.
8. 🔴 **39 rows need a physical label, and unlike the previous 39 they all ask one question** —
   grand vin, second wine, or third — **which no online source can answer**, because the
   distinguishing string appears **0 times in 704 rows at both layers** for all 13 second-wine names.
   ✅ **Three shortcuts make it cheap**: Giscours by back label (zero Cabernet Franc in the grand vin,
   CF in every `La Sirène`, across all six vintages); **Latour Prooftag (2007+) and Palmer QR (2009+)
   resolve through the producer's own authentication**; Margaux 2015 is identifiable on sight
   (screen print on glass, no paper label).
9. ⚠️ **Two open producer-side contradictions, both preserved rather than resolved.** Haut-Brion's
   **own HTML and own fiche technique disagree on the 2018 and 2019 blends** — the two Cabernets are
   swapped, verified against PDF word coordinates so it is not an extraction artefact, and **the
   split is by medium, not language**. Cos d'Estournel's **two canonical records contradict each
   other** on hectares, blend and new oak.
10. ⚠️ **Two questions guests will ask that have no official answer, both on the must-not-say list.**
    Giscours' mid-2000s regulatory episode — 🏛 Légifrance returns **15 decisions, all unrelated** —
    recorded as a third-party claim with **a scripted floor response**. And Mouton's **1993 Balthus
    label**, where the château's own account is the **opposite of the folklore**: the BATF had
    approved it, and the Baroness withdrew the US bottles herself. **"Banned in America" contradicts
    the producer.**
11. ⚠️ **Légifrance is Cloudflare bot-gated (HTTP 403)**, so the **1973 Mouton promotion decree**
    could not be retrieved in the original. The fact is attested from 🏛 the INAO CDC text itself
    (*« … Latour en 1855 et Mouton-Rothschild en 1973 »*) and the château. **Gated, not evidence of
    absence; no bypass attempted.** Same for `crus-classes.com` (DNS-dead) — **the 1855 text itself
    was never obtained statutorily**, and the 1959 Graves classification could not be confirmed to
    cover red *and* white. **Do not state the 1959 red-and-white premise on the floor.**

## 3b. 🔴 Two model questions raised by Batch 4 (research cannot answer these)

1. **Per-vintage appellation strings.** Pride Mountain's label appellation changes every year —
   `64% Napa / 36% Sonoma`, `65% Sonoma / 35% Napa`, `Napa County`, `Napa Valley` — because the
   county line runs through the estate. **The current one-`subregion`-per-cuvée model cannot express
   this.** All 10 OBP bottles are affected.
2. **Article normalisation in the matcher.** De Montille's four Corton rows stall at `candidate`
   because the menu prints `Clos de Roi` and both canonical and the producer print `Clos du Roi`.
   A `de`/`du`/`des` normalisation rule would resolve all four. **This is a matcher fix, not a
   canonical addition.**

Both are recorded in the dossiers and **not acted on**.

## 4. 🔴 ARIADNE — three decisions that gate all UI work

1. **Hero artwork.** `~/Downloads/赤い線画の夢幻的な女性肖像.png` (1254×1254) was found but never
   confirmed as the intended asset. The Home slot is already built and waiting.
2. **Schema changes.** Aroma intensity 0–10, aroma complexity, and the 11-family taxonomy each
   require a migration. Blocked by the standing "do not touch the DB" instruction.
   If approved: migration **plus reverse migration**, on a separate branch.
3. **Fruit Basket — ship or not.** Explore ⇄ List two-mode prototype is distributed on a public
   QA URL (no login). Verified across 3 widths × light/dark.
   🔴 **44pt touch targets are proven unreachable on the image** (min 15.6pt at 320px; 0 of 48
   reach 44pt) → **shipping requires the List mode alongside it.**

## 5. 🟡 Resolve `Les Hautes Mottes, Brut Nature 2018` (OBP, $345)

Confirmed: `Les Hautes Mottes` is a **lieu-dit in Le Mesnil-sur-Oger**, the old-vine parcel
feeding Cœur de Mesnil, Authentique and Grand Cru Millésimé (4 official sources).

**No cuvée of that name exists on gonet.fr** — verified 2026-08-05 against `pages-sitemap.xml`
(53 URLs) and the `/boutique` product list.

**Do not assert it is a later vintage of Grand Cru Millésimé.** Needs the physical bottle label
or an importer technical sheet. This is a floor task, not a research task.

## 6. 🟡 OCR the Michel Gonet technical sheets

7 PDFs are captured in `research/producers/_sources/michel-gonet/ts_*.pdf` but are outline-only
with no text layer (extraction returned one fragment). OCR would likely yield pH, total acidity,
alcohol and disgorgement dates. Not attempted.

## 7. 🟡 Refresh stale state records

- `docs/ai/project_state.md` still records **Phase 3B-U2**; U3 is merged. Now superseded by
  `docs/state/CURRENT_STATE.md` but not deleted.
- `docs/ai/work_queue.md` lists U2/U3 as Ready.
- U3 specification status markers are stale (left intentionally to avoid an unmerged branch)
  → fix in a small PR.
- Local integration worktree is 2 commits behind (`58f2bd9` vs `c4ddde1`) → fetch + fast-forward.

## 8. ⚪ Deferred — do not start without instruction

- **ARIADNE Phase 3B-U4.** Dependencies (U2 + U3) are satisfied and evidence C1/C3/C4/AQ-5 is
  outstanding, but design has not begun. 🔴 **AQ-3 Application Cutover Gate is irreversible
  after the first real observation** — it must be decided before implementation, not during.
- **ADR-002.** Explicitly not to be started.
- **Any new architecture work.** Explicitly not to be started.
- **Canonical writes of any kind.** Including the two obvious Michel Gonet additions
  (`Vindey-Montgueux Blanc de Blancs Extra Brut NV`; vintage `2016` on the existing
  `Mesnil-sur-Oger Grand Cru Blanc de Blancs`). Promotion is Akio / CTO's call.
- **IQ-6** (`required_for_complete`) — unadjudicated. U3 does not depend on it; U4 may.
- **`feature/ariadne-tasting-format`** (`418d99a`) is superseded by PR #10; awaiting deletion
  permission. **`feature/ariadne-backend-verification`** (`9c2ca2f`) is unpushed.
- **Win³** — STANDBY since 2026-06-03 (account $0.11, disarmed). No new deploys until capital
  returns. Re-arming the dead-man trigger is mandatory at that point.

## Last Updated

2026-08-08 (updated after **Batch 23** close-out — 🔴 **5 of 6 cleared the bar, the best rate of the
Closing Mode**; `D-2026-08-08-11`, `-12`, `-13`. Coverage **91.1% / 641 of 704 bottles** across
**134 dossiers**; 🔴 **binding producer criterion 134 / 182 = 73.6%**; remaining **48 producers /
63 bottles**. 🔴 **Emmanuel Brochet and Jean-Luc & Éric Burguet were not written — the archive probe
chose against them (742:3 and 32:3) and they carry forward intact.** 🔴🔴 **Two rulings are now
outstanding on Akio and they are the same ruling: `CDX-45`, and the derived question of whether the
📄 Internet Archive layer may be used when the live ToS forbids copying. Batch 23 measured why it
matters — a producer with 1,364 recoverable archived URLs still landed sub-bar at 66%, and the
"CDX-index-only" middle position was measured to cost real content on one dossier and to be exactly
sufficient on another.** ⚠️ **The Restaurant Beta trigger question is seven batches unanswered:
bottle coverage 91.1% vs binding producer criterion 73.6%, a 17.5-point gap, and on the bottle
number the 80% trigger has now been passed for four batches running.** Earlier:
2026-08-08 (updated after **Batch 22** close-out — **4 of 6 cleared the bar**; `D-2026-08-08-08`,
`-09`, `-10`. 🔴 **Research Layer Closing Mode, unchanged.** Coverage **629 / 704 = 89.3%** across
**128 dossiers**; 🔴 **producer criterion 128 / 182 = 70.3%, across 70% for the first time**;
remaining **54 producers / 75 bottles**. Figures recomputed with `research/producers/coverage.py`,
not carried over from memory. 🔴🔴 **The quality predictor is corrected** (`D-2026-08-08-09`): all
three institutionally-silent producers were identified correctly, **one cleared anyway**, and the
distinguishing fact was a recoverable *former first-party* publication — so §0 recommends an
**Archive check as the zeroth selection step** for Phase 23. 🔴🔴 **`CDX-78`'s mechanism is
withdrawn and replaced** (`D-2026-08-08-10`): the cause is `grep`'s binary-file detection, not
latin-1, and the prescribed positive control is suppressed by the same defect. 🔴 **`CDX-45` is now
at 7 of 20 and has grown a second question — the 📄 Internet-Archive layer under a restrictive ToS,
on which four agents took four positions in one batch.** Earlier:
2026-08-07 (updated after **Batch 17** close-out — **5 of 6 cleared the bar**, the best rate since
Batch 14; `D-2026-08-07-01`. 🔴 **Research Layer Closing Mode.** Coverage **587 / 704 = 83.4%** across
**102 dossiers**; producer criterion **102 / 182 = 56.0%**; remaining **80 producers / 117 bottles**.
✅ **Profile mixing is confirmed as the lever** and §0 recommends a profile-mixed Phase 18 with an
explicit **~4/6** expectation. 🔴 **`Pascal Cotat` + `François Cotat` are owed and must run as a
pair, never split.** 🔴 **One new Akio ruling is outstanding** — `CDX-45`, a ToS stricter than
`robots.txt`. ⚠️ **The Restaurant Beta trigger question is unchanged and still unanswered.** Earlier:
2026-08-06 (updated after **Batch 16** close-out — **4 of 6 cleared the bar, all four High**;
`D-2026-08-06-11`. Coverage **575 / 704 = 81.7%** across **96 dossiers**; producer criterion
**96 / 182 = 52.7%**; remaining **86 producers / 129 bottles**. 🔴 **The 3-bottle tier is exhausted**
— §0 records why value-based selection stops working from here and what should replace it.
✅ **Both Batch 15 rulings closed** by `D-2026-08-06-12` and `-13`; no Akio ruling is outstanding on
the Research Layer. 🔴 **One question remains open for Akio and it is not a research question**:
which figure the >80% Restaurant Beta Planning trigger refers to — bottle coverage (81.7%, crossed)
or the binding producer criterion (52.7%, not crossed). **Planning has not been started.**
Earlier the same day: Batch 12 close-out — the Bordeaux block, 8 of 8)
