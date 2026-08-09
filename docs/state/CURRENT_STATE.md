# Current State

> **Official state document.** Populated from verified repository state on **2026-08-05**
> (updated the same day after Batch 4).
> Every SHA below was resolved with `git rev-parse` after `git fetch --all`, and every PR
> with `gh pr list`, on the date above. Nothing here is carried over from memory unverified.
>
> This file supersedes [`../ai/project_state.md`](../ai/project_state.md), which is **stale**
> (last updated 2026-07-30, still records Phase 3B-**U2** as the current unit).

## Repositories

⚠️ **The project spans two repositories.** Identify with `git remote -v` and `git fetch`
before searching for a file. Assuming a single repo has previously produced false
"file not found" reports.

| Repo | Local path | Purpose |
|---|---|---|
| `akio-ai/theseus-phase0` | `~/Theseus_Phase0` | Governance docs, migration/canonical pipeline, **Research Layer** |
| `akio-ai/theseus-project` | `~/Theseus_Project` | The application. `main` auto-deploys to production |

### `theseus-phase0` — verified refs (2026-08-05)

| Ref | SHA | Note |
|---|---|---|
| `origin/main` | `30d90d1` | Baseline |
| `origin/docs/ai-autonomous-execution-policy` | `625f8ea` | **PR #4 open** → `main` |
| `research/producer-layer-batch1-3` | `4cb92f9` | **PR #5 open** → `main`. Research Layer + `docs/state/`. All batch commits sit on this branch. ✅ **Pushed 2026-08-06** (`df8e8d4..4cb92f9`, fast-forward, 15 commits; `7507f05` and `4cb92f9` verified present on the remote, divergence 0/0). ⚠️ **The Batch 15 commit is deliberately NOT pushed** — Akio's approval covered the Batch 14 push only |

Untracked and deliberately **not** committed: `migration/` (canonical DB — gitignored on the
research branch), `intake/`, `research/producers/_sources/` (source cache — gitignored).

### `theseus-project` — verified refs (2026-08-05)

| Ref | SHA | Note |
|---|---|---|
| `origin/main` | `c9f3897` | **Unchanged.** Production auto-deploy target. ARIADNE not yet shipped here |
| `origin/integration/ariadne-current-main` | `c4ddde1` | Phase 3B U1+U2+U3 + specification system |
| `origin/feature/ariadne-hybrid-ui` | **`601a2ba`** | **PR #10 open**, base = `integration/...`, not draft |
| `origin/feature/phase3b-u3` | `450f44a` | Merged via PR #9 |

🔴 **PR #10's head is `601a2ba`.** Earlier notes recorded `8d42c47`; that is out of date.

Local worktrees exist under session scratchpad directories; three are marked **prunable**
(`ariadne-integration` @ `58f2bd9`, `u3-impl` @ `450f44a`, `ariadne-audit` @ `2ab6841`).
The working checkout `~/Theseus_Project` sits on `feature/theseus-logo-mark` @ `cd03b3f`
with modified icon assets in the working tree.

## Active workstream — Producer Research Layer

**Status: Batch 26 complete — 10 of 10 written, 9 of 10 cleared the bar.** The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`). Phase 26 ran under **`D-2026-08-09-01`: Akio authorised the
batch with Research completion *overriding every other objective*, explicitly not to be paused for
CODEX findings, canonical questions, matcher questions, Restaurant Beta, architecture or policy work,
with engineering findings recorded once and not investigated.** Parameters changed: **4 concurrent
agents** (was 2), Opus / Medium, and a **continuous execution queue** rather than waves — dispatch
the next producer the moment one completes. Selection order unchanged; **bottle count permanently
ignored** (`D-2026-08-08-04`); **a producer is never rejected on probe results**
(`D-2026-08-08-14`/`-18`). **No cache existed for any of the ten.**

| Producer | Region / profile | Completeness | Confidence | Bar |
|---|---|---|---|---|
| **Gatinois** | Champagne · Aÿ · all four layers populated | **88%** | High | ✅ batch best |
| **Mouzon-Leroux** | Champagne · Verzy · biodynamic, solera | **88%** | High | ✅ batch best |
| **Jean Velut** | Champagne · Montgueux (Aube) | **88%** | High | ✅ |
| **Aruga** | Japan · Yamanashi · **勝沼醸造株式会社** | **84%** | High | ✅ |
| **Château Mars** | Japan · Yamanashi · **本坊酒造株式会社** | **82%** | High | ✅ |
| **Cédric Bouchard** | Champagne · Côte des Bar · `✅` layer empty | **80%** | High (🏛) | ✅ |
| **Guilbert Gillet** | Burgundy · Savigny-lès-Beaune · `✅`+`📄` empty | **77%** | Medium-High | ✅ |
| **Antoine Bouvet** | Champagne · Bisseuil · `✅` layer empty | **76%** | Medium-High | ✅ |
| **Marie-Noëlle Ledru** | Champagne · Ambonnay · `✅` layer empty | **71%** | Medium-High | ✅ |
| 🔴 **Composition** | Oregon · Willamette · **invisible to every US register** | 🔴 **41%** | Low-Medium | 🔴 sub-bar |

**Coverage: 678 / 704 bottles (96.3%) across 156 dossiers. Remaining: 26 producers / 26 bottles.**
🔴 **The binding producer criterion is 156 / 182 = 85.7%** (was 80.2%). ⚠️ **The divergence between
the two numbers narrowed again to 10.6 points, from 14.3.** ✅ **Dossier count verified against the
pre-batch tree (`8f81307`): 146 → 156, exactly the ten written.**

⚠️ **The batch was interrupted once by a monthly spend limit, which killed four agents
simultaneously.** ✅ **The four dossiers already on disk survived intact and were committed; the four
killed agents were mid-research and had written nothing, so nothing partial was left behind.** The
limit later cleared and the queue resumed. 🔴 **This is the second spend-limit stop in the
workstream (after Batch 20) and the Batch 20 lesson held exactly: a stop loses the agents' final
report, not the writing.**

🔴🔴 **The headline is a reversal: `CDX-135` is no longer the cheapest fix in `CODEX_TASKS.md`**
(`D-2026-08-09-03`). It is still the best-evidenced — the family now spans **six producers across
two countries**, and `ledru-grand-cru-2015.classification` is **byte-identical** to the printed menu
string (verified by `.encode('utf-8')` equality) while the matcher returns `unresolved` / `0.0`.
🔴 **But two measurements break the cheap framing.** `CDX-203` finds a **fourth locus — the record's
`id`** — and `CDX-149`'s bound does not transfer, because `source_section` exists on 0 of 928
records while **`id` exists on all 928**. `CDX-211` is worse: **Guilbert Gillet carries the defect
and its exact mirror at once** — a false *miss* on one row, and on its sibling a false *join*, where
canonical's only `Planchots` occurrence sits inside **`winemaking_en`** describing a blended plot of
a *different* wine. 🔴 **A naive full-text widening would collapse a $420 and a $460 wine into one
record.** ✅ **Prose fields must be excluded from any matching change.** 🔒 **Recorded only; the
`D-2026-08-08-17` deferral stands.**

🔴🔴 **The batch's second theme is that a brief written by the orchestrator was defective for the
second batch running — and rule 12 caught it twice** (`D-2026-08-09-02`). The Phase 26 brief asserted
as `CDX-165` that the Champagne CDC never enumerates communes. **It was propagated to four agents.
One invoked the brief's own rule and refused the test, reporting the contradiction** (`CDX-186`);
two others confirmed `II b)` independently. ⚠️ **And the orchestrator's correction was itself
over-stated** (`CDX-196`): `II b)` **does** enumerate the 17 grand crus *and* section `IV` **does**
delegate to the loi du 6 mai 1919 — **the claim is decidable only per-section, and both the original
and its correction were half-right.** ✅ **In both instances the cost was zero, and in both the
reason was that an agent declined to execute the instruction it was given.**

🔴🔴 **Third theme: TTB COLA was never as blocked as three batches assumed — but it is not open**
(`D-2026-08-09-04`). Five findings from four agents completed the query recipe: POST to
**`publicSearchColasBasicProcess.do?action=search`** with `productOrFancifulName` +
`productNameSearchType` in `{B,F,E}`, within a **15-year** window (the form body settles the
years-vs-months dispute). 🔴 **Five distinct silent-failure shapes are now recorded and no negative
marker discriminates among them** — the worst returns 200, a correct `<title>`, ~39 kB and **none**
of the four known markers, silently redisplaying the blank form with the product name echoed back
(two brands' responses differed by 4 bytes). ⚠️ **`Total Matching Records:` alone is also
insufficient: a wrong field name returns the unfiltered corpus count, `140344`.** 🔴 **And the
lifting is session/IP-dependent** — `CDX-214` hit a support-ID challenge and `CDX-215` an **F5 Shape
image CAPTCHA** under the completed recipe, both with the positive control equally blocked, and
**neither dossier reported absence.**

⚠️ **`CDX-199` / `CDX-197` generalise that failure past COLA, and this is the most portable result of
the batch.** **Agence Bio opendata returns its entire 137,025-record corpus on an unrecognised
facet** (`?zzznotafacet=xyz` and `?lieu=…` return the identical count, because `lieu` does not
exist), while **`recherche-entreprises` with a wrong `code_commune` returns `total_results: 0` with
no error** — one agent caught itself passing `51009` for Ambonnay, which is `51007`, and discarded
its own zero. ✅ **A returned count is not proof a filter ran; a zero is not absence until the facet
is proven real.**

🔴 **Two reusable reference sections written by this workstream were right in their remedy and wrong
in their stated reason.** `CDX-169`: the Japanese Control Set in `domaine-mie-ikeno.md` records the
GI「山梨」page as UTF-8 and builds a "mixed encoding" caution on it — **both NTA pages are
Shift_JIS**, same md5. `CDX-216`: `antica-terra.md` derives Oregon's 90%/95% labelling thresholds
from 27 CFR § 4.25(b)(1)(iii), but **§ 4.25(b)(1) excludes viticultural areas in its own opening
words** — the outcome holds, the route is state law via OLCC, not federal incorporation.
⚠️ **Both were carried forward as infrastructure to later dossiers before being corrected.**

🔴 **The menu is the defective side for the second time** (`CDX-206`, after `CDX-151`): Antoine
Bouvet's `Bisseuil` row sits under section **`BLANC DE NOIRS`** while the wine is **50% Chardonnay**
per TTB COLA *and* per canonical — two independent sources agreeing against the printed menu.
✅ **The inverse was also adjudicated correctly**: Guilbert Gillet's `Les Planchots du Nord` prints
**no rank**, and three 🏛 sources agree it is a village-level lieu-dit — the CDC's `IV.-2° b)` lists
exactly **22** premier cru climats without it, INAO's produit page independently says "22
lieux-dits", and the cadastre confirms the lieu-dit exists. **The decisive clause is `XII.-2°`,
which sets a labelling rule for climat names on wines from *other* parcels.** `CDX-131`-shaped, not
`CDX-151`-shaped.

⚠️ **`confidence` carried no information about correctness for the fifth batch running, and for the
first time the failure was measured as a class.** `CDX-167`: of 704 OBP rows, **89 score
`exact`/`1.0`, 88 join to canonical, and 40 of those 88 (45.5%) carry no `description` at all** —
including `chave-hermitage-*`, `drc-rsv-*`, `yquem-*`. **`exact`/`1.0` reports a join, not content.**
🔴 **And the defect reached below 1.0**: `CDX-179` is an `alias`/0.9 row where the matcher picked the
**right** record and the record's grapes, dosage and lees ageing all belonged to **three other
cuvées of the same producer**. ✅ **Jean Velut is the counter-example that keeps this honest** — the
first `alias`/0.9 row this batch to survive field-by-field verification intact.

🔴 **Composition is the sub-bar dossier, and its cause is structural rather than a search failure.**
A US wine brand can be **invisible to every register that identifies a producer**: zero from the TTB
permittee list (18,054 permits), OLCC (22,417 licences), Oregon SoS (1,570,523 rows), both AVA
winegrower associations and INSEE-RNE — **each with a live positive control.** US registers key on
**legal entity and premises, never on brand**, and brand→entity resolves only through COLA (CAPTCHA)
and USPTO (401). 🔴 **It holds no TTB permit, so the wine was made on someone else's bonded
premises.** ✅ **This adds a fourth term to `D-2026-08-08-12`'s predictor: did a voice speak × is it
recoverable × is recovery permitted × *can the voice be tied to the producer at all*.**
⚠️ **What keeps `Identity`, `History` and `Style` empty is the official-sources-only rule** — every
identity claim, including the founders' names, existed **only** in magazines, importers and
retailers, and was refused as fact rather than admitted with a hedge. **Nothing was padded.**

🔴 **`CDX-45` fired twice in ten, and the two firings priced out oppositely.** **Château Mars**
(`CDX-173`): the institutional outbound link — the only permitted derivation route — pointed at a
path the site's own `robots.txt` disallows; declined, **cost measured at zero**, because the same
winery's prose sits outside the `Disallow`. **Antoine Bouvet**: Instagram is the producer's sole
declared channel and its `robots.txt` disallows ClaudeBot outright; declined, **cost total** — it
was the only route to both open questions. 🔴 **Three priced data points now exist** (Leprince
79%→~45%, Château Mars zero, Bouvet total) **and they differ on one variable: whether an
unrestricted sibling path exists. Rate now 13 of 48. Akio's ruling remains the highest-value open
item.**

⚠️ **Two canonical assertions were refuted against the register, both floor-facing.** `CDX-205`:
canonical says Antoine Bouvet farms *"without seeking organic certification"* while Agence Bio and
`est_bio` both record **Ecocert `FR-BIO-01` since 2020-11-11**. Guilbert Gillet: canonical tags
**`Biodynamic`** with zero register support, and the real organic registration carries
`datePremierEngagement` **2024-07-13, state `C2`** — **two years after the 2022 vintage on the
list**, so neither word can be said of these bottles. 🔴 **`CDX-189` is the sharper form: a canonical
record describes a cuvée that has never existed** (`mouzon-leroux-l-assemblage-2015`, zero hits
across the live site, 371 archived URLs, Demeter, the Club fiche and COLA; the real wine is
`Les Fervins`).

**Filed `CDX-161` … `CDX-220`.** ⚠️ **`CDX-165` must be retracted *as half-right*, per
`D-2026-08-09-02`.** Other findings worth carrying: `CDX-187` — **Club Trésors de Champagne
membership is time-varying** (Mouzon-Leroux was member #24 from 2014 to **2018-05-23**, absent
today), so checking only the live roster *or* only the archive each yields a confident wrong answer,
which bears directly on the **17 unexamined `special club` records**; `CDX-183` — the Champagne
CDC's cru communes are **pre-2016 names INSEE no longer recognises**, but `geo.api.gouv.fr` carries
the mapping (`51030` → `anciensCodes ["51064","51347"]`), so the zero was a query defect, not a data
absence; `CDX-185` — **authenticating a Champagne site by the SIREN in its mentions légales fails**,
because the printed number is the **CIVC's** (narrowed by `CDX-196`: read *whose* number it is);
`CDX-193` — a COLA **homonym trap**, where `%TEMOIGNAGE%` returns exactly one approval that is **not
this wine** and only `Grape Varietal(s)` separates them; `CDX-210` — the **BIVB endpoint used by
earlier dossiers is dead**, returning the homepage 200 for every query including its own previously
live control; `CDX-220` — **a URL recorded as working in a prior dossier is not a durable route**
(Batch 23's INTEGRITY export now 404s on four dates).

---

### Batch 25 (superseded by the above)

**Status: 6 of 6 written, 🔴 6 of 6 cleared the bar.** The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`): the objective is **minimising unfinished producers at the
established quality standard**, and bottle coverage is informational only. Phase 25 ran under
**`D-2026-08-08-17` — Akio authorised it with Research as the *only* execution priority and deferred
`CDX-45`, `CDX-135`/`CDX-136` and the Restaurant Beta trigger by name.** Selection order unchanged —
**① official producer-authored evidence ② former first-party archive availability ③ institutional
publisher availability ④ profile mixing ⑤ producer completion**, with **bottle count permanently
ignored** (`D-2026-08-08-04`) and the **archive probe used for ordering only**
(`D-2026-08-08-14`, confirmed by `D-2026-08-08-18`). Run at **2 concurrent agents**, Opus / Medium,
in three waves. **No cache existed for any of the six.**

| Producer | Region / profile | Completeness | Confidence | Bar |
|---|---|---|---|---|
| **Domaine Mie Ikeno** | Japan · Yamanashi/Yatsugatake · **first Japanese producer** | **88%** | High | ✅ batch best |
| **Domaine Petitot** | Nuits-Saint-Georges · both rows `exact` 1.0 | **87%** | High | ✅ |
| **H. Goutorbe** | Champagne · Aÿ, Spécial Club | **85%** | High | ✅ |
| **Frédéric Leprince** | Côte de Beaune · négociant-éleveur | **79%** | Medium-High | ✅ |
| **Alex Moreau** | Chassagne-Montrachet · **producer voice = 0 URLs** | **72%** | Medium-High | ✅ |
| **Crété Chamberlin** | Champagne · Moussy · **site live, says nothing** | **71%** | Medium-Low | ✅ |

**Coverage: 665 / 704 bottles (94.5%) across 146 dossiers. Remaining: 36 producers / 39 bottles.**
🔴 **The binding producer criterion is 146 / 182 = 80.2%** (was 76.9%). ⚠️ **The divergence between
the two numbers narrowed again to 14.3 points, from 15.9.**

🔴 **Both coverage numbers now exceed 80%.** The Restaurant Beta trigger asks for "Research over
80%"; the question of *which* number it meant has been open eight batches and **no longer has to be
answered for the condition to be met.** ⚠️ **Recorded only — Akio deferred the trigger by name in
`D-2026-08-08-17`, and Beta planning has not been started.**

🔴🔴 **The headline is that the cheapest fix in `CODEX_TASKS.md` stopped being single-sourced.**
`CDX-135`/`CDX-136` were recorded from A. Margaine alone; **H. Goutorbe reproduces them exactly**
(`CDX-147`) — two rows in `source_section` `SPÉCIAL CLUB`, printing `Grand Cru Brut` with
`label: null`, against canonical's `classification: "Grand Cru Brut Special Club"`; **2012 exists
and was missed, 2015 is genuinely absent, same `match_state`, opposite correct handling.** And
**Domaine Mie Ikeno shows the same mechanism on two further fields** (`CDX-148`): both its rows have
matching canonical records, one reachable via `classification` and the other via `subregion`, each
carrying the printed menu string verbatim. ✅ **`CDX-149` bounds the fix: `source_section` exists on
0 of 928 canonical records** — and that same measurement is what proved Alex Moreau's rows
*genuinely* absent rather than missed.

🔴🔴 **The batch's second theme is that a brief written by the orchestrator was itself a defect**
(`CDX-152`). It instructed an agent to test a `Grand Cru` mention against **the commune of the
registered siège**; the cahier des charges keys the mention to the **harvest**, and a Moussy house
bottling grand-cru-sourced fruit as `Grand Cru` is entirely legal. ✅ **The agent refused the test
before executing it.** 🔴 **Run as written it would have produced "the menu is wrong" — `CDX-132`'s
inversion reached by reasoning rather than extraction, and therefore invisible to every extraction
control this workstream has built.** ✅ **`D-2026-08-08-15` now extends from controls to
instructions: a brief's stated test is evidence like any other.**

🔴 **And for the first time the *menu* is the defective side** (`CDX-151`): a $340 row prints
`Volnay Premier Cru` for a wine the homologated cahier des charges places at village level, with
canonical correct and the matcher returning `exact` / `1.0` regardless. **Fourth consecutive batch
in which `confidence 1.0` carried no information about correctness.**

🔒 **Before Burguet was researched, `CDX-130` was documented only, on Akio's explicit instruction —
no implementation, no canonical write, no matcher change** (commit `341d825`). **The dossier does
not assert that `Alain Burguet` and `Jean-Luc & Éric Burguet` are the same bottler; the central
question of whether the 2005/2006 Clos-de-Bèze is a domaine or a négoce bottling remains `❓`.**

🔴🔴 **The headline is that Batch 23's probe verdict was overturned by the cleanest possible test**
(`D-2026-08-08-14`, narrowing `D-2026-08-08-13`). The probe had deselected exactly two producers,
both at **3 recoverable first-party URLs**, and predicted they could not be reached. Akio approved
both for Batch 24 and **both cleared** — Brochet at 72% on 🏛 CDC + registry with `Winemaking` and
`Style` at **5% each**, Burguet at 76% on the registry seam plus 🏢 BIVB. 🔴 **The probe measures
the recoverability of the producer's *voice*, not the dossier *ceiling*; the registry, INAO and
institutional layers are largely uncorrelated with it. It may order work; it may not refuse work.**
⚠️ **One of the two losing measurements was also simply wrong**: Burguet's site exists at
`domainealainburguet.**fr**` (38 URLs, six live cuvée pages) — Batch 23 measured the `.com`, a 2025
Gandi parking page — and it was found because 🏢 BIVB's archived fiche prints
`contact@domainealainburguet.fr` (`CDX-134`). ✅ **Read directories for email domains, not only for
outbound links, and settle the TLD before treating a probe as a verdict.**

🔴🔴 **The batch's second theme is that every control this workstream relies on failed at least
once, three of them in the direction that yields a confident wrong answer** (`D-2026-08-08-15`).
**PDF extraction injects whitespace into hyphens** — a cahier des charges search for
`Villers-aux-Nœuds` returns 0 because the text reads `Villers -aux-Nœuds`, and stopping there
produces 🔴 **"the menu's `Premier Cru` is wrong", the exact inverse of the truth** (`CDX-132`; two
agents hit it independently, and a self-rolled extractor separately returned 0 hits for the word
`Champagne` on a CID-font PDF). **COLA md5 comparison is not a discriminator** — the interstitial
embeds a per-request support ID, so identical challenges necessarily differ (`CDX-133`, correcting a
finding made earlier in the same batch). **Agence Bio returns 0 on the siège SIRET and 1 on the
établissement SIRET** (`CDX-137`). **An institutional 404 came back at 229,988 B against a valid
page's 228,633 B** (`CDX-139`). ✅ **`CDX-111` said do not report absence when the control fails;
this batch adds: first prove the control is alive, using the query's own parameters.**

🔴🔴 **`label = null` gained a third meaning, and it is the cheapest fix in `CODEX_TASKS.md`.**
A. Margaine's two rows print `Premier Cru Brut` with `label: null` inside the section
`SPÉCIAL CLUB` — 🔴 **the cuvée name was promoted into `source_section`**, and canonical's
`classification` reads `"Premier Cru Brut Special Club"`, containing the menu string as a subset.
**The matcher reads neither field** (`CDX-135`). 🔴 **And the two rows in that section are
`unresolved` for opposite reasons — 2014 exists in canonical and was missed (`CDX-130`'s shape
recurring, filed `CDX-136`), 2018 is genuinely absent — so a bulk pass keyed on `match_state` would
create a duplicate and a wrongly-new record from the same two rows. 17 `special club` records are
unexamined.** ✅ 🏢 **Club Trésors de Champagne names A. Margaine directly** —
*"22 Clubmen ont tiré le millésime « Spécial Club » 2014"*.

🔴 **`CDX-45` fired once in six, in its most total form yet: David Léclapart has no website** (12
candidate domains, 0 URLs; the contact is an ISP address) **and 🏢 Biodyvin lists Instagram and
Facebook as the official contact** — declined, taking `L'Artiste`'s cépage, both cuvées' printed
dosage wording and the 2012/2015 harvest accounts with them. 🔴 **The Ulysse Collin shape by a new
route: not a restrictive ToS on a rich site, but a producer whose entire voice lives on platforms
the rules decline. Rate now 10 of 32; Akio's ruling remains the highest-value open item.**

⚠️ **Marcel Juge is the sub-bar dossier, and the register closed an identity the trade has not.**
🏛 `MARCEL JUGE` (EI, SIREN `324296920`, Cornas) ran **1982-04-08 → 2017-12-31**, so **both menu
vintages fall inside the entity's life** — the "wine made after the domaine dissolved" reading is
false on the register. ⚠️ **But registered existence is not cultivation**, no successor or négoce
entity exists, and who bottled the 2014/2015 is **unretrieved, not unregistered** (COLA challenged).
🔴 **`Farming` 55% and `Important Cuvées` 60% are the ceiling, both from one cause, and nothing was
padded to conceal it.**

---

### Batch 23 (superseded by the above; retained for the probe record)

| Producer | Region / profile | Completeness | Confidence | Bar |
|---|---|---|---|---|
| **Beaurenard** | Châteauneuf-du-Pape · loud, fully certified | **88%** | High | ✅ batch best |
| **Champy** | Beaune · négociant × domaine | **86%** | High | ✅ |
| **Pascal Jolivet** | Sancerre / Pouilly-Fumé · négociant × domaine, Loire | **86%** | Medium-High | ✅ |
| **Cécile Tremblay** | Côte de Nuits · thin, reticent | **84%** | Medium | ✅ |
| **Georges Laval** | Champagne · RM grower, thin | **79%** | Medium | ✅ |
| 🔴 **Antica Terra** | Oregon · US registry-stack probe | 🔴 **66%** | Medium | 🔴 sub-bar |

**Coverage: 641 / 704 bottles (91.1%) across 134 dossiers. Remaining: 48 producers / 63 bottles.**
🔴 **The binding producer criterion is 134 / 182 = 73.6%** (was 70.3%). ⚠️ **The divergence between
the two numbers narrowed again to 17.5 points, from 19.0.**

🔴 **Unwritten and carried forward: Emmanuel Brochet and Jean-Luc & Éric Burguet** — both by probe
(`D-2026-08-08-13`), **not** by any failure or budget stop.
> ✅ **Resolved in Batch 24: both were written and both cleared the bar (72% and 76%), which is what
> narrowed `D-2026-08-08-13` into `D-2026-08-08-14`. Read the Batch 24 section above first.**

🔴🔴 **The Internet Archive probe was promoted from a research step to a selection instrument, and
it decided both of Akio's paired slots by margins that were not close** (`D-2026-08-08-13`).
**Georges Laval beat Emmanuel Brochet 742 recoverable first-party URLs to 3** (`georgeslaval.fr`
683 URLs 2013-11 → 2026-05 with **52 captures in 2017**, plus a former domain holding a 2008 Ecocert
certificate; Brochet's own domain is **3 URLs, one day in 2011, a Flash splash page**).
**Cécile Tremblay beat Jean-Luc & Éric Burguet 32 to 3** — and the decisive fact is not the count
but that Tremblay's **2020-08-04 capture already carries both menu cuvées**, bracketing the 2018 and
2020 harvests, whereas Burguet's domain was **registered 19–20 years after** its 2005/2006 bottles
and its live host is a **Gandi parking page**: a site never existed. 🔴 **The probe must be applied
to the vintages on the menu, not to the producer in the abstract** — 🏢 BIVB carries a fiche for
*both*, which is precisely why the corrected predictor rather than institutional coverage is what
discriminated.

⚠️ **Two probe traps were measured and both are now procedure.** A name-shaped probe returned
`champagne-brochet.com` (**312 URLs, 20 cuvée technical PDFs**) as the strongest Brochet candidate —
🔴 **it is Brochet-Hervieux of Écueil, a different real producer** (`CDX-103`). And **domain guessing
went 0 for 11** on the Côte-de-Nuits pair; the working URL came from the 🏢 BIVB fiche's outbound
link, first try (`CDX-125`). **Attribution is confirmed by cuvée names and address, never by the
domain string.**

🔴🔴 **The quality predictor needs a third variable, and Akio's outstanding `CDX-45` ruling is what
supplies it** (`D-2026-08-08-12`). Antica Terra satisfies `D-2026-08-08-09` emphatically —
**1,364 archived URLs, 2001-03-06 → 2026-07-23, 1,116 × HTTP 200, 118 captures in 2022 and 68 in
2023**, both menu vintages straddled — and still came in **sub-bar at 66%**. The site's `robots.txt`
permits everything but `/wp-admin/`; **its ToS forbids automated retrieval**, so **253 URLs were
declined**. 🔴 **The predictor is therefore: *did a voice speak* × *is it recoverable* × **is
recovery permitted***, and the third term is unruled. ✅ **A genuinely useful refinement came out of
it: a ToS takes the producer's *subjectivity* — cellar practice, self-described style, narrative —
but not the producer's *facts*, because the facts are usually already registered by someone else.**
The agent first scored `Farming` at 10% as ToS-lost and **recovered it to 85% from certification
registries alone**; the shortfall is concentrated in `Winemaking` 5%, `Style` 0%, `History` 15%.
🔴 **Estimated ceiling for a ToS-blocked producer: ~65–70% — permanently at the bar.** ⚠️ **So "the
ToS does not forbid automated retrieval" is now a *de facto* selection criterion. It is recorded,
not adopted** — adopting it would silently shrink the remaining pool, which is Akio's call.

⚠️ **On the derived Archive-vs-ToS question, Batch 22's four-way split became a convergence — but
the convergence was measured to be wrong in two directions.** Three agents took the same middle
position: use the **CDX index only** (URLs, timestamps, status codes, MIME) and fetch **no archived
page bodies**, on the ground that metadata about what existed is not a copy of the protected text.
Two measured its cost at **zero** for their rows. 🔴 **But Pascal Jolivet measured a real loss** —
index-only would have failed to resolve a live internal contradiction (`12 mois` vs `9 mois`
élevage), because metadata shows *that* a 2013 PDF existed, not *what it said* (`CDX-120`) — **while
Cécile Tremblay measured the exact opposite**: the archived pages were textually **identical** to
today's, so the archive's entire contribution was **the date**, which is the straddle proof, and
index-only would have kept it (`CDX-127`). 🔴 **The middle position is cheap for confirming
existence and expensive for recovering content, and which a dossier needs is not knowable before
the probe.** **Akio's ruling is now the single highest-value one open.**

🔴 **The `CDX-87` négociant/domaine axis resolves — but not where it was expected to.** Champy: the
négoce SAS (`CHAMPY`, SIREN 328221874, NAF 46.34Z) is **itself the sole
`Gérant et associé indéfiniment responsable` of `DOMAINE CHAMPY`** (403578974, 01.21Z), and Agence
Bio independently splits the two by *activité* (`Préparation/Stockage` vs `Production/Raisin de
cuve`). Pascal Jolivet has the same two-layer shape but linked by a **third** entity
(`JOLIVET DIFFUSION`) as *associé indéfiniment responsable* of the SCEV — **9 family entities
mapped**. 🔴 **The evidence that was supposed to settle domaine-vs-négoce does not: the bottling
mention identifies the *bottler*, not the fruit source** (`CDX-118`). Jolivet's `LE GRAND CHEMARIN`
— 100% estate-owned since 1993 — still prints `Maison Pascal Jolivet`, and **none of four label
images prints `à la propriété`.** ✅ **What worked instead was Agence Bio's `activites` field**, which
separates `Production` from `Préparation` at entity level. ✅ **And Jolivet states the split
numerically in its own words** — `environ 80% … les autres 20% étant achetés auprès de partenaires
vignerons` — 🔴 **while the 🏢 Pouilly syndicat writes `On renonce au négoce.` Both preserved,
unresolved** (`CDX-30`).

🔴 **The US registry stack does not substitute for the French one, and the gap is categorical rather
than one of coverage.** Antica Terra was selected to probe the hole Opus One exposed.
**INSEE-RNE → Oregon SoS + TTB FOIA permittee list** (50 state schemas, no federal id, active-only).
**Agence Bio → USDA Organic INTEGRITY** (bulk, 78,477 operations, and it *does* carry
Surrendered/Suspended ≈ `ARRETEE`) — **stronger than expected, but with no stable key, so `CDX-85` is
unavoidable**. **HVE → 🔴 nothing**; LIVE is closest and publishes no dates. **INAO cahier des
charges → 27 CFR § 9.202 + § 4.23/4.25 + OAR 845-010** — 🔴 **categorically different: a CDC is a
norm, an AVA is a description**, imposing no yield, farming or winemaking rules whatever.
**Interprofession → Oregon Wine Board census + WVWA**, in which 🔴 **Eola-Amity Hills is not broken
out** (10 AVAs collapsed into one region). ✅ **Three US-only layers have no French equivalent and
are worth keeping: SEC EDGAR** (Houlihan Lokey's 2024-07-26 DEF 14A discloses *"Antica Terra Winery,
which is approximately 14% indirectly owned by Mr. [Scott J.] Adelson"* — the **second** time
investor-side disclosure has pierced producer silence; ⚠️ its absence from the 2023/2025/2026
proxies is the **$120k threshold**, not divestment), **state liquor-licence open data**, and
**USGS EPQS + Census Geocoder**, which works as a boundary instrument *because* AVAs are contour
definitions. 🔴 **`Antica Terra` is not a legal entity** — all three government systems say
`MAKK WINE, LLC`, and a brand-string search of Oregon SoS returns **zero**. 🔴 **Oregon label law
beats federal: varietal 90%, appellation 95%** (vs 75%/85%). 🔴 **Both menu vintages predate the
organic certification** (NOP `8150026808`, effective **2025-05-08**, CROPS scope only) and **no
registry shows a HANDLING/Winery scope**, so the wine can never be labelled organic or biodynamic.
⚠️ **The `CDX-93` authenticity gate does not port** — the US has no SIREN and no mentions légales;
the recorded substitute is **Oregon SoS registry number + registered agent + TTB permit / COLA
applicant name + RDAP domain age**.

🔴 **Two menu rows that looked like transcription errors were adjudicated in opposite directions,
both by first-party evidence.** ✅ **Beaurenard's `Le Boisrenard` is bottled in both colours and the
menu is correct** — the producer's own `/vins/` lists it twice with per-vintage pages
(`vin?id=1T7GQF` Rouge 2021, `vin?id=12VQ3F` Blanc 2022) and signed technical fiches; 🏢 **Demeter
France's certified-operator record for `SCEA PAUL COULON` lists them as separate certified products**
with vintage ranges covering both; 📄 the CDX index shows the red/white pair back to **2004**.
🔴 **So `source_quality_flags: ["section_colour_conflict"]` is a false positive** (`CDX-116`), and it
fires on only one row of the pair. 🔴 **The real risk is the inverse of the flagged one: the two
labels are typographically identical — only the capsule colour and the neck-collar year distinguish
them.** ✅ **Cécile Tremblay's two rows are both correctly ranked** — `Très Girard` is not among
Morey-Saint-Denis's 20 premier cru climats, so the row rightly omits `Premier Cru`; `Aux Murgers`
is a Nuits-Saint-Georges premier cru, so the other rightly carries it. ⚠️ **But the statutory climat
is `Aux Murgers` while the producer and the menu both write `Les Murgers`** — the menu is copying
the label, not erring (`CDX-131`).

🔴🔴 **The batch's highest-value data findings are four faces of one defect: the matcher loses a
real canonical record because the string it was given differs from the string the record was filed
under.** `CDX-101` — a **single grapheme** (`Hauts` vs `Hautes`) yields `unresolved` / `0.0` against
a record agreeing on producer, vintage, rank, dosage **and** colour, **with no near-miss emitted at
all**. `CDX-130` — 🔴 **canonical holds `burguet-clos-de-beze-2005` and `-2006` under
`producer: "Alain Burguet"`, matching appellation and vintage exactly, while both OBP rows report
"no match, no alias, no approximation"; the miss is purely a generation of the family.**
`CDX-124` — 🔴🔴 **`producer:pascal-jolivet` is written into `mapping.json`, `shells.json` and tenant
`t-btg` with `producer_state: exact` and `confidence: 0.9`, and canonical contains zero matching
records: a dangling reference with a high confidence score attached.** `CDX-97` — 🔴 **TTB COLA brand
search is not substring matching: `CHAMPY` → 102 records, `MAISON CHAMPY` → 279, and the two sets
are disjoint**, so querying the printed string alone loses the side both OBP wines live on.
⚠️ **`CDX-87` named the coin-flip; these four measure the misses.**

🔴 **A second correction to this project's own verification method, three batches running.**
`CDX-98`: **public-CSV row counts are not a stable positive control** — the *same* HVE annuaire file
(md5 `19eb9c2c…`) yields **25,446 / 25,331 / 25,330** rows via `splitlines()` / `split('\r\n')` /
`csv.reader`, because **116 bare `LF`s sit inside quoted fields**. Measured identically by two
agents. 🔴 **This extends `D-2026-08-08-10`: "read it in Python" is not sufficient — CSV needs a CSV
parser, and whoever quotes a row count must name the parser.** ✅ Batch 22's `25,329` was right.
🔴 **`CDX-106` is the same shape at the network layer**: `ttbonline.gov`, `egov.sos.state.or.us` and
the USDA INTEGRITY API all return **HTTP 200 carrying challenge or SPA shells, including for paths
that do not exist**, so no status-code liveness check on those hosts means anything — and
`CDX-126` adds the parked domain, which returns 200 with a correct Content-Type and gets archived.
🔴 **`CDX-111` states the discipline that follows: when the positive control itself fails, no
absence may be reported at all** — ROC's directory CSV 404s and known holders are missing, so
nothing can be concluded from it.

🔴 **`CDX-129` is the batch's most dangerous method finding and it fired twice: the vintage was made
by an entity that no longer exists.** Georges Laval's **2017** was made under **SIREN `399628148`
(`VINCENT LAVAL`, EI, 1995-01-02 → 2020-05-31)**, not today's `EARL GEORGES LAVAL` (created
**2020-06-01**); Burguet's **2005** sits exactly on the seam between `ALAIN BURGUET` (activity ended
**2004-12-31**) and `DOMAINE ALAIN BURGUET` (created **2005-01-01**). 🔴 **A registry lookup keyed to
the current entity misses it silently, and every certification date then attaches to the wrong
company.** ⚠️ **Related and measured: `CDX-123` — the HVE annuaire is *opt-out* and covers only
~29% of Sancerre, so "absent from HVE" supports "not listed", not "not certified"**, and the Comité
Champagne directory turned out to be **opt-in oenotourism** (Bérêche, Vilmart and Egly-Ouriet are
all absent), so **its absences carry no signal whatever**.

🔴 **`CDX-76` fired in 4 of 6, and for the first time in both directions.** ⚠️ **A false alarm:**
Georges Laval's `dateArret 2022-11-22` is a **same-day entity-name transfer**, not a lapse — the
successor record carries the same `datePremierEngagement 1995-03-15`, so 2017 is inside the window.
🔴 **Two genuine misses:** Pascal Jolivet holds **two** dates under one house (SCEV `2018-06-28`
`Production` covers both harvests; Maison `2023-01-24` `Préparation` **does not reach the 2022**),
and Antica Terra's certification is **CROPS-only and effective 2025-05-08**. ✅ **One clean pass:**
Cécile Tremblay, Ecocert `2005-08-04`, `dateArret: null`. 🔴 **The fix needs three axes — scope, a
date range, and the entity the date belongs to — not one flag.** ⚠️ **And `CDX-105` is the inverse
failure: canonical asserts "Biodynamic farming (Demeter certified)" for Georges Laval while the
words *biodynamie* and *Demeter* occur zero times across 12 live pages, 4 archived pages and the
2009 PDF.**

🔴 **Two briefing premises were falsified in the statutory text itself, which is worth recording as
a caution about received knowledge.** The 2011 Châteauneuf-du-Pape cahier des charges contains
**zero** occurrences of `mise en bouteille` / `région de production` — **there is no
bottling-in-region obligation** — and **irrigation is not banned** (`L'irrigation peut être
autorisée … D. 645-5`; only voluntary submersion and fertigation are). The `tri qualitatif` and
manual-harvest obligations *are* real. ⚠️ Likewise **hand-harvesting is not required** by either the
Sancerre or the Pouilly-Fumé CDC — it is safely a house choice, the inverse of Jamet. 🔴 **And
`CDX-119`: the current CDC is not the version that governed a vintage** — Pouilly-Fumé needed
**three** texts (2022 harvest → arrêté 2 Sept 2022; 2024 harvest → arrêté 14 June 2023; the current
13 Dec 2024 text governs neither), and the `élevage sur lies fines` obligation was **new in 2023**,
so it did not apply to the 2022 Indigène.

**Filed `CDX-97` … `CDX-131`**, plus evidence added to `CDX-45`, `-46`, `-86`, `-76`/`-90`, `-43`,
`-30`, `-9`, `-41`/`-69`. ✅ **`CDX-86` did not reproduce** — its discipline was followed rather than
tested, and **its measured cost is real**: only one COLA label image was fetched
(md5 `2660ac201758b01a6690752c86cb2f44`), so `Chablis_FL.JPG` on COLA `25171001000018` — **the OBP
wine's own label** — went unread, and settling both Champy rows by label now needs two further
sessions. 🔴 **COLA was open once and challenged four times on the same day across six agents**, a
third independent confirmation of `D-2026-08-08-07`'s session scoping.

---

### (Historical) Batch 22 — 6 of 6 written, 4 of 6 cleared the bar.

The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`): the objective is **minimising unfinished producers at the
established quality standard**, and bottle coverage is informational only. Phase 22 ran the
recommended six under `D-2026-08-08-04`'s selection rule — **① institutional evidence availability
② official producer-authored evidence ③ profile mixing ④ producer completion, bottle count not a
criterion**: **Opus One, Château La Conseillante, Ulysse Collin, Jamet, Leroy, Domaine Coche-Dury.**
Run at **2 concurrent agents**, Opus / Medium. **No cache existed for any of the six.**
⚠️ **The permitted substitution of Clinet or Cédric Bouchard was evaluated and declined** — both are
single-row producers with the same institutional profile as candidates already listed, so neither
showed materially stronger official-source availability.

✅ **Cleared: 4.** La Conseillante ~88% / Medium-High, Opus One ~78% / Medium-High, Jamet ~78% /
Medium, Leroy ~78% / Medium-High.
🔴 **Sub-bar: 2.** Coche-Dury ~65% / Medium, Ulysse Collin ~52% / Low-Medium — **absence proved
positively at every layer in both cases, not padded.**

**Coverage: 629 / 704 bottles (89.3%) across 128 dossiers. Remaining: 54 producers / 75 bottles.**
🔴 **The binding producer criterion is 128 / 182 (70.3%) — it has crossed 70% for the first time.**

🔴🔴 **The batch's most valuable result is that its own prediction was half wrong, and the half that
failed produced a better predictor** (`D-2026-08-08-09`). **Ulysse Collin and Coche-Dury were both
named as expected failures and both landed sub-bar. Leroy was named as the third such profile and
cleared at 78%.** The distinguishing fact is not institutional coverage — **BIVB's sitemap holds
4,194 URLs with 0 for Leroy, and lists 1,167 winegrower fiches including 53 in Meursault with
Coche-Dury absent** — but that **Leroy's own former site published complete holdings with parcel
areas in both a 2005 and a 2014 version, still recoverable from the Archive.** 🔴 **Restated
predictor: a voice that was once put down can be recovered; a voice never raised cannot.** ⚠️ **The
practical consequence is cheap and immediate — check the Archive for a former first-party domain
before selecting a silent producer.**

🔴🔴 **A correction to this project's own verification method, and it is the second consecutive
batch to produce one.** `D-2026-08-08-10`: **`CDX-78`'s corrective stands but its stated mechanism
is withdrawn.** The HVE annuaire false negative is **not** latin-1 — it is **`grep`'s binary-file
detection**, confirmed on three registers by three agents, with **zero NUL bytes** and the trigger
narrowed to the invalid-UTF-8 byte `0xE9` at **offset 43, inside the header line**. 🔴 **`grep -c ""`
— the positive control the rule prescribes — is suppressed by the same defect, so the control
cannot detect the failure it exists to detect.** ⚠️ **The distinction is not pedantic: a latin-1
framing suggests adding an encoding flag and continuing to use `grep`.**

🔴🔴 **And its mirror was found the same day.** `CDX-86`: **the TTB COLA label-image endpoint served
one image under seven different filenames** — 7 byte-identical streams, all HTTP 200 with correct
Content-Type; one fresh session per image returned 5 distinct images. 🔴 **The project now records a
mechanism that fabricates absence and a mechanism that fabricates evidence, and neither is visible
from status codes, content-type or body length.** ⚠️ **Label images are the decisive route for
`_parts.label` classification, so this one strikes at the batch's most-used technique.**

🔴 **`CDX-87` is the highest-value data finding.** OBP prints the bare string `Leroy`; the matcher
resolved it to `Domaine Leroy`, stamped `producer_state: exact`, searched that producer's 7 cuvées
and emitted `unresolved` / `0.0` — **while `leroy-fixin-2009` sat in canonical under
`producer: "Maison Leroy"`, matching on appellation and vintage.** ⚠️ **Both resolutions are equally
valid under the same rule; one was chosen silently and `exact` was printed for a coin-flip.**
🔴 **Research then closed the question: Domaine Leroy did not bottle a Fixin at all — its own
published holdings for 2005 and 2014 bracket the 2009 vintage and neither lists Fixin or Brochon —
so the matcher picked the one entity that could not be right.**

**Filed `CDX-85` … `CDX-96`**, plus the `CDX-78` mechanism correction. 🔴 **`CDX-93` is a new species
of `CDX-43` and a source-authenticity threat rather than a data defect: fabricated AI-generated
"official" producer sites.** `ulysse-colin.com` (one letter off, titled *"Official Website"*, now
HTTP 451 after a takedown); `domaine-leroy.fr` and `maison-leroy.com` sharing **one Google Analytics
ID across two different legal entities**, with **zero SIREN across 911 KB of JS**, while the
family's 26-year-old Gandi domains sit parked. 🔒 **No content from any of them was used.**
🔴 **The rule it suggests: producers with no institution publishing for them are exactly the ones
whose information vacuum gets filled by fabrication — so the thinnest dossiers sit in the most
contaminated search space.**

🔴🔴 **`CDX-45`'s worst case is now measured, and it is total rather than partial — twice.**
**Ulysse Collin: 9 URLs declined, zero requests issued, and no alternative route exists** — the RM
number, the label photograph, the disgorgement date and every historical year live only in the
declined layer, and the dossier is sub-bar partly because of it. **Opus One: `robots.txt` fully
permissive, ToS forbids automated capture, so zero body pages were fetched — including the exact
2022 vintage pages the dossier needed.** 🔴 **Rate now 7 of 20, still ~1 in 3.**
🔴🔴 **Batch 22 also opened a second, narrower question underneath `CDX-45`, and it needs Akio as
much as the parent does: may the 📄 Internet-Archive layer be used when the live site's ToS forbids
reproduction?** ⚠️ **Four agents took four positions in one batch** — Opus One declined the archive
entirely on the reasoning that an archive of the same content carries the same restriction; Ulysse
Collin took an explicit middle position (archive only to restore the producer's own domains);
Leroy used it fully after enumerating all 139 archived URLs and establishing the old site **had no
ToS page at all**; Coche-Dury found the question never arose (no same-domain history exists).
🔴 **Batch 21's Rieussec drew much of its Farming/Winemaking/Style depth from that layer. The
dossiers are not applying one rule, and the inconsistency is now measurable across batches.**

---

### (Historical) Batch 21 — 6 of 6 written, 5 of 6 cleared the bar.

The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`): the objective is **minimising unfinished producers at the
established quality standard**, and bottle coverage is informational only. Phase 21 **resumed the
batch a spend limit had interrupted, without redesigning it** — **Hudson, Sylvain Cathiard,
Domaine Zind-Humbrecht, Domaine William Fèvre** carried forward exactly as selected — **plus two
added from the 1-bottle tail**: **Pommery** and **Château Rieussec**. Run at **2 concurrent
agents**, Opus / Medium. **No cache existed for any of the six.**

✅ **Cleared: 5.** Zind-Humbrecht ~86% / Medium-High, Pommery ~86% / Medium-High, Hudson ~84% /
Medium-High, William Fèvre ~84% / Medium-High, Château Rieussec ~82% / Medium-High.
🔴 **Sub-bar: 1.** Sylvain Cathiard ~52% / Medium — **absence proved, not padded.**

**Coverage: 623 / 704 bottles (88.5%) across 122 dossiers. Remaining: 60 producers / 81 bottles.**
The binding producer criterion is **122 / 182 (67.0%)**.

🔴🔴 **The batch's deliverable was the 1-bottle-tail test, and it settled `D-2026-08-08-04` by
measurement.** That decision retired the bottle-count tier ordering **on an argument**; Batch 20
never reached the test. 🔴 **All four 1-bottle producers cleared, at 82–86%, and the single sub-bar
dossier holds TWO bottles.** ⚠️ **The tail is not shallower than the 2-bottle tier — source depth
tracks institutional coverage, not bottle count. The tier ordering stays retired.**

✅ **`D-2026-08-08-05`'s corrected heuristic held on its first real test, and the failure identifies
itself.** Selection keyed on **institutional coverage rather than producer size**. The two producers
chosen *because* an institution publishes for them — Pommery (Euronext-listed parent, audited URD)
and Rieussec (DBR Lafite) — **both cleared**, and 🔴 **the one failure is the one producer for whom
nobody publishes at all: Sylvain Cathiard, a famous and expensive Vosne-Romanée domaine.** **Size
and prestige predicted nothing; institutional coverage predicted the outcome exactly.**
⚠️ **Two confirmations is not a law.**

🔴🔴 **The batch's structural finding is a method failure, not a data failure — the first one this
workstream has produced.** Every absence claim here is accepted only when a **positive control**
proves the route works. **`CDX-78`: a latin-1 official register defeats both halves at once.**
`grep -i "rieussec"` over the 25,445-row HVE annuaire returns **exit 1**, while Python's `csv` with
explicit latin-1 finds **two rows**; `grep -c "sauternes\|fargues"` returns **0** where **34 rows**
exist. 🔴 **The control fails identically, so the operator cannot distinguish "absent" from
"unreadable".** ⚠️ **Forward-binding; it does not assert that any specific earlier finding is wrong.**

🔴 **Second structural finding: `CDX-46` is restated as *session-scoped* (`D-2026-08-08-07`).**
Five agents measured **three distinct behaviours in one day** — connection reset with no challenge
(2), HTTP 200 with an F5/BIG-IP CAPTCHA interstitial (3), and 🔴 **on Rieussec the base landing page
itself was challenged**, so `D-2026-08-08-02`'s "the basic search is open" did not hold. The action
axis survives; it is no longer sufficient. 🔒 **Nothing solved, nothing bypassed.**

**Filed `CDX-78` … `CDX-84`.** 🔴 **`CDX-80` is a modelling defect the intake had already flagged
`_collision_risk: HIGH`** — canonical stores the *product name* `Y by Yoshiki × Pommery` in the
`producer` field, so the Champagne house has **no producer entity at all**. 🔴 **`CDX-79` extends
the `label` state enum twice and once onto a different field** — `overloaded` (Alsace) and
`producer_carried` (Bordeaux) are exact mirrors, found independently in one batch. ✅ **All six
dossiers carry the column-1 anchored `reached_70:` line** that completion criterion 3 requires.
🔴 **`CDX-45` is unchanged and still the one outstanding Akio ruling, now at 5 of 14.**

---

### (Historical) Batch 20 — stopped at 2 of 6 — ⚠️ by a monthly spend limit, not by any research finding.
🔴 Both written dossiers cleared the bar.** Selection ran for the first time under
`D-2026-08-08-04`, which **retires the bottle-count tier ordering**: priority is now **① official
producer-authored evidence availability ② profile mixing ③ producer completion**, and bottle count
is no longer a criterion. Six were selected — **Leclerc Briant, Marc Hébrart, Hudson, Sylvain
Cathiard, Domaine Zind-Humbrecht, Domaine William Fèvre** — at **2 concurrent agents**, Opus /
Medium. **Both wave-1 agents terminated on the spend limit; waves 2 and 3 never launched.**

✅ **Cleared: 2 of 2 written.** Leclerc Briant ~88% / Medium-High, Marc Hébrart ~76% / Medium-High.
🔴 **Sub-bar: 0.**

**Coverage: 615 / 704 bottles (87.4%) across 116 dossiers. Remaining: 66 producers / 89 bottles.**
The binding producer criterion is **116 / 182 (63.7%)**.

✅ **The dossiers survived the stop, which refines the Batch 9 / Batch 13 lesson.** Both files were
**complete on disk** (101,639 B and 74,176 B, all fourteen headings in order) when the agents died
mid-verification. 🔴 **What a mid-batch stop actually loses is the agents' final report, not the
writing** — reconstructed by reading the dossiers, at **zero re-research cost.**

⚠️ **The prediction was wrong, and the correction is the more useful output.** Hébrart was selected
as the grower counterweight — *"the profile that fails"* — and **cleared**. 🔴 **It has no website
at all, and cleared because a trade association publishes on its behalf; one bottle photograph that
association hosts settled the legal entity, the RM status, the `Premier Cru` label legality and the
identity of both OBP rows.** ⚠️ **"Small grower" is not the predictor; "no institution publishes on
their behalf" is.** Phase 21 must key profile mixing on **institutional coverage**, not size.
🔴 **A 2-of-2 sample is not a baseline.**

🔴 **The 1-bottle-tail test was not reached.** Zind-Humbrecht and William Fèvre were in the
selection specifically to measure whether the 1-bottle tail's source depth differs from the
2-bottle tier. **`D-2026-08-08-04` therefore stands on an argument, not a measurement**, and the
test carries into Phase 21 unchanged.

**Filed `CDX-72` … `CDX-77`.** 🔴 **`CDX-73` is the first entry in `CODEX_TASKS.md` that is fully
solvable from data already present in the row** — the cuvée name sits in `source_section`, a field
nothing reads. 🔴 **`CDX-76` is the second customer-facing-harm entry after `CDX-26`** —
certification is granted per cuvée but stored per producer. ✅ **`CDX-46` recorded its first clean
negative in four batches** (`publicFormDisplay` 6/6 HTTP 200, 7 label images, no challenge) — **do
not generalise Batch 19's 3/3 to "always challenged".** 🔴 **`CDX-45` is unchanged and still the one
outstanding Akio ruling, now at 3 of 8.**

---

### (Historical) Batch 19 — 6 of 6 written, 4 of 6 cleared the bar. The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`): the objective is **minimising unfinished producers at the
established quality standard**, and bottle coverage is informational only. Six producers —
**Bollinger + Bérêche et Fils** (researched together as the Champagne pair), **Colgin, Dunn
Vineyards, Domaine Ghislaine Barthod, Domaine Denis Bachelet**. Run at **2 concurrent agents**,
Medium effort, Opus. **No cache existed for any of the six** — all were full research passes.

✅ **Cleared: 4.** Bollinger ~84% / High, Colgin ~78% / Medium-High, Dunn Vineyards ~76% /
Medium-High, Bérêche et Fils ~74% / Medium-High.
🔴 **Sub-bar: 2.** Domaine Denis Bachelet ~55% / Low-Medium and Domaine Ghislaine Barthod ~45% /
Low-Medium — **both absences proved, neither padded.** Barthod's `✅` and `📄` layers are **both
empty**: absence established on **seven routes**, each with a positive control.

**Coverage: 611 / 704 bottles (86.8%) across 114 dossiers. Remaining: 68 producers / 93 bottles.**
The binding producer criterion is **114 / 182 (62.6%)**.

✅ **The prediction was correct this time, and it was made in advance.** `NEXT_ACTIONS.md` predicted
**~4/6** and named the two small Burgundy domaines as the profile that fails. **It cleared exactly
4/6, and the two failures were exactly the two named producers.** 🔴 **Batch 18's 6/6 was correctly
not carried forward as a baseline** — profile mixing (Champagne ×2 / New World ×2 / Burgundy ×2)
remains the lever, and it predicted both the rate and the identity of the failures.

🔴🔴 **The batch's structural finding: `confidence 1.0` / `exact` was wrong for the third
consecutive batch, and this time the defect is in the matcher's own comparison, not in the data.**
Denis Bachelet row 1 matches menu `Côte de Nuits` to canonical `Côte de Nuits-Villages` on a **token
subset**, dropping `Villages` — **the one token that defines the AOC.** 🏛 The INAO cahier des
charges (real PDF, body verified) admits exactly five communes — **Brochon, Comblanchien, Corgoloin,
Fixin, Premeaux-Prissey** — and permits exactly one alternative name, `Vins fins de la Côte de
Nuits`. 🔴 **There is no AOC called "Côte de Nuits".** The same-shaped row 2 (printed string ⊂
canonical `name`) was called `unresolved`, and **its evidence string — "canonical キュヴェ 2 件に
一致無し" — is factually false**, since `bachelet-gevrey-1991` exists with that exact vintage and
subregion. **The matcher gave opposite verdicts to two identically-shaped rows in one producer.**

🔴 **A second structural finding, measured across two agents on the same day: `CDX-46` is
*action-scoped*, not site-scoped.** In an ordinary browser, COLA's `publicSearchColasBasicProcess.do`
and `viewColaDetails.do?action=publicDisplaySearchBasic` are **fully open** (961 hits for
`%BACHELET%` read successfully), while **`action=publicFormDisplay` — the only path to label
images — was challenged 3/3.** ⚠️ **This refines `D-2026-08-07-04` without contradicting it:** the
Colgin agent read 38 records and 6 label images in a browser, and the Barthod agent hit an image
CAPTCHA **in a browser too**. 🔴 **The consequence is concrete and it is what capped two dossiers:
no physical label could be read for Barthod or Denis Bachelet, and that is the single thing both
dossiers needed.** Batch totals: **`curl` 0/5; browser 1 of 3.** Nothing was bypassed.

🔴 **`S-2` was re-measured properly and the project's own figure was off by an order of magnitude.**
Batches 5–7 recorded "9+ records with quote-marks in cuvée names". The machine scan gives **89
records whose `name` is fully wrapped in literal double quotes, and 175 of 928 containing a double
quote at all.** ⚠️ **But 86 of the 175 use quotes meaningfully — a blanket strip would be wrong.**

⚠️ **A new PDF trap, and the existing check does not catch it.** All three Chambolle-Musigny INAO
product pages link a "Cahier des charges" that returns a **valid 120-page PDF of entirely different
AOCs** (Cassis, Crozes, Gigondas, Languedoc, Pommard; `Chambolle` ×1, `Véroilles` ×0). 🔴 **`file`
reports "PDF document", so Batch 8's HTTP-200-HTML check passes it.** New rule: after confirming a
PDF, **read the AOC name in the body.** See §"Batch 19 notes" below.

---

## (Historical) Batch 18 — 6 of 6 written, 6 of 6 cleared the bar

**Status: Batch 18 complete — 6 of 6 written, 🔴 6 of 6 cleared the bar.** The Research Layer remains
in **Closing Mode** (`D-2026-08-07-01`): the objective is **minimising unfinished producers at the
established quality standard**, and bottle coverage is informational only. Six producers —
**Pascal Cotat + François Cotat** (run as **one research unit producing two dossiers**, never split),
**Kistler Vineyards, Soter, Philipponnat, Domaine Hubert Lamy**. Run at **2 concurrent agents**,
Medium effort, Opus. **No cache existed for any of the six** — all were full research passes.

✅ **Cleared: 6.** Philipponnat ~88% / High, Soter ~84% / High, Domaine Hubert Lamy ~84% / High,
Pascal Cotat ~80% / Medium-High, François Cotat ~78% / Medium-High, Kistler Vineyards ~78% /
Medium-High.
🔴 **Sub-bar: 0. This is the first batch in the project's history with no sub-bar dossier at the
2-bottle tier**, and the fifth ever after Batches 4, 10, 12 and 14 — all of which ran richer tiers.

**Coverage: 599 / 704 bottles (85.1%) across 108 dossiers. Remaining: 74 producers / 105 bottles.**
The binding producer criterion is **108 / 182 (59.3%)**.

⚠️ **The batch beat its own documented prediction twice, and the reason is a caution rather than a
victory.** `NEXT_ACTIONS.md` expected **~4/6** and named the Cotat pair specifically as *"deliberately
drawn from the profile that fails"*. **Both Cotats cleared.** 🔴 **The lever was not profile mixing.**
Profiles were mixed (Loire ×2 / New World ×2 / Champagne ×1 / Burgundy ×1), but the two predicted
failures cleared because **a closed evidence class turned out to be open** — see `D-2026-08-07-04`.
**The prediction method was sound; one of its inputs was false.**

🔴🔴 **The batch's structural finding: a route this workstream had written off as closed was open, and
writing it off had a measured price.** Batch 17 recorded `CDX-46` — TTB COLA is CAPTCHA-gated — on
**three independent confirmations**, and Phase 18's brief inherited it as fact. In Batch 18 **two of
four agents that tried it got straight in with no challenge at all** (6 certificates + 10 label
images including the exact 2024 menu vintages; 603 records for another producer), while **two hit a
genuine Imperva CAPTCHA and correctly did not bypass it.** Part of Batch 17's wall was a **malformed
request**: the date range must be ≤15 years, `receivedCodeArray` / `classTypeDesired` must be POSTed
or the form **silently re-renders**, and ⚠️ **attachments live only under `action=publicFormDisplay`,
so the basic detail page falsely reads as "no label images."** 🔴 **COLA is restated as
*intermittent*, probed per run, never assumed in either direction** (`D-2026-08-07-04`), with two
binding hazards: the attachment endpoint **returns the session's last-viewed COLA's file regardless of
the filename** (measured: one producer's request returned another producer's label — a live
**misattribution** risk), and COLA's own stored values carry errors (a Sancerre filed
`origin = 50 ITALY`; dry whites filed as dessert and as **red**; a brand filed `HUBERY LAMY`).
See §"Batch 18 notes" below.

---

## (Historical) Batch 17 — 6 of 6 written, 5 of 6 cleared the bar

**Status: Batch 17 complete — 6 of 6 written, 5 of 6 cleared the bar.** 🔴 **The Research Layer is in
Closing Mode** (`D-2026-08-07-01`): the objective is no longer maximising bottle coverage but
**minimising unfinished producers at the established quality standard.** Six 2-bottle producers —
**Domaine du Comte Liger-Bélair, Louis Liger Leblanc, Domaine Georges & Christophe Roumier, Château
Cheval Blanc, FUTO, Joseph Phelps**. Run at **2 concurrent agents**, Medium effort, Opus.
**No cache existed for any of the six** — all were full research passes.

✅ **Cleared: 5.** Château Cheval Blanc ~88% / High, Joseph Phelps ~86% / High, Roumier ~85% / High,
Comte Liger-Bélair ~82% / High, FUTO ~78% / Medium-High.
🔴 **Sub-bar: 1.** Louis Liger Leblanc ~48% / Medium-Low — **absence proved on five register paths,
each with a positive control. Not padded.**

**Coverage: 587 / 704 bottles (83.4%) across 102 dossiers. Remaining: 80 producers / 117 bottles.**
The binding producer criterion is **102 / 182 (56.0%)**.

✅ **5/6 is the best clear rate since Batch 14**, against `NEXT_ACTIONS.md`'s standing warning that a
value-ordered 2-bottle batch should be expected to clear at ~2/6. **The lever was profile mixing**
(Burgundy ×3 / Bordeaux ×1 / New World ×2), which Batch 16 identified and Batch 17 confirms:
**producer profile predicts the clear rate better than restaurant value does.**

🔴🔴 **The batch's structural finding: canonical's *identity of the producer* is unreliable, and no
confidence value exposes it.** The problem has now moved upstream three times — Batch 15 found
canonical's **values** wrong on rows the pipeline calls correct; Batch 16 found the **producer's own
material** self-contradictory; **Batch 17 finds canonical wrong about *who the producer is*, which is
the field every other check is keyed on.** Three of six producers carry a canonical producer string
with **no evidence path in any producer, registry or certification source** (`CDX-40`): canonical
stores `Liger-**Bé**lair` where the estate's own site returns that spelling **0 times** and the
unaccented form **152**, and stores `Domaine **Georges & Christophe** Roumier` where the site returns
it **0 times**, the label reads **`Domaine G. Roumier`** and INSEE registers `DOMAINE G ROUMIER ET
SES FILS`. 🔴 **And one string is fabricated outright** (`CDX-39`) — `Louis Liger-Belair`, disproved
three independent ways, **currently holding two bottles / $540 under an unrelated famous domaine's
name.** `CDX-38` names the shape and gives a cheap canonical-wide detection recipe.
See §"Batch 17 notes" below.

---

## (Historical) Batch 16 — 6 of 6 written, 4 of 6 cleared the bar

**Status: Batch 16 complete — 6 of 6 written, 4 of 6 cleared the bar.** The **3-bottle tier's last
six**, approved explicitly by Akio (`D-2026-08-06-11`): **René Geoffroy, Paul Pillot, Gaston Chiquet,
Darioush, Eyrie Vineyards, Kazumi**. Run at **2 concurrent agents**, Medium effort, Opus.
**No cache existed for any of the six** — all were full research passes.

✅ **Cleared: 4.** Kazumi ~86% / High, René Geoffroy ~86% / High, Darioush ~85% / High,
Eyrie Vineyards ~80% / High. **All four are Confidence High** — the clear rate recovered sharply
from Batch 15, and `NEXT_ACTIONS.md`'s prediction of "a similar or worse clear rate" was **wrong**.
🔴 **Sub-bar: 2.** Gaston Chiquet ~55% / Low-Medium, Paul Pillot ~52% / Low-Medium. Neither was
padded, and the two failures have **completely different causes** — one is a policy cost, the other
a proved absence.

**Coverage: 575 / 704 bottles (81.7%) across 96 dossiers. Remaining: 86 producers / 129 bottles.**
The binding producer criterion is **96 / 182 (52.7%)**.
📈 **Bottle coverage has crossed 80%.** 🔴 **The producer criterion has not** — see the scorecard.

🔴 **The batch's structural finding: the producer's own domain is not a single source of truth.**
Batch 15 established that canonical can be wrong on rows the pipeline calls correct. Batch 16 pushes
the problem one layer back: **four of six producers contradict *themselves* in their own official
material**, and in three cases a naive ingestion pass captures the wrong value —
Geoffroy carries **7 internal contradictions** (a fiche whose own label line says `96 mois sur lattes`
while its body says `Minimum 120 mois`; FR and EN pages of the same wine headed `2017` and `2016`);
**Darioush's own fact-sheet PDFs carry hidden layers holding a *different wine's* data**, so text
extraction of the Merlot sheet returns `100% Merlot` when the visible face reads **84% Merlot /
16% Malbec**; Eyrie's download page link text names a **retired cuvée** the PDF itself does not use;
Kazumi serves a **2022 bottle shot on the 2023 product page**. `CDX-27` covered canonical copying an
importer. **This is different: the source *is* the producer and the value still is not determinable.**
See §"Batch 16 notes" below.

---

**(Historical) Batch 12 — 8 of 8.** The **Bordeaux block**, run as one dedicated batch per
`NEXT_ACTIONS.md` §2: Château Margaux, Château d'Yquem, Château Mouton Rothschild, Château Latour,
Château Haut-Brion, Château Giscours, Château Palmer, Château Cos d'Estournel. **All eight cleared
the 70% bar and all eight are Confidence High** — the second batch since Batch 4 with no sub-bar
dossier, and the first ever at eight producers. Run at **8 concurrent agents**, up from Batch 10–11's
maximum of 2. See §"Batch 12 notes" below.

### Completion criteria scorecard — `D-2026-08-06-05`

> 🏁 **RE-MEASURED 2026-08-09 after Batch 27 (the closure batch).** Measured against
> `obp_intake_normalized_20260804.json` (704 rows) and `research/producers/*.md` (181 files).
> **Nothing below is carried over from memory.** Decision of record: `D-2026-08-09-05`.

| # | Criterion | State | Measured 2026-08-09 |
|---|---|---|---|
| **1** | Every OBP producer has a dossier | ✅ **MET — 100%** | **184 distinct producer keys, 184 covered, 0 uncovered.** 181 dossier FILES: two legitimately cover several keys — `joseph-drouhin` (3) and `charles-dufour` (2) — so 181 + 3 = 184, reconciled mechanically. ⚠️ `charles-dufour` covers **two distinct legal producers** proved NOT to be one house (separate SIRENs, numeroBio, Ecocert certificates and VAT); it is one dossier by editorial choice, so dossier count and producer count legitimately diverge |
| **2** | Every OBP bottle is linked to a producer | ✅ **MET — 100%** | **704 / 704** rows carry a well-formed producer key; **0** null, **0** malformed. Bottle coverage 678 → **704 / 704 (100.0%)** |
| **3** | Every producer has a documented confidence level | 🔴 **NOT MET** | Only **50 / 181** carry the strict anchor `^reached_70: (YES\|NO)$`; **5** have no `## Confidence` section at all (`chateau-cos-d-estournel`, `chateau-giscours`, `chateau-haut-brion`, `chateau-latour`, `chateau-margaux`); **131 files fail one of the two checks.** 🔴 **A FORMATTING task, not research** — every dossier states its confidence somewhere, in ≥4 shapes. Measured as failing in Batch 12 and carried since |

🔴 **The honest statement is narrow: the RESEARCH is done and the RECORD-KEEPING is not.**
The queue is empty and criteria ① and ② are met. **The layer is not complete until ③ is fixed**,
and ③ should never be described as remaining research.


> 🪦 **SUPERSEDED by the 2026-08-09 scorecard above (`D-2026-08-09-05`).** Retained as the
> historical reading only. Its criterion-1 figure (122/182) and its "182 producers" denominator
> are both stale: the measured denominator is **184 distinct producer keys**, and all 184 are
> now covered. Do not quote any number from the table below as current.
>
> Measured 2026-08-06 against `obp_intake_normalized_20260804.json` (704 rows) and
> `research/producers/*.md` (76 files). **Nothing below is carried over from memory.**

| # | Criterion | State | Measured |
|---|---|---|---|
| **1** | Every OBP producer has a dossier | 🔴 **67.0%** | **122 / 182 producers** (was 76/182 when this scorecard was written; Batch 13 +2, Batch 14 +6, Batch 15 +6, Batch 16 +6, Batch 17 +6, Batch 18 +6, Batch 19 +6, Batch 20 +2, **Batch 21 +6**). **60 remain.** This — not the 88.5% bottle figure — is the binding constraint. ⚠️ **Criterion 1 counts dossiers, not scores: sub-bar dossiers count here. Batch 21 added one (Sylvain Cathiard, ~52%, absence proved).** 📈 **Bottle coverage is 88.5% while this figure sits at 67.0% — the two diverge by 21.5 points, narrowing for the fourth consecutive batch.** Under `D-2026-08-06-05` only this one is binding |
| **2** | Every OBP bottle is linked to a producer | 🟡 **blocked only by ①** | All **704 / 704** rows carry a well-formed producer name (**0** null, **0** malformed). 550 carry a canonical producer id; the **154** that do not are a *canonical* gap, not a research gap — they include producers already dossiered (Pride Mountain 10, Grgich Hills 8, Ganevat 7, Pol Roger 6). Criterion 2 asks for a **producer**, so the **78** rows awaiting a physical label do **not** block it |
| **3** | Every producer has a documented confidence level | 🟡 **documented, but NOT machine-readable** | Re-measured 2026-08-06 over all **90** dossiers. **85 / 90** carry a `## Confidence` section; **72 / 90** state `reached_70` somewhere. 🔴 **But only 14 / 90 parse with a strict line anchor (`^reached_70:`)** — **50** wrap it in bold (`**reached_70: …`), the remainder embed it in Japanese prose (`ドシエは \`reached_70: NO…`). **18 carry no `reached_70` at all** and **5 have no `## Confidence` section.** All six Batch 15 dossiers use the clean anchored form. ⚠️ **The block described as "machine-readable" is not reliably machine-readable**; any consumer must parse ≥3 shapes. **A formatting fix, not research** |

🔴 **The one live violation of "invented information is never allowed."** Not in the dossiers —
in intake. The parser correctly detects *no cuvée printed* on **292 / 704** rows; on **152** of
those the matcher proposes a canonical cuvée anyway, and **147 are marked `exact`**. **0 of the
152 carry a reviewer note**; only **19** carry any `source_quality_flags`. Under `D-2026-08-06-05`
this is in scope for completion, and no amount of canonical repair fixes it — it is a matcher
defect. See §"Batch 12 notes".

| | |
|---|---|
| Dossiers | **122** — `research/producers/*.md` (file count verified: 122) |
| OBP coverage | **623 / 704 bottles (88.5%)** — Batch 5 **+44**, Batch 6 **+36**, Batch 7 **+34**, Batch 8 **+30**, Batch 9 **+30** (15 + 15 on resume), Batch 10 **+25**, Batch 11 **+24**, Batch 12 **+47**, Batch 13 **+6** (stopped at 2 of 6), Batch 14 **+18**, Batch 15 **+18**, Batch 16 **+18**, Batch 17 **+12**, Batch 18 **+12**, Batch 19 **+12**, Batch 20 **+4** (2 producers only — spend-limit stop), **Batch 21 +8** (6 producers: two 2-bottle + four 1-bottle). 🔴 **The per-batch bottle yield is no longer predictable and is no longer a target: `D-2026-08-08-04` retired the tier ordering, a batch now mixes 1- and 2-bottle producers freely, and Batch 21 confirmed by measurement that the 1-bottle tail is no shallower** |
| Remaining | **60 producers / 81 bottles** — 🔴 **measured tier split: 21 producers hold 2 bottles (42) and 39 hold 1 bottle (39).** 🔴🔴 **The 1-bottle tail is 39 / 60 = 65% of unfinished producers, and Batch 21 measured it directly: all four 1-bottle producers cleared at 82–86%, while the single sub-bar dossier holds two bottles.** ✅ **The tail is not a lower-quality tier. Select on institutional coverage; ignore bottle count entirely** |
| Conflicts register | `research/canonical_conflicts/REGISTER.md` — 20 true conflicts, 54 false positives separated. **Batches 5–11 wrote no new entries.** Batch 8 proposes `C-6` and `P-8`; Batch 10 added evidence to `C-1`, `C-4`, `V-1`, `V-2`, `V-3`, `S-2`, **corrected the recorded impact of `P-2` downward** and left five unnumbered shapes; Batch 11 added evidence to `C-4`, `S-2`, `P-1` and **produced a counter-example to `D-2026-08-05-12`'s reading of `'NV'`**, leaving four further unnumbered shapes; **Batch 12 added evidence to `C-1`, `C-4`, `C-5`, `C-6`, `S-2`, `V-1`, `V-2`, `V-3`, proposes `P-9`, and leaves nine further unnumbered shapes** — all awaiting CTO adjudication, none written |
| Canonical writes | **Zero.** Read-only throughout |

⚠️ **Coverage figure corrected.** The pre-Batch-5 number was recorded as **256 / 704 (36.4%)**.
Recomputing it from `obp_intake_normalized_20260804.json` with an explicit, hand-verified
dossier→producer map gives **245 / 704 (34.8%)** for the same 26 dossiers. The 11-bottle gap could
not be reproduced from the intake file; the counting script is now kept at
`research/producers/coverage.py` so the figure is reproducible. **All numbers in this
document use the recomputed basis.**

| Batch | Producers |
|---|---|
| Pre-batch (2) | Domaine Leflaive, Louis Latour |
| Batch 1 (5) | DRC, Faiveley, Simon Bize et Fils, Château Lafite-Rothschild, Jean-Louis Chave |
| Batch 2 (7) | Doyard, Dunoyer de Segonzac, Larmandier-Bernier, Les Monts Fournois, Michel Gonet, Pascal Agrapart, Pierre Péters |
| Batch 3 (6) | Egly-Ouriet, Drappier, Pierre Gimonnet & Fils, Laherte Frères, Jérôme Prévost, Frédéric Savart |
| Batch 4 (6) | Pride Mountain Vineyards, Grgich Hills Estate, Domaine Dujac, Jacques-Frédéric Mugnier, Domaine Denis Mortet, Domaine de Montille |
| Batch 5 (6) | Domaine Armand Rousseau, Ganevat, Domaine Billaud-Simon, Joseph Drouhin, Olivier Bernstein, Pol Roger |
| Batch 6 (6) | Domaine Bruno Clair, Domaine d'Eugénie, Domaine des Comtes Lafon, Jean-Claude Ramonet, Pierre-Yves Colin-Morey, Caroline Morey |
| Batch 7 (6) | Domaine Laroche, Pierre Girardin, Mayacamas Vineyards, DuMOL, Jacques Selosse, Gosset |
| Batch 8 (6) | Taittinger, Domaine Roulot, Domaine Bachelet-Monnot, Michel Niellon, Domaine de L'Arlot, Clos de la Coulée de Serrant (Famille Joly) |
| Batch 9 (6) | Harlan Estate, Clos de Tart, Armand Heitz, Hundred Acre, Abreu Vineyards, Bergström Wines (last three resumed from cache) |
| Batch 10 (6) | Famille Moussé, Louis Roederer, Billecart-Salmon, Laurent-Perrier, Chateau Montelena, Olivier Leflaive Frères |
| Batch 11 (6) | Vilmart & Cie, Henri Giraud, Alvina Pernot, Anne et Hervé Sigaut, René & Vincent Dauvissat, Thierry Allemand |
| Batch 12 (8) | Château Margaux, Château d'Yquem, Château Mouton Rothschild, Château Latour, Château Haut-Brion, Château Giscours, Château Palmer, Château Cos d'Estournel — the Bordeaux block |
| Batch 13 (2 of 6) | Krug, Ridge Vineyards — **stopped by a monthly spend limit**, not by a finding |
| Batch 14 (6) | Dom Pérignon, Turley, Dominus Estate, Chappellet (Batch 13's remainder, the first two resumed from cache) + Château-Figeac, Promontory (added on restaurant value, `D-2026-08-06-07`) |
| Batch 15 (6) | **Eric Rodez, Lignier-Michelot** (cleared, ~72%) **+ Pierre Gonon, Robert Moncuit, Ultramarine, Maison Chanterêves** (**sub-bar; absence of producer material proved, not padded**) — `D-2026-08-06-09` |
| **Batch 16 (6)** | **Kazumi (~86%), René Geoffroy (~86%), Darioush (~85%), Eyrie Vineyards (~80%)** — all four **High** — **+ Gaston Chiquet (~55%, blocked by `robots.txt`), Paul Pillot (~52%, absence proved)**. **The 3-bottle tier's last six** — `D-2026-08-06-11` |
| Batch 17 (6) | **Château Cheval Blanc (~88%), Joseph Phelps (~86%), Roumier (~85%), Comte Liger-Bélair (~82%)** — all four **High** — **+ FUTO (~78%, Medium-High) + Louis Liger Leblanc (~48%, sub-bar, absence proved on five register paths)** — `D-2026-08-07-01` / `-02` |
| **Batch 18 (6)** | 🔴 **6 of 6 cleared — no sub-bar dossier.** **Philipponnat (~88%), Soter (~84%), Domaine Hubert Lamy (~84%)** — all three **High** — **+ Pascal Cotat (~80%), François Cotat (~78%), Kistler Vineyards (~78%)** — all three **Medium-High**. **The Cotat pair ran as ONE research unit producing TWO dossiers** — `D-2026-08-07-03` |
| ⚠️ **Batch 20 (2 of 6)** | **Leclerc Briant (~88%, Medium-High)** and **Marc Hébrart (~76%, Medium-High)** — 🔴 **both cleared; 0 sub-bar**. ⚠️ **Stopped at 2 of 6 by a monthly spend limit, not by any finding** — **Hudson, Sylvain Cathiard, Domaine Zind-Humbrecht, Domaine William Fèvre** were selected and never started. 🔴 **First batch under `D-2026-08-08-04`** (bottle-count tier ordering retired). ⚠️ **The prediction failed in the useful direction: Hébrart was named as the profile that fails and cleared with no website at all, because a trade association publishes on its behalf** — `D-2026-08-08-05` |
| 🔴 **Batch 21 (6)** | **Domaine Zind-Humbrecht (~86%), Pommery (~86%), Hudson (~84%), Domaine William Fèvre (~84%), Château Rieussec (~82%)** — all five **Medium-High** — **+ 🔴 Sylvain Cathiard (~52%, sub-bar, absence proved on three routes with positive controls, not padded)**. **Batch 20's four unwritten producers resumed unchanged, plus Pommery and Rieussec added from the 1-bottle tail on institutional coverage.** 🔴🔴 **The 1-bottle-tail test is MEASURED: all four 1-bottle producers cleared at 82–86% and the single sub-bar dossier holds two bottles — `D-2026-08-08-04` is confirmed by measurement** — `D-2026-08-08-06` / `-07` |
| **Batch 19 (6)** | **Bollinger (~84%, High)** — researched together with **Bérêche et Fils (~74%, Medium-High)** — **+ Colgin (~78%), Dunn Vineyards (~76%)** — all Medium-High — **+ 🔴 Domaine Denis Bachelet (~55%) and Domaine Ghislaine Barthod (~45%), both sub-bar with absence proved, neither padded**. **Predicted 4/6 in advance and hit exactly 4/6, with the two failures correctly named beforehand** — `D-2026-08-08-01` |

**Batch 21 notes (complete — 6 of 6, 5 of 6 cleared).**

- 🔴🔴 **The headline is a method failure, and it is the first this workstream has produced.**
  `CDX-78`: **a latin-1 official register makes `grep` return a false negative AND makes the
  positive control fail identically.** Measured on the official HVE annuaire (**25,445 rows**):
  `grep -i "rieussec"` → **exit 1**; Python `csv` with explicit latin-1 → **two rows**.
  `grep -c "sauternes\|fargues"` → **0** where **34 rows** exist. 🔴 **Every absence claim in this
  project is licensed by a positive control, and here the control runs through the same broken
  path** — so the operator sees "claim absent, control absent" and concludes *unreachable*, or sees
  a pure-ASCII control succeed and trusts an accented negative. ⚠️ **Forward-binding. It does not
  assert that any specific earlier finding is wrong.**
- 🔴🔴 **The 1-bottle-tail test was the batch's deliverable and it came back negative in the useful
  direction.** `D-2026-08-08-04` retired the tier ordering on an **argument**; Batch 20 never
  reached the measurement. **Batch 21: all four 1-bottle producers cleared (82–86%), and the one
  sub-bar dossier is a 2-bottle producer.** 🔴 **Source depth tracks institutional coverage, not
  bottle count.** ✅ **The decision is now confirmed by measurement rather than reasoning.**
- ✅ **`D-2026-08-08-05`'s corrected heuristic held on its first real test, and the failure names
  itself.** The two additions were chosen *because* an institution publishes for them — Pommery's
  Euronext-listed parent and Rieussec's DBR — and **both cleared**. 🔴 **The single failure is the
  single producer for whom nobody publishes: Sylvain Cathiard, a famous, expensive Vosne-Romanée
  domaine. Size and prestige predicted nothing.** ⚠️ **Two confirmations is not a law.**
- 🔴🔴 **canonical stores a *product name* in the `producer` field, and the intake had already
  flagged it.** `y-by-yoshiki-pommery` carries `producer = "Y by Yoshiki × Pommery"`, so **the
  Champagne house has no producer entity at all**. Proved a product name on **five routes**:
  🏛 `q=yoshiki` returns **12 legal persons, zero under any wine NAF** (controls `q=pommery` 1,016,
  `q=vranken` 65); ✅ the label read at 5–9× prints `by YOSHIKI × CHAMPAGNE POMMERY / BRUT /
  A Reims France` — **only POMMERY carries `CHAMPAGNE`**; 🏢 the 2024 URD names
  `Vranken-Pommery Production` SAS (SIREN `337280911`) as the producing entity and contains
  **`Yoshiki` 0 times in 1,710,519 characters**; the blender is a registered officer of three group
  companies. 🔴 **The intake row already says `_collision_risk: HIGH` with the consequence spelled
  out.** → `CDX-80`.
- 🔴 **The `label` state enum grew twice in one batch, and the two additions are mirrors of each
  other.** `CDX-79`. **`overloaded`** — Zind-Humbrecht's `label` fuses a lieu-dit with a **statutory
  mention** (🏛 `Sélection de Grains Nobles`: Pinot gris **306 g/l must, 18.2% natural TAV**,
  enrichment forbidden, codified 1984-03-01), and **all three `_parts` fields have swapped roles**.
  **`producer_carried`** — Rieussec's `label` is correctly `absent` **and the row is still not
  unique**, because the Bordeaux producer column carries producer *and* wine identity and the estate
  makes two Sauternes. ⚠️ **Label field overloaded in Alsace, producer field overloaded in Bordeaux,
  found independently by two agents.** Plus `present_and_correct` (Pommery): the four-way split
  applies **only when `label` is null**, which no consumer currently knows.
- ✅🔴 **The `label = null` question was settled three times by the same cheap method — a control
  inside the producer's own label template.** Hudson: the 2019 `Little Bit` Chardonnay prints a
  cuvée on the third line while the 2021 estate bottling leaves that line **blank** → `absent`.
  Rieussec: two bottle images from the estate's own template read `CARMES DE RIEUSSEC / SAUTERNES /
  MIS EN BOUTEILLE A LA PROPRIÉTÉ` and `R / RIEUSSEC / BORDEAUX BLANC SEC` — **no cuvée line exists
  in the template at all** → `absent`, with an in-menu control (all 9 `FRANCE | WHITE > BORDEAUX`
  rows have empty `product_name` while the Ganevat rows three lines later carry cuvée names, so the
  transcription path demonstrably works). 🔴 **This is far cheaper than Dunn's route, which needed
  164,431 characters of the estate's prose, and it should be the default test.**
- 🔴 **`D-2026-08-08-03` earned its keep three times, and one instance is a 26-byte decoy.** The
  Sauternes and Barsac cahiers are **453,033 B vs 453,059 B** — indistinguishable by size, separable
  only by reading the AOC name in the body (Sauternes md5 `5ce74d76c6a60014ac88cf7c6032c06b`; the
  INAO extranet's `CDC-Sauternes.pdf` separately returned HTTP 200 **HTML**). On Chablis, **3 of 4
  candidate PDFs were valid PDFs of Bourgogne Aligoté, Champagne and Beaujolais.** All INAO
  citations this batch carry md5s and a body-verified AOC name.
- 🔴 **Two cuvée names proved to have zero statutory standing, both by enumeration with controls.**
  `Champs Royaux` is absent from the in-force Chablis climat list **and** from **1,797 cadastral
  lieux-dits across 17 of 17 AOC Chablis communes** (controls: Les Clos / Les Preuses / Les
  Vaudésirs returned). `Clos Jebsal` is absent from all **51** Alsace Grand Cru names (controls: the
  estate's six actual GC holdings all present) — it is a **1.3 ha cadastral lieu-dit** below GC
  Brand. 🔴 **And the lieu-dit framework only entered AOC Alsace with décret 2011-1373, so on a
  1995 bottle `Clos Jebsal` had no statutory standing — making the empty `_parts.appellation`
  arguably correct for that vintage.**
- 🔴 **The FR/EN axis produced one clean negative and one hit, on different fields.** ⚠️ **Pommery
  refutes `CDX-71`'s recipe**: the FR and EN pages **agree numerically on every value tested** and
  **neither publishes a dosage at all**; the producer's 10 g/L is published **only by the group's
  Japanese subsidiary**, and canonical's 8 g/L matches none of the three languages. **Sixth
  consecutive Champagne producer with a wrong `dosage`, third distinct mechanism.** ✅ **William
  Fèvre is the hit, and the EN version hides the fact that matters**: FR *«sélection de 37 hectares
  parmi nos meilleurs **approvisionnements en raisins**»* vs EN **`DOMAIN SURFACE: 37 hectares`** —
  **bought fruit reading as estate vineyard.**
- 🔴 **`CDX-76` fired in 4 of 6, and every instance is a *temporal* miss.** Zind-Humbrecht's
  biodynamic certification post-dates the 1995 bottle by four years (and the house says the mention
  appears on labels only from 2007); Rieussec's Agence Bio engagement (2021-08-13), HVE (2024-07-10)
  and B Corp (Dec 2023) all post-date the 2020 bottle; Fèvre carries `mixite: "Oui"`, bought fruit
  and **no AB/EU leaf on the label** (read at 2× from the producer's own 2350×5928 image); Pommery's
  Champagne holding is **288 ha with 8 ha organic and 0 in conversion**, and `POMMERY` SAS returns
  Agence Bio `nbTotal 0` against **three sibling SIRETs each returning 1**. 🔴 **A producer-level
  flag is wrong on all four in the same direction. The fix needs a validity date range, not only a
  scope.**
- 🔴 **`CDX-43` fired on 5 of 6, and one instance makes the register itself the trap.**
  🔴🔴 **Agence Bio searched by name for `cathiard` returns exactly one record — `D.CATHIARD`,
  Martillac, the *Bordeaux* family — while the Vosne domaine's own SIRET returns `nbTotal: 0`**
  (control `?nom=leflaive` → 4). **Name-matching would attach Smith Haut Lafitte's organic
  certification to a Burgundy producer that does not hold it.** Elsewhere: **14 `Humbrecht`** legal
  persons under 01.21Z (7 in Gueberschwihr alone); **7 active `Fèvre` growers** around Chablis plus
  Chile's `williamfevre.cl` registered to `Exportadora San Luis S.A.`; **21 `Rieussec` entities**
  with one in the Gironde, while `rieussec.fr` is **the town hall of the commune of Rieussec (34220,
  Hérault)** and `EARL DOMAINE DE RIEUSSEC` (Minervois) is *also* in the HVE annuaire.
  ✅ **Pommery is a clean negative** — the mustard brand has **0** legal persons under `10.84Z` and
  sits inside `LES ASSAISONNEMENTS BRIARDS`. **It collides in search, not in the register.**
- ⚠️ **Two ownership chains closed in the register, and both stopped short of shareholding.**
  William Fèvre runs **four levels** — SIREN `379093016` ← `ALPHA URSAE` `954030458` ←
  `DBR (LAFITE) DOMAINES & CHÂTEAUX` `805105194` ← `LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)`
  `308382928`, with the estate's archived footer flipping from `Maisons & Domaines Henriot`
  (2022-08) to DBR (2024-12); Rieussec runs **three** onto the same two DBR entities. 🔴 **Both are
  chains of *presidency*, not proof of shareholding — the Bollinger discipline was applied and
  "unconfirmed" written rather than inferred.** ⚠️ **Fèvre's 1998 `rachat` buyer is unevidenced and
  was not asserted.** Separately, Pommery: 🏢 `Compagnie Vranken` holds **70.933% capital /
  82.427% votes**, and 🔴 **`VRANKEN MONOPOLE` was RENAMED `Maison Pommery & Associés` in 2026 —
  same RCS Reims `348 494 915` throughout, i.e. not a sale.** ⚠️ **Talks with Henkell International
  opened 2026-06-02 and, per the group's own 2026-08-05 release, "have not resulted in an agreement
  at this stage", with conciliation opened 2026-07-29. Must-Not-Say: "Henkell bought it."**
- ⚠️ **A producer's primary material served from its *former* parent's infrastructure** (`CDX-83`).
  William Fèvre's official fiches and bottle images are still generated on demand by
  **`api-vins.bouchard-pereetfils.com`** and an S3 bucket (`bpfbdd`) belonging to the previous
  owner's group, while the estate was retired into `lafite.com` between 2025-06-24 and 2025-08-17.
  🔴 **Any provenance check that gates on "host matches the producer's domain" cannot reach this
  producer's primary material at all.** ⚠️ **And `lafite.com`'s `robots.txt` carries an empty
  `Disallow:` while the Akamai edge 403s any non-browser UA — including on `robots.txt` itself.**
- 🔴 **Two producers published *less* over time, by two different mechanisms — and neither
  substituted a neighbouring vintage.** Fèvre's fiche is **vintage-agnostic by design** (no vintage
  field on the live PDF or on 20 archived ones; `lafite.com` has **zero** per-wine pages), so **no
  2024 sheet exists and none ever will**. Rieussec's per-vintage pages ran **1996–2010** and the
  loss is **the 2023 site redesign, not the 1984 acquisition** — a different mechanism from Fèvre's.
  ⚠️ **Hudson is the sharpest case: `store.hudsonranch.com` no longer resolves in DNS while the live
  site still links to it, so all four trade-kit tech-sheet links are dead and every wine fact in
  that dossier came via the Internet Archive** (22 sheets enumerated, 13 retrieved). 🔴 **From
  currently-published material alone, not one composition or label could have been written.**
- ✅ **Zind-Humbrecht's 1995 absence is the strongest evidential shape this project has produced for
  `CDX-77`, and it is at the *old* end of the range.** The estate publishes a **complete** vintage
  list, so the gap is measurable rather than inferred: **730 products across 20 pages, vintages
  1996–2024, zero 1995**; a nav facet with the same range; **category id 32 returning 404** between
  31=1998 and 33=1997; a product-id sweep showing no orphan; and **6,461 Archive CDX rows containing
  no 1995 URL** — with the 1996 and 1997 Clos Jebsal SGN present as controls. 🔴 **Substitution
  would have been actively wrong: those two vintages differ at acidity 7.6 vs 4.7 and alcohol
  10.0 vs 14.1.**
- 🔴 **Cathiard's sub-bar result is correct and the absence is proved three ways.** RDAP over
  **18 domains** against the *correct* authority (AFNIC for `.fr`, Verisign for `.com`/`.net` — note
  AFNIC returns 404 for any `.com`, so a wrong-authority check proves nothing): **16 unregistered**;
  the two registered are a **Vinovest-owned** parked lander and a Hostinger park. Internet Archive
  CDX over the full history of the one candidate that ever existed: **11 rows**, every capture a
  **united-domains.de parking template**. BIVB `sitemap.xml`: **4,194 `<loc>` entries, `cathiard` =
  0**, control `nuits-saint-georges` = **42**. ⚠️ **The 20 importer URLs holding exactly the missing
  tasting data were isolated and not fetched — which is why `Style` is thin and the bar was not
  reached. The trade was made correctly.**
- ✅ **What Cathiard produced instead is worth more than a padded dossier.** 🏛 **Both menu names are
  cadastred lieux-dits in the same commune (21464 Nuits-Saint-Georges)** — `AUX THOREY` (1 polygon)
  and `LES DAMES HUGUETTES` (2) — and IGN altimetry on the centroids gives Dames Huguettes
  **391.3 m / 313.6 m** against Aux Thorey **265.2 m** and Les Saint-Georges **250.3 m**. 🔴 **The
  Hautes Côtes wine is not another village; it is the same village, 63–141 m upslope.** `Aux Thorey`
  is **climat #9 of the 41** enumerated from the statute, spelled exactly as printed (`Aux Thoreys`
  does not exist). ⚠️ **One-letter discrepancy left open, not settled**: the cadastre says
  `LES DAMES HUGUETTES` (plural) where OBP prints the singular, and no label was obtainable.
- ⚠️ **Rieussec's `absent` classification still leaves the row ambiguous, and the dossier says so.**
  `R de Rieussec` is excluded by its own label (`BORDEAUX BLANC SEC`), but 🔴 **`Carmes de Rieussec`
  cannot be excluded from a line printing only `Sauternes`.** 🏛 The Sauternes statute's labelling
  chapter **mandates only the AOC name**, so `Sauternes` alone is legally complete and the menu's
  missing 1855 rank is an **omission, not a defect** (Fargues confirmed as one of the five communes
  from the statute's own enumeration). **The physical bottle decides.**
- ⚠️ **A cross-dossier byproduct, deliberately not acted on.** The Sauternes cahier's §X states
  *"le seul « premier cru supérieur » décerné au château d'Yquem, 11 premiers crus et 15 seconds
  crus"*, which answers **Open Question 7 in the completed `chateau-d-yquem.md`** (that estate's own
  site says "twelve seconds"). 🔒 **The agent did not edit that dossier. Closing Policy limits
  revisiting a completed dossier to new *producer-authored* evidence, and this is institutional** —
  carried to Phase 22 as a candidate.

---

**Batch 19 notes (complete — 6 of 6, 4 of 6 cleared).**

- 🔴🔴 **The headline is a matcher defect, and it is the first time the wrong `exact` was traced to
  the comparison itself rather than to the stored data.** Denis Bachelet row 1 (`confidence 1.0`,
  all four states `exact`) matches menu `Côte de Nuits` to canonical `Côte de Nuits-Villages` by
  **token-subset containment**, dropping the token that defines the AOC. 🏛 The INAO cahier des
  charges (real PDF, md5 recorded, body verified) admits **five communes only** — Brochon,
  Comblanchien, Corgoloin, Fixin, Premeaux-Prissey — and permits one alternative name,
  `Vins fins de la Côte de Nuits`. 🔴 **No AOC named "Côte de Nuits" exists.** ⚠️ **The dossier does
  not claim the canonical record is wrong** — Gevrey sits in the AOC's *aire de proximité
  immédiate*, so a Gevrey cellar may legally make it. It claims **nothing supports the `exact`**,
  and recommends `candidate`. 🔴 **Third consecutive batch in which `confidence 1.0` / `exact` was
  wrong (15, 18, 19).**
- 🔴🔴 **And the same producer gave the opposite verdict to an identically-shaped row.** Row 2
  (`Gevrey-Chambertin` 1991, printed ⊂ canonical `name`) was called `unresolved`, and its evidence
  string **"canonical キュヴェ 2 件に一致無し" is factually false** — `bachelet-gevrey-1991` exists
  with that vintage and subregion, differing only by `Vieilles Vignes` inside the name. 🔴 **Row 2
  is therefore *unreachable*, not a gap; creating a record would duplicate** (the Laurent-Perrier
  lesson, third firing). ⚠️ **But it was still refused resolution**: TTB COLA files
  `VIEILLES VIGNES` as a *separate* Fanciful Name from blank-fanciful certificates by the same
  importer, and `vieilles` occurs **0 times** in both INAO statutes — it is an unregulated
  commercial mention. **VV vs non-VV needs the physical bottle.**
- 🔴 **`CDX-46` is *action-scoped*, not site-scoped — measured by two agents on one day.** Browser:
  `publicSearchColasBasicProcess.do` and `viewColaDetails.do?action=publicDisplaySearchBasic`
  **fully open** (961 hits on `%BACHELET%`; Colgin read 38 records and 6 label images, all
  SHA-256-distinct under per-certificate session isolation). 🔴 **`action=publicFormDisplay` — the
  only path to label images — challenged 3/3** (four support IDs recorded). The Barthod agent hit an
  image CAPTCHA **in an ordinary browser**, contradicting the in-batch observation that the browser
  route was open. **Batch totals: `curl` 0/5, browser 1 of 3. Nothing bypassed.** ⚠️ **This refines
  `D-2026-08-07-04` rather than overturning it — the route stays intermittent, but the intermittency
  now has a measured axis.** 🔴 **It is also the batch's binding cost: the two sub-bar dossiers are
  sub-bar because no physical label could be read.**
- 🔴 **COLA's own error rate confirmed again, with a longer lag than the brief assumes.** A
  `DOMAINE BACHELET` red filed as class **`88 DESSERT/PORT/SHERRY`**; a fanciful name filed as
  **`VIELLES VIGNES`** (sic); and an approval-to-vintage lag of **11 years** (2013 approval, vintage
  2002) — 🔴 **longer than the 3–7 years `D-2026-08-07-04` records. Update the assumption.**
- 🔴 **`S-2` re-measured, and the project's own figure was off by an order of magnitude.** Batches
  5–7 recorded "9+". The scan gives **89 records whose `name` is fully wrapped in literal double
  quotes; 175 of 928 contain a double quote at all.** ⚠️ **86 of the 175 use quotes meaningfully —
  a blanket strip would be wrong.** Barthod's `"Les Véroilles"` is one of the 89.
- ⚠️🔴 **A new INAO PDF trap that the existing check does not catch.** All three Chambolle-Musigny
  product pages link a "Cahier des charges" returning a **valid 120-page PDF of entirely different
  AOCs** (Cassis, Crozes, Gigondas, Languedoc, Pommard — `Chambolle` ×1, `Véroilles` ×0). 🔴 **`file`
  reports "PDF document", so Batch 8's HTTP-200-HTML test passes it.** The old trap also recurred
  separately (`PNOCDC-Savigny-les-Beaune.pdf` → 6.9 KB of HTML). **New rule: after `file` confirms a
  PDF, read the AOC name in the body.**
- 🔴 **`_parts.label = null` means two different things, and Batch 19 measured both in one batch.**
  Dunn: **no cuvée exists.** The estate's own words, in two captures seven years apart — *"Dunn
  Vineyards produces two labels, Howell Mountain and Napa Valley"* — with `cuvée`/`cuvee` = **0**
  across **164,431 chars**, and a decisive control: when Dunn *does* have a cuvée it names it
  (`El Camino`, `Trailer Vineyard`). Denis Bachelet: **a cuvée exists and was not printed**
  (`Vieilles Vignes`). 🔴 **Dunn's "make cuvée nullable" conclusion is correct but insufficient;
  a `label_state: absent | unprinted | unknown` is what separates a solvable row from a
  nonexistent one** — which is exactly the distinction Closing Mode needs to count remaining work.
- 🔴 **The `Ark` precedent INVERTS on Dunn — do not transfer it.** Batch 9 found Hundred Acre's
  `Ark` label printing `NAPA VALLEY` and not Howell Mountain. Dunn states the opposite in its own
  words: *"The Howell Mountain wine label reads **both** … as well as the appellation Napa Valley.
  The Napa Valley label **only reads Napa Valley**."* 🏛 Nesting enumerated from the eCFR structure
  API (288 part-9 sections machine-listed → **§9.23 Napa Valley**, **§9.94 Howell Mountain**, whose
  (c) reads *"is part of the Napa Valley viticultural area"*), with §4.25(e)(3)(ii)'s 85% rule
  retrieved. ⚠️ **The estate's "up to 15% valley floor fruit" coincides exactly with the statutory
  15% tolerance — recorded as a measured coincidence, with no motive asserted.**
  ⚠️ **Caveat preserved: the label statement is 2007/2014-era copy, not verified on a 2022 bottle.**
- 🔴 **Canonical's two `Rive Gauche` cuvées are not two wines — they are one wine split into two
  strings.** The front label (7×) reads **`RIVE GAUCHE` alone**; `blanc de noirs` occurs **exactly
  once** in all of Bérêche's text — **inside an Antonio Galloni quote.** The house says 100% Meunier,
  Mareuil-le-Port, invariably across **11 years**. 🔴 **`Rive Gauche Blanc de Noirs Extra Brut` has
  no producer evidence path.** ⚠️ **And the resolution deliberately did not use the menu's
  `BLANC DE NOIRS` section** — the Batch 18 Philipponnat rule against circumstantial section
  arguments was honoured. 🔴 **One error then propagated into four fields** (wrong river Vesle,
  wrong village Ludes, wrong `Premier Cru` tag, wrong grapes) **and was duplicated into a second
  vintage record**, while a third vintage matches the house verbatim.
- 🔴 **`Rilly-la-Montagne` is a real cuvée on an UNLINKED page — HTTP 200, full fiche, absent from
  the grid, from `sitemap.xml`, and from the house's 2026 Livret entirely.** Reachable only by
  scraping slugs out of HTML. 🏛 INAO confirms Rilly-la-Montagne in clause **c) premier cru only**,
  and the statute **expressly authorises commune names as wine names** — this house names five
  cuvées that way. 🔴 **So the menu is right and canonical is empty**: `rilly` appears in **0 of 928**
  records. **A true gap, not the Batch 14 appellation-in-cuvée-position shape.**
- 🔴 **The base-year/vintage axis, settled four ways on Bollinger's `PN VZ15`.** House verbatim:
  *"L'année 2015 est le **socle** de cet assemblage"*; 📄 the house's own fiche uses the **field
  name** `Base wine:` and has no `Vintage` field — design-level evidence, not prose; the label
  prints **no 4-digit year**; and the control on the same page, `La Côte aux Enfants`, **does** print
  `2012`. 🔴 **`V-2`/`V-3` applies but INVERTED vs Philipponnat: not a missing key, a key whose
  *meaning* differs — and canonical already models it correctly** (`vintage: "NV (Base: 2019)"`).
  **A data problem, not a schema problem.**
- 🔴 **The Champagne `dosage` streak broke at six — and the better hypothesis is not "Champagne".**
  Bérêche's canonical `3 g/L` **matches** the house. Bollinger's `7-8 g/L` is **exactly the English
  page**, while FR says **6–7** (and the 2014 fiche says 8–9); its two `PN` records at `6 g/L` are
  **correct**. 🔴 **Proposed root cause: the record was built from the house's EN page, not from the
  FR one** — detectable by listing producers whose FR/EN pages disagree numerically. ⚠️ **And the
  brief's own "always take the French" rule met its first counter-example**: Bérêche's **label** and
  EN `<title>` read `Bérêche` (circumflex) while its **French pages carry the house's own typo**
  `Bérèche` (grave). **The label decides, not the language.**
- 🔴 **Two producers are absent from canonical entirely — the Abreu/Soter shape, now at five.**
  `Colgin` and `Dunn` both return 0 on producer-equality. ⚠️ **Both whole-record substring scans
  returned pure collisions and nothing else** — `colgin` hits two `Aubert Wines` descriptions
  ("ex-Peter Michael / Colgin"), and `dunn` hits **`Jeb Dunnuck` inside an Egly-Ouriet `obp_note`**.
  **Exactly the Bollinger `bolling` / `Claude Bolling` shape. Report collisions separately from hits.**
- 🔴 **`Proprietary Blend` is the MENU's word, measured project-wide: 12 rows across 8 producers**
  (Colgin, Dominus, Harlan, Hudson, Joseph Phelps, Mayacamas, Opus One, Ridge). Colgin's TTB labels
  read **`NAPA VALLEY RED WINE`** with field 10 `GRAPE VARIETAL(S)` = **`N/A`** on all six
  winery-filed COLAs. **Fourth instance of the Grgich `'Estate,'` / Mayacamas shape.**
- 🔴 **A producer rewrote its owner's own words.** LVMH's 2017-11-21 release says *"selective
  **acquisition** of the best existing terroirs"* and states a **60% stake sold, 40% retained**;
  Colgin's `/history/` prints the same sentence as *"**partnering** with the best terroirs"* and
  says only "strategic partner" (`majority`/`stake`/`acquire` = 0 hits). 🔴 **The 🏢 layer contradicts
  the ✅ layer on the ✅ side's own quotation.** Recorded, not adjudicated.
- ⚠️ **Bollinger inverts the Philipponnat certification shape: the register says MORE than the house.**
  🏛 Agence Bio records `Production` / `Raisin de cuve` since **2022-07-21**, yet `biologique`
  occurs **0 times** in the house's pages. 🔴 **And ownership was NOT established** — SJB
  (`GROUPE BOLLINGER`) is Président of five sister companies but **not of `CHAMPAGNE BOLLINGER`**,
  whose directors are all natural persons; French registers do not publish shareholders. 🔴 **This is
  "unconfirmed", not Cheval-Blanc "silence" — the 🏢 layer is empty. Do not blur the two.**
- 🔴 **`CDX-40` fired again, and in the same village as Roumier.** **No legal person named
  `Domaine Ghislaine Barthod` exists anywhere in the French register** — the person is registered
  `BARTHOD-MICHEL, Ghislaine`. 🔴 **And her sole trader (SIREN `343319042`, since 1986) was CLOSED on
  `2025-07-25`; the only active Chambolle vineyard entity is now `BOILLOT-BARTHOD` (SIREN
  `440146546`), gérants Ghislaine Barthod-Michel and Clément Boillot.** ⚠️ **Both OBP vintages (2017,
  2020) fall in the window where both entities coexisted — the bottling entity is undetermined.**
- 🔴 **`CDX-43`'s sharpest instance yet: both the register-name route AND the domain route land on
  the wrong producer.** `domaine-bachelet.fr`, `domainebachelet.fr`, `domainebachelet.com` and
  `bachelet.wine` **all belong to Domaine Jean-Claude Bachelet et Fils, Saint-Aubin**, whose site's
  `<meta name="author">` reads `Domaine Bachelet` — 🔴 **while Denis Bachelet's own viticulture
  company is literally registered as `DOMAINE BACHELET` (SIREN `424004547`), and no
  `DENIS BACHELET` exists under NAF `01.21Z` at all.** **21 `Bachelet` legal persons enumerated
  under 01.21Z**; `Bachelet-Ramonet` is **two** legal persons at one address; **`BERNARD BACHELET`
  is another active vigneron in Gevrey-Chambertin itself, ~300 m away.** ✅ **The mandatory
  pre-check against `domaine-bachelet-monnot` was confirmed at SIRET, not merely repeated.**
  ⚠️ **`Bérêche` is the largest single firing: 29 legal persons, 6 in Ludes, three at one address.**
  🔴 **And the menu's misspelling `Berthod` collides with a real active Burgundy grower** —
  `DOMAINE AURELIE BERTHOD`, Pernand-Vergelesses, SIREN `829792928`, NAF 01.21Z.
- ⚠️ **`CDX-45` recurred twice more (2 of 6, matching Batch 18's rate) and its price is now itemised.**
  🔴 **Bollinger is the purest form yet: no `robots.txt` at all (404 — zero machine-readable limits),
  but the CGU carries a database *sui generis* clause forbidding "l'extraction ou la réutilisation
  répétée et systématique".** The agent fell back conservatively and fetched **21 of 153 FR pages**,
  🔴 **so every negative count in that dossier is scoped to 21 pages, not the site.** Colgin's
  **superseded 2024** terms forbade "data mining, bots, spiders" and permitted search spiders
  *"but not caches or archives"*; **its current terms contain none of those words.** Both quoted as
  data, both acted on in no way, **no legal interpretation performed.** 🔴 **Akio's ruling remains
  outstanding, and the recurrence rate is stable at ~1 in 3.**
- ⚠️ **The `robots.txt` price was paid a third and fourth time, and recorded.** `domaine-magnien.com`
  disallows seven language paths — **not fetched**; CCOF's member API sits under a disallowed
  `/wp-json/` — **not fetched**; Colgin's `/credits` — **not fetched, live or archived.**
- 🔴 **The importer refusal held under maximum temptation for the second consecutive batch.**
  Barthod's importer material **asserts a white Chardonnay `Les Graviers` exists** — the exact fact
  the dossier records as unknown. **Seven such URLs were isolated into
  `IMPORTER_urls_not_ingested.txt` and never fetched.** 🔴 **Consequently the WHITE-section question
  is left open rather than answered**: 🏛 AOC Bourgogne permits *"VINS BLANCS, ROUGES ET ROSÉS"*, so
  the menu's WHITE placement is **not statutorily impossible**, and **`C-6` was deliberately NOT
  declared.** ✅ **The same-name trap was tested and did NOT fire** — `GRAVIER` is absent from the
  cadastral lieux-dits of Beaune (281), Savigny (168), Chorey (82), Morey, Gevrey and Vougeot;
  🏛 `LES GRAVIERS` **is** a real Chambolle lieu-dit (commune 21133) and is the **easternmost of its
  80**, ~1.5 km east of the cru band — **consistent with the `Bourgogne`-level printing.**
  ⚠️ **The Boillot-attribution hypothesis is neither confirmed nor denied. No direct evidence, so
  not asserted.**
- ⚠️ **`Les Véroilles` cannot be ranked without the bottle.** 🏛 It is the first of Chambolle's 24
  premier cru climats, **but its `LIEUDIT` column reads `Les Véroilles (en partie)`**, and Ch. XII §2
  lets non-1er-cru parcels carry the same climat name at **≤ half the appellation's type size**.
  🔴 **So `Chambolle-Musigny Les Véroilles` exists legally as both village and premier cru; only the
  physical label decides, and COLA was closed.** The menu's `Premier Cru` is **flagged unverified,
  not called wrong** — and `cuvee_state: exact` at `confidence 0.95` **never checked rank at all.**
- ⚠️ **Two "publishing regression" instances, both milder than Hubert Lamy's.** Bérêche's 2015
  archived site carried `Dosage` / `Dégorgement` / per-vintage `Production` for **every** cuvée; the
  current site dropped all of it except the one unlinked Rilly page. Dunn's data-rich site is
  **entirely delisted** — 639 CDX URLs, **0 PDFs, ever**, no per-vintage data for any year, and its
  `/tasting-notes/` page is 37,700 chars **of critics**, cached as unusable. 🔴 **Dunn's Style
  section is permanently unfixable from public sources; the annual newsletter needs team supply.**
- ⚠️ **Three soft-404 / silent-failure traps reproduced, none of which size or status code catches.**
  Dunn's archived `sitemap.xml` is **md5-identical to `/contact/`**; Bollinger's `charte.pdf` returns
  **HTTP 200 with HTML** (caught by `file`) and its 404 page is **339,824 bytes**, so a 404 looks
  like success on size alone; and champagne-bollinger.com is a Nuxt SPA whose **URLs require a
  trailing slash** or 302 to a 333-byte stub.
- 🔴 **`Pritchard Hill` is not an AVA** — **0 hits in 27 CFR Title 27** (positive control:
  `Howell Mountain` = 4, §9.94). ⚠️ **Canonical nonetheless stores
  `subregion = "Napa Valley — Pritchard Hill"` on `Continuum Estate`, and the OBP menu prints
  `'Pritchard Hill,'` on a Chappellet row.** Recorded for whoever adjudicates the USA vocabulary.
- 🔴 **The USA appellation vocabulary is worse than "no Oregon", re-measured.** All **79** USA
  records: `region` = `California` (single value) and **`appellation_id` = `None` on 79 of 79**. AVA
  granularity survives only as free-text `subregion` — **38 distinct spellings for 79 records.**
  🔴 **§9.94's nesting (Howell Mountain inside Napa Valley) is structurally unrepresentable.**
- ✅ **`CDX-41` / the `384` denominator confirmed a fourth and fifth time.** Three agents independently
  re-measured **383** distinct producers. ⚠️ **The intake evidence template still prints
  "canonical 384 生産者" on every unresolved row — the verdict is right and the denominator is wrong.**

**Batch 18 notes (complete — 6 of 6, and 6 of 6 cleared).**

- 🔴🔴 **The headline is a method finding, not a producer finding: a closed evidence class was open,
  and closing it had cost dossiers.** `D-2026-08-07-04` restates `CDX-46` in full. The measured price
  is precise — **it is what carried the Cotat pair over the bar**, against this project's own standing
  prediction that both would fail. ⚠️ **Generalise carefully: three independent agents recording the
  same wall is normally strong evidence, and it was still wrong.** The corrective is cheap and is now
  policy: **probe the route per run; never inherit "closed" from a prior batch.**
- 🔴🔴 **`Chavignol` is not an appellation — proved on seven independent routes.** The in-force
  Sancerre cahier des charges (*décret n° 2011-1021*; the PDF body verified rather than assumed, per
  the Batch 8 filename trap) contains `Chavignol` **0 times**; the only DGC is `Val de Loire`. It is a
  **lieu-dit cadastré** inside commune Sancerre (Etalab + BAN). **Both Cotats' physical labels print
  `SANCERRE`**; `Chavignol` appears only as `VIGNERON À CHAVIGNOL`. 🔴 **INAO's only registered
  `Chavignol` denomination is a goat cheese.** → `_parts.appellation = "chavignol"` on both Pascal
  rows is wrong, and canonical stores the same token in `subregion` with an inconsistent separator.
- 🔴🔴 **The menu has the two `Monts Damnés` forms exactly backwards, and only the paired research
  could show it.** Physical labels: **Pascal = `Les Monts Damnés`** (plural, with article);
  **François = `Monts Damnés`** (no article). The menu prints Pascal as **`Mont Damnes`** — a singular
  that exists on **neither** label. ✅ **This is the vindication of the "never split a surname family"
  rule** (`D-2026-08-07-02`, third confirmation of `CDX-34`/`CDX-43`): neither dossier alone could
  have produced it. ⚠️ **Corollary for any normalisation rule: stripping accents and articles merges
  two distinct producers' cuvées.** Both Cotats also make a `La Grande Côte`.
- 🔴🔴 **A `confidence 1.0` / `exact` row was wrong again — and this time the error was traced to its
  source, an importer's physical back label.** Canonical's `lamy-concis-du-champs-2021` stores
  `subregion = "Chassagne-Montrachet Premier Cru"`; **`Le Concis du Champs` is a village wine**, on
  five agreeing routes (the domaine's own range list, which has a *separate* premier cru heading
  holding only Macherelles/Chaumées; the domaine's own front label at two vintages; 🏛 INAO's Chassagne
  1er cru climat table with `Concis` = **0 hits** and four positive controls; 🏛 the DGFiP cadastre).
  🔴 **The record contradicts itself** — `subregion` says Premier Cru while `classification` says
  village. 🔴 **And TTB COLA `15041001000094` (2015) carries a US back label reading
  `1ER CRU LE CONCIS DU CHAMP / APPELLATION CHASSAGNE MONTRACHET 1er CRU CONTROLÉE`, prepared by the
  importer, while the domaine's own front label on the same wine says village.** This is the **third**
  measured instance of importer text winning inside canonical (after Moncuit and `CDX-27`) and **the
  first proved with the physical artefact.** Exactly the Chanterêves shape: **the menu is right,
  canonical is wrong, and a $580 village wine presents to a guest as Premier Cru.**
- 🔴 **Two menu-side defects, both settled against the producer's own label — the menu is not
  reliably the correct side either.** (1) **Kistler row 1**: the estate's own bottle shot (600 dpi)
  and both tech sheets title the wine **`Sonoma Coast Chardonnay`**; `Russian River Valley` appears in
  **no** producer source. 🏛 The two AVAs **overlap** (§9.66 and §9.116, enumerated from the eCFR
  structure API rather than inherited), so §4.25(e)(4) governs which name is lawful. (2)
  **Philipponnat row 2** prints `Grand Cru` where canonical says `Premier Cru`; **canonical is right**,
  proved by recovering the **deleted** 2012 fiche from the Internet Archive and reading *that
  vintage's own label* at 600 dpi, with the 2018 Blanc's genuine `Grand Cru` label as a control. 🏛
  INAO confirms at clause level — Mareuil-sur-Aÿ is **Premier Cru only**, and the mention attaches to
  `raisins récoltés`. **That is the Gaston Chiquet rule (harvest commune, not producer address)
  firing a second time.**
- 🔴 **Canonical `dosage` failed for a fifth consecutive Champagne producer.** Philipponnat's house
  dosage is an **invariant 4.25 g/L across every fiche 2008–2019**; canonical stores **3 g/L** and
  **5 g/L** on the two OBP records, plus a wrong 4.5 found incidentally. Grape splits are wrong on
  both rows (65/35 vs **71/29**; 80/20 vs **73/27**) and Clos des Goisses ageing reads `7+` against
  the house's `neuf ans`. Running tally: **Billecart-Salmon (19 items), Roederer, Laurent-Perrier,
  Krug, Philipponnat.**
- ✅ **The counter-case, and it matters: `Extra Brut` verified three independent ways.** Printed on
  both labels (600 dpi), backed by a **numeric** dosage in the fiches, and inside the 🏛 statutory
  0–6 g/L band of Reg. (EU) 2019/33 Annex III. **This is the rare fully-correct menu field**, and the
  deliberate contrast to Krug — where `Brut` appeared 0 times in official sources and was still
  **not** called a menu defect because the statutory sugar declaration was unverified.
- 🔴 **A three-way `candidate` was resolved on direct evidence, and the circumstantial argument was
  refused.** Philipponnat row 1's `Clos des Goisses` matched three canonical cuvées. The estate
  publishes its **own L.V. release rule** — *vingt-cinq ans* for Clos des Goisses — so a 2014
  `Long Vieillissement` **cannot exist in 2026**; and the rosé's official name is `Juste Rosé`, a word
  the menu does not print. 🔴 **The "it sits in the BLENDS section, not ROSÉ" argument was recorded as
  corroboration only.** That is the Batch 12 matcher defect (silently resolving in favour of the
  flagship on zero evidence) **deliberately not reproduced by hand.**
- 🔴 **`Récolte du Domaine` has a second instance, and it is again *unreachable*, not a gap.** The
  Hubert Lamy domaine lists **`Derrière chez Edouard` and `Derrière chez Edouard Haute Densité` as
  separate items under the same Saint-Aubin premier cru heading, both planted 2000**, plus a third red
  `Vieilles Vignes`. Same producer, appellation, rank and vintage — **the only axis lives inside the
  cuvée string**, with no separate entity to point at. ⚠️ **Treating row 2 as a gap would create a
  duplicate** (the Laurent-Perrier lesson; the gap/unreachable distinction is load-bearing).
  ✅ `Haute Densité` **is** on the label and is the COLA `Fanciful Name` — but 🔴 **the domaine never
  states its own parcel's density**: the ~30,000 pieds/ha figure is explicitly a *historical*
  statement about pre-phylloxera Burgundy and was **not** transferred to the parcel.
- 🔴 **`Estates` is a counter-example, not a sixth `CDX-15`.** Soter's `'Estates,'` is **printed on the
  label** (1400 dpi) and the estate itself calls it a **series** of four wines. The plural does real
  work — the 2022 is **95% Eola-Amity Hills Estate + 5% Mineral Springs**. `3f-10` confirmed a **sixth**
  time: **pattern existence is not evidence; test every row on its own label.**
- 🔴 **Canonical still holds zero Oregon, re-measured a year on.** 928 records = **France 845 / USA 79
  / Japan 4**, and **all 79 USA records are `region='California'`**. `Soter`, `Willamette`, `Yamhill`,
  `Mineral Springs`, `Beacon Hill` return **0 hits** on producer-equality *and* whole-record substring.
  🔴 **Promoting Soter is a region-vocabulary job, not a producer insert** — the same shape as
  `CDX-17` and Batch 14's missing `Zinfandel` grape category.
- 🔴 **Two producers are absent from canonical entirely, and both are the Abreu shape.** `cotat`
  returns **0** on whole-record substring across all 928 records; `Soter` likewise. **Recorded as
  gaps, not conflicts** — no register class covers "producer not present" and forcing one would be
  wrong. ✅ **`CDX-41` independently re-measured and confirmed** (328/928 = 35.3% carrying
  `vintage: "—"`), and **distinct producers measured at 383 by three separate agents — never the
  intake string's 384.**
- 🔴 **`保有: ゼロ件` is the Roumier shape a second time.** All three canonical Kistler records carry
  `vintage: "—"` — they are *cuvée* records, not bottle records, so "no 2024" means something
  different from a gap. Second observation after Joseph Phelps.
- 🔴 **A new "producer publishes nothing" shape — publishing *regression*.** Hubert Lamy's site was
  **data-rich from 2008 to 2024** and was replaced in 2024–25 by a **one-page brochure that deleted
  all parcel and vinification data**; the domaine publishes **zero PDFs across its entire archived
  history**. Recoverable only via the Archive, base year ≤2024. This is a **sixth** shape on top of
  Batch 8's three and Batch 11's four, and it needs a different remedy from all of them.
  ⚠️ **And it is entangled with a `robots.txt` directive**: `Disallow: /document/` was **honoured and
  not fetched**, which is very likely where any distributable material sits — **`D-2026-08-06-12`'s
  price, second measured instance** after Gaston Chiquet.
- 🔴 **A producer's own domain is not proof of the producer's authorship — the mirror image of
  `CDX-27`.** Soter's `/founders/` page is a **verbatim Wine Spectator article reprinted** on the
  producer domain with a self-declared byline, and `/our-story/` is **live Lorem ipsum**. Both were
  isolated and used for nothing. 🔴 **Detection depended on the estate labelling it; an unlabelled
  case would be undetectable.**
- 🔴 **Certification is registered under a name that is not the producer's.** 🏛 **Demeter USA holds
  Soter's certification as `Mineral Springs Ranch`, not `Soter`** (185 members enumerated a–z, positive
  control passes). **Searching the brand returns nothing and you conclude "not certified" — wrongly.**
  `CDX-43` in register form, and canonical has **no field for registrant identity**, which is the field
  that makes a certification claim verifiable. ⚠️ Registers split three ways for one producer: Demeter
  **yes** (other name), Salmon-Safe **yes** (own name), LIVE **absent** from 284 enumerated members
  *while the estate claims LIVE certification on every sheet* — recorded **"not listed", never "not
  certified."**
- ⚠️ **The Batch 10 "practised vs certified" rule fired cleanly on Philipponnat.** 🏛 Agence Bio first
  engagement **2023-07-12**, scoped **`Préparation` only**; 🏛 HVE **2024-02-29**. **Both postdate the
  2012 and 2014 harvests, so nothing is claimable in either direction for these bottles** — and the
  estate itself writes that it farms organically *«sans pour autant entrer en conversion officielle»*.
  Hubert Lamy is the clean-negative counterpart: Agence Bio returns **0** on an exact SIRET with two
  working positive controls, so **no engagement exists at all** and the test is inapplicable.
- ✅ **`CDX-30` is confirmed *not* a base rate for a third, fourth, fifth and sixth time — by four
  different mechanisms.** Kistler: text layer and 150/600 dpi render agree exactly. Philipponnat: agree,
  **and** the FR/EN pages are byte-equivalent in every number, so **not** a Batch 8 degraded-translation
  case. Soter: clean **because there is no text layer at all** (type fully outlined; no `/OCProperties`,
  `/OCG`, `/Annots`, `/JS`, `/EmbeddedFile`). Hubert Lamy: **no producer PDF exists to test**.
  🔴 **But the Roumier form *did* fire on Hubert Lamy** — COLA approval dates lag label vintages by
  3–7 years, so a 2019 label's `13% ABV` and `1390 FLACONS RÉCOLTÉS` **must not** be transferred to
  the 2021 bottles on the menu.
- ⚠️ **`CDX-45` recurred once and was absent twice — it is producer-specific, not boilerplate.**
  Soter's `/terms-of-service/` forbids scraping while its `robots.txt` allows everything (second
  instance after Joseph Phelps). **Kistler and Philipponnat are clean negatives** — zero occurrences of
  `data mining` / `robots` / `scraping` in their terms — and Hubert Lamy **has no ToS page at all**.
  🔴 **Akio's ruling is still required, but the recurrence rate is 2 of 6, not universal.**
  🔒 Separately, **B Corp's `bcorporation.net` `robots.txt` names ClaudeBot with `Disallow: /`** — not
  queried, so Soter's `Certified B Corporation` logo remains **unverified**, correctly.
- ⚠️ **Registers are not uniformly open, and the map has changed.** 🔴 **Oregon SOS is bot-challenged
  (Akamai), exactly like California's** — contrary to the batch brief's expectation that a different
  state would be reachable. USDA Organic INTEGRITY now requires an **API key** (signup = account
  creation, **refused**) and **returns HTTP 200 + an SPA index for every unknown path**, so the
  soft-404 hazard has migrated from producer sites into the register itself. CCOF remains a JS shell —
  **not a proved negative.** Légifrance returned Cloudflare `403`. **None bypassed.**
- 🔴 **`CDX-43` scale, re-measured on two new surnames.** **61 `Cotat` legal persons** nationwide, 11 in
  postcode 18300 (**one is a car garage**), 8 under NAF `01.21Z` of which **4 are in Chablis** —
  separation holds **only at SIRET**. **6 `Lamy` legal persons** in Côte-d'Or NAF `01.21Z`, two sharing
  an address. And Philipponnat's most natural search string returns a **SIREN closed in 1992**, one
  digit off the live one. ⚠️ **A look-alike domain was also found and not accessed**: `hubertlamy.com`,
  registered 2025-06-20 by a third party on Vietnamese nameservers. Running total of rejected
  look-alikes: **15+**.
- ✅ **The importer refusal held under maximum temptation.** North Berkeley Imports' Cotat pages contain
  **hectares, the 1998 split, the filiation and the farming method** — **every item both Cotat dossiers
  record as unknown.** They were cached as `IMPORTER_…` and **used for nothing**, per Batch 8's
  authorship test. 🔴 **This is the exact material whose ingestion produced the Hubert Lamy defect
  above.**

**Batch 4 notes.** Two producers (Pride Mountain, Grgich Hills) had **no canonical producer record at
all** — 18 OBP bottles were `producer_state = unresolved` purely for that reason. Both US dossiers
reached **High** confidence because both wineries publish per-vintage technical data. Two structural
findings are recorded in the dossiers and **not acted on**: Pride Mountain's appellation string
changes per vintage (`64% Napa / 36% Sonoma` / `Napa County` / `Napa Valley`), which the current
one-subregion-per-cuvée model cannot express; and de Montille's four Corton rows stall at
`candidate` on a single character (`Clos de Roi` vs `Clos du Roi`).

**Batch 5 notes.**
- **Joseph Drouhin covers 10 bottles, not 7** — the same dossier resolves `Joseph Drouhin` (7),
  `Drouhin-Vaudon` (2) and `Drouhin` = Domaine Drouhin Oregon (1), which are three separate
  canonical producers. Drouhin publishes a per-wine **`Supply:`** field stating whether each wine is
  estate fruit, estate + purchased, or **purchased only** — two OBP bottles are purchased-only.
- 🔴 **Ganevat is the first dossier deliberately left below the bar: `reached_70: NO (~55%)`.**
  Its official site (`ganevat.fr`) returns a maintenance page with no content, so there is no
  producer-authored source at all. The dossier is built entirely from **Agence Bio** (French public
  register), **Ecocert** and **Demeter France** (certifiers) and the **INAO cahier des charges**.
  History, winemaking and style are recorded as unavailable rather than inferred. Treat as
  **`awaiting material from the team`**.
- **Billaud-Simon's legal notice names `Mrs Eve Faiveley` as Publication Director** — a direct link
  to the existing `domaine-faiveley.md` dossier. The site says nothing about ownership, so the
  dossier states only what the legal notice states.
- **Two OBP rows printed `Joseph Drouhin | Côte de Beaune | 2023 | $240` are not a duplicate** —
  one is in the WHITE section and one in RED, and Drouhin makes both.
- **A systematic canonical defect surfaced across three Batch-5 producers**: cuvée names stored with
  literal double quotes (`"Clos Saint-Jacques"`, `"Les Preuses"`, `"Mont de Milieu"`,
  `"Marquis de Laguiche"`). Recorded under **S-2**, not as new entries.

**Batch 6 notes.**
- 🔴🔴 **Three of the six had no usable producer source, and the failure mode was a trap, not an
  absence.** `comtes-lafon.com` presents as the official site — first person, `/history`,
  `/philosophy`, `/vineyards` — but its bundle carries the line *"This account is an independent fan
  page … not affiliated with or endorsed by the official company."* `ramonet.fr` is a Dovendi
  domain-for-sale page. `caroline-morey.com` is a Newport Beach wedding photographer. **None of
  their content was used.**
  → **New standing check before any site is treated as official: legal notice, disclaimer text,
  reciprocal link from the owner/appellation body, or address matching a public register.**
  In Batch 6 only `brunoclair.com` (legal notice + contact) and `domaine-eugenie.com` (reciprocal
  link from Artémis Domaines) passed.
- **Four dossiers are deliberately below the bar** — Comtes Lafon (~45%), Ramonet (~35%),
  Pierre-Yves Colin-Morey (~30%), Caroline Morey (~30%). All are built from INAO cahiers des charges
  and the Agence Bio register only, and all are marked **`awaiting material from the team`**.
- **Bruno Clair states in writing why it is *not* certified organic** — to keep synthetic mildew
  treatments available in years like 2016 — while using none in years like 2019–2020. It also
  publishes a per-wine, per-vintage *drink now / lay down* table: **5 of the 6 OBP bottles are
  `lay down` by the producer's own judgement.**
- 🔴 **Domaine d'Eugénie's official wine list is 11 wines, all Pinot Noir — the three OBP whites
  (Chassagne `Les Perclos`, Meursault 1er `Porusots`, Montrachet GC) are not on it**, although the
  estate page does claim holdings in Chassagne-Montrachet and Meursault. **Their attribution is
  unresolved and the dossier refuses to assert it.**
- **Ramonet located the cause of two `candidate` stalls**: canonical `Le Montrachet Grand Cru` vs
  menu `Montrachet Grand Cru` (leading article), and canonical `Chassagne-Montrachet Blanc` vs menu
  `Chassagne-Montrachet` (colour word in the name). The first is the same article-normalisation
  issue already recorded from Batch 4's de Montille; the second is solvable from the OBP section.

**Batch 7 notes.**
- **A fourth same-name trap**: `pierregirardin.com` is a Marseille photographer's portfolio. Not
  used. Running total of sites that look like the producer and are not: **4** (Comtes Lafon,
  Ramonet, Caroline Morey, Pierre Girardin).
- **Mayacamas is the strongest winemaking record in the three batches** — per-varietal fermentation
  vessel, maceration length, fermentation temperature, foudre volumes and wood origin, new-oak
  percentage, total élevage and bottle conditioning, and *"Malolactic fermentation is prohibited"*
  for the Chardonnay. Its site blocks scripted access outright (Cloudflare WAF), so the text was
  read by ordinary browser viewing; no challenge was circumvented. Two internal contradictions are
  preserved: estate size **475 vs 465 acres**, Cabernet blocks **12 vs 26**.
- **`Mount Veeder Proprietary Blend` is not a cuvée name** — the producer calls it `Red Wine`. Same
  shape as Batch 4's Grgich `'Estate,'`: the menu prints a category word as if it were the cuvée.
- 🔴 **Selosse's `Le Bout du Clos` is on the menu under BLANC DE NOIRS, but the producer states the
  parcel is 80% Pinot Noir / 20% Chardonnay** — the one exception among the six Lieux-Dits.
- **Gosset's cuvée pages are entirely JS-rendered**, so only the official cuvée names could be
  fixed. That was still decisive: the official name is **`Grande Réserve`** (both OBP *and*
  canonical write `Grand Réserve`), `Celebris` **2002 is absent** from the official range, and
  canonical carries **`Célébris` and `Celebris` as two accent variants** — which is exactly what
  stalls the two OBP Celebris rows at `candidate`. Same shape as **C-1**.
- **Three dossiers below the bar**: Selosse (~60%), DuMOL (~45%), Pierre Girardin (~25%).
- **Quote-marks in canonical cuvée names reached 9 records** across Batches 5–7 (7 double-quoted,
  2 single-quoted). A full sweep of all 781 cuvées is now warranted under **S-2**.

**Batch 8 notes.**
- **Four of six cleared the bar** — Domaine de L'Arlot (~88%), Clos de la Coulée de Serrant (~88%),
  Taittinger (~85%), Bachelet-Monnot (~75%). **Two are deliberately below it and marked
  `awaiting material from the team`**: Domaine Roulot (~60%) and Michel Niellon (~60%). In both
  cases the blocker is the same and is now proven rather than assumed — **there is no
  producer-authored text in existence to read.**
- 🔴 **Absence of an official site was *proved*, not merely reported.** `domaineroulot.fr` is
  genuinely registered to `Domaine Guy Roulot` (AFNIC WHOIS, since 2004) but serves an empty OVH
  placeholder; `bachelet-monnot.com` resolves **MX-only** (Microsoft 365 + SPF, no A/AAAA record) —
  an email-only domain; Michel Niellon has no domain at all (five candidates, all NXDOMAIN), and the
  village syndicat lists **Instagram** as the domaine's "site internet". Agence Bio independently
  corroborates each with an empty `siteWebs` field.
- 🔴 **Public-register research now substitutes for a missing website, and it works.** The
  Ganevat route (Agence Bio → certifier → INAO) was extended with the **French state company
  register** (`recherche-entreprises.api.gouv.fr` — SIREN, address, officers, NAF) and the
  **DGFiP/Etalab cadastre** (lieu-dit parcels). `Les Luchets` was settled by exactly this pairing:
  **absent from the INAO Meursault cahier des charges** (therefore not a Premier Cru) but **present
  in the cadastre** as a real lieu-dit of commune 21412. Farming for Roulot — no website at all —
  is nonetheless the best-evidenced section in that dossier (Ecocert `FR-BIO-01`, first engagement
  **2010-04-15**, `mixité: Non`, certificate covering *"Récoltes 2014 et suivantes"*).
- 🔴 **Taittinger's canonical `founded_year = 1734` has no basis on the official site.** A full-site
  scan found the only genuine 1734 refers to the **construction of the Château de la Marquetterie**,
  a building. The house's own account of its origin is **1932** (Pierre Taittinger and Paul Evêque
  acquiring Forest-Fourneaux, whose founding year the site never states). Proposed as **`P-8`**.
  This one is floor-facing, which is what makes it urgent.
- 🔴 **The matcher crossed a colour boundary.** OBP row 5 for Taittinger is printed in the **ROSÉ**
  section but was proposed against the canonical **Blanc de Blancs** record. `Comtes de Champagne
  Rosé` is a genuinely distinct wine — own product page, own technical sheet, Pinot-dominant with
  Bouzy red, 12 years' ageing against 10. Canonical holds **only one** `Comtes de Champagne` record,
  so the matcher has no structural means to discriminate colour. Proposed as **`C-6`**; same root
  cause as **C-4**.
- 🔴 **The OBP menu misstates the appellation on three bottles.** Coulée de Serrant's five rows all
  print `Savennières`, but only `Les Vieux Clos` is AOC Savennières; the three `Coulée de Serrant`
  bottles ($500 / $400 / $600) are **AOC Coulée de Serrant**, a standalone appellation. Triple-
  sourced (domaine statement, INAO cahier des charges, Demeter product list). INAO further records
  that the AOC was homologated as `Savennières Coulée de Serrant` in **November 2011** and
  **renamed `Coulée de Serrant` in 2014** — so canonical's `classification` field carries the
  **superseded** name. Same family as the Bordeaux `facts.subregion` trap.
- 🔴 **Canonical prose is carrying unsourced assertions into floor-facing copy.** Verifying the
  Coulée de Serrant record against official sources found `extended aging` **wrong** (official
  élevage is **6–8 months**), `subregion` flattening three AOCs into one string, and the drinking
  window, tasting notes and *"market price from $100"* resting on nothing — the domaine publishes no
  per-vintage notes at all. INAO gives the vineyard as **6 ha 87 a**, not the 7 ha canonical states.
  Bachelet-Monnot shows the same shape from the other side: its two village records carry a Vinous
  score (`89〜91点（ヴィナス）`) inside `obp_note`, while the **$880 / $680 / $640 1er Crus are empty
  shells**. The most expensive bottles are the hardest to talk about.
- **Michel Niellon: only 1 of 5 printed climat names matches INAO.** `Les Chenevottes` is exact;
  `Clos Saint Jean` → `Clos Saint-Jean`, `Les Chaumees` → `Les Chaumées`, `Les Champs Gains` →
  `Les Champs gain` (singular, lowercase `g` — a **plural difference no normalisation rule bridges**,
  requiring an explicit alias). 🔴 **`Clos de la Maltroie` is supported by no source whatsoever** —
  INAO records `La Maltroie`, and the domaine's own list writes `« La Maltroie »`. Needs a physical
  label. Confusion risk with the separate **Château de la Maltroye** is recorded in Must-Not-Say.
- **A model gap on the geographic axis.** Niellon row 4 prints `'Les Chaumees, Clos de la
  Truffiere,'` — a 1er Cru climat *plus* a named clos inside it. `Truffière` occurs **zero times**
  anywhere in the Chassagne cahier des charges: it sits **below the appellation's legal
  granularity**. A one-string cuvée model cannot express *climat + sub-parcel*. Structurally akin to
  `V-3` (one key is insufficient) but on the geographic rather than the release axis. **No new
  number was opened** — absorb-or-open is CTO's call.
- **L'Arlot's monopole map corrects a likely floor assumption.** Three clos are monopoles —
  `Clos des Forêts Saint Georges` (7.2 ha), `Clos de l'Arlot`, `Clos du Chapeau` (1.6 ha) — while
  **Les Suchots and Romanée-Saint-Vivant are not.** The cheapest OBP row ($210 Clos du Chapeau)
  *is* a monopole; the $3,700 Romanée-Saint-Vivant is not. **RSV 2023 is officially confirmed**
  (producer-signed fiche technique; first Arlot vintage was **1991**).
- ⚠️ **A producer can contradict itself, and both readings must be kept.** L'Arlot's website gives
  three different organic dates in one sentence (practices since 2000 / AB certification 2014 /
  organic farming initiated 2003); the Agence Bio register gives `datePremierEngagement`
  **2010-07-16**. Neither is asserted alone. Similarly Roulot's two legal entities (SCEA 1983, GFA
  2012) are reported as registry data and explicitly **not** interpreted as a succession story.
- **Importer sheets were rejected on authorship, not on content.** A Kermit Lynch PDF for Roulot
  carrying vineyard hectares, vine ages and a founding date was refused — third-person marketing,
  no domaine byline — and cached as `IMPORTER_…`. The same test excluded Skurnik and Grand Cru
  Selections for Bachelet-Monnot. **The importer-technical-sheet exception requires demonstrable
  domaine authorship; none of these met it.**
- ⚠️ **Two silent-failure traps to carry forward.** (1) **INAO extranet filenames are inconsistent
  across appellations** — hyphenated works for Chassagne-Montrachet, all-lowercase-no-hyphen
  (`pnocdcpuligny-montrachet.pdf`) for Puligny, and **no hyphens at all**
  (`PNOCDCSavennieresCouleeDeSerrant.pdf`) for Savennières. A wrong guess returns **HTTP 200 with
  HTML**, so it fails silently; always verify the body is a real PDF. (2) **Coulée de Serrant's
  English pages are degraded machine translation** with *different numbers* from the French
  (`Coulée`→"Casting", `rendement`→"output"). **Always take the French.**
- **Site authenticity: zero look-alikes adopted, and one instructive near-miss.** No fake producer
  site appeared in Batch 8. The Chassagne-Montrachet village syndicat site passed three of four
  checks — its Niellon page's address matches the company register **exactly** — but has **no legal
  notice**, so it was capped at `📄` and never `✅`, with every narrative claim drawn from it sealed
  in Must-Not-Say. Two adjacency risks were held strictly separate: Nicolas Joly's
  `renaissance-des-appellations.com` (his association, not the domaine) and his books, neither used
  as a fact source.
- ⚠️ **The intake file and the store-layer mapping disagree.** For Bachelet-Monnot,
  `obp_intake_normalized_20260804.json` reports all five rows `match_state = exact`, but
  `research/out/t-01/mapping.json` resolves only the three 1er Crus to `canonical_release`; both
  village Pulignys fall to a `research_shell` (`rs:pro:3b2de71b94633613`) with only the producer
  bound. Accurate phrasing is **producer 5/5, release 3/5**. Canonical records for the village wines
  *do* exist, so this reads as a wiring gap rather than missing data. **Coverage figures in this
  document are computed from the intake file** via `coverage.py` and are unaffected, but the
  discrepancy needs adjudication before anyone reports "resolved" counts from the store layer.

**Batch 9 notes (complete — 6 of 6).**
- **All six cleared the bar**: Clos de Tart ~90%, Armand Heitz ~90%, Bergström ~85%, Harlan Estate
  ~85%, Abreu ~82%, Hundred Acre ~78%. The New World / corporate-estate hypothesis in the Batch 9
  proposal held — these producers publish per-vintage technical data, and none needed the
  no-website fallback route.
- ✅ **The resume prediction was correct.** `hundred-acre`, `abreu-vineyards` and `bergstrom-wines`
  were written from their existing caches (122 / 42 / 70 files) with **no new research sweep** —
  only targeted gap-filling. The caches were left byte-intact. This is now a demonstrated pattern:
  **a spend-limit stop mid-batch costs the writing pass, not the research.**
- 🔴 **Hundred Acre: 4 of its 5 OBP rows are not Hundred Acre wines.** One company (`One True Vine,
  LLC`) runs three separately-branded wineries. `'Fortunate Son'` (rows 3–4) is bought-in fruit at
  a different winery — the proprietor writes verbatim *"Make no mistake this wine is NOT Hundred
  Acre"*. `'Summer Dreams'` (rows 1–2) files its 2025 labels under a **separate legal entity**,
  `Summer Dreams Wines LLC`, Healdsburg. **Only row 5 (`'Ark'`) is Hundred Acre.** This is the
  **second instance** of the Harlan/Mascot brand-axis shape in one batch. Escalated, not fixed.
- 🔴 **The `Ark` label says `NAPA VALLEY`, not Howell Mountain.** Both TTB COLAs declare the
  appellation as Napa Valley and the approved front label prints it; the string `Howell` appears in
  **no** producer source and in **none** of the 105 TTB records. Canonical's
  `subregion = "Napa Valley — Howell Mountain"` has no primary-source backing — an
  **attribute-provenance** problem that fits none of `P-1`…`S-4` or `CAT-1`…`CAT-9`.
- 🔴 **Abreu is absent from canonical entirely, and so is every one of its vineyard names.** 928
  records / 383 distinct producers: zero hits for `Abreu`, and zero for `Madrona`, `Thorevilos`,
  `Posadas`, `Cappella`, `Rothwell`, `Tilting`. The matcher never even raised a candidate. Recorded
  as a **gap, not a conflict** — no register class covers "producer not present", and forcing one
  would be wrong.
- **Abreu's `Napa Valley` on Thorevilos is correct, not menu sloppiness.** David Abreu states on the
  official page that Thorevilos *"doesn't belong to any sub-appellation"* — the vineyard sits
  between the St. Helena and Howell Mountain AVAs. **No conflict was manufactured.** Two of the
  three menu cuvée names are abbreviations, though: official forms are **`Las Posadas Howell
  Mountain`** and **`Madrona Ranch`**.
- 🔴 **Abreu never calls these wines "Cabernet Sauvignon."** The word appears **zero times** across
  all seven official wine pages; the self-description is `single-site Cabernet blends`, and the
  winemaker explicitly rejects varietal percentages. Under 27 CFR §4.23(b) a `Cabernet Sauvignon`
  designation needs ≥75%. Same shape as Harlan's `Proprietary Blend` and Mayacamas' `Red Wine` —
  now a **fourth** instance of the menu printing a category word as fact.
- 🔴 **Bergström's certification question is settled in both directions.** All five vineyard pages
  carry the producer's own field `Farming Style: 0% conventional, non-certified BD/regenerative-
  ecological` — *the producer itself says non-certified* — while the marketing copy says "We are
  Biodynamic farmers". Demeter USA's directory was browsed by letter and **resolves completely for
  `B` (13 entries, Bergström absent)**, with four other Oregon members present, so this is a
  **proved negative, not a coverage artefact**. USDA Organic INTEGRITY was a JS shell and the Oregon
  Wine Board was Cloudflare-gated, so **no claim is made about organic certification**.
- ⚠️ **Bergström OBP row 5 (`Dundee Hills Pinot Noir`, 2023, $440) carries no cuvée name at all.**
  Four independent lines point to **`Bergström Vineyard Pinot Noir`** — sole Dundee Hills estate
  vineyard, sole 2023 Dundee Hills red in the producer's catalogue, and a price within $3 of the
  measured markup. **It was routed to Open Questions as a physical-bottle task, not written as
  fact.**
- **Canonical holds zero Oregon producers.** All 79 USA records are `region='California'`. A
  vocabulary decision, not a Bergström-specific miss.
- ✅ **TTB COLA was reachable for both US producers this time** (108 Bergström records, 105 Hundred
  Acre) — unlike Harlan and Abreu in the same batch, where it returned a CAPTCHA and execution
  **declined to bypass it**. Same registry, different outcomes; availability is not stable.
- 🔴 **`Harlan Estate` and `The Mascot` are different legal entities.** `The Mascot, LLC.` is named
  verbatim in its own legal terms, and draws fruit from the **younger vines of three separate
  estates** (Harlan Estate, Promontory, the BOND vineyards), vinified at each winery and combined
  only at the final blending table. `harlanestate.com` never mentions it. **3 of the 5 Harlan OBP
  rows are therefore attributed to the wrong producer.** Escalated, not fixed.
- 🔴 **A third instance of the menu printing a category word as a cuvée name.**
  `Oakville Proprietary Blend` ($5,600) is not a name — the wine is simply **`Harlan Estate`**, and
  the string `Proprietary Blend` appears in no official source. Identical to Batch 7's Mayacamas
  (`Red Wine`) and Batch 4's Grgich (`'Estate,'`). Related catch: **`Oakville` must not be recorded
  as the appellation** — 27 CFR §9.134 puts the AVA's western boundary at the 500-foot contour while
  the producer's own geology essay places the vineyards at **325–550 feet**, straddling it, and the
  official site states no appellation at all.
- 🔴 **A producer/cuvée same-string collision — a new shape, left unnumbered.** For Clos de Tart the
  `producer` and the cuvée `name` are the identical string, producing the entity
  `cuvee:clos-de-tart-clos-de-tart`. Demonstrable harm: `La Forge de Tart` scores **0.7143** against
  `Clos de Tart` on the tokens `de` + `Tart` — **both of them producer-name tokens** bleeding into
  cuvée matching. A canonical-wide inventory is needed (`Clos des Lambrays`, `Château Latour` … are
  the same shape) **before** anyone assigns a number.
- **Clos de Tart's statutory basis for `La Forge de Tart` was found, not assumed.** Morey-Saint-Denis
  cahier des charges **IV.2°c)** lets wine from the delimited Clos de Tart parcels claim MSD premier
  cru ***sans nom du climat d'origine***. `La Forge` is an estate sub-plot name, not a classified
  climat. Ownership is **Artémis Domaines since 2018** (Mommessin 1932–2018), and the Ecocert
  registration `dateEngagement 2018-04-16` closes the prior Bureau Veritas registration **on the
  same day** — a clean handover matching the ownership change.
- 🔴 **Canonical prose failed verification for a third and fourth producer.** `clos-de-tart-2018`
  states `aging: "new oak 50%"` against an official **80%**, `7.5ha` against **7.53**, names two
  winemakers found in **no** official source, carries an unsourced `points: 96`, and its Japanese
  description calls the owner a retail conglomerate rather than Artémis Domaines. This now spans
  Coulée de Serrant, Bachelet-Monnot, Clos de Tart and (per Armand Heitz) canonical élevage months.
  **`obp_note` and `description` are not trustworthy without verification.**
- ⚠️ **Armand Heitz bounded an unanswerable question rather than guessing it.** OBP row 5
  ($3,400 Chevalier-Montrachet) prints `?` for the vintage. The producer states 2013 was its first
  millésime, so the candidate set is "2013 onward" — **the dossier establishes the ceiling and
  refuses to name a year.** The parcel is **0.0966 ha**. Also confirmed: INAO *and* the producer
  both write **`Perrières` without the article**; only the menu adds `Les`.
- 🔴 **The intake ↔ mapping divergence is now confirmed four times** — Bachelet-Monnot (Batch 8),
  Clos de Tart, Armand Heitz, and now Hundred Acre. In the first three,
  `obp_intake_normalized_20260804.json` reports a cuvée-level `exact` match that
  `research/out/t-01/mapping.json` does not carry. **Hundred Acre is worse and different in kind**:
  in this checkout's `research/store/t-01/shells.json` (2026-07-29) the two Summer Dreams rows are
  **parse-broken** — `producer_or_brand` swallowed the whole line
  (`"2024\t\t'Summer Dreams, The Sun Also Rises,'"`), `original_raw_line` retains only the tail, and
  `canonical` is `{}`. So in the snapshot on disk those rows have **no producer at all**, where the
  intake package reports `producer_state: exact`. **Three independent agents have now flagged this
  unprompted, two of them pushing back on a briefing premise.** Systematic, not incidental.
  **Coverage figures in this document come from the intake file via `coverage.py` and are
  unaffected**, but no "resolved" count should be quoted without naming its artifact.
- **A fifth look-alike site, and a refusal worth recording.** `themascotwine.com` is a GoDaddy
  parking lander; the real site is **`mascotwine.com`** — a one-letter trap. Separately, when the
  **TTB COLA registry** returned a bot challenge demanding a CAPTCHA, execution **declined to
  bypass it** and recorded the label data as unverified rather than substituting a merchant source.
- **Two more INAO filename forms** beyond Batch 8's three: `PNOCDCClos-de-Tart.pdf` and
  `PNOCDC-MoreySaintDenis.pdf`. Seven wrong guesses again returned **HTTP 200 with HTML**. Also:
  `clos-de-tart.com` publishes **no `robots.txt` and no sitemap**, and every unknown URL returns a
  183 KB soft-404 at HTTP 200 — URL structure had to be read off the homepage navigation.

**Batch 10 notes (complete — 6 of 6).**
- **All six cleared the bar and all six are Confidence High** — Roederer ~88%, Billecart-Salmon
  ~88%, Olivier Leflaive ~82%, Famille Moussé ~80%, Laurent-Perrier ~80%, Chateau Montelena ~80%.
  This is the **first batch since Batch 4 with no sub-bar dossier**, and the reason is selection:
  every one of the six is a commercially substantial house that publishes **fiches techniques**.
  The batch ran at a **maximum of 2 concurrent agents** throughout.
- 🔴🔴 **The dominant finding, and it is now a base rate rather than a sample: canonical's stored
  values contradict producer-official sources for all six producers.** Batches 8–9 recorded this as
  *unsourced prose* in `obp_note` / `description` for four producers. Batch 10 shows it **extends
  into typed structured fields** — `grapes`, `dosage`, `aging`, `founded_year`, `subregion`.
  Ten of ten producers examined this way have now failed:
  - **Billecart-Salmon — 19 contradicted items across all 4 records.** Grape splits inverted,
    dosages `5 / 6 / 7 g/L` against official **3.9 / 3.8 / Extra Brut**, `founded 1816` against
    **1818**, an **invented parcel ("Mont Blanche")**, an "1830s rosé tradition" against the
    domaine's official **1970s**, and unsourced MLF and hand-disgorgement claims.
  - **Louis Roederer — one `house_style` string duplicated verbatim across all 16 records**,
    asserting (i) rosé "via **saignée** … with red wine" and (ii) fruit "**Demeter-certified**".
    **Both are false.** The house's own word is `infusion`; `saignée` appears in no official source,
    and Demeter France returns zero results. The same field also carries **96–98 point scores that
    exist nowhere official.**
  - **Laurent-Perrier** — `saignée` and `MLF performed` asserted where the house says `macération`
    exclusively; `Ch 55 / PN 45` matching **neither** official figure; "#26 is the latest release"
    when **Nº27 shipped January 2026**.
  - **Famille Moussé** — `grapes = Pinot Meunier 100%` against official **80% Meunier / 20% Pinot
    Noir**; `dosage 3 g/L` against **2.5** and **0.5**.
  - **Chateau Montelena** — `100% CS` against **94.1 / 99 / 99** across the three vintages;
    "restrained new oak" against **45% new**; a *Bottle Shock* film claim appearing in **zero**
    producer sources.
  - **Olivier Leflaive** — the **intake** `evidence` string asserts a négociant arm "separated in
    1984"; **both halves are unsupported by any official source.**
  🔴 **This is the highest-severity finding of the batch, and it is floor-facing text.** It is
  measurement, not adjudication, that is missing — nobody has swept the field.
- 🔴 **The matcher never reads the menu section heading, and Roederer proves it.** The intake
  `evidence` string is **byte-identical across all four Roederer rows including the ROSÉ one.**
  Canonical is **not** missing the colour axis here: it carries four Cristal cuvées, and row 4's
  correct target `cristal-rose-2014` **already exists and is factually correct**. **Billecart-Salmon
  is a second counter-example** — four records, prestige white and prestige rosé already split.
  ⚠️ **Consequence for `C-6`: its premise needs splitting.** Canonical structure and matcher input
  are two different defects, and **fixing canonical alone does not fix the row.** Evidence added to
  `C-6`'s second recommendation only; the direct family for these rows is **`C-4`**.
- 🔴 **`V-1` is sharper than the register records, and Laurent-Perrier is why.** Grand Siècle's
  three base vintages **overlap between itérations** — 2008/2007 in both Nº25 and Nº26, 2012 in both
  Nº26 and Nº27. So unlike Krug, **`base_year` does not even work as a surrogate key: there is no
  correct value for the `vintage` field.** A "fix the vintage field" migration would not merely
  mangle this data — **it has nothing to write.** Worse, adding Nº27 under the present schema makes
  **`(cuvée, vintage="NV")` non-unique inside canonical**, so the schema blocks its own gap fill.
  Roederer's `Collection 246` (= the house's **246th assemblage**, base vintage **2021**) would be a
  further notation; a re-measurement of the current export found **26 records / 7 notations** against
  the register's 24 / 5 — **noted, not adjudicated.**
  ⚠️ **`Grande Cuvée` is Krug's cuvée name.** Any normalisation rule mapping the menu's
  `Grande Cuvée No. 26` onto the official `Itération Nº26` **would collide with the producer at the
  centre of `V-1`.**
- 🔴 **`V-2` is undercounted and `V-3` extends.** Four magnum records exist, **three with no
  standard-bottle sibling**, and format is **double-encoded** in `name` *and* in the existing
  `obp_format` field. Grand Siècle `Les Réserves` releases the **same itération number twice** as
  undisgorged magnums, so identity needs **itération × format × disgorgement state** — two keys are
  insufficient, not just one.
- 🔴 **`P-2`'s recorded impact is wrong, and downward.** The register states 3 OBP bottles held in
  false unresolved. **Measured: 1.** Canonical holds a single Fortes Terres record
  (`mousse-fortes-terres-2018`); OBP has 2018 / 2019 / 2020, so an entity merge resolves **2018
  only**. **`P-2` decomposes into 1 entity-split + 2 vintage gaps.**
  ✅ **The official confirmation `P-2` asked for has been obtained.** Agence Bio operator
  `numeroBio 44958` carries **one SIRET `449 670 702 00025`** bearing **both** names —
  `raisonSociale = SARL CHAMPAGNE MOUSSÉ FILS` and `denominationcourante = SARL FAMILLE MOUSSÉ`,
  gérant Cédric Moussé. **One house, two names.** Merging remains **the CTO's call, not executed**;
  `REGISTER.md` was not written to.
- 🔴 **A new brand-axis sub-shape, and it is harder than the three known instances: the axis lives
  *inside* the cuvée string.** Olivier Leflaive's **`Récolte du Domaine`** distinguishes estate fruit
  from bought fruit at **identical producer, appellation and vintage** — 8 cuvées carry it in 2023,
  proven three ways (page `<h2>`, official fiche PDF title line, and the EN page leaving it
  untranslated). Unlike Harlan/The Mascot or `P-6`/`P-7`, **there is no separate entity to point
  at.** Cited to the **proposed** `CAT-3`, which names this producer verbatim and is still
  unadjudicated. **No number opened.**
- 🔴 **`D-2026-08-05-08`'s failure condition was demonstrated live.** Olivier Leflaive is absent from
  canonical **at the producer layer**. Of the **16 records matching `leflaive`: 7 are Domaine
  Leflaive, 0 are Olivier Leflaive, and 9 matched only because "Leflaive" appears in *other
  producers'* prose** (Mortet, d'Auvenay, Lafon ×2, La Pierre Ronde ×2, Sauzet ×2, Ramonet).
  🏛 **Four distinct SIRENs confirmed** — Olivier Leflaive Frères `332 160 092` (NAF 11.02B),
  Domaine Leflaive `778 245 316` (NAF 01.21Z, different street), Domaines Leflaive `490 715 836`,
  Valentin Leflaive `808 335 251`. **Substring matching on `Leflaive` is exactly the defect that
  corrupted the coverage figure by 11 bottles.**
- **Canonical gaps widened across the batch** — Roederer's whole `Collection` line, `cristal-2016`
  and essentially the entire non-Cristal range; Laurent-Perrier's Nº27 and Alexandra 2012 (7 of 9
  official cuvées absent); Montelena's Chardonnay and non-Estate Cabernet (**one** record total, and
  it carries `vintage='—'`, so rows 3 and 4 cannot both resolve to it); Moussé's 7 of 10 cuvées.
  **These stay out of the register as gaps.**
- ⚠️ **Laurent-Perrier row 2 is *not* a gap** — `laurent-perrier-grand-siecle-26` exists and is
  **unreachable**, because the identifier is spelled three ways. **Treating it as a gap would have
  created a duplicate record.** The gap/unreachable distinction is load-bearing.
- 🔴 **The menu is not reliably the defective side — three counter-examples in one batch, and the
  "category word as cuvée name" pattern did not recur.** (1) Billecart's `Le Réserve` **is** the
  producer's own current name: the house has renamed its NV range (`Brut Réserve`→`Le Réserve`,
  `Brut Rosé`→`Le Rosé`) and moved the Collection to Extra Brut dosage — the residue is **a rename
  in progress that canonical has no way to express** (new shape, unnumbered). (2) Montelena rows 1–2
  print the producer's **actual product names**, and rows 3–4 reproduce the **label's gold banner**;
  the menu is **more faithful to the label than `montelena.com`**, which uses three different forms
  of the same wine's name on one page — **the instability is the producer's, not the menu's.**
  (3) Montelena's canonical `subregion = "Napa Valley — Calistoga"` **is** primary-source backed
  (label reads `CALISTOGA · NAPA VALLEY`; Calistoga **27 CFR §9.209** sits inside Napa Valley
  §9.23, established by **T.D. TTB-83, 74 FR 64612**, petitioned by Chateau Montelena's own Bo
  Barrett) — **a clean counter-example to Batch 9's attribute-provenance shape.**
  **Pattern existence is not evidence that a given row is another instance.**
- ⚠️ **"Practised vs certified" decided the Farming section for all six, landing differently every
  time.** Moussé: Ecocert `FR-BIO-01`, **first engagement 2022-09-01** — **all three OBP vintages
  predate conversion**, so these bottles must not be called organic, and the site never mentions
  certification at all. Roederer: **135 ha certified organic** (Ecocert, engagement 2018-03-12,
  `mixité: Oui`), **Demeter France returns zero** — its biodynamic language stops at *practice*.
  Billecart: an active Ecocert certification **the official site never mentions**, but scoped to
  **`Préparation` only** — so **both** "Billecart is organic" and "Billecart has no certification"
  are false, and the must-not-say list blocks both directions. Montelena: the producer publishes
  **nothing** — Farming is **Low** and marked so, and a distributor's "solar power / conscious
  farming" claims were **routed to must-not-say rather than used**. Olivier Leflaive: organic
  absence **proved** (Agence Bio `nbTotal: 0`, `est_bio: false`), with **HVE 3 on 15 of 74 cuvées
  and `Raisonnée` on 58** — and the marker and the certification **do not coincide** (the 8
  `Récolte du Domaine` wines are all HVE 3, but 7 further HVE 3 wines do not carry the name).
  **No rule was invented; it went to Open Questions.**
- **Site authenticity: 6 of 6 passed and zero look-alikes were encountered** — the first batch with
  no reject since the check became standing (`D-2026-08-05-09`). Two adjacency risks were held
  strictly separate: Roederer's sibling estates (Deutz, Delas, Pichon Comtesse, Roederer Estate …)
  and the four Leflaive legal entities — **`domaine-leflaive.com` and `leflaive.fr` were never
  opened.** `billecart-salmon.com` is **NXDOMAIN** (an IP Twins defensive registration) — unusable,
  **not fraudulent**. ⚠️ Roederer's own `/fr/sitemap.xml` emits **148 entries pointing at a staging
  host** (`roederer-site.pp.mzrn.net`) — **a config leak on the genuine site, not an impostor**;
  nothing was fetched from it.
- ⚠️ **Traps, re-confirmed and extended.** The **INAO filename trap fired again**:
  `PNOCDC-Pernand-Vergelesses.pdf` and `PNOCDC-Batard-Montrachet.pdf` return **HTTP 200 with HTML**;
  the working names are `PNOCDCPernand-Vergelesses.pdf` / `PNOCDCBatard-Montrachet.pdf`. **TTB COLA
  was CAPTCHA-gated for Montelena and fully open for Billecart in the same batch** — availability
  remains unstable and **the challenge was not bypassed**; Montelena's label data came from
  producer-published bottle-shot imagery and is flagged as such. **Alcohol age gates are
  self-declarations, not bot challenges** (Moussé, Roederer, US wineries) and were entered via each
  site's own link.
- ⚠️ **`Special Club` has no basis in the producer's own sources.** Canonical's cuvée name embeds
  it, but `club` / `spécial` / `special` occur **0 times** across 69,221 characters of Moussé's
  official site, and `mousse` occurs **0 times** in the Club Trésors de Champagne roster of 25
  members. Whether a **cross-producer collective designation** belongs inside a name string at all
  is a real modelling question — **described, not decided.**
- **Physical-label tasks added: 10**, bringing the floor total to **18**. See `NEXT_ACTIONS.md` §3f.

**Batch 11 notes (complete — 6 of 6).**
- **Four cleared the bar** — Vilmart & Cie ~85% (High), Anne et Hervé Sigaut ~78% (Medium-High),
  Henri Giraud ~76% (Medium), Alvina Pernot ~74% (Medium). **Two are deliberately below it and
  marked `awaiting material from the team`** — René & Vincent Dauvissat ~64%, Thierry Allemand ~62%.
  **+24 bottles; the estimate was exact.** The batch ran at a **maximum of 2 concurrent agents**
  throughout.
- ✅ **`NEXT_ACTIONS.md`'s risk warning was correct and is now measured.** The six remaining
  4-bottle producers were flagged as carrying the Roulot / Niellon profile, and the batch produced
  the **first sub-bar dossiers since Batch 8** — but only two of six, not all six. **The yield held
  (+24, exactly as projected) while the quality dropped**, which is the trade the warning described.
- 🔴🔴 **The dominant methodological finding: "the producer publishes nothing" is not one condition
  but at least six, and they need different responses.** Batch 8 proved absence for Roulot (OVH
  placeholder), Bachelet-Monnot (MX-only) and Niellon (no domain). Batch 11 adds **four more
  distinct shapes in a single batch**:
  - **Publishing stopped, site still live** (Henri Giraud) — `champagne-giraud.com` is now a splash
    + legal site: 8 pages, 4 PDFs, all 2025 event programmes, **zero fiches techniques**.
  - **Site frozen at a past vintage** (Sigaut) — all 11 wine pages stop at **2019**, last news item
    **2020-12-29**. Every OBP row (2022, 2023) is a vintage the domaine has never documented.
  - **Domain owned but never published** (Alvina Pernot) — `alvinapernot.com` has a live A record
    and MX, registered one month after incorporation, and `GET /` returns **9 bytes** (`<!-- -->`).
    The sole Wayback capture is byte-identical.
  - **Domain never registered at all** (Thierry Allemand) — `.com` ×3 → Verisign RDAP 404, `.fr` ×2
    → AFNIC `NOT_FOUND_DOMAIN_NAME_WITH_NAME`, Wayback returns HTTP **200** with
    `archived_snapshots: {}` (a resolving negative, not a gate).
  - A fifth register-side variant: **Agence Bio holding a `Site Officiel` record whose `url` is an
    empty string** (Dauvissat) — neither Roulot's `[]` nor Pernot's blank body.
  🔴 **Consequence: `awaiting material from the team` is too coarse a status.** Giraud's and
  Sigaut's material *existed and was published*; Dauvissat's and Allemand's never did. The first
  two are recoverable by archive work, the last two only by procurement.
- ✅ **Internet-Archive recovery of a producer's own former pages is now an established route.**
  Henri Giraud's entire cuvée substance came from archived copies of the house's own pages,
  **authenticated by the mentions-légales block embedded in each capture** and tagged `📄`
  throughout, kept strictly distinct from `✅` live content. ⚠️ Wayback returned **HTTP 429** for
  one agent in the same batch — **a gate is not evidence of absence.**
- 🔴🔴 **Site authenticity: nine look-alikes rejected in one batch — more than the previous five
  batches combined, and one of them was in the briefing.** `vilmart.fr` (**Dovendi** domain-for-sale
  parking, the same operator as Batch 6's `ramonet.fr`), `champagnegiraud.com` (Afternic parking,
  **one character** from the real domain), `apwines.com` (**Andrew Peace Wines, Australia**),
  `dauvissat.fr` (Dovendi for-sale, WHOIS holder `Nomio24` — **the same registrant as the Vilmart
  catch**), `dauvissat.com` (redirects to a personal LinkedIn), `domaine-dauvissat.fr` (**a
  genuinely different estate, at Beine**), `allemand.fr` (unrelated Wix 404). **Zero words were
  used from any of them.**
  🔴 **`vilmart.fr` was supplied to the agent by the orchestrator as the likely official domain.**
  The pre-check caught it. **This is the strongest evidence yet that `D-2026-08-05-09` must run even
  when the domain looks obvious — including when the briefing asserts it.**
- 🔴 **`D-2026-08-05-08` (substring matching on a name) fired in five of six producers**, and the
  entity counts are larger than any previous batch: **11 distinct registered `Dauvissat` entities**
  (the subject is three co-located legal persons, and **`Dauvissat-Camus` is the land-holding GFA,
  not a wine brand**); **three Vilmart entities in one village**; a separate
  **`DOMAINE ELISA SIGAUT`** (SIREN 917436057) in Chambolle; a separate **`THEO ALLEMAND`** sole
  trader at the same address and NAF as the subject; and `ALLEMAND INVEST` / `GARAGE ALLEMAND` in
  the register. 🔴 **A new place for it to fire: Agence Bio's own search API returns `LALLEMAND`
  entries for a `nom=allemand` query** — which is precisely why **only an exact-SIRET negative
  counts as a proved negative.**
- 🔴 **A non-vintage Cornas is a counter-example to `D-2026-08-05-12`'s reading of `'NV'`.** That
  sweep measured 88 `'NV'` records and held them **legitimate for non-vintage Champagne**.
  `allemand-chaillot-nv` is a **Cornas** — the INAO CDC reserves the appellation for
  *vins tranquilles rouges*, records "Pas de disposition particulière" for complementary geographic
  mentions, and anchors the whole claim regime to the `déclaration de récolte`. **So the 88 cannot
  be treated as a homogeneous legitimate class; the reading needs restating per appellation.**
  The record is **distinct, not a phantom**: it uniquely carries `dosage: "N/A — Still Wine"` — a
  **Champagne field on a Rhône record** — alongside `vintage: "NV"`, plus three sibling divergences
  (`name` embeds the appellation, `subregion`, `classification`). Template-derived. The
  `"Chaillot" Cornas` name shape is the **inverse of `C-4`** (Batch 10's Montelena finding).
  **No number opened.**
- 🔴 **`S-2` gains its sharpest evidence yet, and it explains why the count reached 175.** At Alvina
  Pernot the matcher's own `evidence` strings read `'La Garenne' ≡ '"La Garenne"'` at
  **`confidence: 1.0`** — **the quote-mark corruption is invisible to matching**, so
  *"it matches, therefore the record is healthy"* fails for this entire family. Thierry Allemand
  shows the same defect rendered **two different ways within four rows of one producer**: the
  Reynard rows propagate the quotes downstream into `proposed_canonical_cuvee`, the Chaillot rows
  normalise them away. **Evidence added; no new number.**
- 🔴 **Blanket article/accent normalisation is now refuted by a concrete counter-example, not just
  cautioned against.** Dauvissat's `La Forest` appears **0 times** in either INAO Chablis cahier;
  the legal forms are `Forêts` / `Les Forêts` (under the `Montmains` umbrella) and BIVB prints a
  third form, `Forêt`. 🔴 **And `La Forêt` and `Sur la Forêt` genuinely exist under a *different*
  umbrella (`Vau Ligneau`) — so naive normalisation lands `La Forest` on the wrong vineyard.**
  This needs an **explicit alias**, the Batch 8 `Les Champs Gains` precedent. Related floor-facing
  catch: **`Les Clos` is the only one of the seven Chablis Grand Cru climats carrying an article —
  do not strip it.** Sigaut independently reproduced INAO self-inconsistency inside a single
  24-row list, including one row where INAO prints two spellings itself
  (`Les Feusselottes (ou Les Feusselotes)`).
- 🔴 **Canonical's stored values: the count is now 13 of 14 producers, and Batch 11 separates three
  distinct failure modes that had been collapsed into one.** Thierry Allemand carries all three at
  once: **contradicted** (`vintage: NV`; a `Biodynamic` tag with **no certification of any kind**;
  a Chaillot-subject `description` **byte-identical across all five records including both Reynard
  ones** — the Roederer duplication shape), **unsourced** (`aging "18+ months"`, `winemaking`,
  `tasting`, `points: 95`, `drinking_window`, vine ages), and **absent as key** (`grapes` missing
  on both Reynard records though present and INAO-correct on the Chaillot ones; `obp_note` present
  **only** on the impossible NV record and absent from all four rows actually on the menu).
  🔴 **Alvina Pernot is the exception and it is instructive: all four of her records are bare
  shells** — `grapes`, `aging`, `founded_year`, `description`, `obp_note`, `winemaking`, `tasting`,
  `points` absent **as keys**, so field-verification was unexecutable on 10 of 10 fields. **Canonical
  is not wrong there; it is empty** — while all four rows read `match_state = exact` at
  `confidence 1.0` against a $360 / $640 / $720 / $720 lineup. **A distinct shape, unnumbered.**
- 🔴 **A fourth counter-example to "the menu is the defective side" — and, for the first time since
  the caution was written, a clean case where the menu *is* the defective side.**
  Counter-example: INAO ×2 and BIVB all print `La Pièce sous le Bois` with **lowercase *sous***;
  OBP matches them exactly; **canonical alone** writes `"La Pièce Sous le Bois"`.
  The genuine menu defect: **OBP misspells `Theirry Allemand` on all four Rhône rows** (i/r
  transposition), against INSEE/Sirene's `THIERRY ALLEMAND` (SIREN 432434637).
  ⚠️ **Both directions now have worked examples. The caution is about not assuming — not about
  never blaming the menu.**
- 🔴 **`match_state = exact` is repeatedly under-specified rather than correct.** Sigaut row 1 binds
  a $240 village Chambolle to a cuvée id carrying **no lieu-dit**, while the domaine bottles
  **three** village-level Chambolles (`village`, `Derrière le Four`, `Les Bussières`) — a `C-4`-shaped
  sink. Henri Giraud row 1 is `exact` at `confidence 1.0` while the **menu says `Brut Nature`,
  canonical says `Brut`, and the house says neither** — the dosage axis is simply not compared.
  Vilmart inverts it: **the only row intake marked resolved (`Coeur de Cuvée 2016`) is the only row
  that could not be confirmed officially**, while the `unresolved` 2017 has a full fiche.
  **`match_state` measures canonical agreement, not existence.**
- 🔴 **A cross-producer binding hazard, `P-1`-shaped.** `arlaud-les-sentiers-2021` is the **same
  climat under a different producer** as Sigaut's row 4. A producer-relaxing matcher would bind the
  row to Domaine Arlaud. Dauvissat has the identical shape:
  `raveneau-montee-de-tonnerre-2021` is the same climat **and the same vintage** as its row 3 —
  which is why that row is a **producer-level** gap, not a cuvée-level one.
- ⚠️ **"Practised vs certified" landed in four more distinct configurations, and the temporal trap
  is now the recurring one.** Giraud: 🏛 Agence Bio `ENGAGEE` but **`etatProduction: C2`** (second
  conversion year), `activites: [Production]` only — **the exact inverse of Billecart's
  `Préparation`-only** — so both OBP vintages (2016, 2022) predate the current cycle and **neither
  "organic" nor "no organic registration" may be said.** Dauvissat: Ecocert `FR-BIO-01`,
  **`datePremierEngagement 2021-04-27`**, scope `Agriculteur (production végétale)` — **farming
  only, not winemaking** — so 2019 predates certification entirely and 2021 is conversion year one.
  Allemand: **no certification of any kind**, proved three ways (exact-SIRET ×3 → `nbTotal: 0`;
  the **Biodyvin 2025 member list, 224 names, fully resolving** → no `ALLEMAND`, no `CORNAS`; and
  **Demeter France's 2024 CDC p.16 makes organic certification a `condition préalable`**, so Demeter
  is structurally impossible) — **which contradicts canonical's `Biodynamic` tag outright.**
  Pernot and Sigaut: proved negatives by exact SIRET (`nbTotal: 0`, ×4 entities for Sigaut).
  🔴 **The temporal trap now has three instances** (Moussé, Giraud, Dauvissat): **a current
  certification says nothing about a bottle whose vintage predates it.**
- 🔴 **Thierry Allemand's most-asked question was refused, deliberately.** The sulphur regime for
  1998 / 1999 / 2001 / 2006 has **no producer source for any year**, and third-party accounts
  disagree among themselves. **No blanket claim was made in either direction** — it is the first
  item on the must-not-say list and a physical-label task. These are the batch's most expensive
  bottles ($1,600–$2,600).
- ✅ **Cadastral evidence settled a below-INAO-granularity question.** `Chaillot` and `Reynard`
  occur **0 times** in the Cornas cahier — the Batch 8 Niellon `Truffière` shape — but DGFiP/Etalab
  confirms both as **real cadastral lieux-dits of commune 07070** (Chaillot ~17.8 ha, Reynard
  ~23.7 ha, abutting), and CDC XII.2°a) **explicitly permits a smaller unit on the label if it is a
  lieu-dit cadastré on the harvest declaration.** Unlike Chassagne, **Cornas has a general legal
  pathway** — and no premier cru or climat system at all.
- 🔴 **`Les Blanches Voies` is a parcel name, not a cuvée name.** Read off Vilmart's own bottle
  shots: `BLANC DE BLANCS 2011 / LES BLANCHES VOIES` and `BLANC DE NOIRS 2017 / LES BLANCHES VOIES`.
  The house calls these part of *"quatre cuvées millésimées"* and **no NV Blanc de Blancs exists in
  the range**, while the menu prints the row `NV` — and the house **never writes "Extra Brut"
  anywhere** (0 hits across all HTML + 12 fiches). A new menu-side shape — **a label's parcel
  sub-line printed as the cuvée name** — adjacent to `C-4` but distinct from the "category word as
  cuvée name" family. Routed to a physical-label task rather than declared a menu defect.
- ⚠️ **The INAO filename trap fired four more times and produced a *third* naming convention.**
  Working: `PNOCDCChablis.pdf`, `PNOCDCChablisGrandCru.pdf` (fully concatenated — every hyphenated
  Grand Cru variant is a decoy), `PNOCDC-Chambolle-Musigny.pdf` (**hyphen after `PNOCDC`**), and
  🔴 **`PNO2023AOPCornas.pdf` — the form `PNO<year>AOP<Name>.pdf`, unlike anything on record.**
  Failing guesses returned **HTTP 200 with HTML** (7 of 9 for Dauvissat, 9 of 9 for Allemand).
  🔴 **New caveat, found independently by three agents: several of these are opposition-procedure
  (PNO) drafts that merge struck-through old values with new ones in the extracted text**
  (`40 50 hl`, `171 180 g`, `20092021`, `115160 hectares`). **Bare number extraction would silently
  quote superseded figures** — only unmerged single values were used, and no yield or sugar figures
  were quoted where the pair was ambiguous.
- **Physical-label tasks added: 21**, bringing the floor total to **39**. See `NEXT_ACTIONS.md` §3g.

**Batch 12 notes (complete — 8 of 8). The Bordeaux block.**
- **All eight cleared the bar and all eight are Confidence High** — Margaux ~88%, d'Yquem ~88%,
  Mouton Rothschild ~88%, Latour ~88%, Haut-Brion ~88%, Giscours ~88%, Cos d'Estournel ~88%,
  Palmer ~85%. **+47 bottles; the estimate was exact.** Coverage **468 → 515 / 704 (66.5% → 73.2%)**.
  🔴 **This is the largest single-batch gain since Batch 5, and it came from the block every batch
  since Batch 5 had deferred.** The deferral reason (`NEXT_ACTIONS.md` §2) was that Bordeaux needs
  `facts.subregion` matching and is more efficient as one dedicated batch — which is what it got.
- ⚙️ **Run at 8 concurrent agents against Batches 10–11's maximum of 2, one producer per agent, no
  shared state.** No agent read another's producer. The parallelism held: no cross-contamination
  appeared, and **three agents independently converged on the same matcher defect from three
  different angles** (see below), which is corroboration a serial run would not have produced.
- 🔴🔴 **The dominant finding, and it is a pipeline defect rather than a data defect: the intake
  parser detects that no cuvée name was printed, and the matcher proposes one anyway.**
  Every OBP Bordeaux row prints the **appellation** in the wine-name column — `Margaux`, `Pauillac`,
  `Pessac-Léognan`, `Saint-Estèphe`, `Sauternes` — and the parser records this correctly:
  `_parts.label` is `null` on **69 of 69 Bordeaux rows** and on **292 of 704 rows corpus-wide**.
  🔴 **But 152 of those label-null rows still emit a `proposed_canonical_cuvee`, and 147 of the 152
  are marked `cuvee_state: exact`.**
  🔴🔴 **And the proposed cuvée is not an echo of the appellation — it is the grand vin.** For
  Giscours, `normalized_cuvee` holds `Margaux` while `proposed_canonical_cuvee` holds
  **`Château Giscours`** (`cuvee:chateau-giscours-chateau-giscours`); the six rows read `unresolved`
  only through `vintage_state`, never through `cuvee_state`. **So the matcher does not merely invent
  a cuvée from an appellation — it silently resolves grand-vin-versus-second-wine, on zero evidence,
  in favour of the grand vin, for exactly the rows this batch proves are undecidable from official
  sources.** Every château in the block bottles a second wine in the same appellation at a fraction
  of the price. Three independent demonstrations, none of which knew about the others:
  - **Mouton** — all six rows carry the evidence string
    `名称トークン集合一致: 'pauillac' ≡ 'Château Mouton-Rothschild'`. **The token sets share zero
    members.** `cuvee_state` is `exact` regardless, and two rows reach `confidence 1.0` on nothing
    but "a row with that vintage exists."
  - **Palmer** — the same shape (`{margaux}` vs `{château, palmer}`, zero overlap) with the
    distinction stated precisely: **`C-6` is evidence carrying *no* information; this is evidence
    carrying *false* information**, which actively misleads a reviewer rather than merely failing to
    help one.
  - **Haut-Brion / Giscours** — the store layer then preserves the empty `product_name` correctly
    and collapses the rows into a single shell keyed **without vintage**.
  → 🔴 **Detect → override → collapse, across three layers.** Fixing canonical cannot fix these rows.
  This is the sharpest available evidence for the **`C-6` premise split** Batch 10 asked for.
  🔴 **The override is unhedged in 96.7% of cases** (147 `exact`, 3 `alias`, 2 `candidate`), and
  `source_quality_flags` is **empty on every affected row**, so nothing warns a reviewer.
- 🔴 **A consequence that should be stated wherever match states are consumed: `exact` is not a
  stronger identification than `unresolved` here.** All six Haut-Brion rows are `producer_state:
  exact` **and** `cuvee_state: exact`; only `vintage_state` differs. **The 1993 and 1987 rows that
  read `match_state = exact` at `confidence 1.0` matched their cuvée on the same false token-set
  claim as the four `unresolved` rows** — the difference between them is purely whether canonical
  happens to hold that vintage. This is the fourth and sharpest instance of Batch 11's finding that
  **`match_state` measures canonical agreement, not existence.**
- 🔴 **The store-layer collapse is now measured, and it destroys price and vintage.** Haut-Brion:
  **$14,940 of listings in one shell** (`rs:pro:7e4577c3f98cf640`). Yquem: **six vintages and three
  prices in one shell** (`rs:pro:434164aa9498d56f`), vintage absent from shell identity, only the
  2017 transcription retained. Cos: `rs:rel:1354e538b20bd449` merges the **WHITE $680** and
  **RED $900** rows and **discards the $900 price**. **141 of 1047 shells are multi-line.**
  This is the **fifth-plus instance** of the intake↔store divergence (Bachelet-Monnot, Clos de Tart,
  Armand Heitz, Hundred Acre) and the first where the discarded axis had **already been flagged
  upstream**.
- ⚠️ **The intake `source_quality_flags` vocabulary is real, populated, and was nearly written off.**
  Eleven tokens over 704 rows: `missing_price` 28, `producer_spelling` 13, `cross_section_duplicate`
  8, `cuvee_spelling` 7, `canonical_model_note` 6, `format_in_name` 6, `disgorgement_in_name` 4,
  `section_colour_conflict` 3, `section_region_conflict` 2, `malformed_vintage` 2,
  `disgorgement_unknown` 1. 🔴 **Two flags are almost entirely Batch 12's**: all **6** `format_in_name`
  rows are Yquem, and **2 of the 3** `section_colour_conflict` rows are Cos d'Estournel.
  🔴 **Four of eight agents independently reported these flags as non-existent** — because the intake
  package lives **outside the repo** at `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`
  and each defaulted to the store layer's separate `flags` field inside it. **That was a defect in the
  batch briefing, not in the agents**, and all four were corrected. → workflow fix recorded in
  `NEXT_ACTIONS.md` §1.
- 🔴🔴 **Canonical is storing reference tables as wine records, and the scale is now measured at
  roughly 130 of 928 (~14%).** Three disjoint populations found independently:
  - **61 records** carry `1855 Médoc Classification · Nème Grand Cru Classé` and break down
    **5 / 14 / 14 / 10 / 18 — exactly the official 1855 red-list structure.** Canonical is holding
    the classification table itself. (Margaux corroborates from the other side: a **second**
    classification-string schema, `Premier Grand Cru Classé (1855)`, 5 records, attaches **only** to
    real bottles — so shell and bottle are distinguishable, and Lafite and Château Margaux are the
    only two premiers crus with **zero** bottle records.)
  - **37 records (4.0%)** whose provenance is a **third-party critic's reference book** — 34
    `Vintage Reference — Parker's Bordeaux` carrying `producer: "Bordeaux"` and **real year values**,
    2 `Château Profile`, 1 `Appellation Reference`. 🔴 **They carry `type: "Wine"`, `color`,
    `obp_format`, `glassware`, `serving_temp` and `food_pairings` — schema-indistinguishable from a
    sellable bottle.**
  - **35 records** hold a **region or appellation name in the `producer` field.**
  🔴 **Worse than inert: the shells are load-bearing.** `haut-brion-1855` is `vintage: "—"` and
  resolves to `vintage: {}`, yet it is the `_stub` source for cuvée facts — **its wrong values
  default onto the four vintages that have no record of their own.**
- 🔴 **The canonical base rate held for producers 15–22, but the shape is now more precisely
  characterised.** Failure counts: Margaux 18/33, Cos 21/33, Latour 20/40, Giscours 23/34,
  Mouton 23/48, Haut-Brion 34/61, Palmer 15/27, d'Yquem (2 records fully checked, 8 contradicted +
  8 unsourced of 38). ⚠️ **But Mouton supplies a real counter-example and it should temper the
  claim**: its **51-entry artist-label archive 1973–2023 matches the official list exactly, all 51**,
  and geography passes cleanly. **Failures concentrate in numeric specs, not enumerations** —
  *"canonical is wrong on numbers"* is what the evidence supports; *"canonical is wrong"* overstates it.
- 🔴 **A new failure direction: typed field and prose contradict each other *inside one record*, and
  the prose is the correct one.** `mouton-rothschild-1855` stores `aging: 24 months` while its own
  `obp_note` says ~20 months, which matches the château's *"about twenty months"*. **This inverts
  Batch 10's finding**, and means a "trust the typed field, drop the prose" migration would make
  this record actively worse. Unnumbered.
- 🔴 **Verbatim string duplication reappears in typed fields, twice.** `grapes` `CS45/M37/CF18` is
  **byte-identical** on `haut-brion-1855` and `haut-brion-1993` — official 1993 is
  **`Merlot 53 / CS 29 / CF 18`**, so the principal variety is inverted and every value is wrong;
  `aging "24 months (new oak 100%)"` is byte-identical across all three Haut-Brion records against an
  official *"dix-huit à vingt mois"* and an adaptive new-oak share measured at 62–90%. Yquem's
  `terroir` (103 ha vs the producer's 113/104/100) and `serving_temp` are duplicated across all nine
  of its records. **Same shape as Roederer's `house_style` and Allemand's `description`.**
- 🔴 **Statutory impossibilities found in three canonical records.**
  (a) `yquem-ygrec-2017.classification = "Sauternes — Dry White"` — the AOC Sauternes CDC requires
  **≥45 g/L fermentable sugar** and the château's own Y sheet says **7 g/L**; a dry wine cannot be
  AOC Sauternes. The same record's `obp_note` (JA, correctly dry) and `obp_note_en` (109 g/L, sweet)
  **describe two different wines.**
  (b) `haut-brion-1855.classification = "1855 **Médoc** Classification"` — falsified on three layers
  (INAO consolidated CDC, arrêté 10 déc 2024, says *« Premier Grand Cru » du classement des vins de
  Bordeaux de 1855*; the château says *la Classification des Vins de la Gironde*; four real labels
  print only `Premier Grand Cru Classé en 1855`). **The record contradicts itself** — its own
  `description` says "the only non-Médoc château". **`Cru Classé de Graves` is absent from all three
  records** though the château calls it a "double distinction".
  (c) The two WHITE Cos d'Estournel rows print **`Saint-Estèphe`**, which 🏛 the INAO CDC reserves
  *« aux vins tranquilles rouges »* (décret 14 Nov 1936, six black varieties, no white).
- 🔴 **The single most consequential floor fact of the batch: not one of the 47 rows can be resolved
  to a specific wine from menu data, and this is provable rather than merely unattempted.** Every
  château in the block bottles a second (and often third) wine in the **same appellation** — and a
  corpus-wide regex sweep for **every** such name (`Pavillon`, `Forts de`, `Petit Mouton`, `Aile d`,
  `Clarence`, `Clarté`, `Bahans`, `Alter Ego`, `Sirène`, `Pagodes`, `Goulée`, `Labory`, `Ygrec`,
  `Carruades`) returns **zero hits across all 704 rows at both the intake and store layers.**
  **Elimination-by-absence therefore fails for every producer in the block.** Two estates make it
  acute: **Latour's third wine is `Le Pauillac de Château Latour` — the cuvée name *is* the
  appellation**, and the château states it was designed *« pour le proposer en priorité à la
  restauration »*; **Margaux's third wine is `Margaux du Château Margaux`.** 🔴 **This is a four-way
  collision — producer / cuvée / AOC / commune — strictly worse than Batch 9's Clos de Tart shape,
  where the same string was *redundant* (one referent); here it is *ambiguous* (three referents).**
  → **39 of the 47 rows carry a physical-label task for this reason alone.**
  ✅ **Three producers were nonetheless resolved on producer evidence**: all six Haut-Brion rows are
  the grand vin rouge, all six d'Yquem rows are the grand vin (none is Ygrec, none a non-declared
  year), and all five Palmer rows are the grand vin — each confirmed against the château's own
  per-vintage fiches.
- ✅ **Two producer-published discriminators were found that make the label task cheaper.**
  **Giscours: the grand vin contains zero Cabernet Franc in all six vintages; `La Sirène` contains
  CF in all six** — a back-label reading settles it. **Latour and Palmer both run producer-operated
  bottle authentication** (Latour Prooftag from vintage 2007, Palmer QR from 2009), so 2009–2017
  bottles are resolvable through the producer's own tool; only 1996 and 2000 need visual inspection.
  Margaux adds a third: **the 2015 grand vin carries a screen print applied directly to the glass in
  place of paper labels**, so that row is identifiable on sight.
- 🔴 **`D-2026-08-05-08` fired in every producer, and Haut-Brion qualifies the disambiguation rule
  the project relies on.** 🔴 **SIREN is not granular enough**: `Château Haut-Brion`,
  `Château La Mission Haut-Brion` and `La Tour Haut-Brion` are **three SIRETs of one SIREN**
  (`572179026`), while Quintus (389905811) and Les Carmes (341826170) *do* separate cleanly.
  **Identity keys need SIRET granularity.** Measured false-positive rates on naive substring
  matching: Margaux **53 hits, precision 1/53** (including Château Lagrange in Saint-Julien, not even
  in the appellation); Cos **10 hits for 2 real records (80% false)**, one of them a Burgundy record
  hit via a winemaker's CV line; Giscours **7 of 8 false (87.5%)**, with a new variant — **the
  producer name is also a street name** (`ROUTE DE GISCOURS`), which pollutes the company register
  itself. 🔴 **And canonical's id scheme carries the defect too**: `latour-blagny-2019`,
  `latour-vignes-franches-2022` and `latour-epenots-2022` are **Louis Latour**, a different producer
  with its own dossier, sharing the `latour-` prefix with Château Latour.
- 🔴 **A domain trap of a kind not previously recorded, and it is the most dangerous one yet.**
  `mouton-rothschild.com` — the most obvious-looking domain — **redirects to
  `chateau-darmailhac.com`, a sibling château owned by the same group.** Not parking, not a fan page,
  not a look-alike: **the genuine owner serves a different estate's content from the obvious
  address.** Trusting it would have written Château d'Armailhac's material into this dossier under a
  clean authenticity check. Zero words used. **It must never enter a canonical `url` field.**
  Also rejected: `chateau-latour.fr` (invalid TLS, 139-byte nginx 404 — *more* obvious-looking than
  the real domain), and 🔴 `chateau-giscours.fr`, whose AFNIC holder is
  **`SOC D'EXPLOITATION DU CHATEAU GISCOURS` — the estate itself** — serving nothing with **0 Wayback
  captures. Third-party sites still cite it as official; they are wrong.** That is the Batch 11
  "domain owned but never published" shape (Alvina Pernot), now recurring.
  ✅ **Overall the block was clean: 7 of 8 producers adopted a domain that passed §2a on first
  inspection**, and `gcc-1855.fr` was independently authenticity-verified by four agents
  (SIRET `48484166300012`).
- ⚠️ **`Cru Classé` is not one string, and no single form is "correct".** Mouton: 🏛 the 1855 rank is
  **not in the AOC Pauillac cahier des charges at all** (its étiquetage clause reads *"Pas de
  disposition particulière"*); the legal basis is **Décret du 19 août 1921, art. 13 3° b)**, which
  permits **both** `cru classé` and `grand cru classé`. 🔴 **And the front label prints no
  classification whatsoever** — verified on 1996, 2001 and 2019 labels spanning the whole OBP range,
  which closes off "older vintages carried it". The château itself uses two forms (EN
  `Premier Cru Classé`, FR `Premier grand cru classé`). Proposed as **`P-9`** — a three-way naming
  split between the classifying body, the producer and canonical.
- ✅ **Mouton's 1973 promotion and the 1855 ranks are attested from a statutory instrument, not
  folklore** — the INAO CDC text itself reads *« dont les premiers Lafite-Rothschild, Latour en 1855
  et Mouton-Rothschild en 1973 »*. ⚠️ The **Journal officiel** original of the 1973 decree could not
  be retrieved: **Légifrance is Cloudflare bot-gated (HTTP 403)**. Recorded as **gated, not evidence
  of absence**; no bypass attempted. Same for `crus-classes.com` (DNS-dead) and
  `inao.gouv.fr/produit/saint-estephe-16807` (403 WAF).
- 🔴 **The §2c INAO filename trap fired again and produced a new failure mode: a struck-through
  *list item*, not a number.** Palmer established that the **in-force** consolidated CDC (homologué
  **31 March 2023**, JORF 5 April 2023) lists **four** communes for AOC Margaux —
  `Arsac, Labarde, Margaux-Cantenac et Soussans` — and that **the five-commune reading is a PNO
  strikethrough extraction artifact**, because the deleted `Cantenac` survives text extraction.
  🏛 `geo.api.gouv.fr/communes/33268` confirms `Margaux-Cantenac` with `anciensCodes: ["33091"]`:
  **the commune of Cantenac no longer exists.** ⚠️ **So the trap is not confined to merged numeric
  pairs (`40 50 hl`, `115160 hectares`) — it corrupts enumerations too**, and Giscours had already
  recorded two mutually inconsistent five-commune readings from a 2009 décret and a 2022 PNO before
  the in-force text settled it. Also confirmed: `3-CDC-Margaux.pdf` and `PNOCDCMargaux.pdf` are
  **both** PNO drafts; all three Latour CDC guesses returned **HTTP 200 with 8,354 bytes of HTML**.
- ⚠️ **Producers contradict themselves, and both readings were kept every time.** 🔴 The sharpest:
  **Haut-Brion's own HTML and its own downloadable fiche technique disagree on the 2018 and 2019
  blends — the two Cabernets' figures are swapped** (2018: CF 11.9 / CS 38.7 vs CS 11.9 / CF 38.7).
  FR and EN agree *within* each medium, so **the split is by medium, not language**; verified against
  PDF word coordinates, so it is not an extraction artefact, and both readings sum to 100.0%.
  Also: Mouton's **84 ha vs 90 ha on the same page**, three harvest-date mismatches, and its own
  artist list containing **four non-artist years** (1953, 1977, 2000, 2003) against its "a different
  artist every year since 1945" claim; Cos's two canonical records contradicting **each other** on
  hectares, blend and new oak.
- ⚠️ **"Practised vs certified" and the temporal trap decided Farming for all eight, and the trap
  fired hardest yet.** **Palmer** is the extreme case: it holds **three** registrations
  (🏛 Agence Bio/Ecocert `numeroBio 157054`, `datePremierEngagement 2011-09-08`; 🏛 Demeter France;
  🏛 Biodyvin) and its own timeline runs 2009 trial → *« intégralement converti à la biodynamie à
  partir du millésime 2014 »* — 🔴 **yet not one of its five OBP bottles can carry any of the three
  labels** (1996 predates the first trial by 13 years; 2012/2013 sit inside the partial conversion).
  **Mouton**: the group SA *is* registered (`numeroBio 1816`, engagement 2019-09-04) but **Le Pouyalet
  is not among its four registered `lieux d'activité`**, and exact-SIRET queries on both the vineyard
  establishment and the label's proprietor GFA return **`nbTotal: 0` — proved negatives**; the
  château's own site returns **zero hits for all 13 certification terms**. **Haut-Brion**: exact-SIRET
  `nbTotal: 0` on **all seven SIRETs**; the group's organic registration belongs to a **different
  legal person** (`CLARENCE DILLON WINES`, SIREN 480805639, engagement 2023-03-10) whose only organic
  wine is Klara, Sud de la France. **Giscours**: `est_bio: true` sits on a **different legal person
  with the wrong scope at the same address** — recorded as an unnumbered shape.
  🔴 **In every one of these cases both "organic" and "not organic" are on the must-not-say list.**
- 🔴 **`awaiting material from the team` gained a seventh shape — and it is the opposite of the other
  six.** Château Margaux publishes a **live, deep, actively-maintained site** (358 URLs, a page per
  vintage back to 1900) that contains **no technical winemaking content at all**. Not a dead domain,
  not a frozen site, not archive-recoverable in the Giraud sense: **a rich site with one deliberately
  empty section.** d'Yquem shows the Batch 11 "publishing stopped, site still live" shape instead —
  the current `yquem.fr` is a **6-URL brochure whose `sitemap.xml` emits `http://localhost/` for every
  `<loc>`** — and **archive recovery worked**, yielding vintage pages 1893–2014.
- 🔴 **Counter-examples to "the menu is the defective side" reached ten in one batch, the largest
  count yet.** d'Yquem: **four vintages absent from canonical but proven to exist from the château's
  own fiches** — the menu is right, canonical is missing them. Haut-Brion: the front label was
  **redesigned at the 2004 vintage** and no longer prints the appellation, so four of six OBP bottles
  carry **no `Pessac-Léognan` on the front** while the menu prints it correctly — **the menu is right
  and the label moved it.** Giscours: the single word `Margaux` **correctly excludes** the estate's
  Haut-Médoc third wine — **the column works**; what it cannot do is separate grand vin from second.
  Latour: 🔴 **neither side is defective** — an appellation-only Bordeaux list is a standard
  restaurant convention, not damage, which is a **third direction** beyond the two worked examples
  Batches 10–11 established.
- 🔴 **Canonical claims refuted outright by the producer, worth listing because they are
  floor-facing.** `giscours-1855` states the owner "also owns Château du Tertre" — **refuted by both
  the producer (AJ Domaines = Giscours + Caiarossa only) and the register** (du Tertre's operating
  company SIREN 894341353, associés Les Grands Chais de France / Terres Bordelaises) — **and the
  false claim is duplicated across four fields**. It also says "Eric owns since 1995" (he died 2018)
  and calls the estate a "pioneer of rosé" against the producer's own "2019, newest in the range".
  `palmer-1855` calls **Alter Ego a "second wine"** — the château's terms are
  *« L'autre grand vin »* / *"THE OTHER WINE"*, and `second vin` / `second wine` / `deuxième vin`
  return **0 hits across 67 FR + 2 EN pages**; it presents `CS 47 / Merlot 47 / PV 6` as the estate's
  permanent encépagement when that string is **verbatim the official 2016 vintage assemblage** and
  the château publishes no planting percentages at all (**a value with a time axis stored in a field
  that has none** — unnumbered); and it garbles the Historical wine (`Blend`→**`Wine`**,
  **15%**→**10% syrah**, and an unsourced "Vin de France"). `latour-1855`'s `lutte raisonnée` is
  **stale by a decade** and understates biodynamics **~4.7×**, and it **inverts** the official
  *"the oldest document dates from 1331"* into "records go back to *before* 1331".
- ⚠️ **Two producer-side facts that will be asked about and have no official source.** Giscours:
  a widely-repeated mid-2000s regulatory episode — 🏛 **Légifrance juri search returns 15 decisions,
  all unrelated** (succession / GFA / lease; one candidate checked and confirmed to concern a
  different Bommes estate). **Recorded as a third-party claim with no official source, placed on the
  must-not-say list with a scripted floor response.** Mouton: the **1993 Balthus label** — the
  château's own account is the **opposite of the folklore** (the BATF *had approved* it; the Baroness
  withdrew the US bottles herself and asked for the approval to be rescinded). **"Banned in America"
  contradicts the producer.**
- **Physical-label tasks added: 39**, bringing the floor total to **78**. See `NEXT_ACTIONS.md` §3h.

**Batch 13 notes (partial — 2 of 6).** Krug ~86% and Ridge Vineyards ~85%, both High, **+6 bottles**.
Stopped by a **monthly spend limit, not by a finding**. The four unwritten producers were completed
in Batch 14. The full findings — the inverse-of-`CDX-1` shape at Krug, the **Krug iD** as a physical
surrogate key for `V-1`/`CDX-8`, and Ridge's worked confirmation of `3f-10` — are recorded in
`NEXT_ACTIONS.md` §0b and in the two dossiers.

**Batch 14 notes (complete — 6 of 6).**
- **All six cleared the bar** — Chappellet ~85% (High), Turley ~80% (High), Dominus Estate ~80%
  (Medium-High), Promontory ~80% (Medium-High), Dom Pérignon ~78% (Medium-High), Château-Figeac ~75%
  (Medium-High). **+18 bottles.** Run at **3 concurrent agents**, the cap set by `D-2026-08-06-06`.
  The last free slot was **deliberately left empty** rather than extended a third time.
- ✅🔴 **The Batch 9 resume precedent held a third time, and it is now a measured pattern rather than
  a prediction.** Dom Pérignon (**28 MB / 449 files**) and Turley (**2.4 MB / 14 files**) were
  written from their existing caches with **no research sweep**, caches left byte-intact. Turley is
  the sharper demonstration: `page_trade-assets.html`, **already on disk**, held the URLs of the
  official tech-sheet PDFs for the **exact 2023 vintages printed on the menu**. **A spend-limit stop
  costs the writing pass, not the research.**
- 🔴🔴 **The dominant finding: `label = null` handling produces two opposite failures, and this batch
  caught the second.** Batch 12 measured the matcher **over-proposing** on `label = null` rows (152
  rows given a cuvée anyway, 147 marked `exact`, always the grand vin). **Promontory is the
  inverse** — canonical's record has `producer == name == "Promontory"` (the `CDX-18` collision), so
  producer agreement alone collapses the candidate set to **exactly one correct record**, and the
  matcher still returned `cuvee: null` / `unresolved` / `confidence 0.0` on all three rows.
  **Dom Pérignon is a third face**: `_parts` correctly yields `label: null` / `style: "brut"`, yet
  `normalized_cuvee` becomes `"Brut"` and the matcher searches canonical cuvées for a **style
  token**. 🔴 **One defect, three faces — and none of them is fixable by repairing canonical.**
- 🔴 **The inverse-of-`CDX-1` shape is confirmed a second time and is worse than at Krug.**
  Dom Pérignon's intake evidence claims *"canonical キュヴェ **2 件**"*; canonical holds **15**,
  including `dom-perignon-2015`, `dom-perignon-2013` and `dom-perignon-p2-2003` — **the
  exactly-right target for all three rows**, each sitting at `confidence 0.0`. ⚠️ **This is not a
  gap, and treating it as one would create duplicates.** ✅ **Counter-case in the same batch:**
  Dominus' *"1 件"* claim was verified **true**. The evidence string is not uniformly wrong; it must
  be checked per producer.
- ✅🔴 **`3f-10` now has four independent confirmations, each by a different route, and one of them
  inverts the rule's own example.** Turley: `'Estate,'` sits in the same quoted vineyard-name slot as
  `"HAYNE VINEYARD"` and the label prints `TURLEY ESTATE` — **not** a category word. Chappellet:
  `Signature` **is** the official product name (made permanent in **1984**), but **the word is not
  printed on the front label** — what is printed is Donn Chappellet's **gold autograph**, so the menu
  is right and *"it says Signature on the label"* is false. Dominus: `Proprietary Blend` **is** a
  `CDX-15` instance, but for the **opposite reason** from Ridge — at **95 / 95 / 87%** Cabernet a
  varietal designation **would** have been lawful under 🏛 **27 CFR §4.23(b)** and the estate simply
  **declines to name the grape**, whereas Ridge Geyserville (71/19/8/2) legally **could not**.
  🔴 **Pattern existence remains no evidence. Test every row on its own label.**
- 🔴 **Three row-groups were deliberately left unresolved, and that is the correct output.**
  **Dominus** — the estate publishes that Napanook produces three wines, and the official bottle
  shots show **Dominus and Napanook both printing `napa valley red wine` *and* `estate bottled`**,
  same vineyard, same appellation, same harvest dates. **Figeac** — `Petit-Figeac` (2018) and
  `La Grange Neuve de Figeac` (2009) sit in the same AOC. **Promontory** — `CDX-15` left undecided
  because the front label has not been read. ⚠️ **In every case circumstantial evidence pointed at
  the grand vin and was refused as circumstantial.** This is the Batch 12 defect being avoided by
  hand, which is exactly why the fix belongs in the matcher.
- ✅ **Batch 12's second-wine measurement replicated exactly.** `Petit-Figeac`, `Petit Figeac` and
  `Grange Neuve` return **0 hits across all 704 rows at both layers**, as all 13 Bordeaux second-wine
  names did. And `_parts.label` is `null` on **60 of 60** rows in `FRANCE | RED > BORDEAUX` —
  **section-wide structure, not row defects.** The parser also writes `_parts.rank: "Grand Cru"` by
  slicing those words out of the **appellation name** `Saint-Émilion Grand Cru`.
- 🔴 **Statutory questions were settled by enumerating the statute rather than asserting it.**
  `Pritchard Hill` is **not an AVA** — the string `Pritchard` appears **0 times** across all **288
  sections of 27 CFR Part 9**, enumerated mechanically from the eCFR title-27 structure API; it is
  simultaneously a place name and the cuvée-position designation, and the appellation of origin
  printed is `NAPA VALLEY`. Figeac's 2022 promotion to `Premier Grand Cru Classé "A"` **cannot be
  backdated to any OBP bottle**: *arrêté du 15 décembre 2022* art. 2 applies *«à compter de la
  récolte 2022»*, and **four different official wordings** of the rank were recorded (Légifrance /
  INAO / ODG / the estate) — `CDX-25` holding.
  ⚠️ **The orchestrator's brief supplied two wrong CFR citations and the agent caught both against
  eCFR** — St. Helena is **§9.149** and Howell Mountain **§9.94**, not §9.150 / §9.36.
  **Verify citations; do not inherit them from a brief.**
- 🔴 **A canonical vocabulary gap larger than a missing producer.** `Zinfandel` appears in **zero
  `grapes` arrays across all 928 records.** Promoting Turley means adding a **grape category**, not
  a producer — the same shape as `CDX-17`'s missing Oregon. Turley, Chappellet and Figeac are all
  **gaps, not conflicts** (`CDX-23`); Figeac's 6 substring hits are all `producer='Bordeaux'`
  vintage-guide records, i.e. the ~130 **non-bottle** class Batch 12 measured.
- 🔴 **Producer-published data is not automatically reliable, and two producers failed differently.**
  **Chappellet's own product pages carry wrong-vintage prose** — the 2022 Signature page's growing
  season describes **2020**, the 2022 Pritchard Hill page describes **2019** and quotes a 2019
  review. **Any pipeline scraping product pages instead of the wine-notes PDFs ingests wrong-vintage
  facts as truth.** **Dominus' own tech sheets duplicate figures across different wines**
  (`DOM_2020` and `NK_2020` both 1,600 cases; `NK_2021` and `Othello-2021` both 3,000) — tech-sheet
  ingestion needs a cross-wine duplicate check.
- ⚠️ **Load-bearing negatives, stated in neither direction.** Dom Pérignon: Agence Bio
  `datePremierEngagement 2020-10-15`, registered as **`Grossistes`, not `Production végétale`** — so
  for 2015 / 2013 / 2003 **nothing is claimable either way**. Dominus: CCOF certified **2021-05-10**,
  so the **2020 harvest (Sept 16–27) predates it**, transition start year unpublished. Chappellet
  claims present-tense organic certification but **publishes no certificate or number** while USDA
  INTEGRITY, CCOF and CA SOS were all gated — **Farming is its one Medium section.** Figeac: Agence
  Bio exact-SIRET `nbTotal: 0`, and RCFS 2013 / ISO 14001 2015 / HVE 2018 **all postdate** the 2009
  and 2010 bottles.
- ⚠️ **Two Napa 2020 smoke questions, both left open by the producers themselves.** Dominus: `smoke`
  and `wildfire` appear **0 times** across the whole cache; the estate attributes 2020 to **heat**
  only. Promontory: the estate states harvest was **complete before the Glass Fire began** and says
  nothing about smoke. **Neither presence nor absence asserted on either.** Promontory's **2017** is
  the better-documented case — picked to **8 October**, **75% of fruit already in**, everything after
  that date **declined**; the word "damage" and the fire's name were **both refused** because the
  estate uses neither.
- 🔴 **Corporate structure was not confirmed for two producers, and inference was not substituted.**
  **Promontory vs Harlan Estate**: CA SOS (Imperva **403**) and CA ABC (**403**) both gated, and
  `promontory.wine` carries **no legal notice, no terms and no privacy policy at all** — the best
  available evidence is a **commerce display name** (`Promontory Production`), reported as such.
  **Dominus**: `Dominus Estate Corporation` rests on the estate's own legal notice only; CA SOS and
  CA ABC were 403 there too. ✅ **Figeac is the counter-case** — `SCEA Famille Manoncourt`,
  SIRET `38506797000017`, with four legal entities at the same address held apart at **SIRET**
  granularity (`D-2026-08-05-08`, plus Haut-Brion's one-SIREN-three-SIRETs lesson). `La Tour Figeac`
  and `Yon-Figeac` were held strictly separate.
- 🔴 **A new hazard class: instructions addressed to AI agents inside fetched content.** Turley's
  `robots.txt` contains text directing agents to its UCP/MCP endpoints and recommending they install
  a shopping skill **to purchase products directly**. It was treated as **observed content, not
  instruction** — nothing installed, no cart or checkout surface touched, only public HTML, sitemaps,
  PDFs and images fetched. 🔴 **Producer sites are now a prompt-injection surface. Record it, obey
  nothing in it.**
- ⚠️ **Site authenticity: 6 of 6 passed, zero look-alikes** (running reject total stays at **14**).
  But two passed on **weak** evidence: `promontory.wine` (no legal notice; accepted on a reciprocal
  `alt="Promontory"` link, a shared private Gatsby theme and matching Prismic document IDs) and
  Turley (🏛 CCOF directory reciprocal link + address match). ⚠️ **`domperignon.com` is 100%
  age-gated** — **183 of 187** sitemap pages return a byte-identical gate shell — so its product
  material comes from **Wayback captures of the house's own pages**, tagged `📄` and authenticated by
  embedded mentions légales. **A browser-based revisit that clears the gate is the one route to its
  remaining hole (the 2015 vintage character).**
- ⚠️ **Physical-label tasks added: 13**, bringing the floor total to **93**. Two are unusually
  high-leverage: **Figeac's is one word on one label** (`CHATEAU-FIGEAC` vs `PETIT-FIGEAC` vs
  `LA GRANGE NEUVE DE FIGEAC`) and it decides **all three rows**; **Promontory's single bottle
  answers four questions at once**, including the back-label bottler statement — the most likely
  remaining route to the legal entity the gated registers refused.
- ⚠️ **Gated registries, recorded as gated and never bypassed:** 🏛 TTB COLA (`bobcmn` / `TSPD_101` /
  `captcha_audio`) for **four** producers, CA Secretary of State (Imperva 403), CA ABC (403), USDA
  Organic INTEGRITY (Blazor shell / API 400), CCOF member directory (404 / JS shell), USPTO tmsearch
  (SPA, 405), Légifrance (403 — worked around by recording verbatim texts in a cache note).
  **A gate is not evidence of absence.**

**Batch 15 notes (6 of 6 written; 2 of 6 cleared the bar).**

- 🔴 **The headline is that the bar was missed by a majority, and that this is the correct result.**
  Cleared: **Eric Rodez ~72% / Medium-High**, **Lignier-Michelot ~72% / Medium-High**. Sub-bar:
  **Pierre Gonon ~55% / Medium**, **Robert Moncuit ~55% / Medium**, **Ultramarine ~45% / Low**,
  **Maison Chanterêves ~40% / Low**. First batch since 11 to miss the bar; the first ever to miss
  by a majority. **In every sub-bar case the absence was proved, not assumed** — RDAP over every
  plausible domain, Internet Archive CDX across full site history, sitemap enumeration, and
  explicit `✅` / `📄` source counts. **No dossier was padded with importer, merchant or critic
  prose**, and the sections that had no evidence were left near-empty on purpose.
- 🔴 **Three distinct shapes of "no producer material" — worth separating, because the remedies
  differ.** ① **Absence** — Pierre Gonon has no website at all (Verisign + AFNIC RDAP, Agence Bio
  `siteWebs: []`); Chanterêves has a **1,929-byte one-page splash** whose entire Archive history is
  **8 URLs**, oldest 2014-12-17. ② **Silence** — Ultramarine's site is real and authenticated
  (`Ultramarine Wines, LLC`, Petaluma; three `ultramarine*.com` registered **within 20 seconds** of
  each other on 2013-12-12) yet has **zero product pages** and a **0-byte `sitemap.xml`**; one page
  carries substantive prose, and it is **two sentences**. ③ **Lapsed and reoccupied** — Robert
  Moncuit's `champagnerobertmoncuit.com` was genuinely theirs (Archive from 2003), **lapsed, and was
  re-registered 2021-01-22**; it is now a French recipe / kitchen-gadget content farm where
  `Moncuit` / `Mesnil` / `Chardonnay` appear **0 times**, and an importer still cites it as official.
  **A producer domain can be authentic in Archive and hostile now.**
- 🔴🔴 **THE STRUCTURAL FINDING: `match_state` is orthogonal to correctness, and the resolved rows
  are the dangerous ones.** Half this batch's rows arrived already resolved — Chanterêves **3×
  `exact` / `confidence 1.0`**, Moncuit **3× `alias` / `0.9`** — and **canonical was wrong on two of
  them.** The `evidence` array checks only token-set equality and vintage existence; **nothing
  validates whether the stored value is lawful.** `confidence 1.0` means *canonical was matched*,
  **not** *canonical is correct*. Unresolved rows at least carry a flag; these carry none.
- 🔴🔴 **A customer-facing error found at `confidence 1.0`.** Canonical's `chantereves-godeaux-2022`
  stores `subregion = "Savigny-lès-Beaune Premier Cru"` while its **own** `classification` says
  village level — internally contradictory. 🏛 INAO settles it: the Savigny premier-cru table lists
  **`Petits Godeaux`**, and the 🏛 DGFiP cadastre for commune **21590** holds **`LES GODEAUX` and
  `PETIT GODEAUX` as two distinct lieux-dits**. `Les Godeaux` is village level. **The menu is right,
  `_parts.rank = null` is right, and canonical is wrong** — a **$280 village wine presents to a
  guest as Premier Cru.**
- 🔴🔴 **PROVENANCE: canonical carries importer marketing copy at the same weight as producer
  statement.** Moncuit's canonical body text (350L oak, full malo, unfiltered, 80/20 Mesnil/Oger,
  "five parcels 2 ha 1951–1987", tag `Organic-leaning`) maps **verbatim** onto the US importer
  **Grand Cru Selections** — and **contradicts the estate's own archived material**, which says
  **`cuves inox thermo-régulées`** with published dosages of **12 / 4 / 8 g/L** and never mentions
  barrels. **Canonical has no provenance or source-layer field**, so the two sit at equal weight and
  the importer's version won. `tags` on the Chanterêves records likewise carries the importer name
  `Grand Cru Selections` as though it were a wine attribute.
- 🔴 **The measured conflict rate is a FLOOR, not an estimate — `CDX-5` has an un-detectable form.**
  Canonical stores for Gonon `aging: "18 months barrel"`, `grapes: ["Syrah 100%"]` and a "quartzite"
  terroir **with no verifiable source**. Every prior `CDX-5` was found because a producer statement
  contradicted it; **here there is no counterpart, so it cannot be falsified.** Two details look
  wrong anyway: the CdC permits **10% co-planted marsanne/roussanne**, and Gonon's own 2023
  certificate shows **Marsanne in conversion**. ⚠️ **Every conflict found to date was detectable by
  construction. That is a sampling bias.**
- ✅🔴 **THE REUSABLE METHOD — a current certificate CAN license named past vintages.** Every farming
  section to date has hit the same wall (a present-tense certification says nothing about a 2010 or
  2015 harvest). **Gonon breaks it:** the EU (UE) 2018/848 certificate
  `FR-BIO-01.250-0023998.2026.001` (Ecocert, self-published to **EU TRACES-NT**, fetched from both
  sources) **lists certified products by vintage** — `Saint-Joseph rouge 2015 … 2024`, all
  `Biologique`. All three OBP vintages fall explicitly inside scope. **First time in the Research
  Layer.** ⚠️ **It is not universal:** at Moncuit the certificate URL **404s** and Agence Bio shows
  `etatCertification: ARRETEE` / `dateArret: 2025-03-02`, so the route is **closed** there.
- ✅ **Agence Bio now has a three-part mandatory method, and three separate false-negative paths were
  measured.** ① the opendata API **silently truncates** (`nb=2000` returns **20** records) and
  **403s without a browser UA** → page with `debut`; ② querying a **stale SIRET** returns
  `nbTotal: 0` (Gonon); ③ 🔴 **run a POSITIVE CONTROL** — Chanterêves enumerated all **1,859 / 1,859**
  Côte-d'Or operators *and* confirmed a known-certified SIRET returns `nbTotal: 1`, proving the zero
  was a true negative rather than a broken query. **This control is now standard.** ⚠️ Also measured:
  `dateEngagement` is `null` across all records via this endpoint — **use `datePremierEngagement`.**
- ✅ **Dated farming, stated in neither direction where undatable.** Rodez: `datePremierEngagement`
  **2009-04-08**, Ecocert `FR-BIO-01`, activities **Production + Préparation** — the **opposite** of
  the Dom Pérignon `Grossistes` precedent — so **2010 and 2011 are conversion-period harvests, 2012
  is the first certified year**, and all three **predate Demeter (2015)**. Moncuit: engaged
  **2011-06-13** but **withdrawn 2025-03-02**, which makes the importer's "not formally certified"
  **wrong as history**. Lignier-Michelot: **not organic**, and **two *other* Lignier domaines in
  21220 *are* registered** — a name-confusion trap that would have produced a false positive.
- ✅🔴 **`3f-10` reaches a fifth independent confirmation, again by a new route — and this time it
  is a positive.** Lignier's **`Vieilles Vignes` is a real cuvée name printed on the 2023 front
  label**, so `CDX-15` does **not** hold there. Rodez's **`Empreinte Noire`** likewise reads off the
  house's own bottle shot as the front-label top line. 🔴 **Pattern existence remains no evidence
  for any individual row.**
- 🔴 **The menu was right and the database wrong, twice — a reversal of the batch-12/14 pattern.**
  Beyond Les Godeaux: 🏛 the **Saint-Joseph CdC** (arrêté 4 July 2024, JORF 7 July) states
  **`Dénominations géographiques: Pas de disposition particulière`** — **no cru or lieu-dit tier
  exists in the appellation**, so `label: null` on all three Gonon rows is correct **by
  construction**, not a defect. **Menu-side scepticism must be symmetric.**
- ✅ **Statutory questions settled by enumeration, not assertion.** 🏛 `Sonoma Coast` = **27 CFR
  § 9.116** (eCFR title-27 structure API: 3,951 sections, **288 in Part 9**); § 4.39(m) vineyard
  designation = **95%**; § 4.25(e)(3)(ii) AVA = **85%**; 🔴 **`Blanc de Blancs` / `Blanc de Noirs`
  are NOT TTB-regulated** — **0 hits** for either, and for `blanc de`, across all of Part 4 and the
  whole of title 27, so **nothing on a US label obliges the grape** (the variety was deliberately
  **not** inferred from the style term on two of three Ultramarine rows). ⚠️ **West Sonoma Coast
  (§ 9.283, May 2022) postdates the 2018 vintage** — the two AVAs must not be conflated. `Estate
  bottled` is **legally impossible** here (§ 4.26). 🏛 **Champagne `grand cru` is a COMMUNE-level
  mention** grounded in *usages locaux* (AOC Champagne CdC, arrêté 25 janvier 2024, Chap. Ier §II-b;
  17 Marne communes, **Le Mesnil-sur-Oger and Oger both listed**) — **structurally unlike Burgundy**,
  and canonical's `Grand Cru` is therefore **legally correct** for Moncuit even though its `dosage`
  in the same record is wrong (`Brut Nature — 0 g/L` on records whose own `name` says **Extra
  Brut**; EU 2019/33 Annex III makes these distinct categories).
- 🔴 **A third documented cause for `unresolved` / `confidence 0.0`.** Gonon row 1 (2022) is a
  **benign canonical vintage gap** — `producer_state` and `cuvee_state` both `exact`, only the
  vintage missing (canonical holds 2015 and 2018) — and Rodez and Ultramarine are **normal**
  no-match instances where the evidence string names the real reason. **Together with Batch 12
  (over-proposal) and Batch 14 Promontory (candidate collapse), the state value alone now provably
  cannot distinguish four different situations. The `evidence` string must be read.**
- 🔴 **Authenticity traps, all four new, all recorded as `NOT_THE_PRODUCER_*` where applicable.**
  ① **A producer subdomain is not producer-authored** — `e-shop.<lignier-domain>` is operated by a
  **retailer** (`SARL LIT DE VINS`, RCS Dijon 421 428 566), images off `grandsbourgognes.com`, CGV
  disclaiming the photos → **read the legal operator in the mentions légales / CGV, not the domain**.
  ② **Domain homograph** — `domaine-gonon.fr` is a **different producer** (Vergisson 71960,
  Mâconnais, Pouilly-Fuissé). ③ **Two legally distinct houses of the same name** — ours is
  `CHAMPAGNE ROBERT MONCUIT` **SCEV**, SIREN 437740350, Le Mesnil-sur-Oger, gérant **Pierre
  AMILLET**; the other is `EARL DU PETIT ORME` (SIREN 400594313, Bergères-lès-Vertus) running
  `champagne-robert-moncuit.com` — **discriminator: Bergères-lès-Vertus is *premier* cru only in the
  CdC**. ④ **Unremoved CMS demo content** — **33 of 34** WooCommerce "products" in Rodez's sitemap
  are theme demos (`Nissan GTR`, `Harley Davidson`), with `Lorem ipsum` and fake testimonials;
  **a naive crawler ingests "Nissan GTR" as a Champagne Rodez product.**
- 🔴 **FIRST OCCURRENCE — a producer `robots.txt` that disallows AI agents by name, and an open
  question for Akio.** Ultramarine's `robots.txt` (Cloudflare Managed) **disallows ClaudeBot and
  GPTBot** and declares `Content-Signal: search=yes, ai-train=no, use=reference`. The agent logged
  it as **data**, stayed within reference scope, and did **no bulk transcription**. 🔒 **The
  `Disallow` directive was nonetheless not honoured.** ~92 producers remain and some fraction will
  carry the same directive. **Awaiting an Akio ruling before Phase 16 briefs are written:** honour
  `Disallow` and mark the producer unreachable, or treat `Content-Signal: use=reference` as
  governing. **Not decided unilaterally.**
- ⚠️ **Producer silence recorded as silence, not filled.** The widely repeated claim that Éric Rodez
  trained at **Krug** has **zero house-authored basis** — `Krug`, `oenolog`, `chef de cave`,
  `diplôme` all return **0 hits** on the producer domain. Recorded as producer silence: neither
  asserted nor denied, leaving a real hole in §History. Likewise **Michael Cruse is not named
  anywhere** on the Ultramarine site; the only link is a **shared address** with `Cruse Wine
  Company, LLC`, kept strictly separate and recorded as an open question.
- ⚠️ **Unresolved, routed to physical labels (3 producers).** Chanterêves' **négociant-vs-domaine
  split per row** — two entities share one address (`CHANTEREVES` **SARL**, SIREN 523460509, NAF
  46.34Z wholesale; `DOMAINE CHANTEREVES` **SCEA**, SIREN 400732111, NAF 01.21Z viticulture, gérants
  Guillaume Bott + **Tomoko Kuriyama-Bott**) and the house publishes **no per-cuvée attribution**,
  so the back-label **`Mis en bouteille par`** subject is the shortest route. Lignier's **2020 Les
  Faconnières** existence (the domaine publishes no vintages; shop stocks only 2021/2022). Moncuit's
  **`Chétillon(s)` plural-vs-singular** printing — the 🏛 DGFiP cadastre for INSEE **51367** holds
  **`CHÉTILLON`** and **`CHETILLON DE HAUT`** in the **singular**, and the lieu-dit is **shared**
  with Péters, Pierre Moncuit and Élise Bougy. ⚠️ **Neither OBP Moncuit cuvée appears in the
  estate's own site across its entire archived life (2003–2020)**, whose lineup was `Cuvée Réserve
  Brut` / `Cuvée Réserve Extra Brut` / `Grande Cuvée` / `Millésime`.
- ⚠️ **Spelling divergences flagged, explicitly NOT called errors.** `Morgeot` is the registered
  singular against the menu's `Les Morgeots` (no label image; French usage permits the colloquial
  plural). Lignier's official climat is **`Les Faconnières`** (grave accent, no cedilla) — INAO,
  label and menu agree; only the domaine's own site carries an accent-less variant.
- ⚠️ **Gated and never bypassed:** 🏛 TTB COLA (CAPTCHA / F5-Shape), California SOS bizfile (Imperva
  403), California ABC (Cloudflare 403), TTB FOIA bonded-premises lists (404), INPI `data.inpi.fr`
  (auth required), INAO `inao.gouv.fr/produit/*` and EU eAmbrosia (404 / Angular SPA), Instagram and
  X post bodies (login wall / JS). **A gate is not evidence of absence.**
- 🔍 **Route not taken, offered as an option.** Tomoko Kuriyama's X account (~7.9K posts) is the
  single highest-value route to lift the Chanterêves dossier out of Low, and it is **JS-gated rather
  than absent**. Not pursued — **whether a founder's social feed counts as producer-authored
  material is an Akio decision**, not an agent's.

**Batch 17 notes (complete — 6 of 6 written; 5 of 6 cleared the bar). Research Layer Closing Mode.**

- **Five cleared** — Cheval Blanc ~88% / High, Joseph Phelps ~86% / High, Roumier ~85% / High, Comte
  Liger-Bélair ~82% / High, FUTO ~78% / Medium-High. **One sub-bar** — Louis Liger Leblanc ~48% /
  Medium-Low. **+12 bottles.** Run at **2 concurrent agents** throughout. ✅ **No agent lost work to
  an API error** — the "cache as you go" instruction held.
- 🔴 **Selection tie-break stated explicitly** (`D-2026-08-07-02`), as `NEXT_ACTIONS.md` required once
  the 3-bottle tier was exhausted. **The surname rule fired on `Liger`, not `Cotat`** — the menu
  string `Louis Liger Leblanc` sits beside `Domaine du Comte Liger-Bélair` and proved to be the
  `CDX-34` shape attached to the highest-value producer left. **The pairing was vindicated: neither
  dossier could have proved `CDX-39` alone.** ⚠️ **Pascal Cotat + François Cotat are deferred to
  Phase 18 as a pair, never split.**

**The producer-identity findings (`CDX-38` … `CDX-40`, `CDX-43`).**
- 🔴🔴 **A fabricated attribution, already committed inside canonical.** `liger-leblanc-belissand-2022`
  and `liger-leblanc-millandes-2013` had their **`producer` field alone rewritten** to `Louis
  Liger-Belair` while the **`id` slug preserves the menu string** — so the matcher cannot reach the
  records built from its own input (`CDX-38`, the *source-string-orphaned record*: **neither gap nor
  conflict**). Disproved three ways: the same menu prints `Comte Liger-Belair` **correctly** two rows
  away; neither climat is among the Comte's **14**; and the name **is not a wine business in the
  French register**. 🔴 **Probable root cause is the schema — `producer` has no way to express "not
  established", which likely *forced* a value.**
- 🔴 **A surname is not a producer key, and neither is a domain** (`CDX-43`). **`domaine-roumier.fr`
  belongs to Domaine *Laurent* Roumier**, not the subject — the most natural search string returns
  the wrong producer. **11 `Roumier` entities, 6 wine producers in one village, 3 on one street;
  8 `Liger-Belair` legal persons.** And Comte Liger-Bélair's site is **published by a different legal
  person** (négoce `SAS`, SIREN 830699930) than the one that makes the wine (viticulture `SCEA`,
  SIREN 429010846).

**The canonical-data findings (`CDX-41`, `CDX-42`).**
- 🔴 **`CDX-6` is an undercount by ~2.5×**: **328 of 928 canonical records (35.3%) carry
  `vintage: "—"`**, plus 88 `NV`; only **512** have a real vintage. ⚠️ **And the evidence string hides
  it** — `保有: ゼロ件` is literally accurate but reads as "one vintage missing" when it means "this
  cuvée has no vintage dimension at all." **Indistinguishable from the benign Gonon vintage-gap shape
  without reading the record.**
- 🔴 **Stored values contradict the producer's own fiches, in a customer-facing field with no
  confidence check.** Roumier's `obp_note`: Bonnes-Mares new oak canonical **40–60%** vs fiche
  **30%**; Musigny canonical **30–50%** vs fiche **`Pas de fûts neufs`** (zero) — **exactly
  inverted**, while the areas in the same records match **to two decimals**, so the record *looks*
  verified. **`roumier-echezeaux` is a wine the estate has never published** in 26 years of site
  history. `phelps-insignia` carries an `obp_note` of **`$250–350/btl` against an OBP price of
  $1,095**.

**Method findings worth reusing.**
- ✅ **`_parts.label = null` was CORRECT on three rows and must not be "fixed"** — Roumier both rows
  (the two Bonnes-Mares soils are vinified apart but **assembled for bottling**; Corton-Charlemagne
  is *"le seul vin blanc du Domaine"*) and Phelps row 1 (the wine **has no cuvée name**). **No
  physical-label task for any of the three** — the opposite of Batch 12's Bordeaux verdict.
  ⚠️ Cheval Blanc is the contrary case **in the same batch**: both rows genuinely unseparable, proved
  — `Le Petit Cheval`'s label **also** prints `St Émilion Grand Cru`, its bottling line reads `Mis en
  bouteille au Château Cheval Blanc`, `petit cheval` returns **0 hits in 704 rows** across 3
  spellings, and for 2018 **both wines are labelled 14,5°**. 🔴 **The test must be run per producer,
  never applied section-wide.**
- 🔴 **`CDX-15` resolves a fifth way, and this time the test is inapplicable.** FUTO's front label
  carries **`FUTO` and a two-digit vintage, nothing else**; **the two wines are distinguished only by
  metal colour** (copper vs silver). ✅ Insignia falls on the **Dominus side** — 2022 is **92% CS**, so
  a varietal designation was lawful under §4.23(b) — **and the estate publishes its reason**, which
  Dominus did not.
- ⚠️ **`CDX-30` is NOT a base rate** (`CDX-47`). Two new forms (Cheval Blanc's **missing basis year**;
  FUTO **deleting its own primary data**, loss along the time axis of one URL) but **Joseph Phelps is
  a clean negative** — extraction and 150 dpi visible-face rendering agree exactly. ⚠️ **The statutory
  layer is not exempt either: INAO's plain Saint-Émilion cahier des charges cites the wrong SIQO**,
  verified with two extractors and a 110 dpi render.
- ✅ **Positive controls now fire in both directions.** Cheval Blanc **is** in Agence Bio — but from
  **2024-03-12**, and `Raisin de cuve` / `Vins de raisin` are **absent**: the engagement covers the
  **polyculture, not the vines**. FUTO and Phelps are the **inverse of Darioush** — both are in the
  FFF register while **neither producer claims it**. **A register can contradict a producer's claim
  *and* a producer's silence.**
- 🔴 **A whole evidence class is closed: TTB COLA is CAPTCHA-gated**, confirmed by **three
  independent agents** (`CDX-46`); CA SOS 403, CA ABC unreachable. Measured cost: FUTO's **legal
  entity, permit number and premises address are all unknown**, so the `5500`-as-street-number
  hypothesis is **unverified**. **No agent bypassed it**; all recorded *not retrieved*, never *not
  registered*.
- 🔴 **A 403 by User-Agent is NOT producer refusal** — Comte Liger-Bélair's host returns 403 by UA
  **while `robots.txt` grants full access.** Must be distinguished from `CDX-31`.
- 🔴🔴 **One new question needs Akio and cannot be answered by research** — `CDX-45`: Joseph Phelps's
  **Terms of Service forbid data mining while its `robots.txt` allows everything.**
  `D-2026-08-06-12` covers `Disallow` only. Quoted as data, never acted on.

**Batch 16 notes (complete — 6 of 6 written; 4 of 6 cleared the bar).**
- **Four cleared and all four are High** — Kazumi ~86%, René Geoffroy ~86%, Darioush ~85%, Eyrie
  Vineyards ~80%. **Two are sub-bar** — Gaston Chiquet ~55%, Paul Pillot ~52%. **+18 bottles; the
  estimate was exact.** Run at **2 concurrent agents** throughout. ✅ **`NEXT_ACTIONS.md` predicted
  "a similar or worse clear rate than Batch 15" and that prediction was wrong** — the rate went from
  2/6 to 4/6. The reason is not method: it is that **three of the four that cleared are New World
  estates publishing per-vintage technical sheets**, the same profile that carried Batches 9, 10 and
  14. **Grower Champagne and small Burgundy remain the weak profile**, exactly as warned — both
  sub-bar dossiers came from that half.
- 🔴🔴 **The dominant finding: the producer's own domain is not a single source of truth, and the
  failure is machine-readable in three different ways.** This is one layer *behind* Batch 15's
  finding (canonical wrong on rows the pipeline calls correct):
  - 🔴 **Darioush is the sharpest and the most dangerous.** The producer's own fact-sheet PDFs carry
    **hidden or duplicate layers containing a different wine's data**. Naive text extraction of the
    **Merlot** sheet yields `100% Merlot`; the **visible face reads 84% Merlot + 16% Malbec**. The
    Cabernet sheet extracts to `76% CS, 20% Merlot, 2% Malbec, 2% Petit Verdot / Limited Library
    Release`. **An ingestion pipeline reading these PDFs would store a legally different wine.**
  - 🔴 **René Geoffroy carries seven internal contradictions on its own domain.** The Terre 2015
    label line says `96 mois sur lattes` while the same PDF's body says `Minimum 120 mois`; the live
    FR page says `Millésime 2017` and the live EN page says `Vintage 2016` with **all other fields
    identical**; the Terre 2012 page carries **three different years and two bottle counts**; and
    Volupté's stated vine age *decreases* 35→30 over five years.
  - ⚠️ **Eyrie's link text is not its product name** — `download.shtml` labels a PDF
    "2017 Pinot gris **Original Vines**" while the document's own heading reads `Pinot gris The
    eyrie`. **A crawler trusting anchor text over document content ingests a retired cuvée name.**
  - ⚠️ **Kazumi serves the wrong vintage's bottle shot** — the 2023 and 2022 Cabernet pages share one
    image whose label reads **2022**. **Any label-reading pipeline must OCR the year off the image
    and reconcile it against the page.**
  🔴 **`CDX-27` recorded canonical copying importer marketing copy. This is a different problem: the
  source *is* the producer and the value still is not determinable.** Filed as `CDX-30`.
- 🔴🔴 **`robots.txt` cost a dossier, and the cost is measurable.** `gastonchiquet.com/robots.txt`
  is 78 bytes — `User-agent: *` / `Disallow: /` (HTTP 200, `Microsoft-IIS/10.0`, `Last-Modified:
  2022-10-26`). Under `D-2026-08-06-12` this is binding, so **not one page, image or PDF on the
  producer domain was fetched and the dossier carries zero `✅` sources.** 🔴 **The material
  demonstrably exists**: 35 PDFs were indexed on that domain by URL metadata alone, including the
  Spécial Club fiches techniques (`FR SC13.pdf`, `FR_7_SC14.pdf`, `GB FT SC11.pdf`) and
  `Certificat HVE Niveau 3 2015 Champagne Gaston Chiquet.pdf`. ✅ **Execution also declined to launder
  the block through the Internet Archive** — CDX **URL metadata only**, no archived bodies. ⚠️ **The
  file is plausibly a 2022 IIS migration leftover rather than an intentional AI refusal** (it
  declares a `Sitemap:` while disallowing everything), which is precisely why the *policy* question
  and the *intent* question must be kept apart. **Recommendation recorded: approach the estate for
  materials rather than relax the ruling.**
- ✅ **The absence route worked without a single producer page, and produced the batch's best
  register work.** Chiquet was still settled on the questions that matter to the floor:
  🏛 **`Vauzelle Terme` is in Aÿ, proved cadastrally** — DGFiP/Etalab commune `51030` holds
  `VAUZELLE`, `VAUZELLE TERME` and `VAUZELLE CROHAU`; IGN apicarto returns parcel `510300000B1780`,
  7,550 m², `nom_com: Aÿ-Champagne`; the name is **absent** from Dizy, Mareuil-sur-Aÿ and Bisseuil,
  each of which has its own file. 🏛 **And the menu's Grand Cru / Premier Cru split is legally
  correct**: the INAO cahier des charges lists **Ay** among the 17 grand cru communes (§I-II-b) and
  **Dizy, Hautvillers, Mareuil-sur-Ay** as premier cru only (§I-II-c). 🔴 **The decisive nuance is
  that the mention attaches to the *harvest commune*, not the producer's address** — so Dizy-based
  Chiquet may lawfully print `Grand Cru` on an Aÿ wine.
- 🔴 **Paul Pillot is the 7th distinct shape of "the producer publishes nothing", and the first that
  is unrecoverable in principle.** 🏛 `domainepaulpillot.com` has been **continuously renewed for 21
  years** (registered 2005-05-18, expires 2027-05-18, last updated 2026-04-17) and runs **live
  Microsoft 365 mail** (`MX → …mail.protection.outlook.com`, `SPF -all`, `MS=` tenant token) — while
  every HTTP path returns **404** from an OVH `Site not installed` page. **The estate pays for the
  domain, uses it for business mail, and has not republished a website since 2015.** 🔴 **Worse, the
  old site was Flash**: the 2015 HTML embeds a single 900×550 object and carries no body text, and
  the sub-files holding the actual content (`tonton/lesvinsen.swf` …) were **never captured by the
  Internet Archive at all** — a CDX sweep covering the whole domain (316 rows, down to `favicon.ico`)
  returns **0** for `tonton/`. **The content is unrecoverable by any route.**
- ✅ **Positive controls are now standard practice and they earned their keep.** Pillot's organic
  absence was proved **three independent ways** — Agence Bio by SIRET (0), by name (0), plus SIRENE's
  `est_bio: false` / `liste_id_bio: null` — and the query's validity was demonstrated by the *same*
  query returning **three other Chassagne Pillot estates** and **23 neighbouring domaines**. Chiquet,
  Darioush, Eyrie and Kazumi all did likewise (Demeter USA 185 members A–Z, LIVE 285, Salmon-Safe
  full list, Napa Green 164, Fish Friendly Farming 248+253 by watershed). 🔴 **Darioush is why this
  matters**: its blanket claim that *"All sites are deemed Bee Friendly and Fish Friendly Farming"*
  is **refuted by the FFF register** — only 3 of its 5 vineyards are listed — while the register
  **also lists two the producer's own page omits**. The contradiction runs in **both directions**.
- 🔴 **Two OBP rows are the same wine under two names, eight years apart, and the menu cannot show
  it.** Eyrie's **`Original Vines` is the pre-2017 name of `The Eyrie`** — rows 2 ($280, 2022) and 3
  ($400, 2014) are the identical 7-acre 1965–74 planting across a **completed rename**. `CDX-19`
  recorded a rename *in progress* (Billecart); this is a rename **already finished**, with both names
  live on the same list. The 2015/2016 sheets exist in neither the live site nor the archive, so the
  boundary is fixable only to 2014→2017.
- 🔴 **`Signature` is printed on none of Darioush's three labels.** Producer bottle shots read
  `DARIŌUSH` + `Napa Valley Cabernet Sauvignon` / `Chardonnay` / `Merlot`; 🏛 **37 TTB COLAs** under
  permit `BW-CA-6165` contain **zero** `SIGNATURE` fanciful names. It is a **range spanning 8
  varietals across two appellations** — `Signature Pinot Noir, Russian River Valley` and a Viognier
  from **Los Carneros (Sonoma)** put it outside Napa entirely. ✅ **And the menu is not the defective
  side**: `Napa Valley <varietal>` is the literal label line, and 🏛 27 CFR §4.23(a) **requires** an
  appellation when a varietal is the type designation. A **Montelena-type clean result**. ⚠️ One real
  finding underneath: the **Merlot is 84% Merlot + 16% Malbec** — lawful under §4.23(b) with 9 points
  of margin, but **not** the 100% varietal a reader would assume.
- 🔴 **Kazumi's Koshu is the batch's hardest single question, and it was left open in both
  directions.** 🏛 The full text of **27 CFR §4.91** was retrieved: `Koshu` appears **0 times** in the
  approved grape-variety list. 🏛 **Three APPROVED COLAs nonetheless carry `Grape Varietal(s) =
  Koshu`.** §4.93 provides a petition route but the record of one could not be reached. **No claim of
  illegality and no claim of listing was made.** 🏛 **UC Davis FPS corroborates the variety** —
  *V. vinifera*, Japan, traced to material sent to Davis in **1927** (USDA P.I. 80039), virus-cleaned
  2009 — and its **berry colour `Rose`** explains why one Koshu COLA is classed `TABLE RED WINE`.
- 🔴 **`Skellenger Lane` *is* the Oakville AVA boundary.** 🏛 27 CFR §9.134(c)(1) begins the boundary
  at Silverado Trail × Skellenger Lane and runs it ~1.7 miles along that road — the same regulation
  that carries the 500-foot contour Batch 9 hit at Harlan. **The vineyard sits on the AVA's northern
  edge, and which side it falls on was deliberately not decided.** ✅ The appellation is nonetheless
  safe on this row: `Skellenger Vineyard` and `OAKVILLE, NAPA VALLEY` are **both printed on the
  label**, so unlike Batch 9's `Ark` the menu, the label and the producer's text agree.
- 🔴 **Kazumi's permit holder changed twice, and the producer's site never says so.** 🏛 COLA history:
  `CROSBY ROAMANN, LLC` (2016) → `WINE FOUNDRY, VIGNETTE WINERY, LLC` (2017–2022) → **`Kazumi Wines
  LLC` (2024–2026)**, all at 45 Enterprise Ct, Napa. **Wines before 2024 were made under other
  companies' permits**; `Wine Foundry` and `estate` both occur **0 times** across the producer's 17
  pages. ✅ **Unlike Hundred Acre, no foreign brand contaminates the filings** — all 18 COLAs are
  `KAZUMI`, so the *producer attribution itself is sound* for all three rows. The open question is
  **producer vs winery-of-record**, and it is a schema question, not a research one.
- ⚠️ **`CDX-21` survived its counter-example, and is now better specified.** Chiquet **is** on the
  Club Trésors roster (25 members, all enumerated) where Moussé was **not** — so the Batch 10 finding
  does not generalise. **But the Club's own words settle the category**: `Spécial Club` is a
  **"label"**, `Exclusivement réservée à ses membres`, requiring **two blind tastings by a jury of
  five oenologists with unanimous approval**, and identified by a **dedicated bottle shape** bearing
  the Club's blason. **It is a collective designation, not a producer's cuvée name** — which is
  exactly what `CDX-21` asks. ⚠️ Canonical embeds `Special Club` in **12 record names**, and **4 of
  those producers are not on the current roster**.
- 🔴 **The 4-estate surname trap in Chassagne-Montrachet.** 🏛 **Four independent Pillot estates** —
  `Domaine Paul Pillot` (SIREN 491417333), `Jean-Marc & Antonin Pillot`, `Fernand & Laurent Pillot`,
  `Lamy-Pillot` — **different SIRETs, different addresses, all claiming 1er crus, with overlapping
  climats.** `Clos Saint-Jean` is held by several of them **and by Batch 8's Michel Niellon**.
  🔴 **Counting coverage or matching by surname substring would collapse four estates into one, or
  inflate one into four** — the Batch 10 `Leflaive` defect (16 substring hits, 7 correct) recurring
  in surname form. **This is why `coverage.py` keys on explicit hand-verified names.**
- ⚠️ **Normalisation shapes recurred, and one gained producer-side proof.** OBP `Charmois` ⇄ INAO
  `Le Charmois` is the **4th** leading-article instance (after de Montille, Ramonet, Armand Heitz).
  OBP `Clos Saint Jean` ⇄ INAO `Clos Saint-Jean` is the **2nd** on the identical string (Niellon was
  the 1st) — 🔴 **but this time the producer's own 2015 text writes it hyphenated**, so "the menu
  dropped the hyphen" can be asserted **from producer-derived evidence**, which Niellon could not do.
- ⚠️ **An off-by-one in the matcher's own evidence string, independently measured by three agents.**
  Every `evidence` line reads `canonical 384 生産者`; the 928-record export yields **383** distinct
  non-empty `producer` values with **0** empty. Cause not investigated (rule 10). Small, but it means
  **the matcher's producer universe and the export do not agree**, and no coverage claim should quote
  the 384.
- ⚠️ **Two site-authenticity notes.** ✅ **Chiquet's site was authenticated without being read** —
  Club Trésors reciprocally links `gastonchiquet.com` and lists an address and phone matching SIRENE
  exactly, and RDAP shows 25 years of continuous French registration. ⚠️ **A new hostile shape:
  `clubtresors.com` serves a *polite* `robots.txt`** (`Allow: /`, plus an `LLM-Policy: /llms.txt`)
  whose entire sitemap is one URL — a **GoDaddy parking page**. **Accessible, well-mannered and
  empty** is the worst shape for an automated collector; the real site is
  `clubtresorsdechampagne.com`. ✅ Kazumi's common-given-name risk was neutralised by a **federal**
  record (`Kazumi Wines LLC` at the site's own legal address); four look-alike domains were RDAP-
  probed and all were unregistered. **Zero look-alike sites were adopted in this batch.**
- ⚠️ **Registry availability remains unstable and nothing was bypassed.** TTB COLA was **fully open**
  for Darioush (37 records) and Kazumi (18) and **CAPTCHA-gated** for Eyrie; Oregon SoS
  **CAPTCHA-gated**; California SoS returned **Incapsula 403** for both Napa producers; USDA Organic
  INTEGRITY was a **Blazor Server SPA** — reproducing the Batch 9 failure exactly, so it is now a
  known-unreadable route rather than a per-agent problem. **No challenge was circumvented in any
  case**, and each is recorded as unavailable rather than substituted with a merchant source.
  ⚠️ Internet Archive returned **429** during Pillot's re-verification — **a rate-limit is not a
  negative result**, and the dossier says so.
- ⚠️ **A brief error was caught and corrected by execution.** This orchestration's Eyrie brief stated
  the Dundee Hills AVA as 27 CFR **§9.202**; it is **§9.180** (§9.202 is Eola-Amity Hills). The agent
  verified against eCFR rather than accepting the brief. **Recorded because the previous batches'
  pushback pattern — three agents contradicting a briefing premise — is the reason this layer is
  trusted.**

Governing workflow: fixed template, **70% completeness bar**, four evidence layers never mixed
(verified fact / source-derived / Akio's insight / unresolved), `## Akio's Insight` is
**Akio-only and never written or rewritten by anyone else**, official sources only
(Wikipedia prohibited), canonical duplicates are **escalated, never resolved**.

## Paused workstream — ARIADNE Phase 3B

- Phase 3B **U3 complete**, merged via PR #9. **U4 not started.**
- **PR #10 (Hybrid UI) is open and unmerged.**
- The aroma-selection redesign (Fruit Basket Explore/List) is **prototype only** — neither PR #10
  nor the DB was touched by it.
- **U4's decisive branch point is the Application Cutover Gate (AQ-3)** — irreversible after the
  first real observation is written.

## Blockers

Everything below is **waiting on Akio**, not on execution capacity. See
[`NEXT_ACTIONS.md`](NEXT_ACTIONS.md).

1. **Phase 15 selection** (producer research) — ⚠️ **not a blocker on execution.**
   `D-2026-08-06-06` §7 removed the per-batch approval gate, so research continues by default;
   this entry records only that **the selection is worth a glance**. **Twelve producers remain in
   the 3-bottle tier and the 2-bottle tier begins immediately after** — the coverage curve is flat
   by arithmetic, not by choice, and the **producer** criterion (84/182) is what moves.
   ⚠️ **Expect the sub-bar rate to rise for the first time since Batch 11**: five of the six
   strongest Phase 15 candidates are grower Champagne or Burgundy/Rhône domaines, i.e. the
   **Roulot / Niellon publishing profile**, and **no cache exists for any of the twelve**.
   See `NEXT_ACTIONS.md` §0 "Recommended Phase 15".
   🔴 **Batches 12 and 14 together materially raised the value of Shape C.** The `label = null`
   defect is now measured **in both directions** — over-proposing (Batch 12: 152 rows, 147 marked
   `exact`, always the grand vin) and **under-proposing** (Batch 14: Promontory, where the single
   correct record was the only candidate and still went `unresolved` at `0.0`). Together with the
   reference-table contamination (~130 of 928 records), these are **measurement-first, cheap and
   floor-facing** — see `NEXT_ACTIONS.md` §0 and §1
2. Review / merge of PR #5
3. **Conflict-register adjudication, now spanning Batches 8, 9 and 10** — accept or reject proposed
   `C-6` and `P-8`; adjudicate the **`CAT-1`…`CAT-9` category proposals in §D**, which are still
   only proposals (Batch 9 cited `CAT-3 brand_axis` for Hundred Acre precisely because no *accepted*
   class fits); and decide whether these unnumbered shapes get numbers — the geographic *climat +
   sub-parcel* gap (Niellon), a non-year sentinel `vintage = '—'` (Roulot), classification drift
   within one cuvée (Bachelet-Monnot), the producer/cuvée same-string collision (Clos de Tart), and
   **attribute-provenance** (Hundred Acre `Ark`: a canonical `subregion` with no primary source).
   🔴 **Batch 10 adds five more unnumbered shapes** — attribute *values* (not just prose)
   contradicting producer-official sources; no way to express a **superseded cuvée name during a
   rename** (Billecart); the **brand axis inside the cuvée string** (`Récolte du Domaine`); the
   matcher **over-splitting a product name that legitimately contains its appellation**
   (`Napa Valley Chardonnay` — the inverse of `C-4`); and a **cross-producer collective
   designation embedded in a name** (`Special Club`). It also **corrects `P-2`'s recorded impact
   from 3 bottles to 1** and supplies the official entity confirmation `P-2` asked for
4. 🔴 **Canonical's stored values contradict producer-official sources — 21 of 22 producers
   examined.** 🔴 **Batch 12 adds eight and reframes the item: alongside wrong values, canonical is
   carrying ~130 of 928 records (~14%) that are not bottles at all** — 61 encoding the 1855
   classification table (breaking down 5/14/14/10/18, the exact official structure), 37 whose
   provenance is a **third-party critic's reference book** and which are **schema-indistinguishable
   from sellable bottles**, and 35 holding a region or appellation in the `producer` field.
   **They are not inert**: `haut-brion-1855` is `vintage: "—"`, resolves to `vintage: {}`, and is the
   `_stub` supplying cuvée facts — so its wrong values **default onto the four vintages with no
   record of their own**. ⚠️ **Mouton supplies the first real counter-example and it should temper
   the wording**: its 51-entry artist archive matches officially **51/51**, and geography passes —
   **failures concentrate in numeric specs, not enumerations.** No longer confined to `obp_note` prose: Batch 10 found the same failure in **typed
   fields** (`grapes`, `dosage`, `aging`, `founded_year`), including **19 contradicted items across
   Billecart-Salmon's four records** and **one false `house_style` string duplicated verbatim across
   all 16 Roederer records**. 🔴 **Batch 11 separates three failure modes that had been collapsed
   into one — *contradicted*, *unsourced*, and *absent as key* — and finds all three inside a single
   producer** (Thierry Allemand, which also reproduces the Roederer duplication shape: one
   Chaillot-subject `description` byte-identical across five records including both Reynard ones).
   ⚠️ **Alvina Pernot is the one exception and it sharpens the item rather than softening it: all
   four of her records are bare shells** — 8 fields absent *as keys* — **while every row reads
   `match_state = exact` at `confidence 1.0`.** **The scope is still unmeasured, and measurement is
   cheap** — this is the highest-severity open item, because the text is what floor staff read
5. **Canonical `region` vocabulary has no Oregon** — all 79 USA records are `California`. Blocks
   Bergström promotion and every future Pacific-Northwest producer
6. Hero artwork confirmation (ARIADNE)
7. Schema-change permission (aroma intensity / complexity / 11-family taxonomy — all need migrations)
8. Fruit Basket: ship or not
9. `Les Hautes Mottes 2018` — physical bottle or importer sheet needed
10. **Physical-label checks now blocking seventy-eight rows** — 🔴 **Batch 12 adds thirty-nine, and
    they are structurally different from the previous thirty-nine.** The earlier tasks each settle a
    *spelling, an appellation or an identity detail*. **All 47 Bordeaux rows share one question —
    grand vin, second wine, or third? — and 39 of them cannot be answered from any online source**,
    because the distinguishing string was never printed on the menu and appears nowhere in the
    corpus (0 hits / 704 rows, both layers, for all 13 second-wine names). ⚠️ **These are the most
    expensive rows on the list** ($280–$6,890; Margaux alone is eight bottles between $2,440 and
    $6,890). ✅ **Three producer-published shortcuts cut the cost sharply**: Giscours is settled by
    a back label (**zero Cabernet Franc in the grand vin across all six vintages; CF in every
    `La Sirène`**); **Latour (Prooftag, vintages 2007+) and Palmer (QR, 2009+) both run
    producer-operated bottle authentication**, so 2009–2017 resolve through the producer's own tool
    and only 1996/2000 need visual inspection; and **Margaux 2015 is identifiable on sight** (screen
    print applied directly to the glass, no paper label). The remaining eight are ordinary reads:
    d'Yquem 375 mL capacity marking and the Ygrec appellation line, Haut-Brion's 1987 label
    (decides whether it is the last Graves-form or first Pessac-Léognan-form bottle), Cos
    d'Estournel's two WHITE-row appellation lines, Palmer's Historical XIXth Century Wine
    designation and white-wine name, and Mouton's classification wording.
    ⚠️ **Several settle multiple escalations per photo.** The original thirty-nine follow —
    **Batch 11 added twenty-one**: Vilmart
    ×2 (row 4 `Les Blanches Voies` — cuvée-name stacking, missing millésime, the never-published
    `Extra Brut`, RM/NM code; and whether `Coeur de Cuvée 2016` exists at all, since OBP holds it
    in stock at $440 while no official 2016 fiche could be found), Henri Giraud ×4 (rows 2 and 4
    identity; 🔴 **whether row 4's "2022" is a `MILLÉSIME` or an MV-style base year — this single
    check decides `V-1` vs an ordinary vintage**; whether the Esprit Nature back label says
    `Brut Nature`; whether Argonne carries `2016` and a bottle number), Alvina Pernot ×5 (which
    name row 2's label bears, `La Pièce sous le Bois` vs `Blagny`; official existence of the 2023
    `Les Vignes de Mon Père`; which of the four `Les Folatières` lieudits; the `(en partie)`
    portion of PSB; and 🔴 **the `mis en bouteille` wording — the only thing that can resolve the
    `46.90Z` domaine-vs-négoce question**), Sigaut ×4 (lieu-dit / `Vieilles Vignes` on row 1's
    label; producer form on rows 2–4; `mis en bouteille` + importer; ABV on all four, absent from
    every official source), Dauvissat ×1 consolidated (settles the `La Forest` alias target,
    whether row 1's village Chablis carries a cuvée name, and the canonical producer name),
    Thierry Allemand ×5 (🔴 **the sulfites declaration — the single most-asked question about these
    $1,600–$2,600 bottles, and unanswerable from any public source**; the name spelling across
    three conflicting renderings; the cuvée-name label form; ABV against the 13.5% cap; and whether
    any vintage-less Chaillot physically exists, which bears directly on `allemand-chaillot-nv`).
    The original eight (`Clos de la
    Maltroie` (Niellon, unsupported by any source), `Clos de` vs `Clos des Bouchères` (Roulot),
    `La` vs `Clos de la Coulée de Serrant`, Taittinger row 5 Rosé-vs-BdB 2012, Armand Heitz
    Chevalier `?` vintage, Hundred Acre `'Ark'` 2022 appellation, Abreu label brand/type
    designation, Bergström row 5's cuvée name) **plus ten from Batch 10**: Moussé ×3 (does the
    bottle bear `Spécial Club`; the mandatory RM/NM/RC matriculation code, absent from the site;
    three unconfirmed vintages), Roederer ×1 (the ROSÉ-section 2014 — both `Cristal 2014` and
    `Cristal Rosé 2014` exist officially), Billecart ×1 (row 3: `Brut Rosé` or `Le Rosé`, `Brut` or
    `Extra Brut`), Laurent-Perrier ×1 (`Itération Nº27/Nº26` or `Grande Cuvée No. 27/26` — the only
    evidence separating a menu typo from a market-specific label), Montelena ×1 (back label:
    `ESTATE BOTTLED` per 27 CFR §4.26 — the front label does not carry it), Olivier Leflaive ×3
    (which of two Bâtard-Montrachet 2023; Meursault 2023 bare vs 5 lieu-dits; whether
    `Récolte du Domaine` appears on the bottle at all). All are floor tasks, not research tasks.
    ⚠️ **Several settle multiple escalations per photo**

## Operating constraints in force

- **No push without CEO approval.** Commit freely; do not push.
- **Never `--amend` on a shared repo.** Verify HEAD is your own commit first.
- `git add -A`, `git clean -fdx`, `rebase`, force-push are **prohibited**. Explicit paths only.
- PRs reference `Tracks #N`; **`Closes` is prohibited**.
- **Done** = merged **and** validated **and** documentation updated **and** acceptance criteria met.
- Project field writes are not granted; report required transitions instead.
- **This machine has no `node`.** Run JS/tests with `jsc`.
- `gh` can silently switch active account → `gh auth status` → `gh auth switch --user akio-ai`
  → `gh auth setup-git`.
- `docs/specifications/` TEMPLATE / style-guide / README are **frozen**; changes require an ADR.
- **Verify only the scope that changed.** Producer-research verification is limited to dossier
  structure, required sections, and the untouched-ness of canonical and `REGISTER.md`. Repository-
  wide git inspection, integrity sweeps, canonical-wide scans and repeated mtime checks are **not**
  run unless the task explicitly modifies those areas. See `D-2026-08-05-13` and
  [`../ai-autonomous-execution-policy.md`](../ai-autonomous-execution-policy.md).

## Last Updated

2026-08-08 (updated after **Batch 25** — 🔴 **6 of 6 written, 6 of 6 cleared, the first clean sweep
of the Closing Mode**. Bottle coverage **94.5%**; 🔴 **binding producer criterion 146 / 182 = 80.2%**;
remaining **36 producers / 39 bottles**. 🔴 **Both numbers now exceed the Restaurant Beta trigger's
80%, so the eight-batch question of which number it meant no longer has to be answered for the
condition to be met — recorded only; Akio deferred the trigger by name.** Adds **`D-2026-08-08-17`**
(Akio: **Phase 25 authorised with Research as the *only* execution priority; `CDX-45`,
`CDX-135`/`CDX-136` and the Restaurant Beta trigger deferred by name**), **`-18`** (🔴 **the archive
probe is confirmed ordering-only on a second independent batch — a producer whose domain postdates
both menu vintages cleared at 71%, and a producer with 0 recoverable first-party URLs cleared at
72%**) and **`-19`** (scope and outcome). Filed **`CDX-147` … `CDX-160`**. 🔴🔴 **`CDX-147` and
`CDX-148` end the single-sourcing of `CDX-135`/`CDX-136`: the pair reproduces exactly on
H. Goutorbe, and the same mechanism appears on two further fields — `classification` and
`subregion` — on a producer in another country; `CDX-149` bounds the fix by measuring that
`source_section` exists on 0 of 928 canonical records.** 🔴🔴 **`CDX-152` is the method finding: a
brief written here specified an invalid legal test — commune-of-domicile for a `Grand Cru` mention,
where the law keys it to the harvest — and the agent refused it before executing; run as written it
would have inverted the truth by reasoning rather than extraction.** 🔴 **`CDX-151` is the first
entry where the *menu* is the defective side, and `CDX-150` puts a wrong appellation, colour, grape
and vintage in floor-facing prose under `exact` / `1.0`.** 🔴 **`CDX-45` now stands at 11 of 38, and
its ToS half is quantified for the first time: honouring one site's reproduction ban strictly drops
that dossier from 79% to ~45%.** Earlier the same day, after **Batch 24** —
**6 of 6 written, 5 cleared, 1 sub-bar**. Bottle coverage
**92.8%**; 🔴 **binding producer criterion 140 / 182 = 76.9%**; remaining **42 producers /
51 bottles**. 🔒 **`CDX-130` was documented only before Burguet was researched, on Akio's
instruction — no implementation, no canonical write, no matcher change** (`341d825`). Adds
**`D-2026-08-08-14`** (🔴🔴 **the archive probe ranks work but may not refuse it — the two producers
it deselected at 3 URLs each both cleared, at 72% and 76%; and one of the two losing measurements
was wrong, the site existing on the `.fr`**), **`-15`** (🔴🔴 **a control is not a control until it
is taken with the query's own parameters and proven to return — six independent control failures in
one batch, three of them producing confident wrong answers**) and **`-16`** (scope and outcome).
Filed **`CDX-132` … `CDX-146`**. 🔴🔴 **`CDX-132` is the most dangerous: PDF extraction injects
whitespace into hyphens, so a cahier des charges search for a commune returns 0 and yields the exact
inverse of the truth about a `Premier Cru` claim.** 🔴 **`CDX-133` corrects a finding made earlier
in the same batch — the COLA discriminator is the body string, not the md5.** 🔴🔴 **`CDX-135` gives
`label = null` a third meaning (the cuvée name was promoted into `source_section`) and `CDX-136` is
`CDX-130` recurring on A. Margaine, where two rows in one section are `unresolved` for opposite
reasons.** 🔴 **`CDX-45` now stands at 10 of 32.** Earlier the same day, after **Batch 23** —
**6 of 6 written, 5 cleared, 1 sub-bar**, the best rate of the Closing Mode; bottle coverage
**91.1%**, producer criterion **134 / 182 = 73.6%**, remaining **48 / 63**. Added `D-2026-08-08-11` (scope and outcome), **`-12`**
(🔴🔴 **the quality predictor needs a third term — *is recovery permitted?* — measured on a producer
with 1,364 recoverable archived URLs that still landed at 66% because its ToS forbids automated
retrieval; `CDX-45` is a *ceiling*, not an edge case**) and **`-13`** (🔴 **the Internet Archive
probe is promoted from a research step to a selection instrument; it decided both paired slots,
742:3 and 32:3**). 🔴 **Emmanuel Brochet and Jean-Luc & Éric Burguet are unwritten by probe and
carry forward.** Filed **`CDX-97` … `CDX-131`**. 🔴🔴 **Four of them are one defect — the matcher
loses a real canonical record because the string differs by a brand prefix, one grapheme, a family
generation, or nothing at all (`CDX-97`, `-101`, `-124`, `-130`); `CDX-130` is the sharpest, since
canonical *holds* both Burguet Clos-de-Bèze records while the rows report no match of any kind.**
🔴 **`CDX-98` corrects `D-2026-08-08-10` again: "decode in Python" is insufficient — CSV needs a CSV
parser (25,446 / 25,331 / 25,330 rows from one file).** 🔴 **`CDX-45` now stands at 8 of 26 and is
the single highest-value ruling outstanding, with the derived Archive question measured to cut both
ways.** ⚠️ **The Restaurant Beta trigger question is seven batches unanswered; the divergence
narrowed to 17.5 points.** Earlier:
2026-08-08 (updated after **Batch 22** — **6 of 6 written, 4 cleared, 2 sub-bar**;
`D-2026-08-08-08` / `-09` / `-10`. Coverage **629 / 704 = 89.3%** across **128 dossiers**;
🔴 **producer criterion 128 / 182 = 70.3%, across 70% for the first time**; remaining **54
producers / 75 bottles**. Figures recomputed with `research/producers/coverage.py`, not carried
over from memory. Filed **`CDX-85` … `CDX-96`** plus a mechanism correction to `CDX-78`.
🔴🔴 **Two of this batch's findings are about the project's own methods rather than its data**: the
`grep`-binary-detection correction (fabricates absence, and silences its own control) and its mirror
`CDX-86` (the COLA image endpoint fabricates evidence — one image under seven filenames, all HTTP
200). 🔴 **Canonical, `REGISTER.md`, `intake/`, `migration/` and `research/out/` were not modified;
verification was scoped to the six new dossiers per `D-2026-08-05-13`.** Earlier:
2026-08-08 (updated after **Batch 20** — ⚠️ **2 of 6 written, both cleared**; stopped by a monthly
spend limit, not by a research finding; `D-2026-08-08-04` / `-05`. Coverage **615 / 704 = 87.4%**
across **116 dossiers**; producer criterion **116 / 182 = 63.7%**; remaining **66 producers / 89
bottles**. Figures recomputed with `research/producers/coverage.py`, not carried over from memory.
🔴 **The four unwritten producers carry forward to Phase 21 unchanged, including the unmeasured
1-bottle-tail test.** Earlier:
2026-08-07 (updated after **Batch 17** — 6 of 6 written, **5 of 6 cleared the bar**;
`D-2026-08-07-01`. 🔴 **The Research Layer is in Closing Mode**: the objective is minimising
unfinished producers, not maximising bottle coverage. Coverage **587 / 704 = 83.4%** across **102
dossiers**; producer criterion **102 / 182 = 56.0%**; remaining **80 producers / 117 bottles**.
Figures recomputed with `research/producers/coverage.py`, not carried over from memory.
✅ **5/6 is the best clear rate since Batch 14** — the lever was **deliberate profile mixing**
(Burgundy ×3 / Bordeaux ×1 / New World ×2), confirming for the second time that **producer profile
predicts the clear rate better than restaurant value does.**
🔴🔴 **The batch's structural finding: canonical's *identity of the producer* is unreliable and no
confidence value exposes it.** Three of six producers carry a canonical producer string with **no
evidence path in any producer, registry or certification source** (`CDX-40`), and **one is fabricated
outright** (`CDX-39`) — two bottles / $540 sitting under an unrelated famous domaine's name.
`CDX-38` names the shape (*source-string-orphaned record*) with a cheap detection recipe.
🔴 **`CDX-41` corrects `CDX-6`: 328 / 928 records (35.3%) are not bottles, not ~130.**
🔴 **One new Akio ruling is outstanding** — `CDX-45`, a producer whose **ToS forbids data mining
while its `robots.txt` allows everything**; `D-2026-08-06-12` does not reach it.
📈 **Bottle coverage is 83.4% and the producer criterion 56.0% — still diverging, now by 27 points.
Which figure the Restaurant Beta trigger refers to remains unconfirmed, and planning has NOT been
started.** ⚠️ **The 2-bottle tier still has depth; the per-batch yield halves from here by
construction.** Earlier:
2026-08-06 (updated after **Batch 16** — 6 of 6 written, **4 of 6 cleared the bar, all four High**;
`D-2026-08-06-11`. Coverage **575 / 704 = 81.7%** across **96 dossiers**; producer criterion
**96 / 182 = 52.7%**; remaining **86 producers / 129 bottles**. Figures recomputed with
`research/producers/coverage.py`, not carried over from memory.
✅ **Batch 15's two open rulings are now closed by Akio** — `D-2026-08-06-12` (producer `robots.txt`
`Disallow` is **binding**; record the producer as unavailable and continue) and `D-2026-08-06-13`
(a founder's social feed is **supporting context only, never primary evidence**). 🔴 **`-12` cost a
dossier immediately**: Gaston Chiquet's domain serves `Disallow: /`, so its dossier carries **zero**
producer-domain sources.
📈 **Bottle coverage has crossed 80%**, which Akio named as the Restaurant Beta Planning trigger —
🔴 **but the binding producer criterion is 52.7%, and the two figures now diverge by 29 points.
Which figure the trigger refers to is still unconfirmed, and planning has NOT been started.**
🔴 **The 3-bottle tier is exhausted; every remaining producer holds 2 bottles or fewer.**
Earlier the same day: **Batch 15** — 2 of 6 cleared; `D-2026-08-06-09`; coverage 557 / 704 = 79.1%
across 90 dossiers. **Batch 14** — 6 of 6 cleared; `D-2026-08-06-07`; 539 / 704 = 76.6% across 84)
