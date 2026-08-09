import json, collections
OBP="/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json"
rows=json.load(open(OBP))
# explicit dossier -> OBP proposed_canonical_producer (or raw) mapping. Verified by hand.
M={
 "chateau-lafite-rothschild":["Château Lafite-Rothschild"],
 "domaine-de-la-romanee-conti":["Domaine de la Romanée-Conti"],
 "domaine-de-montille":["Domaine de Montille"],
 "domaine-denis-mortet":["Domaine Denis Mortet"],
 "domaine-dujac":["Domaine Dujac"],
 "domaine-faiveley":["Domaine Faiveley"],
 "domaine-jean-louis-chave":["Domaine Jean-Louis Chave"],
 "domaine-leflaive":["Domaine Leflaive"],
 "domaine-les-monts-fournois":["Domaine Les Monts Fournois"],
 "domaine-simon-bize-et-fils":["Domaine Simon Bize et Fils"],
 "doyard":["Doyard"],
 "drappier":["Drappier"],
 "dunoyer-de-segonzac":["Dunoyer de Segonzac"],
 "egly-ouriet":["Egly-Ouriet"],
 "frederic-savart":["Frédéric Savart"],
 "grgich-hills-estate":["Grgich Hills"],
 "jacques-frederic-mugnier":["Domaine J.-F. Mugnier"],
 "jerome-prevost":["Jérôme Prévost"],
 "laherte-freres":["Laherte Frères"],
 "larmandier-bernier":["Larmandier-Bernier"],
 "louis-latour":["Louis Latour"],
 "michel-gonet":["Michel Gonet"],
 "pascal-agrapart":["Pascal Agrapart"],
 "pierre-gimonnet-et-fils":["Pierre Gimonnet & Fils"],
 "pierre-peters":["Pierre Péters"],
 "pride-mountain-vineyards":["Pride Mountain"],
 # Batch 5
 "domaine-armand-rousseau":["Domaine Armand Rousseau"],
 "ganevat":["Ganevat"],
 "domaine-billaud-simon":["Domaine Billaud-Simon"],
 "joseph-drouhin":["Joseph Drouhin","Domaine Drouhin-Vaudon","Drouhin"],
 "olivier-bernstein":["Olivier Bernstein"],
 "pol-roger":["Pol Roger"],
    # Batch 6
 "domaine-bruno-clair":["Bruno Clair"],
 "domaine-eugenie":["Eugénie"],
 "domaine-des-comtes-lafon":["Domaine des Comtes Lafon"],
 "jean-claude-ramonet":["Jean-Claude Ramonet"],
 "pierre-yves-colin-morey":["Pierre-Yves Colin-Morey"],
 "caroline-morey":["Caroline Morey"],
    # Batch 7
 "domaine-laroche":["Domaine Laroche"],
 "pierre-girardin":["Pierre Girardin"],
 "mayacamas-vineyards":["Mayacamas Vineyards"],
 "dumol":["DuMOL"],
 "jacques-selosse":["Jacques Selosse"],
 "gosset":["Gosset"],
    # Batch 8
 "taittinger":["Taittinger"],
 "domaine-roulot":["Domaine Roulot"],
 "domaine-bachelet-monnot":["Domaine Bachelet-Monnot"],
 "michel-niellon":["Michel Niellon"],
 "domaine-de-l-arlot":["Domaine de L'Arlot"],
 "clos-de-la-coulee-de-serrant":["Clos de la Coulée de Serrant (Nicolas Joly)"],
    # Batch 9 (complete - 6 of 6; the final three were resumed from their
    # existing _sources caches after the earlier spend-limit stop).
 "harlan-estate":["Harlan Estate"],
 "clos-de-tart":["Clos de Tart"],
 "armand-heitz":["Armand Heitz"],
    # NOTE: 'Hundred Acre' counts all 5 OBP rows because the dossier documents all
    # five. But the dossier's finding is that 4 of those 5 are Fortunate Son /
    # Summer Dreams wines - sibling brands, one of which files under a separate
    # legal entity. Coverage here means "a sommelier can speak to the row without
    # lying", NOT "the row is correctly attributed in canonical". See the
    # brand-axis escalation in hundred-acre.md.
 "hundred-acre":["Hundred Acre"],
 "abreu-vineyards":["Abreu"],
 "bergstrom-wines":["Bergström"],
    # Batch 10.
    # 'Famille Mousse' counts all 5 OBP rows: the menu prints the same house two
    # ways ('Famille Musse' in BLANC DE NOIRS, 'Musse Famille' in SPECIAL CLUB)
    # and the dossier documents both. One house, proven by a single SIRET
    # carrying both names - see the P-2 evidence in famille-mousse.md.
 "famille-mousse":["Famille Mousse"],
 "louis-roederer":["Louis Roederer"],
 "billecart-salmon":["Billecart-Salmon"],
 "laurent-perrier":["Laurent-Perrier"],
 "chateau-montelena":["Chateau Montelena"],
    # 'Olivier Leflaive Freres' has no proposed_canonical_producer at all - it is
    # absent from canonical at the producer layer - so this key is the raw menu
    # string. Do NOT fold it into 'Domaine Leflaive': four separate SIRENs exist
    # and substring matching on 'Leflaive' is the exact D-2026-08-05-08 defect.
 "olivier-leflaive":["Olivier Leflaive Frères"],
    # Batch 11. All six are 4-bottle producers, selected in NEXT_ACTIONS.md as the
    # remainder of the 4-bottle tier. Four cleared the bar; Dauvissat (~64%) and
    # Thierry Allemand (~62%) are deliberately below it and marked
    # 'awaiting material from the team' - both publish nothing at all. They are
    # still counted: the dossier exists and a sommelier can speak from it without
    # saying anything false, which is what the bar measures (D-2026-08-04-02).
 "vilmart-et-cie":["Vilmart & Cie"],
 "henri-giraud":["Henri Giraud"],
 "alvina-pernot":["Alvina Pernot"],
 "domaine-anne-et-herve-sigaut":["Domaine Anne et Hervé Sigaut"],
    # 'Rene & Vincent Dauvissat' has no proposed_canonical_producer - the producer is
    # absent from canonical entirely (0 hits across all 928 records), so this key is
    # the raw menu string and key() falls back to source_producer_raw. Recorded as a
    # GAP, not a conflict - the Abreu precedent (D-2026-08-05-14).
 "rene-et-vincent-dauvissat":["René & Vincent Dauvissat"],
    # The menu misspells this producer 'Theirry Allemand' on all four rows (i/r
    # transposition); the key below is the proposed_canonical_producer, which the
    # matcher resolved correctly at producer_state='alias'.
 "thierry-allemand":["Thierry Allemand"],
    # Batch 12 - the Bordeaux block, run as one dedicated batch per NEXT_ACTIONS.md
    # section 2. All 47 rows print the APPELLATION where other sections print a
    # cuvee, so every key below is a producer key only; NONE of these rows can be
    # resolved to grand vin vs second wine from menu data. Measured across the
    # intake file: _parts.label is null on 69 of 69 Bordeaux rows, and a regex
    # sweep for every second/third-wine name in the block (Pavillon, Forts de,
    # Petit Mouton, Aile d, Clarence, Clarte, Bahans, Alter Ego, Sirene, Pagodes,
    # Goulee, Labory, Ygrec, Carruades) returns ZERO hits in all 704 rows at
    # either layer. Coverage here means "a sommelier can speak to the row without
    # lying" (D-2026-08-04-02), NOT "the row is attributed to a single wine".
    # 39 of the 47 rows carry a physical-label task for exactly that reason.
 "chateau-margaux":["Château Margaux"],
 "chateau-d-yquem":["Château d'Yquem"],
 "chateau-mouton-rothschild":["Château Mouton-Rothschild"],
    # 'Chateau Latour' must not be folded together with 'Louis Latour', which is a
    # separate Burgundy negociant with its own dossier - different SIREN, different
    # departement. Canonical shares the id prefix 'latour-' across both producers
    # (latour-blagny-2019 etc. are Louis Latour), which is the D-2026-08-05-08
    # substring defect sitting inside the id scheme rather than in a name field.
 "chateau-latour":["Château Latour"],
    # Haut-Brion qualifies the disambiguation rule the project relies on: Chateau
    # Haut-Brion, La Mission Haut-Brion and La Tour Haut-Brion are three SIRETs of
    # ONE SIREN (572179026), so SIREN separation fails for three of the five
    # Haut-Brion brands. Quintus and Les Carmes do separate cleanly by SIREN.
 "chateau-haut-brion":["Château Haut-Brion"],
 "chateau-giscours":["Château Giscours"],
 "chateau-palmer":["Château Palmer"],
    # Batch 13 (partial - stopped at 2 of 6 by a monthly spend limit, not by a
    # finding). Selection changed basis here: under D-2026-08-06-05 the binding
    # criterion is PRODUCER count (76/182), so bottle yield no longer drives the
    # pick. Both of these are 3-bottle producers.
    #
    # 'Krug' resolves producer_state=exact on all three rows but cuvee_state=
    # unresolved at confidence 0.0, because the matcher was handed a candidate set
    # of 2 canonical cuvees when canonical actually holds 13 Krug records -
    # INCLUDING krug-grande-cuvee-171/-172/-173 with the correct base years already
    # stored. That is the inverse of CDX-1 (which overrides on absent evidence);
    # filed as a Batch 13 addition in docs/state/CODEX_TASKS.md, not investigated.
    # Counted because the dossier lets a sommelier speak to all three rows without
    # saying anything false (D-2026-08-04-02).
 "krug":["Krug"],
    # The menu prints 'Ridge'; the matcher resolves it to 'Ridge Vineyards'. Only
    # 1 of the 3 rows is a CDX-15 'category word as cuvee name' instance
    # ('Proprietary Blend', row 3). 'Estate' is a real front-label designation Ridge
    # itself defines, and Ridge added 'VINEYARD' to the Geyserville front label at
    # the 2024 vintage specifically - so on that row the MENU is the accurate side.
    # Worked confirmation of NEXT_ACTIONS.md 3f-10.
 "ridge-vineyards":["Ridge Vineyards"],
    # Two of the four Cos rows are printed in the WHITE section under a red-only
    # AOC (Saint-Estephe, decret 14 Nov 1936). They are counted because the dossier
    # documents both candidate whites; the appellation printed on those two rows is
    # legally impossible either way. Escalated, not fixed.
 "chateau-cos-d-estournel":["Château Cos d'Estournel"],
    # Batch 14 (Phase 14). The first four below CLOSE Batch 13, which had stopped at
    # 2 of 6 on a monthly spend limit. Dom Perignon and Turley were written from
    # their existing _sources caches (28 MB / 2.4 MB); Dominus and Chappellet were
    # full research passes. The Batch 9 precedent held for the third time: a
    # spend-limit stop costs the WRITING pass, not the research.
    #
    # Dom Perignon: producer_state=exact on all 3 rows, cuvee_state=unresolved at
    # confidence 0.0. The intake evidence claims 'canonical キュヴェ 2 件'; canonical
    # actually holds 15 records, INCLUDING dom-perignon-2015 / -2013 / -p2-2003 -
    # the exactly-right target for every one of the three rows. Second instance of
    # the inverse-of-CDX-1 shape after Krug, and worse. Filed, not investigated.
    # Rows 1-2 print 'Brut', which is a statutory sugar term, not a cuvee name
    # (0 hits in 397 KB of house material AND 0 in the AOC Champagne CDC) - but the
    # menu is NOT called defective: the label may print it. Physical-label task.
 "dom-perignon":["Dom Pérignon"],
    # Turley is absent from canonical entirely - a GAP, not a conflict (CDX-23).
    # Stronger than a missing producer: 'Zinfandel' appears in ZERO grapes arrays
    # across all 928 records, so promoting Turley means adding a grape category.
    # No proposed_canonical_producer, so this key is the raw menu string. Do NOT
    # fold in the 5 substring hits on 'Turley' - they are all Helen Turley
    # (Marcassin / Aubert) or Ehren Jordan's biography. D-2026-08-05-08.
    # 'Estate' on row 1 is NOT a category word: it sits in the same quoted
    # vineyard-name slot as "HAYNE VINEYARD" and the front label prints
    # 'TURLEY ESTATE'. Second consecutive producer where CDX-15 did not replicate.
 "turley":["Turley"],
    # Dominus: the intake's 'canonical キュヴェ 1 件' claim was verified TRUE (unlike
    # Dom Perignon's). All 3 rows have _parts.label null and are NOT resolved: the
    # estate publishes that Napanook produces three wines (Dominus, Napanook,
    # Othello), and the official bottle shots show Dominus AND Napanook both
    # printing 'napa valley red wine' + 'estate bottled', same vineyard, same
    # appellation, same harvest dates. Nothing in the row separates them.
    # Counted under D-2026-08-04-02 ("a sommelier can speak to the row without
    # lying"), NOT because the row is attributed to a single wine. 3 physical-label
    # tasks. 'Proprietary Blend' IS a CDX-15 instance here, but for the inverse
    # reason from Ridge: all three vintages are >=75% CS (95/95/87), so a varietal
    # designation WOULD have been lawful under 27 CFR 4.23(b) - the estate simply
    # declines to name the grape. Ridge Geyserville (71/19/8/2) legally could not.
 "dominus-estate":["Dominus Estate"],
    # Chappellet is absent from canonical entirely (producer exact 0, whole-record
    # substring 0) - a GAP (CDX-23), and the matcher is NOT at fault. Raw menu key.
    # 'Pritchard Hill' is NOT an AVA: the string 'Pritchard' appears 0 times across
    # all 288 sections of 27 CFR Part 9, enumerated mechanically from the eCFR
    # title-27 structure API. It is simultaneously a place name and the cuvee-position
    # designation; the appellation of origin printed is NAPA VALLEY.
    # 'Signature' is the correct official product name (made permanent in 1984) but
    # the word is NOT printed on the front label - what is printed is Donn
    # Chappellet's gold autograph. Third route to the same 3f-10 lesson.
 "chappellet":["Chappellet"],
    # Batch 14 additions beyond the Batch 13 remainder. Selected on restaurant value
    # per the standing selection priority; both are 3-bottle producers, because the
    # 4-bottle tier is exhausted and the binding criterion is PRODUCER count.
    #
    # Figeac: absent from canonical - GAP (CDX-23). The 6 substring hits on 'Figeac'
    # are all producer='Bordeaux' vintage-guide reference records, i.e. the ~130
    # non-bottle class Batch 12 measured. Raw menu key ('Figeac', not the estate's
    # own 'Château-Figeac'). All 3 rows print the APPELLATION where other sections
    # print a cuvee (_parts.label null on 60 of 60 Bordeaux rows - section-wide),
    # so NONE can be separated from the second wine: Petit-Figeac (2018) and
    # La Grange Neuve de Figeac (2009) sit in the same AOC. Batch 12 replicated
    # exactly: 'Petit-Figeac' / 'Petit Figeac' / 'Grange Neuve' return 0 hits across
    # all 704 rows at both layers. Counted per D-2026-08-04-02; 3 physical-label
    # tasks. The 2022 'A' promotion CANNOT be backdated to any of these bottles -
    # arrete du 15 decembre 2022 art. 2 applies 'a compter de la recolte 2022'.
 "chateau-figeac":["Figeac"],
    # Promontory: highest-value producer remaining on the menu ($10,740 / 3 rows).
    # The wine's official name is 'Promontory' - string-identical to the producer,
    # i.e. the CDX-18 collision. Producer agreement alone therefore collapses the
    # candidate set to exactly one correct record, and the matcher STILL returned
    # cuvee null / unresolved / 0.0 on all three rows. This is the INVERSE of the
    # Batch 12 Bordeaux defect (which over-proposed the grand vin on label=null
    # rows); both failures originate in the same label=null handling.
    # The estate never says 'Cabernet Sauvignon' - 0 hits across 6 pages and 102 CMS
    # documents, more absolute than Abreu - but CDX-15 is left UNDECIDED because the
    # front label has not been read (3f-10). Corporate structure vs Harlan Estate is
    # NOT confirmed: CA SOS and CA ABC both 403-gated and promontory.wine carries no
    # legal notice at all. No inference substituted.
 "promontory":["Promontory"],
    # ------------------------------------------------------------------
    # Batch 15 (Phase 15). Six producers, all 3-bottle, selected on restaurant
    # value; approved explicitly by Akio. Max 2 concurrent agents. NO cache
    # existed for any of the six - all were full research passes.
    #
    # !! 4 of 6 are SUB-BAR (reached_70: NO). This is the first batch since 11
    # where the bar was missed, and it was missed by a majority. The cause is
    # NOT method drift: in every case the absence of producer-authored material
    # was PROVED (RDAP on every plausible domain, Archive CDX over full site
    # history, sitemap enumeration, source counts reported). Per the Phase 15
    # execution policy, a sub-bar dossier is VALID when producer-authored
    # material is demonstrably unavailable. None was padded.
    #
    # The batch's structural lesson: match_state is orthogonal to correctness.
    # Half these rows arrived already resolved (Chantereves 3x exact/1.0,
    # Moncuit 3x alias/0.9) and canonical was WRONG on two of them. The
    # resolved rows are not the safe column - they are the column where errors
    # carry no flag.
    #
    # Eric Rodez: GAP (0 exact, 0 substring across 928). 'Empreinte Noire' read
    # off the house's own bottle shot as the front-label top line - GRAND CRU is
    # printed, 'Blanc de Noirs' is NOT (the menu section header asserts it; the
    # label does not). Farming DATED against Agence Bio: datePremierEngagement
    # 2009-04-08, Ecocert FR-BIO-01, activities Production+Preparation (the
    # opposite of the Dom Perignon 'Grossistes' precedent), so 2010/2011 are
    # conversion harvests and 2012 is the first certified year; all three
    # predate Demeter (2015). The widely-repeated Krug claim has ZERO
    # house-authored basis (Krug/oenolog/chef de cave/diplome all 0 hits on the
    # producer domain) and is recorded as producer silence, not asserted.
    # Ingestion hazard: 33 of 34 WooCommerce sitemap 'products' are unremoved
    # theme demos (Nissan GTR, Harley Davidson) - a naive crawler ingests them
    # as Champagne Rodez products.
 "eric-rodez":["Eric Rodez"],
    # Lignier-Michelot: GAP (0 exact, 0 substring; faconni* 0). 'Vieilles Vignes'
    # is a REAL cuvee name printed on the 2023 front label - CDX-15 does not hold
    # here. Fifth independent confirmation of 3f-10, each by a different route.
    # Clos de la Roche confirmed a standalone AOC (decret 2011-1451); the domaine
    # bottles only one, so row 3's label=null is correct and not a defect.
    # Official climat spelling 'Les Faconnieres' (grave, no cedilla) confirmed at
    # INAO. No organic: all 1,859 Cote-d'Or Agence Bio operators enumerated,
    # absent; two OTHER Lignier domaines in 21220 ARE registered - name-confusion
    # trap. 2020 Les Faconnieres existence unverified -> physical-label task.
    # !! Authenticity lesson: e-shop.<producer-domain> is operated by a RETAILER
    # (SARL LIT DE VINS, RCS Dijon 421 428 566), images off grandsbourgognes.com.
    # A producer subdomain is not proof of producer authorship - read the legal
    # operator in the mentions legales / CGV, not the domain.
 "lignier-michelot":["Lignier-Michelot"],
    # Pierre Gonon: SUB-BAR ~55%. Zero producer-authored sources - the domaine has
    # NO website, proved via Verisign + AFNIC RDAP and Agence Bio siteWebs: [].
    # Trade prose was available, self-contradictory (14-18/15-18/18 months; foudre
    # vs barrique) and deliberately unused. Winemaking and Style left near-empty.
    # !! The batch's best method finding came from the producer with the least
    # material: the EU (UE) 2018/848 certificate FR-BIO-01.250-0023998.2026.001
    # (Ecocert, self-published to EU TRACES-NT) lists certified products BY
    # VINTAGE - Saint-Joseph rouge 2015..2024, all Biologique. First time in the
    # Research Layer that a CURRENT certificate licenses NAMED PAST vintages.
    # Reusable for the remaining producers. Agence Bio first engagement
    # 2009-10-16, correcting the '2004' that circulates in trade prose.
    # Statutory: Saint-Joseph CdC (arrete 4 July 2024) states 'Denominations
    # geographiques: Pas de disposition particuliere' - no cru/lieu-dit tier
    # EXISTS, so label=null on all 3 rows is correct by construction.
    # Row 1 (2022) is a BENIGN canonical vintage gap - producer/cuvee exact,
    # only the vintage missing (canonical holds 2015, 2018). Recorded as the
    # explicit contrast case to CDX-1: unresolved + confidence 0.0 is NOT by
    # itself a defect indicator; the evidence string must be read.
    # !! Un-detectable CDX-5: canonical stores aging '18 months barrel',
    # grapes ['Syrah 100%'] and a 'quartzite' terroir with no verifiable source.
    # Every prior CDX-5 was found because a producer statement contradicted it;
    # here there is no counterpart, so the measured conflict rate is a FLOOR.
    # (CdC permits 10% co-planted marsanne/roussanne; the 2023 certificate shows
    # Marsanne in conversion, so 'Syrah 100%' is itself doubtful.)
    # Trap: domaine-gonon.fr is a DIFFERENT producer (earl gonon, Vergisson
    # 71960, Maconnais, Pouilly-Fuisse). Agence Bio returns nbTotal 0 for a
    # STALE SIRET - a second false-negative path beyond the nb/UA truncation bug.
 "pierre-gonon":["Pierre Gonon"],
    # Maison Chanteraves: SUB-BAR ~40%, the lowest of the batch. chantereves.com
    # is a 1,929-byte one-page splash; Archive CDX over the site's ENTIRE history
    # returns 8 URLs total (oldest 2014-12-17) - it has never had a content page.
    # All alternate domains NXDOMAIN. Zero producer-authored material exists.
    # !! HIGHEST-IMPACT FINDING OF THE BATCH - a customer-facing error that
    # survived confidence 1.0. Canonical's chantereves-godeaux-2022 stores
    # subregion 'Savigny-les-Beaune Premier Cru' while its OWN classification
    # says village level. INAO settles it: the Savigny premier-cru table lists
    # 'Petits Godeaux', and the DGFiP cadastre for commune 21590 holds LES
    # GODEAUX and PETIT GODEAUX as two DISTINCT lieux-dits. Les Godeaux is
    # village level. The MENU is right, _parts.rank=null is right, CANONICAL IS
    # WRONG - a $280 village wine presents to a guest as Premier Cru.
    # The evidence array only checks token-set equality and vintage existence;
    # NOTHING validates whether canonical's stored rank is lawful. confidence
    # 1.0 means 'canonical was matched', not 'canonical is correct'.
    # Negociant vs domaine = BOTH, per-row undetermined: CHANTEREVES SARL
    # (SIREN 523460509, NAF 46.34Z wholesale) and DOMAINE CHANTEREVES SCEA
    # (SIREN 400732111, NAF 01.21Z viticulture) share one address; the house
    # publishes no per-cuvee attribution -> back-label 'Mis en bouteille par'
    # is the shortest route. Physical-label task.
    # Farming absence proved to the batch's best standard: 0 for both SIRETs,
    # full departement-21 paging (1,859/1,859, UA set), PLUS a POSITIVE CONTROL
    # (a known-bio SIRET returns nbTotal 1) proving the zero is a true negative
    # rather than the truncation bug. This control is now standard.
    # 'Morgeot' is the registered singular; menu prints 'Les Morgeots'. Flagged
    # as divergence, explicitly NOT called an error (no label image; French
    # usage permits the colloquial plural).
    # canonical 'tags' carries the US importer name 'Grand Cru Selections' as
    # though it were a wine attribute.
 "maison-chantereves":["Maison Chanterêves"],
    # Ultramarine: GAP (0 exact, 0 substring; also 0 for heintz/keefer/michael
    # mara). SUB-BAR ~45%, but a SILENCE case, not an absence case - and the
    # distinction is worth keeping. The site is real and authenticated
    # (Ultramarine Wines, LLC, Petaluma; three ultramarine*.com domains
    # registered within 20 seconds of each other on 2013-12-12), yet has ZERO
    # product pages and a 0-byte sitemap.xml. Six ✅ pages, exactly one of which
    # carries substantive prose: two sentences.
    # The score is almost entirely STATUTORY, which is the transferable lesson -
    # with near-zero house material, four regulatory questions were still settled
    # by enumeration: Sonoma Coast = 27 CFR 9.116 (eCFR title-27 structure API,
    # 3,951 sections, 288 in Part 9); 4.39(m) vineyard designation = 95%;
    # 4.25(e)(3)(ii) AVA = 85%; and !! 'Blanc de Blancs'/'Blanc de Noirs' are
    # NOT TTB-regulated - 0 hits for either (and for 'blanc de') across all of
    # Part 4 and the whole of title 27. They are customary terms only, so
    # nothing on the label obliges the grape. The variety was NOT inferred from
    # the style term for two of three rows.
    # West Sonoma Coast (9.283, May 2022) POSTDATES the 2018 vintage - the two
    # AVAs must not be conflated. 'Estate bottled' is legally impossible here
    # (4.26: Petaluma winery, all three vineyards third-party owned).
    # Michael Cruse is NOT named anywhere on the Ultramarine site; the only link
    # is a shared address with Cruse Wine Company, LLC. Kept strictly separate,
    # recorded as an open question, no Cruse material used.
    # !! _parts.varietal is populated with STYLE terms ('blanc de blancs') that
    # are not varieties and have no legal definition; appellation_display is
    # likewise polluted ('Sonoma Coast Blanc de Noirs') while appellation splits
    # correctly. Distinct from CDX-1 -> CODEX_TASKS.md.
    # !! Producer robots.txt (Cloudflare Managed) disallows ClaudeBot/GPTBot by
    # name and declares Content-Signal: search=yes, ai-train=no, use=reference.
    # Logged as data, reference scope only, no bulk transcription. FIRST
    # occurrence in the Research Layer - awaiting an Akio ruling before Phase 16.
 "ultramarine":["Ultramarine"],
    # Robert Moncuit: SUB-BAR ~55%. ✅ = 0, 📄 = 8 (archived pages of the estate's
    # OWN former site), 🏛 = 12. The estate has no live website:
    # champagnerobertmoncuit.com was genuinely theirs (Archive from 2003) but
    # LAPSED and was re-registered 2021-01-22 - it is now a French recipe /
    # kitchen-gadget content farm where Moncuit/Mesnil/Chardonnay appear 0 times.
    # An importer still cites it as official. A lapsed-and-reoccupied producer
    # domain is a new authenticity shape: authentic in Archive, hostile now.
    # Canonical's Grand Cru IS legally correct here (AOC Champagne CdC, arrete
    # 25 janvier 2024, Chap. Ier §II-b: 17 Marne communes may append grand cru;
    # Le Mesnil-sur-Oger and Oger are both listed). Champagne grand cru is a
    # COMMUNE-level mention grounded in usages locaux, not a climat
    # classification - structurally unlike Burgundy. §IX-b authorises a lieu-dit
    # cadastre on the label, which legitimises 'Les Chetillons'.
    # !! But confidence 0.9 was again orthogonal to correctness: canonical stores
    # dosage 'Brut Nature - 0 g/L' on records whose own name says EXTRA BRUT.
    # EU 2019/33 Annex III makes these distinct categories (extra brut 0-6 g/L;
    # brut nature <3 g/L AND no post-tirage addition). Grand Cru right, dosage
    # wrong, in the same record.
    # !! PROVENANCE, the generalisation of the Gonon finding: canonical's body
    # text (350L oak, full malo, unfiltered, 80/20 Mesnil/Oger, 'five parcels
    # 2 ha 1951-1987', tag 'Organic-leaning') maps VERBATIM onto the US importer
    # Grand Cru Selections - and CONTRADICTS the estate's own archived material,
    # which says cuves inox thermo-regulees with published dosages of 12/4/8 g/L
    # and never mentions barrels. Canonical has no provenance/source-layer field,
    # so importer marketing copy and producer statement sit at EQUAL WEIGHT.
    # Organic settled against the importer: Agence Bio numeroBio 6858, Ecocert
    # FR-BIO-01, datePremierEngagement 2011-06-13, but etatCertification ARRETEE
    # / dateArret 2025-03-02. The importer's 'not formally certified' is wrong as
    # history. The Ecocert certificate URL 404s (consistent with withdrawal), so
    # the Gonon per-vintage-certificate route is CLOSED here.
    # 'Les Chetillons' exists cadastrally but in the SINGULAR (DGFiP/Etalab,
    # INSEE 51367: CHETILLON, CHETILLON DE HAUT). The lieu-dit is shared with
    # Peters, Pierre Moncuit and Elise Bougy - and SCI LES CHETILLONS
    # (SIREN 321102584) belongs to the PIERRE Moncuit side.
    # Trap: TWO legally distinct 'Champagne Robert Moncuit'. Ours is the SCEV,
    # SIREN 437740350, Le Mesnil-sur-Oger, gerant Pierre AMILLET. The other is
    # EARL DU PETIT ORME (SIREN 400594313, Bergeres-les-Vertus) which runs
    # champagne-robert-moncuit.com; discriminator is that Bergeres-les-Vertus is
    # PREMIER cru only in the CdC.
    # Neither OBP cuvee appears in the estate's own site across its whole
    # archived life (2003-2020): that lineup was Cuvee Reserve Brut / Cuvee
    # Reserve Extra Brut / Grande Cuvee / Millesime.
 "robert-moncuit":["Robert Moncuit"],
    # Batch 16 - the 3-bottle tier's last six. 4 of 6 cleared the bar.
    # Geoffroy: canonical splits this house across TWO producer strings -
    # 'Rene Geoffroy' (2 records) and 'Geoffroy' (3 records). Only the OBP-facing
    # string is keyed here; the split is described in the dossier, not resolved.
    # The label itself reads GEOFFROY, and 'Millesime' is a menu-appended
    # descriptor found nowhere on the label or in the producer's own hierarchy.
 "rene-geoffroy":["René Geoffroy"],
    # Pillot: producer_state=unresolved on all 3 rows, so the key is the raw
    # heading. Absence from canonical is a GAP (CDX-23), and the matcher is
    # behaving correctly - there is no candidate to raise.
    # Trap: FOUR independent Pillot estates in Chassagne-Montrachet, all
    # different SIRETs, all claiming 1er crus, with overlapping climats
    # (Jean-Marc & Antonin / Fernand & Laurent / Lamy-Pillot / Paul).
    # Counting coverage by surname substring would collapse 4 into 1 or
    # inflate 1 into 4 - the Batch 10 'leflaive' defect in surname form.
 "paul-pillot":["Paul Pillot"],
    # Chiquet: gastonchiquet.com serves 'Disallow: /' - honoured per Akio's
    # Phase 16 ruling, so ZERO producer-domain sources were fetched and the
    # dossier carries no line-level check anchors from the estate itself.
 "gaston-chiquet":["Gaston Chiquet"],
    # Darioush: 'Signature' is a RANGE, not a cuvee - printed on none of the
    # three front labels (verified against 37 TTB COLAs and producer bottle
    # shots). The range spans 8 varietals across 2 appellations.
 "darioush":["Darioush"],
    # Eyrie: brand on the label is 'The Eyrie Vineyards' WITH the article;
    # OBP drops it and normalized_producer degrades further to 'eyrie'.
    # 'Original Vines' is the pre-2017 name of 'The Eyrie', so OBP rows 2 and 3
    # are the same 1965-74 planting eight years apart, across a rename.
 "eyrie-vineyards":["Eyrie Vineyards"],
    # Kazumi: 'Koshu' is a grape here and a PLACE in canonical's only koshu
    # record (Aruga, subregion 'Yamanashi Koshu') - a live Napa<->Yamanashi
    # crossover path on one token. Permit holder changed twice; wines before
    # 2024 were made under other companies' permits.
 "kazumi":["Kazumi"],
    # ------------------------------------------------------------------
    # Batch 17 (Phase 17) - RESEARCH LAYER CLOSING MODE. The objective changed
    # here: no longer maximise bottle coverage, but MINIMISE UNFINISHED PRODUCERS
    # at the established quality standard. The 3-bottle tier is exhausted, so all
    # six are 2-bottle producers and restaurant value no longer separates
    # candidates - the tie-break is stated explicitly: producer completion >
    # official-source availability > existing cache > restaurant value > bottles.
    # NO cache existed for any of the six. 5 of 6 cleared the bar.
    #
    # !! Profiles were mixed deliberately (Burgundy x3 / Bordeaux x1 / New World
    # x2) on the Batch 16 measurement that PROFILE predicts the clear rate better
    # than value does. It worked: 5/6, the best rate since Batch 14.
    #
    # THE BATCH'S STRUCTURAL LESSON: canonical's PRODUCER STRING is unreliable in
    # a way no confidence value exposes. Three of six producers have a canonical
    # producer name with no evidence path in ANY producer, registry or
    # certification source - and one of those names is FABRICATED outright.
    # Batch 15 = canonical's values wrong; Batch 16 = the producer's own material
    # self-contradictory; Batch 17 = canonical's IDENTITY of the producer wrong.
    #
    # Comte Liger-Belair: the surname collision is 8 distinct Burgundy
    # 'Liger-Belair' legal persons, separated by SIREN. OBP's 2 rows belong to
    # SCEA DOMAINE DU COMTE LIGER-BELAIR (SIREN 429010846, Vosne-Romanee).
    # !! The WEBSITE PUBLISHER is a DIFFERENT legal person - SAS COMTE
    # LIGER-BELAIR (SIREN 830699930, NAF 46.34Z negoce). A producer domain is not
    # proof of who the producer is; read the legal operator (Batch 15's rule,
    # confirmed in a new form).
    # !! Canonical stores 'Liger-Belair' WITH an acute accent at confidence 1.0.
    # The estate's own site: 'Belair' 152 hits, 'Belair' with accent 0. INSEE and
    # the Ecocert EU certificate both read unaccented. The accent exists in no
    # producer, statutory or certification path - and it sits in the column that
    # flags nothing.
    # Three spellings of Reignots and INAO's is neither the estate's nor the
    # menu's: statutory registration is 'Aux Raignots' (INAO 22150); the estate
    # writes 'Aux Reignots' and ITSELF states the spelling varies. The menu is
    # therefore NOT wrong - only the missing article 'Aux' is menu-specific, and
    # no label image exists -> physical-label task, not a correction.
    # 'Aux Cras' confirmed ambiguous across TWO communes from INAO (Beaune
    # 9598/9599 and Nuits-Saint-Georges 22203); canonical's cuvee name holds only
    # '"Aux Cras"' - the commune lives in subregion alone.
    # The Gonon per-vintage-certificate route FAILS here: the EU 2018/848
    # certificate's earliest named vintage is 2019, so neither 2009 nor 2011 can
    # be called organic. Positive control passed.
    # Retrieval hazard: the host returns 403 BY USER-AGENT while robots.txt grants
    # full access. A 403 must NOT be read as producer refusal.
 "domaine-du-comte-liger-belair":["Domaine du Comte Liger-Bélair"],
    # !!!! Louis Liger Leblanc - SUB-BAR ~48%, and the most serious finding in the
    # Research Layer to date. Sub-bar because the material does not exist: absence
    # proved on FIVE register paths, each with a positive control. Not padded.
    #
    # THE THIRD DEFECT SHAPE, NAMED: a SOURCE-STRING-ORPHANED RECORD. canonical
    # holds liger-leblanc-belissand-2022 and liger-leblanc-millandes-2013, which
    # correspond 1:1 to the two OBP rows. Their id slug preserves the menu string
    # 'liger-leblanc'; the PRODUCER FIELD ALONE was rewritten to 'Louis
    # Liger-Belair'. The matcher compares only producer, so canonical cannot reach
    # the records built from its own input. NOT a gap (CDX-23) - the records
    # exist. NOT a conflict - no competing values. NOT the _parts.label=null
    # family - label is non-null on both rows.
    # Detection recipe: scan for records whose normalized id slug diverges from
    # normalized producer.
    #
    # !!!! AND THE REWRITE IS A FABRICATED ATTRIBUTION. Disproved three ways:
    # (a) the same menu prints 'Comte Liger-Belair' CORRECTLY in two other rows of
    # the same section, so the string is not a mangling of it; (b) neither
    # Belissand nor Les Millandes is among the Comte's 14 climats; (c) 'Louis
    # Liger-Belair' is not a wine business in the French register. Two bottles /
    # $540 sit in canonical under an unrelated famous domaine's name. This is the
    # D-2026-08-05-08 'leflaive' defect ALREADY COMMITTED INSIDE CANONICAL, at
    # confidence 0.0 - it becomes customer-facing the moment it is promoted.
    # !! The schema has no way to express 'producer not established', which likely
    # FORCED the fabrication - the defect may be schema-caused, not a one-off.
    #
    # A strong hypothesis was raised and KILLED with the producer's own material:
    # Claude Leblanc (Beaune negociant, SAS Claude Leblanc / RCS BEAUNE B 313 053
    # 787) matches on surname and region and a third-party site even lists a
    # 'Claude Leblanc Beaune 1er Belissand' - but their own /nos-vins/ contains
    # ZERO occurrences of Belissand, Millandes or Liger. Rejected, not folded.
    # The climats are settled statutorily so the dossier is useful at worst (the
    # Chiquet precedent), and the spelling verdict INVERTS between the two rows:
    # INAO registers 'Belissand' UNACCENTED (9601 rouge / 9600 blanc), so the menu
    # is exactly right and the widespread trade 'Belissand' with accent is the
    # form off-register; INAO registers 'LES Millandes' (9276/9275) while menu and
    # canonical both print 'Le'. No label image exists (no producer domain), so
    # that stays a physical-label task, not a correction.
    # Blocked: TTB COLA returns a CAPTCHA -> recorded 'not retrieved', explicitly
    # NOT 'not registered'. Not bypassed.
 "louis-liger-leblanc":["Louis Liger Leblanc"],
    # Roumier: the surname collision is WORSE than Liger's - 11 entities, 6 wine
    # producers in ONE village, 3 on ONE street (4 / 10 / 14 rue de Vergy).
    # !! The domain 'domaine-roumier.fr' belongs to Domaine LAURENT Roumier
    # (SIRET 38265498600019, per its own mentions legales), NOT the subject. The
    # most natural search string returns the WRONG producer. Attribution of the
    # two rows to DOMAINE G ROUMIER ET SES FILS (SIREN 778173427) is positively
    # supported but NOT EXCLUSIVE - Herve and Laurent publish no wine list - so it
    # is recorded as unresolved rather than folded.
    # !! canonical's producer string has no evidence path anywhere: the producer
    # site returns 'Georges & Christophe' 0 times; the LABEL (read off the visible
    # face of two official fiches) reads 'Domaine G. Roumier'; INSEE registers
    # 'DOMAINE G ROUMIER ET SES FILS'. Already baked into the producer id.
    # !! 'roumier-echezeaux' is a wine the estate has NEVER published - current
    # list 11 wines, archived 2006-2010 site the same 11, no Echezeaux in 26 years
    # of site history - yet canonical carries 0.35ha / Flagey-Echezeaux prose.
    # !! canonical's obp_note winemaking data contradicts the estate's own fiches,
    # INVERTEDLY: Bonnes-Mares new oak canonical 40-60% vs fiche 30%; Musigny
    # canonical 30-50% vs fiche 'Pas de futs neufs' (zero). Areas match to two
    # decimals, so the record LOOKS verified. CDX-26 family, in a display field
    # with no confidence check at all.
    # The white row's intake evidence was CORRECT - tested, not assumed. The
    # estate's own page: Corton-Charlemagne is 'le seul vin blanc du Domaine',
    # 0.2040 ha on the commune of PERNAND-VERGELESSES, made by the family since
    # 1968. Statutory kicker: Chambolle-Musigny is named in Corton-Charlemagne's
    # aire de proximite immediate, which is WHY a Chambolle house may make it.
    # !! _parts.label=null is CORRECT on BOTH rows, structurally: Bonnes-Mares'
    # two soils are vinified separately but assembled for bottling, and
    # Corton-Charlemagne is the only white. NO physical-label task - the opposite
    # of Batch 12's Bordeaux verdict. The test must be run per producer.
 "domaine-georges-et-christophe-roumier":["Domaine Georges & Christophe Roumier"],
    # Cheval Blanc - the batch's strongest dossier (~88%), and its best finding is
    # a METHOD finding. Absent from canonical = GAP (CDX-23), matcher correct; the
    # 10 whole-record substring hits are ALL producer='Bordeaux' vintage-guide
    # reference records, exactly the Batch 12 non-bottle class that Figeac hit.
    # The AOC-vs-classification confusion is settled by reading the PHYSICAL
    # LABEL, not by inference: at 10x on the estate's own per-vintage bottle
    # shots, the 2014 and 2018 faces carry 'St Emilion Grand Cru' (the AOC, in a
    # ribbon) AND '1er GRAND CRU CLASSE "A"' on a separate line in a different
    # typeface. The menu prints the first. INAO confirms 'Saint-Emilion' (decret
    # 1936, 53 hL/ha) and 'Saint-Emilion grand cru' (decret 1954, 46 hL/ha) are
    # two DISTINCT AOCs, not tiers of one.
    # The 2021 withdrawal does NOT reach back: arrete 29 oct 2012 lists Cheval
    # Blanc at distinction A 'a compter de la recolte 2012'; arrete 15 dec 2022
    # applies from recolte 2022 and abrogates it. Both bottles sit inside the
    # earlier window and both labels print the 'A'. Exact mirror of Figeac.
    # Neither row is separable - PROVED, not assumed: Le Petit Cheval's label ALSO
    # prints 'St Emilion Grand Cru' and its bottling line reads 'Mis en bouteille
    # au Chateau CHEVAL BLANC', so it matches the menu's producer string too;
    # 'petit cheval' returns 0 hits across all 704 rows in 3 spellings at both
    # layers; and for 2018 BOTH wines are labelled 14,5 deg, so alcohol cannot
    # split them either. Physical-label task per row; counted under
    # D-2026-08-04-02. One narrowing: the 2014 Petit Cheval blanc is out - the
    # estate calls it 'un Bordeaux blanc' and SEGC is red-only.
    # !! Agence Bio returns the OPPOSITE of what trade prose would say: the estate
    # IS registered (numeroBio 60268, Ecocert FR-BIO-01) but datePremierEngagement
    # is 2024-03-12 and the 20 certified productions are vegetables / fruit /
    # flowers / herbs - 'Raisin de cuve' and 'Vins de raisin' are ABSENT. Three
    # positive controls (Pontet-Canet, Palmer, Guiraud) return both. The
    # engagement covers the POLYCULTURE, not the vines, and touches neither
    # 2014 nor 2018.
    # !! CDX-30 SECOND FORM, needing no hidden layer: this estate uses no PDFs at
    # all, yet its own material gives FOUR different surfaces (39 / 39,5 / 42 /
    # 32,54 ha) and FIVE different parcel counts (51/52/55/56/59), and its undated
    # overview says CF 55% / Merlot 40% while the 2018 vintage census says Merlot
    # 48% > CF 47%. The general pages carry NO REFERENCE YEAR, so a reader cannot
    # reconcile them. Values need a BASIS YEAR and canonical has no field for one.
    # !! The statutory source itself has a copy-paste error: INAO's plain
    # 'Saint-Emilion' cahier des charges ch. VI cites the WRONG SIQO ('Saint-
    # Emilion grand cru'). Verified with two extractors AND a 110 dpi render.
    # A public-register class does not guarantee internal consistency.
    # Site-authenticity trap, IN-GROUP: 'chevalblanc.com' is LVMH's HOTEL brand
    # (Courchevel/Maldives, 266 'lvmh' occurrences). Same capital group as the
    # estate, which makes it more dangerous, not less. Not cited. 'LVMH' appears
    # 0 times in 109,806 chars of estate text, so the dossier does not write
    # 'LVMH-owned' - it names Arnault and Frere as the estate itself does.
 "chateau-cheval-blanc":["Cheval Blanc"],
    # FUTO: GAP (CDX-23), matcher correct; producer-exact 0 AND whole-record
    # substring 0 - the short-token false-positive risk did not materialise. Both
    # AVAs already exist in canonical as subregions (Oakville 10, Stags Leap
    # District 3), so promotion needs no new vocabulary.
    # !! CDX-15 RESOLVES A FIFTH WAY - the front label has NO PRODUCT VOCABULARY
    # AT ALL. Read at 1400px across 4 official bottle shots: the label carries
    # 'FUTO' and a two-digit vintage, nothing else. No Estate, no 5500, no
    # Oakville, no Stags Leap District, no Cabernet Sauvignon, no Napa Valley.
    # The two wines are distinguished ONLY BY METAL COLOUR (copper = 5500,
    # silver = Oakville, confirmed on two 2021 bottles side by side). The
    # 'is the word on the label' test that settled Ridge / Turley / Darioush /
    # Chappellet is INAPPLICABLE here - a fifth outcome by a fifth route.
    # 'Estate' is the back half of a SITE PROPER-NAME, and a public register
    # proves it independently: Fish Friendly Farming lists 'Futo Wines - Oakville
    # Estate' and 'Futo Wines - Stags Leap Estate' in different watersheds
    # (positive control 283/309 rows). !! Note the DIRECTION: the producer never
    # claims FFF - the exact inverse of Darioush, whose blanket claim the same
    # register refuted. Zero certification claims of any kind.
    # !! CDX-30 THIRD FORM: the producer DELETED ITS OWN PRIMARY DATA. Archived
    # /futo-5500/ and /futo-oakville/ carry per-vintage case counts and bottling
    # months; the current site reproduces the tasting notes VERBATIM but has
    # stripped those lines, and replaced the named founders (Tom and Kyle Futo)
    # with a corporate subject. Not PDF layers (Darioush), not undated-vs-dated
    # pages (Cheval Blanc), but LOSS ALONG THE TIME AXIS OF THE SAME URL. A
    # pipeline reading only the live site concludes 'production not published' -
    # wrongly.
    # Statutory: the 4.26 ASYMMETRY. One winery cannot be inside both Oakville
    # (9.134) and Stags Leap District (9.117), so 'Estate bottled' could be lawful
    # for the Oakville wine but not the 5500 absent a second bonded premises. NO
    # violation alleged - the estate never uses the term (0 hits) and the front
    # label has no 'Estate'. Unsettled because TTB is blocked.
    # Both rows resolve and clear 4.23(b): 2018 5500 = 92% CS / 8% Merlot, 447
    # cases, bottled July 2020; 2019 Oakville = 100% CS, 485 cases, April 2021.
    # !! 2019 is the FIRST vintage the Oakville wine was named 'Cabernet
    # Sauvignon' - 2004-2018 it was 'Oakville Estate Red Wine'. One vintage
    # earlier the menu's varietal designation would have been wrong.
    # Prior name of the property is OAKFORD VINEYARDS (not OVID), bought 2002.
    # Blocked: TTB COLA CAPTCHA-gated (F5/Shape 'bobcmn'), CA SOS Incapsula 403,
    # CA ABC unreachable -> legal entity, permit number and premises address all
    # UNKNOWN, and the '5500 = street number' hypothesis is UNVERIFIED
    # ('Silverado' 0 hits; contact is a P.O. Box). No inference substituted.
    # The estate publishes NO tech sheets at all (0 PDFs), proven by machine
    # search - so no cooperage/ageing/analytics exist to retrieve.
 "futo":["Futo"],
    # Joseph Phelps: intake evidence ACCURATE ('canonical キュヴェ 1 件' = measured
    # 1); matcher correct on BOTH rows, neither over- nor under-proposal.
    # !!!! Row 2 is the ROUMIER shape, not the Gonon shape - AND IT IS SYSTEMIC.
    # canonical's single record 'phelps-insignia' carries vintage '—': a CUVEE
    # record, not a bottle. Measured across the whole export: 328 OF 928 RECORDS
    # (35.3%) CARRY vintage '—', plus 88 NV; only 512 have a real vintage. So
    # Batch 12's '~130 records aren't bottles' is an UNDERCOUNT by ~2.5x. The
    # evidence string '保有: ゼロ件' is literally accurate but reads as 'one vintage
    # missing' when it actually means 'this cuvee has no vintage dimension'.
    # !! _parts.label=null on row 1 is CORRECT (tested): the wine genuinely has no
    # cuvee name - the label prints only brand + varietal + AVA. Same conclusion
    # as Roumier, opposite of Batch 12. No physical-label task; the 2022-specific
    # tech sheet resolves the row uniquely.
    # 'Proprietary Blend' IS CDX-15 and Insignia falls on the DOMINUS side - with
    # the estate's own stated REASON, which is better than Dominus gave: 2022
    # Insignia is 92% Cabernet Sauvignon, so a varietal designation was lawful
    # under 4.23(b) with 17 points to spare; the label prints 'RED WINE', never
    # 'Proprietary Blend'; and /story/ says verbatim that Joe chose the name to
    # 'emphasize the importance of blending as a determinant of quality over
    # varietal designation.'
    # !! 'ESTATE GROWN' on the label vs '21% Trusted grower fruit' on the same
    # PDF. 4.26(a)(2) requires ALL grapes from owned/controlled land for 'Estate
    # bottled', so the CS cannot qualify - and the estate prints the
    # NON-REGULATED term 'Estate Grown' instead. 4.26(d) quoted; NO illegality
    # asserted. Also the CS's named vineyards total only 79%, so the 85% Napa
    # Valley AVA rule (4.25(e)(3)(ii)) is NOT VERIFIABLE from producer material.
    # Insignia's six vineyards total 100%, all inside Napa Valley AVA - clean.
    # !! CDX-30 is a CLEAN NEGATIVE here - text extraction and 150dpi visible-face
    # rendering agree exactly on both PDFs, no hidden layers, and Insignia's
    # bottle photo shows 2022 matching the sheet. CDX-30 IS NOT A BASE RATE.
    # Ownership is the INVERSE of Cheval Blanc: 'LVMH' appears 8x, all inside the
    # estate's own announcement post (datePublished 2022-06-29); 'Moet Hennessy'
    # 19x of which 16 are the age-gate boilerplate; 'acquisi*' = 0. The only
    # permanent org-level trace is 'David Pearson - Maison President'. The 2022
    # harvest (reds picked Sept 9 - Oct 5 2022) fell entirely AFTER the
    # announcement; closing date NOT published. The estate's own Aug-29-2022 press
    # kit still says LVMH 0 times.
    # Registers ran BOTH directions and both worked: Napa Green member present
    # with 'certified winery' + 'climate smart', matching the estate's claim word
    # for word (164 members enumerated, positive control); FFF shows 7 Phelps
    # vineyards certified with acreages WHILE the estate's 143,732 chars say
    # 'Fish Friendly' 0 times, 'organic' 0, 'biodynamic' 0 - the exact inverse of
    # Darioush. FFF also calls Yountville Ranch biodynamic; the estate never does
    # - flagged as register-only, not adopted.
    # !! 'Yountville' AVA/vineyard-name COLLISION: 9.160 is an AVA, but Phelps's
    # 'Yountville' is a VINEYARD in Oak Knoll District (9.161), and FFF shows a
    # SECOND 'Yountville Vineyard' belonging to Domaine Chandon. Any pipeline
    # resolving that token as an AVA is always wrong for this producer.
    # 111 tech-sheet PDFs enumerated: Insignia 1974-2019 + 2021-2023, CS 1973-2019
    # + 2021-2022 - 2020 ABSENT from both, reason unpublished, not speculated on.
    # !! ToS/robots CONFLICT, new and unresolved: /terms/ forbids 'data mining,
    # robots' while robots.txt allows everything with Crawl-delay: 10 (honoured).
    # Quoted as data, never acted on. D-2026-08-06-12 covers Disallow, NOT a
    # ToS/robots.txt conflict -> FLAGGED FOR AKIO as a gap in that ruling.
 "joseph-phelps":["Joseph Phelps"],
    # Batch 18 (6 of 6 cleared - the first batch in the project's history with no
    # sub-bar dossier at the 2-bottle tier, and the second-best clear rate ever).
    # Researched as ONE FAMILY, two dossiers, per D-2026-08-07-02. Never split.
    # !! The pair was PREDICTED sub-bar by NEXT_ACTIONS.md and cleared anyway.
    # The single reason: TTB COLA opened with NO CAPTCHA and returned 6
    # certificates + 10 label images including the exact 2024 menu vintages.
    # !! CHAVIGNOL IS NOT AN APPELLATION - proved on 7 independent routes. The
    # in-force Sancerre CDC (decret 2011-1021) contains 'Chavignol' 0 times; the
    # only DGC is 'Val de Loire'. It is a lieu-dit cadastre inside commune
    # Sancerre. Both producers' physical labels print SANCERRE; Chavignol appears
    # only as 'VIGNERON A CHAVIGNOL'. INAO's only registered Chavignol
    # denomination is a GOAT CHEESE. So _parts.appellation='chavignol' on both
    # Pascal rows is wrong.
    # !! The menu has the two Monts Damnes forms EXACTLY BACKWARDS. Labels:
    # Pascal = 'Les Monts Damnes' (plural, with article); Francois = 'Monts
    # Damnes' (no article). The menu prints Pascal as 'Mont Damnes' - a singular
    # that exists on NEITHER label. Resolved by reading labels, not assuming.
    # !! The active legal person named PASCAL COTAT is run by someone who is not
    # a Cotat: SCEA SIREN 901332601 created 2021-07-01, the day after Pascal's
    # entreprise individuelle closed; RNE's current gerant is FLEURIET AYMERIC.
    # Date of the change NOT retrievable. Both OBP rows are 2024. Not interpreted.
    # CDX-43 reproduced hard: 61 'Cotat' legal persons nationwide, 11 in postcode
    # 18300 (one is a CAR GARAGE), 8 under NAF 01.21Z of which 4 are in CHABLIS.
    # Separation holds ONLY at SIRET.
    # Canonical absence is TOTAL: producer-equality 0, whole-record substring
    # 'cotat' 0. Abreu-shaped GAP, not forced into a register class.
    # Producer publishing absence PROVED: 16 domains RDAP'd (14 unregistered),
    # DNS, Archive CDX over 8 hosts. Batch-11 shape = 'domain held, never
    # published'. The North Berkeley importer pages contain hectares, the 1998
    # split and the farming method - every item both dossiers record as unknown.
    # Cached as IMPORTER_* and REFUSED, per rule 5 / Batch 8.
 "pascal-cotat":["Pascal Cotat"],
 "francois-cotat":["François Cotat"],
    # !! Row 1: the MENU is the defective side, a first for this series. The
    # estate's own bottle shot (600 dpi) and both tech sheets title the wine
    # 'Sonoma Coast Chardonnay'; 'Russian River Valley' appears in NO producer
    # source. Canonical is right, the menu is wrong. (2024 unverifiable, so not
    # asserted as absolute.) AVAs enumerated independently from the eCFR
    # structure API: RRV = 9.66, Sonoma Coast = 9.116; they OVERLAP, so 4.25(e)(4)
    # governs which name is lawful.
    # !! Both OBP rows are wines the estate ITSELF designates restaurant-channel,
    # verbatim in its tech sheets ('in order to be able to supply our restaurant
    # clients'). That is why they are absent from the public site and from all
    # 137 press pages. ABSENCE FROM A PRODUCER'S SITE IS NOT DISCONTINUATION -
    # new shape.
    # 'Hoyu: zero ken' is the ROUMIER shape: all 3 canonical Kistler records
    # carry vintage '-'. CDX-41's 328/928 = 35.3% independently re-measured and
    # CONFIRMED. Distinct producers = 383, NOT the intake string's 384.
    # CDX-40 positive check (unlike 3 of 6 in Batch 17): 'Kistler Vineyards' is
    # real on 5 paths. The front label prints only 'Kistler', so OBP's printed
    # form and canonical's are both right at different layers.
    # Row 2 label=null is a THIRD FACE, neither Batch 12 over-proposal nor
    # Promontory under-proposal: the estate supplies THREE evidenced candidates,
    # so unresolved is correct for a reason the matcher did not give. CDX-15
    # instance explicitly DECLINED - candidate 1 is unproven.
    # kistler-sonoma-coast-pn has zero evidence path across 5 routes while the
    # evidenced 'Russian River Valley Pinot Noir' is absent from canonical.
    # Canonical holds what has no evidence and lacks what does.
    # Farming: FFF proved negative WITH positive control (5 watersheds, 169
    # farms). USDA INTEGRITY = JS shell and CCOF = POST-only, so NO positive
    # control - nothing asserted in either direction on organic certification.
 "kistler-vineyards":["Kistler Vineyards"],
    # !! CANONICAL STILL HOLDS ZERO OREGON. Re-measured: 928 records = France 845
    # / USA 79 / Japan 4, and all 79 USA records are region='California'. Soter,
    # Willamette, Yamhill, Mineral Springs, Beacon Hill = 0 hits on BOTH
    # producer-equality and whole-record substring. Bergstrom's Batch 9 finding
    # holds. Promoting Soter is a REGION-VOCABULARY job, not a producer insert -
    # same shape as CDX-17 and Batch 14's missing Zinfandel grape category.
    # !! The menu's 'Yamhill-Carlton' contradicts the producer's own declaration:
    # the 2022 AND 2023 MSR tech sheets both state APPELLATION: Willamette
    # Valley. Yamhill-Carlton is where the VINEYARD sits. Soter has a DIFFERENT
    # wine that genuinely carries Yamhill-Carlton. Lawful either way (9.183 nests
    # inside 9.90, 85% met both ways); the estate elected the parent AVA.
    # !! 'Estates' is a COUNTER-EXAMPLE, not another CDX-15. It is printed on the
    # label (1400 dpi) and the estate calls it a SERIES of 4 wines. The plural
    # does real work: 2022 = 95% Eola-Amity Hills Estate + 5% Mineral Springs.
    # 3f-10 confirmed a 6th time - pattern existence still proves nothing.
    # !! Demeter holds Soter's certification under 'Mineral Springs Ranch', NOT
    # 'Soter' (185 members enumerated a-z, positive control passes). Searching
    # the brand name returns nothing and you conclude 'not certified' - wrongly.
    # CDX-43 in REGISTER form. Canonical has no field for registrant identity.
    # Registers split three ways: Demeter yes (other name), Salmon-Safe yes
    # (own name), LIVE absent from 284 enumerated members WHILE the estate claims
    # LIVE certification on every sheet. Recorded 'not listed', never 'not
    # certified'.
    # !! /founders/ on the producer's own domain is a VERBATIM Wine Spectator
    # reprint (self-declared byline) and /our-story/ is live Lorem ipsum.
    # PRODUCER DOMAIN != PRODUCER AUTHORSHIP - the mirror image of CDX-27.
    # Isolated as a non-producer source and used for nothing.
    # 'ESTATE GROWN' neck band + the estate's own 4.26(c) wording ('long-term
    # leases and grape contracts ... "Estate" controlled'). Statute quoted, NO
    # illegality asserted. Joseph Phelps precedent recurring in another state.
 "soter":["Soter"],
    # !! The three-way candidate resolved on DIRECT evidence, not circumstance.
    # The estate publishes its own L.V. release rule - 25 years after harvest for
    # Clos des Goisses - so a 2014 Long Vieillissement CANNOT EXIST in 2026
    # (canonical's L.V. is 1999). And the rose's official name is 'Juste Rose', a
    # word the menu does not print. The BLENDS-section argument is recorded as
    # circumstantial corroboration ONLY - the Batch 12 matcher defect was not
    # reproduced by hand.
    # !! Row 2's printed 'Grand Cru' is a MENU defect; canonical's 'Premier Cru'
    # is right. Proved by recovering the DELETED 2012 fiche from the Archive and
    # reading that vintage's own label at 600 dpi, with 1522 Blanc 2018's 'Grand
    # Cru' label as a control. INAO confirms at clause level: Mareuil-sur-Ay is
    # Premier Cru only, and the mention attaches to raisins RECOLTES - the Gaston
    # Chiquet rule (harvest commune, not producer address) firing again.
    # !! Canonical dosage wrong on BOTH rows - a 5TH CONSECUTIVE Champagne
    # producer after Billecart (19 items), Roederer, Laurent-Perrier and Krug.
    # House dosage is an invariant 4.25 g/L across every fiche 2008-2019;
    # canonical stores 3 g/L and 5 g/L. Grape splits wrong on both rows too
    # (65/35 vs 71/29; 80/20 vs 73/27), CdG ageing 7+ vs 'neuf ans'.
    # 'Extra Brut' verified all THREE ways - label (600 dpi), a numeric dosage in
    # the fiches, and the statutory 0-6 g/L band of Reg. (EU) 2019/33 Annex III.
    # The rare fully-correct menu field, and the contrast case to Krug.
    # V-2/V-3: L.V. re-releases the SAME base vintage 20-25 years later, so
    # producer x cuvee x vintage collides and degorgement state is a 4th key.
    # NOT written to REGISTER.md.
    # Farming - the Batch 10 rule fires: Agence Bio first engagement 2023-07-12,
    # scoped 'Preparation' ONLY, and HVE 2024-02-29. Both POSTDATE the 2012 and
    # 2014 harvests, so NOTHING is claimable in either direction for these
    # bottles. The estate itself writes it farms organically 'sans pour autant
    # entrer en conversion officielle'.
    # Ownership = complete Cheval Blanc-type silence: Lanson/BCC/Paillard =
    # 0 hits across 85 French pages / 380,485 chars. Established from the
    # register and the parent's own site instead.
    # CDX-43 fired twice: the natural search string returns a SIREN closed in
    # 1992, one digit off the real one.
 "philipponnat":["Philipponnat"],
    # !! THE exact / confidence 1.0 ROW IS WRONG, AND IT IS CANONICAL THAT IS
    # WRONG. lamy-concis-du-champs-2021 stores subregion 'Chassagne-Montrachet
    # Premier Cru'. Le Concis du Champs is a VILLAGE wine. Five routes agree: the
    # domaine's own range list (which has a SEPARATE premier cru heading holding
    # only Macherelles/Chaumees); its own front label at two vintages (2012,
    # 2016) with no '1er Cru' anywhere; INAO's Chassagne 1er cru climat table
    # ('Concis' = 0 hits, 4 positive controls present); and the DGFiP cadastre
    # (real lieu-dit, not classified). THE MENU IS CORRECT. Exactly the
    # Chantereves shape - and the record contradicts ITSELF, subregion saying
    # Premier Cru while classification says village.
    # !! AND THE SOURCE OF THE ERROR WAS TRACED TO THE IMPORTER'S BACK LABEL.
    # TTB COLA 15041001000094 (2015) carries a US back label reading '1ER CRU LE
    # CONCIS DU CHAMP / APPELLATION CHASSAGNE MONTRACHET 1er CRU CONTROLEE',
    # prepared by the importer. The domaine's OWN front label on the same wine
    # says village. THIRD measured instance of importer text winning inside
    # canonical - and the first proved with the physical label.
    # !! Row 2 is an UNREACHABLE RECORD, NOT A GAP. The domaine lists 'Derriere
    # chez Edouard' and 'Derriere chez Edouard Haute Densite' as SEPARATE items
    # under the same Saint-Aubin premier cru heading, both planted 2000, plus a
    # third red Vieilles Vignes. Same producer/appellation/rank/vintage; the only
    # axis is INSIDE the cuvee string. Recolte du Domaine shape, 2nd instance.
    # Treating it as a gap would create a duplicate (the Laurent-Perrier lesson).
    # 'Haute Densite' IS printed on the label (2019, COLA 26126001000834) and is
    # the COLA Fanciful Name. But the domaine NEVER states its own parcel's
    # density - the '~30,000 pieds/ha' is explicitly a HISTORICAL statement about
    # pre-phylloxera Burgundy. Not transferred to the parcel.
    # Spelling INVERTS the Niellon precedent: INAO writes 'Derriere Chez Edouard'
    # and the MENU matches INAO character-for-character, while the DOMAINE writes
    # lowercase 'chez'. Row 2's printed rank is correct (INAO's 30-climat list).
    # Proved absence, rule 7: ZERO PDFs across the domaine's entire archived
    # history. New Batch-11 shape - 'PUBLISHING REGRESSION': a data-rich
    # 2008-2024 site replaced in 2024-25 by a one-page brochure that DELETED all
    # parcel and vinification data. Recoverable only via Archive; base year <=2024.
    # robots.txt Disallow: /document/ honoured and NOT fetched - which is likely
    # where any distributable material sits, so the per-vintage absence is
    # inseparable from the directive (D-2026-08-06-12's price, 2nd instance).
    # Roumier form FIRED here: COLA approval dates lag label vintages by 3-7
    # years, so the 2019 label's 13% ABV and '1390 FLACONS RECOLTES' must NOT be
    # transferred to 2021.
 "domaine-hubert-lamy":["Domaine Hubert Lamy"],
    # Batch 19 (Phase 19) - Closing Mode. 4 of 6 cleared the bar.
    # Bollinger ~84% High: 'PN VZ15' - the '15' is a BASE YEAR, not a vintage
    # declaration (house verbatim "L'annee 2015 est le socle"; the house fiche's
    # own field is named 'Base wine:'; no 4-digit year on the label; control =
    # 'La Cote aux Enfants' which DOES print 2012). canonical already models it
    # as 'NV (Base: 2019)' - a data gap, not a schema gap.
    # Bereche ~74% Medium-High: canonical's TWO 'Rive Gauche' cuvees are ONE
    # wine split into two strings ('blanc de noirs' occurs once in all house
    # text, inside a critic quote). 'Rilly-la-Montagne' page is HTTP 200 but
    # UNLINKED - absent from the grid, the sitemap and the 2026 Livret.
    # Colgin ~78% Medium-High: absent from canonical entirely (Abreu/Soter
    # shape). Both labels read 'NAPA VALLEY RED WINE'; COLA field 10 GRAPE
    # VARIETAL = 'N/A' on all six winery-filed COLAs. 'Proprietary Blend' is
    # the MENU's word - 12 rows across 8 producers.
    # Dunn ~76% Medium-High: the estate's own words, in two captures 7 years
    # apart - "Dunn Vineyards produces two labels, Howell Mountain and Napa
    # Valley." cuvee/cuvee = 0 across 164,431 chars. _parts.label = null is
    # CORRECT. The Ark precedent INVERTS here: the Howell label prints BOTH
    # names, the Napa label prints only Napa Valley.
    # Barthod ~45% SUB-BAR, absence proved on 7 routes with positive controls.
    # Denis Bachelet ~55% SUB-BAR, absence proved; and its row 1 'exact'/1.0 is
    # unsupported - there is no AOC called 'Cote de Nuits'.
 "bollinger":["Bollinger"],
 "bereche-et-fils":["Bérêche et Fils"],
 "colgin":["Colgin"],
 "dunn-vineyards":["Dunn"],
 "domaine-ghislaine-barthod":["Domaine Ghislaine Barthod"],
 "domaine-denis-bachelet":["Domaine Denis Bachelet"],
    # Batch 20. Selection rule changed: bottle-count tier ordering RETIRED
    # (D-2026-08-08-04). Selection is now official-source availability x profile
    # mixing x producer completion only. Batch stopped at 2 of 6 by a monthly
    # spend limit, NOT by any research finding - both dossiers were fully
    # written to disk before the stop and both clear the bar.
 "leclerc-briant":["Leclerc Briant"],
 "marc-hebrart":["Marc Hébrart"],
    # Batch 21. Resumed Batch 20's four unwritten producers unchanged (the stop
    # had been financial, not a research finding), plus two added from the
    # 1-bottle tail on D-2026-08-08-04's rule: institutional evidence
    # availability x profile mixing x producer completion. 6 of 6 written,
    # 5 of 6 cleared. The 1-bottle tail test is now MEASURED and the tail did
    # NOT behave worse than the 2-bottle tier: all four 1-bottle producers
    # cleared (82-86%), and the single sub-bar dossier holds TWO bottles.
    # Source depth tracks institutional coverage, not bottle count.
 "hudson":["Hudson"],
 "sylvain-cathiard":["Sylvain Cathiard"],
 "domaine-zind-humbrecht":["Domaine Zind-Humbrecht"],
 "domaine-william-fevre":["Domaine William Fèvre"],
 "pommery":["Pommery"],
 "chateau-rieussec":["Rieussec"],
    # Batch 22 -- selected purely on institutional evidence availability,
    # official producer-authored evidence, profile mixing and producer
    # completion. Bottle count was NOT a criterion (D-2026-08-08-04, and
    # vindicated by measurement in Batch 21). Two producers were named in
    # advance as expected failures; one of them cleared. See D-2026-08-08-08.
 "opus-one":["Opus One"],
 "jamet":["Jamet"],
 "chateau-la-conseillante":["La Conseillante"],
 "ulysse-collin":["Ulysse Collin"],
    # slug is `leroy`, not `domaine-leroy`: which Leroy entity bottled the
    # Fixin 2009 was the dossier's central question. The matcher normalised the
    # bare string `Leroy` to `Domaine Leroy`; canonical's counterpart record
    # sits under `Maison Leroy`. The OBP row keys on the matcher's value.
 "leroy":["Domaine Leroy"],
 "domaine-coche-dury":["Domaine Coche-Dury"],
    # Batch 23 -- Closing Mode. Selection order set by Akio for this phase:
    # (1) official producer-authored evidence, (2) former first-party archive
    # availability, (3) institutional publisher availability, (4) profile
    # mixing, (5) producer completion. Bottle count permanently ignored
    # (D-2026-08-08-04). Every producer got the D-2026-08-08-09 Internet
    # Archive probe as step 0, BEFORE any writing. Two slots were pairs
    # decided by that probe: Georges Laval beat Emmanuel Brochet 742
    # recoverable first-party URLs to 3; Cecile Tremblay beat Jean-Luc & Eric
    # Burguet 32 URLs straddling the menu vintages to 3 on a single day two
    # decades after them. Emmanuel Brochet and Jean-Luc & Eric Burguet
    # therefore remain UNWRITTEN and carry forward. 5 of 6 cleared the bar.
 "champy":["Champy"],
 "georges-laval":["Georges Laval"],
 "beaurenard":["Beaurenard"],
 "pascal-jolivet":["Pascal Jolivet"],
 "cecile-tremblay":["Cécile Tremblay"],
    # sub-bar at 66%, and the cap was NOT a research failure: the site's ToS
    # forbids automated retrieval while robots.txt permits it (CDX-45), so 253
    # URLs were declined. Farming/Location/Identity are strong; Winemaking and
    # Style are what the ToS took. See D-2026-08-08-XX (Batch 23 close-out).
 "antica-terra":["Antica Terra"],
    # Batch 24 -- Closing Mode, eighth batch. Selection order unchanged and set
    # by Akio: (1) official producer-authored evidence, (2) former first-party
    # archive availability, (3) institutional publisher availability,
    # (4) profile mixing, (5) producer completion; bottle count permanently
    # ignored (D-2026-08-08-04). The two producers Batch 23's probe deselected
    # -- Emmanuel Brochet and Jean-Luc & Eric Burguet -- were written here on
    # Akio's explicit approval, and BOTH cleared the bar, which falsifies the
    # probe's use as a *rejection* instrument (it ranks recoverability, it does
    # not predict the ceiling). Before Burguet was researched, CDX-130 was
    # documented only, on instruction: no implementation, no canonical write,
    # no matcher change. 5 of 6 cleared; Marcel Juge is sub-bar at 66% because
    # the producer's first-party layer does not exist at all.
 "emmanuel-brochet":["Emmanuel Brochet"],
 "jean-luc-et-eric-burguet":["Jean-Luc & Eric Burguet"],
 "suenen":["Suenen"],
 "david-leclapart":["David Léclapart"],
 "a-margaine":["A. Margaine"],
    # Sub-bar at 66%: the registry closed the identity (SIREN 324296920,
    # 1982-04-08 -> 2017-12-31, so both menu vintages fall INSIDE the entity's
    # life) but no producer-authored layer has ever existed, so Farming and
    # Important Cuvees cap the dossier. Counted, and recorded as sub-bar.
 "marcel-juge":["Marcel Juge"],
    # ---- Batch 25 (2026-08-08). Ninth batch of Research Layer Closing Mode.
    # Akio approved Phase 25 with Research as the ONLY execution priority and
    # CDX-45 / CDX-135-136 / Restaurant Beta all explicitly deferred. Selection
    # order unchanged: (1) producer-authored evidence, (2) former first-party
    # archive availability, (3) institutional publisher availability,
    # (4) profile mixing, (5) producer completion; bottle count ignored
    # (D-2026-08-08-04). Archive probe used for ORDERING ONLY (D-2026-08-08-14).
    # 6 of 6 cleared the bar -- the first clean sweep of the Closing Mode.
    #
    # H. Goutorbe: CDX-135/CDX-136 reproduced on a SECOND producer. Menu prints
    # 'Grand Cru Brut' in section SPECIAL CLUB with label=null; canonical's
    # classification 'Grand Cru Brut Special Club' contains it as a subset. 2012
    # EXISTS and was missed; 2015 is genuinely absent -- same match_state,
    # opposite correct handling. Club Tresors names 'Champagne Henri Goutorbe a
    # Ay' among the 20 Clubmen of the 2012 Special Club. CDX-129 at its sharpest:
    # the eponymous entity HENRI GOUTORBE (SIREN 780358420) closed 2009-02-01,
    # three years BEFORE the 2012 harvest; the maker is CHAMPAGNE GOUTORBE PERE
    # ET FILS. Canonical's grapes 80/20 contradicted by three independent layers
    # (all 70/30). Diacritic trap: the CDC spells the commune 'Ay'; searching
    # 'Ay-with-trema' returns 0 and inverts the truth (sibling of CDX-132).
 "h-goutorbe":["H. Goutorbe"],
    # Domaine Mie Ikeno: first JAPANESE producer in this workstream; the dossier
    # carries a reusable France->Japan control set (NTA licence list, GI Yamanashi
    # notification, the fruit-wine labelling standard, houjin-bangou, organic JAS,
    # prefectural union) for Aruga / Chateau Mars. BOTH rows exist in canonical and
    # both were dropped -- Chardonnay matches on classification, Merlot on
    # subregion, both verbatim menu strings; neither row is genuinely absent.
    # Canonical's "never exported" is FALSE and would print on a New York wine
    # list: the producer publishes /restaurantinfo listing 9 NY restaurants
    # (2024-12-01), Paris 2026-04, MoMA 2026-07. Merlot record's prose is
    # byte-identical to the Chardonnay's (CDX-146). Winemaker's name misspelled in
    # obp_note. Archive bracketed the vintage exactly: the 2020 product pages
    # survive at ~47 KB with TECHNICAL NOTES; the live equivalents are 525-555 B
    # login shells.
 "domaine-mie-ikeno":["Domaine Mie Ikeno"],
    # Alex Moreau: CDX-87 live -- canonical holds ONLY 'Bernard Moreau et Fils',
    # and the menu carries a Bourgogne blanc from EACH Moreau. Register kept them
    # separate without asserting kinship: SIREN 420075160 (01.21Z, active, NO
    # enseigne) vs 443328042 (46.34Z, enseigne BERNARD MOREAU ET FILS, closed
    # 2023-05-02 = BEFORE the 2023 harvest, CDX-129), same gerant, same two
    # addresses in the same order. Producer voice = 0 URLs; all three permitted
    # domain-derivation routes closed; name permutation 0/10 and twice returned
    # real unrelated businesses. CDX-135 ruled out by measurement: canonical has
    # NO source_section field at all (0/928). Cleared at 72% on the "do not say"
    # list, with Winemaking 15% / Style 0% unpadded.
 "alex-moreau":["Alex Moreau"],
    # Domaine Petitot: selected BECAUSE both rows matched exact 1.0. Verdict --
    # the match is correct and the content underneath is wrong (clean CDX-146):
    # the 2022 record carries the 2020 vintage's prose byte-identical, the two
    # records disagree on classification for one wine, aging contradicts the
    # producer on both numbers, and the siege is CORGOLOIN not Nuits-Saint-Georges.
    # Wine proved to be Nuits-Saint-Georges "Les Poisets", 0.97 ha, VILLAGE, not
    # premier cru. New trap: the root URL 500s (Laravel) while /fr and /en serve
    # 40 KB -- and the BIVB fiche links the broken root. Never call a site dead
    # from / alone.
 "domaine-petitot":["Domaine Petitot"],
    # Crete Chamberlin: the only producer of the batch absent from canonical
    # entirely; verified across ALL fields (chamberlin/quintile/eclipsis = 0), so
    # both unresolved/0.0 are CORRECT matcher output and no fix is owed. A THIRD
    # type of thin voice -- not Brochet (never spoke), not Leclapart (declined):
    # the site is live with an age gate and a contact form and has read
    # '- SITE EN COURS DE CREATION -' unchanged from 2022-01-11 to today.
    # Probe does NOT bracket the vintages (domain registered 2020-12-03, after
    # both) and the dossier cleared anyway -- D-2026-08-08-14 holding for a
    # second time. HVE 2023-06-02 attaches to NEITHER bottle.
 "crete-chamberlin":["Crété Chamberlin"],
    # Frederic Leprince: the second exact-1.0 pair, and the more serious one.
    # leprince-garenne-2022's prose is about Volnay, Pinot Noir and 2020 on a 2022
    # WHITE Puligny record -- wrong on all four axes. And the menu's 'Volnay
    # Premier Cru' is WRONG while canonical's 'Volnay Village' is right: the
    # homologated CDC's 28 premier cru climats include neither lieu-dit the
    # producer names. He is a negociant-eleveur (46.34Z; no 01.21Z Leprince exists
    # in Burgundy), and the EI that held both harvests closed 2023-01-01.
    # 1 declined URL (Instagram) and the cost is measurable: the site froze in
    # April 2021, so it is the only live producer voice -- Leclapart's shape,
    # proven by measurement. ToS-vs-quotation counterfactual measured: honouring
    # the reproduction ban strictly drops the dossier 79% -> ~45%. FOR AKIO.
 "frederic-leprince":["Frédéric Leprince"],
    # ------------------------------------------------------------------
    # Batch 26. Ten producers written, nine over the bar - the largest batch in
    # the workstream. Composition is the one sub-bar dossier (41%), and the
    # cause is structural rather than a search failure: the US registers key on
    # LEGAL ENTITY and BONDED PREMISES, not on brand, so a producer with no TTB
    # licence of its own (i.e. made at someone else's premises) is invisible to
    # every register that identifies a producer. TTB 18,054 / OLCC 22,417 /
    # Oregon SoS 1,570,523 / two AVA grower bodies / INSEE-RNE all returned 0
    # with the positive control alive in each. Counted per D-2026-08-04-02.
 "gatinois":["Gatinois"],
 "mouzon-leroux":["Mouzon-Leroux"],
 "jean-velut":["Jean Velut"],
 "aruga":["Aruga"],
 "chateau-mars":["Château Mars"],
 "cedric-bouchard":["Cédric Bouchard"],
 "guilbert-gillet":["Guilbert Gillet"],
 "antoine-bouvet":["Antoine Bouvet"],
 "marie-noelle-ledru":["Marie-Noëlle Ledru"],
 "composition":["Composition"],
    # ------------------------------------------------------------------
    # Batch 27 - the closure batch. The remaining 26 producers, all single-bottle.
    #
    # Charles Dufour counts BOTH menu keys against ONE dossier, and the reason is
    # the opposite of the Famille Mousse precedent: there, two printed names were
    # proved to be one house by a single SIRET. Here the same test was run and
    # came back NEGATIVE. 'Charles Dufour' is SAS LES VINS DU 7 (SIREN 519991012,
    # numeroBio 100334); 'Charles Dufour / Francoise Martinot' is SAS DOMAINE
    # FRANCOISE MARTINOT (SIREN 520000977, numeroBio 104757) - separate SIRENs,
    # separate Ecocert certificates, separate VAT, neighbouring addresses on the
    # same street in Landreville. One FAMILY, two registered and separately
    # certified entities; Charles Dufour is President of the first and Directeur
    # General of the second. They are NOT merged in canonical and must not be:
    # a name-collapse here destroys a $280 and a $560 wine, the CDX-211 shape.
    # The single dossier documents both entities and both rows, which is what
    # D-2026-08-04-02 measures ("a sommelier can speak to the row without
    # lying"). The multi-name mapping follows the joseph-drouhin precedent.
    # !! Criterion 1 caveat: this is 1 dossier covering 2 distinct legal
    # producers, so dossier count and producer-key count diverge by one here.
 "charles-dufour":["Charles Dufour","Charles Dufour / Françoise Martinot"],
    # Dhondt-Grellet: the institutional outbound link — permitted authenticity
    # route (1) — pointed at a HIJACKED domain. vignerons-independants-champagne
    # still publishes dhondt-grellet.com; RDAP shows it re-registered 2018-02-04
    # at GMO/Onamae (Japan), now serving a Japanese real-estate leaseback site.
    # Archive CDX shows three tenants on one domain with zero captures across
    # the 2017-2018 drop window. Route (1) is necessary and NOT sufficient: it
    # must be conjoined with a registration-date check. The 2012-2016 archive
    # layer IS authenticated (printed siege + phone match SIRENE and the
    # institutional fiche), so the dossier's primary layer is archive-only.
 "dhondt-grellet":["Dhondt-Grellet"],
    # Benoit Dehu: the producer's only authenticated domain went to registrar
    # `client hold` on 2026-08-06, three days before the dossier was written, and
    # does not resolve. Authenticity still closed via two permitted routes (the
    # Comite Champagne directory link and the contact@ address inside the
    # Association des Champagnes Biologiques fiche), but route (3) cannot close
    # because .com redacts the registrant. 🔴 The CDX-45 tally must NOT absorb
    # this as a "$0, unrestricted siblings" data point: 0 URLs were declined and
    # the coverage loss is nonetheless total, because the cause is domain expiry
    # rather than a robots restriction. Different mechanism, different lesson.
 "benoit-dehu":["Benoît Déhu"],
    # Vincent Bernard: a true GAP, settled mechanically - 0 of 928 at every one
    # of the five loci (producer / classification / subregion / name / id), with
    # the near-hits (Bernard Moreau et Fils, Vincent Paindavoine, Domaine Le
    # Petit Saint Vincent) explicitly ruled out. This key is therefore the RAW
    # MENU STRING: proposed_canonical_producer is null on this row.
    # 🔴 SUB-BAR at ~60%, and counted anyway per D-2026-08-04-02. The reason it
    # is sub-bar is not a search failure: the authenticated house
    # (SIREN 343868931, Tours-sur-Marne) calls itself vigneron-cooperateur and
    # publishes exactly three NV premier cru cuvees, while `Grand Cru`,
    # `Extra Brut`, `Blanc de Noirs`, `millesime` and `2020` appear NOWHERE in
    # its 39-URL live sitemap or 79-URL Archive history. The house->bottle link
    # is NOT closed and the dossier declines to assert it in either direction.
    # The only primary trace of the bottle is TTB COLA 25199001000385.
 "vincent-bernard":["Vincent Bernard"],
    # Bernard Moreau et Fils: NOT a GAP - canonical holds the matching record
    # (moreau-bourgogne-blanc-2020) and the row is still cuvee_state unresolved.
    # CDX-257: every intake row whose source_wine_raw is exactly `Bourgogne` is
    # unresolved (0/4) and 2 of the 4 had an available canonical record. The
    # parser is CORRECT - the menu product_name is literally empty - and the
    # fallback from appellation to cuvee simply never fires. Localised to
    # `_parts.label == null`; the Simon Bize control with a non-null label
    # resolves exact. Matcher code not read.
    # !! No vine-growing entity of this name exists in CP 21190: the only
    # registered match is SIREN 443328042 BERNARD MOREAU ET SES FILS, NAF 46.34Z
    # (beverage WHOLESALE, not viticulture), dissolved 2023-05-02. 16 Moreau
    # entities in 21190 and 7 BIVB Moreau fiches ruled out on NAF + commune.
    # 🔴 `Moreau` must never be used as an alias or normalisation key.
 "bernard-moreau-et-fils":["Bernard Moreau et Fils"],
    # Eric Forest: a GAP, proved 7 ways (0 at every locus over 928), and the row
    # cannot be tied to any wine the producer makes. He publishes 8 cuvees and
    # NONE is a Bourgogne Blanc; `Bourgogne Blanc` is 0 across 7 channels
    # including a 2023-01 Archive capture inside the vintage period. That zero is
    # validated the way a facet must be: the SAME ODG page prints `Bourgogne
    # Blanc` for two OTHER producers, so the vocabulary exists and the absence is
    # real. Physical-label task raised; no cuvee inferred. Counted per
    # D-2026-08-04-02 - the dossier lets staff speak to the row without lying,
    # and its top must-not-say is precisely that the wine cannot be identified.
    # !! The 2023 vintage was made by a legal entity that no longer exists:
    # SIREN 428188767 (EI, 1999-11-11) closed 2025-07-31, replaced by SIREN
    # 989552989 created 2025-07-22, same gerant. Both SIRETs queried.
 "eric-forest":["Eric Forest"],
    # Domaine Francois Raveneau: the batch's cleanest exact/1.0 audit - 0 fields
    # contradicted, 8 supported, 3 semantic drift, 1 unverifiable. The join IS
    # correct. And the record is still a SKELETON: 15 fields, no description /
    # tasting / obp_note / terroir / drinking_window and NOT EVEN `grapes`, a
    # value the Chablis CDC fixes absolutely (Chardonnay B only) and the producer
    # prints on all 11 cuvees. 🔴 The one field the matcher scored vintage:exact
    # on (2021) is the ONLY field no primary source could confirm this session.
    # Second counter-example after Jean Velut, and a sharper one: correctness of
    # the JOIN and presence of CONTENT are fully independent axes.
 "domaine-francois-raveneau":["Domaine François Raveneau"],
    # Michelot: identity resolves at BRAND level and NOT at legal-entity level
    # for the 2016 vintage, and the dossier says so instead of choosing. Seven
    # Michelot entities exist in commune 21412 (facet proven) plus eight more in
    # the Cote-d'Or under vine-growing NAF. Dated against 2016: MESTRE MICHELOT
    # was created 2017-07-26 (AFTER the vintage) and ODILE MESTRE (MICHELOT)'s
    # vine-growing etablissement closed 2015-12-31 (BEFORE the harvest), leaving
    # a 19-month registered gap across the 2016 harvest on the grower side that
    # the registers do not close. DOMAINE CHANTAL MICHELOT could not be
    # positively excluded. Brand/vinification attributed to SARL MICHELOT
    # (SIREN 489034413, 31 rue de la Velle); the 2016 GROWER is left unnamed and
    # a physical-label task raised whose decisive test is the postal number on
    # the back label: 31 vs 33 rue de la Velle.
    # 🔴 `Michelot` must never be an alias key - the same menu carries
    # Lignier-Michelot on 3 rows; a substring rule collapses 2 producers /
    # 2 communes / 4 rows.
 "michelot":["Michelot"],
    # Pierre Morey: the domaine/negociant ambiguity RESOLVES on the producer's
    # own signed layer, but only for this climat. Meursault Perrieres 1er cru is
    # the ONLY Meursault 1er cru on the Domaine Pierre Morey side (17 domaine vs
    # 36 Maison Morey-Blanc items); every other Meursault 1er - Charmes,
    # Genevrieres, Boucheres, Gouttes d'Or, Poruzots - is Morey-Blanc. That
    # matters because they are different legal persons with different organic
    # histories: Domaine SIREN 398077834 engaged 1998-07-16, Morey-Blanc SIREN
    # 384800736 engaged 2010-02-03. BOTH predate the 2022 harvest, so the organic
    # claim survives the vintage test here - the first producer this batch where
    # it does. Physical-label task still raised (31 vs 13 rue: `9 rue Comte
    # Lafon` vs `13 rue Pierre Mouchoux`).
    # 🔴 The surname trap reproduces at FULL-NAME length: full-string
    # `pierre morey` over 928 records = 1 hit, 100% false, living in
    # description_en of a Remi Jobard record as a QUOTATION of the man. The
    # discriminator is the FIELD, not the token length. GAP, not a miss.
 "pierre-morey":["Pierre Morey"],
    # Anne-Claude Leflaive: 🔴 the MENU NAMES A PERSON WHO DIED 2015-04-06 in the
    # producer slot of a 2022 wine. INSEE deaths register (matchID), positive
    # control alive. The 2022 vintage was made by SOCIETE CIVILE D'EXPLOITATION
    # CLAU DE NELL, SIREN 504451154, created 2008-05-23, never closed. No primary
    # or institutional source uses the person's name as the producer (0 of 9).
    # The Leflaive trap is settled on registers ONLY: zero shared SIREN, siege,
    # NAF or dirigeant with Domaine Leflaive (778245316) / Domaines Leflaive
    # (490715836) / Olivier Leflaive Freres (332160092) / Leflaive SAS
    # (884378621). `?q=LEFLAIVE` returns 116 legal entities - the substring
    # hazard measured. Canonical GAP: 0 over 5 loci and 0 over 11 prose fields.
    # 🔴 Floor-critical: the appellation of this cuvee is VINTAGE-DEPENDENT
    # (IGP Chenin -> IGP Val de Loire -> AOC Anjou); the 2022 row is AOC Anjou.
 "anne-claude-leflaive":["Anne-Claude Leflaive"],
    # Domaine Hudelot-Noellat: 🔴 THE MENU IS RIGHT AND CANONICAL IS WRONG, and
    # the matcher reached "no identification basis" by using the ONLY field that
    # is wrong. Candidate hudelot-noellat-le-charme-2014 matches the row on 5 of
    # 6 loci - producer (alias), vintage `2014` BYTE-IDENTICAL, classification
    # `Chambolle-Musigny Premier Cru` BYTE-IDENTICAL to _parts.printed_rest,
    # subregion, colour. The sixth, `name` = "Le Charme", appears 0 times in the
    # producer's entire published corpus (site HTML 0 / app.js 149,676 chars 0 /
    # official fiche PDF 0), while producer, INAO register and menu all say
    # `Les Charmes`.
    # ⚠️ The fix is NOT "match on classification": hudelot-baillet-charmes is a
    # DIFFERENT registered company in the same commune with a byte-identical
    # classification. Only producer AND vintage AND classification separate them.
 "domaine-hudelot-noellat":["Domaine Hudelot-Noëllat"],
    # Domaine Arlaud: the two axes came apart in the OPPOSITE direction from the
    # Raveneau case. The exact/1.0 JOIN is correct (9 identity/classification
    # fields supported, 0 contradicted, `Les Sentiers` verified against the
    # HOMOLOGATED CDC decret 2011-1545). But the CONTENT is worse than a
    # skeleton: 17 fields present / 13 missing including `grapes` and `farming`,
    # and the only prose fields present - description / description_en - are
    # MD5 BYTE-IDENTICAL to arlaud-gevrey-chambertin-2023 and describe a Gevrey
    # village blend of La Justice + Les Seuvrees. The record contradicts its own
    # classification. Raveneau was "right and empty"; this is "right and carrying
    # ANOTHER WINE'S TEXT".
    # C-2 is escalated as a NON-DUPLICATE guard: `Domaine Arlaud` vs `Cyprien
    # Arlaud` are two SIRENs (418411518 / 803273424), different NAF, only one in
    # Agence Bio. Recorded to PREVENT a future merge.
 "domaine-arlaud":["Domaine Arlaud"],
    # Claude Dugat: a THIRD exact/1.0 failure shape - not an empty skeleton and
    # not another wine's text, but mixed content: 9 supported / 7 unsupported /
    # 4 CONTRADICTED, with canonical's headline claim contradicted by INAO's own
    # documents. Canonical says Griotte-Chambertin is "Gevrey's smallest grand
    # cru (2.7ha)"; across all nine Gevrey grand cru CDCs of the same generation
    # Griotte is "un peu plus de 2,50 hectares" while MAZOYERES-CHAMBERTIN is
    # "pres de 2 hectares". Griotte is NOT the smallest and `2.7 ha` appears in
    # no primary source reached. 🔴 INAO also derives the toponym from Burgundian
    # « cras » / « criot » = VERY STONY GROUND, not from the sour cherry - which
    # kills the standard floor patter canonical encodes. Both are must-not-say.
    # Physical-label task: the CDC permits no lieu-dit or cuvee sub-denomination,
    # _parts.label is null, the producer publishes nothing, and LA GIBRYOTTE
    # (SIREN 449156512, gerante Laetitia Dugat) is registered at the SAME address
    # and could not be ruled out as the commercial channel.
 "claude-dugat":["Claude Dugat"],
    # Domaine Fourrier: 🔴 SUB-BAR at ~65%, counted per D-2026-08-04-02, and the
    # absence is proved rather than assumed - the dossier contains ZERO ✅ lines
    # because no producer-authored layer exists at all. Both plausible domains
    # are parked squats registered AFTER the vintage (domaine-fourrier.com
    # 2024-05-19, domainefourrier.com 2021-03-29). Domain guessing now 0-for-42.
    # 🔴 The crux row is a true canonical GAP and the obvious fix is the
    # measured-dangerous one: `champeaux` is 0 across all five loci, yet the
    # full-field scan finds it 3x - ALL THREE in English prose fields of a
    # DIFFERENT producer (mortet-gevrey-mes-cinq-terroirs-2023). Extending
    # matching over prose would bind this Fourrier 2018 $1,200 row to a Denis
    # Mortet 2023 VILLAGE record. Independent new pair confirming CDX-135/-211.
 "domaine-fourrier":["Domaine Fourrier"],
    # Domaine Dugat-Py: canonical DOES hold a serviceable record
    # (dugat-py-vv-2021, classification and subregion byte-identical to the
    # printed `Gevrey-Chambertin`, vintage 2021) - and firing the
    # appellation->cuvee fallback would still be WRONG. The producer bottles
    # THREE village-level Gevrey cuvees (Cuvee Coeur de Roy TVV / Les Evocelles
    # TVV / Vieilles Vignes), confirmed by a 2021-09-24 Archive capture inside
    # the vintage year and by three separate TTB COLA approvals. The fallback
    # would be a 1-in-3 guess. 🔴 CDX-340: the fix must be GATED on the producer
    # bottling exactly one wine at that appellation level.
    # 🔴 CDX-339 corrects CDX-257 as the orchestrator relayed it: over all 704
    # rows there are 161 bare-appellation rows, cuvee_state exact on 84 and
    # unresolved on only 76. The hard population - bare appellation AND
    # unresolved AND canonical holds a producer+appellation+vintage match - is
    # exactly 9 rows. The defect is real; its universality was not.
 "domaine-dugat-py":["Domaine Dugat-Py"],
    # Domaine Marc Roy: JOIN right / CONTENT wrong, and the one substantive
    # field is the false one. All 5 loci converge on marc-roy-la-justice-2022
    # with no dispersion. The record has 15 fields, no grapes/description/
    # tasting, and its single substantive geographic claim - subregion
    # "Gevrey-Chambertin Premier Cru" - is CONTRADICTED by the CDC: the premier
    # cru climat table has 26 entries and La Justice is not among them
    # (`justice` = 0 across the whole document with all three false-zero causes
    # varied; control `Gevrey-Chambertin` = 22). A $430 village row is presented
    # internally as premier cru, and that one false field is effectively the
    # record's entire content.
    # ✅ The named `La Justice` cross-producer hazard was checked and is NOT a
    # false-positive case: the 2 other-producer hits are genuine Arlaud prose
    # describing their village blend. All 5 cross-producer hits are PROSE, zero
    # in name/id/classification/producer - the field decomposition is decisive.
 "domaine-marc-roy":["Domaine Marc Roy"],
    # Domaine Robert Groffier: JOIN clean (all 5 loci converge on one record,
    # zero competing candidates, real vintage "2017", 31 fields incl. grapes),
    # CONTENT mixed 9 supported / 9 unsupported / 3 contradicted - and the
    # pattern is STRUCTURED: everything deducible from the AOC decree is right,
    # almost everything producer-specific is unsourced. `subregion:
    # Chambolle-Musigny` is contradicted - registered siege and producer both
    # say MOREY-SAINT-DENIS.
    # 🔴 The row is UNSEPARABLE and the failure is on the MENU side: the producer
    # lists TWO wines both called `Bonnes-Mares Grand Cru` (regular 300 bottles;
    # Prestige « Les Terres Blanches » 1-2 pieces, separate keys in the site's
    # own data), while the homologated CDC (decret 2011-1685) MANDATES `grand
    # cru` on the label at XII.2 and provides NO sub-denominations at II. The
    # printed string is the legal minimum and carries zero cuvee information.
    # Price does not discriminate. Physical-label task raised.
 "domaine-robert-groffier":["Domaine Robert Groffier"],
    # Clinet: GAP (0 at every locus over 928, presence measured first). The
    # second wine is `Fleur de Clinet` and the producer's own shop states it has
    # been "Second Vin de la propriete, depuis le millesime 2016" - so it ALREADY
    # EXISTED for the 2017 vintage on this row. The name appears NOWHERE in
    # THESEUS: 0 of 704 OBP rows, 0 of 928 canonical records. The group sells
    # four different Pomerol wines and TTB COLA holds >=20 FLEUR DE CLINET
    # approvals from 2011, six of them 2018-dated (control alive). Row counted
    # per D-2026-08-04-02 / D-2026-08-06-04; physical-label task raised, and the
    # grand vin vs second wine question was NOT guessed.
    # ⚠️ The two official domains are published by the NEGOCE (GROUPE CLINET
    # SIREN 450300884, 46.34Z), not by the viticultural CHATEAU CLINET
    # (333633311, 01.21Z) - same two gerants. Entities were excluded on human
    # control and etat, NEVER on NAF. Authenticity closed on the printed SIRET,
    # not RDAP, whose registrant is redacted.
 "clinet":["Clinet"],
    # Evangile (Chateau L'Evangile): GAP - 0 at all five loci over 928, with
    # locus PRESENCE measured first (928/928/856/928/928). Written to 88% before
    # its agent was killed mid-report by the monthly spend limit; the FILE was
    # complete and self-consistent on disk and was verified by the orchestrator
    # rather than by the agent. Batch 20/26 precedent holds a third time: a stop
    # costs the agent's report, not the writing.
    # 🔴 Same shape as Clinet on the adjacent Pomerol row: the second wine
    # `Blason de L'Evangile` is ALSO AOC Pomerol, `blason` is absent from all 704
    # OBP rows and all 928 canonical records (control `lafite` hits 13 / 19), and
    # the current site has DELETED its dedicated page - the second wine's primary
    # description survives only in the archive layer. Grand vin vs second NOT
    # decided; physical-label task raised.
    # ⚠️ Floor: the associe is DOMAINES BARONS DE ROTHSCHILD (LAFITE) SIREN
    # 308382928, a DIFFERENT legal person from BARON PHILIPPE DE ROTHSCHILD SA
    # (459202644). Staff must not say this shares an owner with Mouton.
 "evangile":["Evangile"],
    # Domaine Marc Sorrel: JOIN correct, CONTENT broken in a SEVENTH shape -
    # (a) and (b) COMPOUNDED. sorrel-le-greal-2017 is the right producer/cuvee/
    # vintage, and its description + description_en are md5 BYTE-IDENTICAL to the
    # sibling sorrel-hermitage-blanc - a WHITE wine - while the record is also an
    # empty skeleton missing 14 fields INCLUDING `grapes`. So the only prose on an
    # $800 red is the white's text, and the record cannot even state the grape.
    # The borrowed text's headline claim (Crozes-Hermitage domaine) is
    # CONTRADICTED by SIRENE siege and the producer's own printed address, both
    # Tain-l'Hermitage.
    # 🔴 `Le Greal` is NOT a cadastred lieu-dit: the homologated CDC (BO-AGRI
    # uuid 44a11782..., arrete 10 dec 2024, verified single-appellation) contains
    # `cuvee` 0x and `Greal` 0x, and XII-2-b permits only a cadastred lieu-dit -
    # TTB files it in the Fanciful Name column. 2017 was governed by decret
    # 2011-1806, whose XII text could not be reached; stated as a limit.
 "domaine-marc-sorrel":["Domaine Marc Sorrel"],
    # Kongsgaard Wine: NOT a GAP, and the crux resolved cleanly. The printed
    # `Napa Valley Chardonnay` is BYTE-IDENTICAL (md5 d6cb990a...) to the `name`
    # of kongsgaard-napa-chard, and that name occurs in 1 of 928 records. The
    # matcher failed because its own evidence line shows it searched with
    # _parts.appellation = 'napa valley' - THE VARIETAL TOKEN STRIPPED - while
    # the full string sat unused in _parts.printed_rest (CDX-410).
    # ✅ NO physical-label task: the producer bottles exactly two Chardonnays and
    # they ARE separable on menu data - 27 CFR 4.23(a) + 4.25(e)(3)(ii) make
    # "Napa Valley Chardonnay" the mandatory appellation+varietal pair rather
    # than a cuvee, and TTB COLA registers The Judge ALWAYS with Fanciful Name
    # THE JUDGE while the standard wine's rows are blank-fanciful.
    # 🔴 Canonical says the fruit is estate-grown on Atlas Peak and Coombsville;
    # the producer's own archived note for the exact vintage says it is PURCHASED
    # from Carneros growers Hudson and Hyde. 27 CFR 4.26(a)(2) independently
    # forbids "Estate bottled". Canonical's "2000 founding" is also wrong (1996).
 "kongsgaard-wine":["Kongsgaard Wine"],
    # Yannick Alleno & Michel Chapoutier: the two-person producer slot resolves
    # to a real SEPARATE JOINT VEHICLE - SARL ALLENO & CHAPOUTIER, SIREN
    # 522668649, created 2010-04-15, NAF 01.21Z, Tain-l'Hermitage - not
    # Chapoutier's own entity (M CHAPOUTIER, SIREN 435580477, NAF 11.02B) and not
    # a negoce. Predates the 2022 vintage by 12 years. ⚠️ Sole registered
    # dirigeant is Michel Chapoutier; Yannick Alleno does NOT appear in
    # `dirigeants`. The collaboration itself was NOT narrated from press.
    # 🔴 `Croix de Chabot` is NOT a cadastred lieu-dit: all 26 Saint-Joseph
    # communes swept (codes resolved via geo.api.gouv.fr, 26/26 fetched, 1,617
    # distinct lieu-dit names), exact `croix de chabot` = 0; the only `chabot` is
    # the lieu-dit CHABOT in Tournon-sur-Rhone. Cadastre, TTB (Fanciful Name
    # column) and the producer's own text converge. The label was NOT called
    # illegal - CDC XII-2-a governs geographic mentions, not trademark names.
 "yannick-alleno-michel-chapoutier":["Yannick Alléno & Michel Chapoutier"],
    # Odette: GAP (0 canonical hits across all 29 fields incl. prose; presence
    # measured first). Both assigned questions settled with NO physical-label
    # task - the second producer this batch where COLA's Fanciful Name column
    # did the separating.
    # ✅ `Reserve` is NOT a category word here: COLA 13337001000345 carries
    # Fanciful Name = RESERVE, and the SAME BRAND also has a blank-fanciful
    # Chardonnay (13079001000356), so RESERVE is a DISCRIMINATOR inside this
    # producer rather than decoration.
    # 🔴 The Reserve Chardonnay is NOT estate fruit - Odette's 45 acres are Stags
    # Leap District Bordeaux varieties, while this wine is Hudson Ranch, Los
    # Carneros. So the producer's own "certified organic" claim, scoped to "our
    # 45 acres" / "every Odette ESTATE wine", DOES NOT REACH THIS BOTTLE. Largest
    # must-not-say on the row.
    # 🔴🔴 CDX-420: `Napa Valley Chardonnay` is byte-identical to the `name` on
    # kongsgaard-napa-chard - A DIFFERENT PRODUCER. The varietal-token-stripping
    # heuristic that correctly resolved the Kongsgaard row would MIS-RESOLVE this
    # one. Byte-identity on `name` must be gated on `producer` agreement.
 "odette":["Odette"],
    # Morgen Long: 🔴 THE ORCHESTRATOR'S OREGON PREMISE WAS FALSE FOR THIS
    # PRODUCER. It DOES hold its own TTB permit (OR-W-21265, MORGEN LONG WINE
    # LLC, Newberg), an OLCC winery licence (379187), an Oregon SoS LLC
    # (108335290, registered 2015-02-03) and 36 TTB COLAs. The Composition
    # finding - that a US brand without its own permit is invisible to every
    # register that identifies a producer - remains structurally true but did
    # NOT apply here; the US stack was near-fully productive.
    # ✅ Fanciful Name resolved the row, NO physical-label task: `X OMNI
    # VINEYARD` appears on exactly 2 of 36 COLAs, in different years, never two
    # in one year. Caveat kept: COLA has no vintage field, so which COLA covers
    # the 2023 bottle is not claimed.
    # ⚠️ The 2017 COLAs (5) were filed under LINGUA FRANCA, LLC's premises in
    # Salem - a custom-crush / alternating-proprietorship start; own plant
    # registry from 2018.
 "morgen-long":["Morgen Long"],
    # Stags' Leap - THE FINAL PRODUCER. The three-way apostrophe split settled
    # from primary sources, which is the single most valuable thing this dossier
    # gives the floor:
    #   `Stags' Leap`          (after s)  = THE OBP ROW'S WINERY. TTB permit
    #                                       BW-CA-4614, DBA STAGS' LEAP WINERY.
    #   `Stag's Leap`          (before s) = A DIFFERENT WINERY. TTB BW-CA-4609.
    #   `Stags Leap District`  (none)     = THE AVA. 27 CFR 9.117(a) verbatim,
    #                                       `Stags Leap` x4, apostrophe x0.
    # 🔴 Canonical is a GAP for the apostrophe-after-s winery (0 of 928, all
    # fields) - but it HOLDS `Stag's Leap Wine Cellars` x2 whose ids both begin
    # `stags-leap-`, and intake's normalized_producer is ALREADY "stags leap"
    # with the apostrophe stripped. Any apostrophe-insensitive normalisation
    # collapses this $270 `The Leap` onto CASK 23 / S.L.V.
    # ✅ `The Leap` settled with NO physical-label task: a registered Fanciful
    # Name on brand STAGS' LEAP, x4 under BW-CA-4614, authorised by 27 CFR
    # 4.34(a). Also registered by two unrelated wineries, so it identifies only
    # in conjunction with the brand.
    # ⚠️ THE PRODUCER ITSELF MISSPELLS THE AVA: across its own 71 pages
    # `Stags Leap District` appears 18x correctly and 2x as `Stags' Leap
    # District` - one of them on the 2022 The Leap product page.
 "stags-leap":["Stags' Leap"],
}
def key(r): return r.get('proposed_canonical_producer') or r.get('source_producer_raw')
c=collections.Counter(key(r) for r in rows)
covered=set()
tot=0
for slug,names in M.items():
    n=sum(c.get(x,0) for x in names)
    miss=[x for x in names if x not in c]
    if miss: print("!! unmatched name(s) for",slug,miss)
    tot+=n; covered.update(names)
print(f"dossiers={len(M)}  bottles_covered={tot}/{len(rows)}  = {tot/len(rows)*100:.1f}%")
rem=[(n,p) for p,n in c.items() if p not in covered]
rem.sort(reverse=True)
print(f"remaining producers={len(rem)} bottles={sum(n for n,_ in rem)}")
print("--- next candidates (non-Bordeaux) ---")
BDX={'Château Margaux',"Château d'Yquem",'Château Giscours','Château Haut-Brion','Château Latour','Château Mouton-Rothschild','Château Palmer',"Château Cos d'Estournel"}
k=0
for n,p in rem:
    if p in BDX: continue
    print(f"  {n:>3}  {p}"); k+=1
    if k>=40: break
