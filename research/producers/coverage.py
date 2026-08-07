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
    if k>=26: break
