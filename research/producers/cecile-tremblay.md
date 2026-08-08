# Cécile Tremblay

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Cécile Tremblay` は 0 件である。`Tremblay` を名に含む `producer` は `Bessin-Tremblay`（シャブリ、2 件）のみで、これは無関係の別生産者である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.domaine-ceciletremblay.fr`。真正性は 🏛 SIRET 一致で確認済み、下記 ④）
> `📄` **同一ドメインの旧版を Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ INAO の AOC Morey-Saint-Denis・Nuits-Saint-Georges cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ AFNIC RDAP ／ TTB COLA）
> `🏢` **機関発行者**（BIVB ＝ Bureau Interprofessionnel des Vins de Bourgogne / `bourgogne-wines.com`）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**（`obp-beverage-2026-08:7dd190c5b0` ＝ Très Girard 2020 ／ `obp-beverage-2026-08:558190c185` ＝ Les Murgers 2018）
>
> ---
>
> 🔴🔴 **⓪ 本書は「Cécile Tremblay か Jean-Luc & Éric Burguet か」を Internet Archive プローブで決めた結果である。決定手続きそのものが Phase 23 の成果物なので、まず数字を出す（§Sources「Part-A プローブ」に全量）。**
>
> | | **Cécile Tremblay** | **Jean-Luc & Éric Burguet** |
> |---|---|---|
> | 🏛 **実在ドメイン** | 🔴 **`domaine-ceciletremblay.fr`**（AFNIC RDAP 登録 **2019-01-09**、Gandi、有効期限 2028） | 🔴 **`domainealainburguet.com`**（Verisign RDAP 登録 **2025-04-02**、Gandi） |
> | 📄 **CDX 実測 URL 数** | 🔴 **32**（`matchType=domain`・`collapse=urlkey`・`limit=1000`） | 🔴 **3** |
> | 📄 **CDX 日付幅** | 🔴 **2020-05-15 → 2022-04-01** | 🔴 **2025-07-11 のみ（1 日）** |
> | 📄 **PDF 数** | **1**（`_files/ugd/425b2d_…pdf` ＝ mentions légales） | **0** |
> | 📄 **区画／キュヴェ頁の有無** | 🔴 **有り。`/les-appellations` が村名・1er cru・GC を列挙している** | 🔴 **無し** |
> | 📄 **対象ヴィンテージを挟むか** | 🔴 **挟む。2020-08-04 の捕捉に `Morey-Saint-Denis Très Girard` と `Nuits-Saint-Georges "Les Murgers"` が現に載る（2018 収穫の後・2020 収穫の直前）** | 🔴 **挟まない。2005/2006 収穫の 19〜20 年後にドメイン登録** |
> | **現況（実測）** | ✅ **HTTP 200・Wix・5 頁が現に稼働** | 🔴 **HTTP 200 だが中身は Gandi のパーキング頁（`This domain name has been registered with Gandi.net … is unavailable`、2,396 B）。サイトは一度も存在していない** |
> | 🏢 **BIVB 生産者フィシュ** | ✅ **有り**（`tremblay-cecile-vosne-romanee-21700`） | ✅ **有り**（`burguet-alain-gevrey-chambertin-21220`） |
> | 🏛 **Agence Bio（SIRET 照会）** | 🔴 **有り。`numeroBio 106439` / Ecocert / `datePremierEngagement 2005-08-04` / `dateArret: null`** | 🔴 **4 SIRET すべて 0 件** |
> | 🏛 **HVE 公式 annuaire** | **0 件** | **0 件** |
> | 🔍 **canonical** | **0 件（absent everywhere）** | 🔴 **`burguet-clos-de-beze-2005` / `-2006` が `producer: "Alain Burguet"` で**実在する**** |
>
> 🔴🔴 **判定 = Cécile Tremblay。** `D-2026-08-08-09`（「一度発した声は回収できる。発されなかった声は回収できない」）を **OBP に載っている当のヴィンテージに対して**当てた結果である。Tremblay 側は 2018 と 2020 の両方を、造り手自身が公開したキュヴェ一覧が**現に挟んでいる**。Burguet 側は 2005/2006 に対して一次発信が**存在した形跡そのものが 0** であり、届く可能性のあったのは TTB COLA だけだった —— そしてそれは本 run で challenge に遭った（下記 ⑤）。
> ⚠️ **オーケストレーターが指摘した非対称は実測でも成立した。** Tremblay の 2018/2020 は live 層で届く。Burguet の 2005/2006 は archive か登記でしか届かず、**archive 層は空だった**。仮に Burguet を書いていたら、書けたのは 🏛 登記と 🏛 INAO と 🏢 BIVB フィシュだけで、**Clos-de-Bèze の由来という中心的な問いには 1 行も答えられなかった**。ceiling は proven absence で決まっていた。
> 🔴 **ただし Burguet 側で 1 つだけ、書かなかったからこそ記録すべき実測がある —— 🏛 登記に `SARL DU DOMAINE ALAIN BURGUET`（SIREN `394303770`、NAF `46.34Z` ＝飲料卸、`date_creation 1994-03-01`）という**ネゴシアン兄弟法人**が現に存在し、2005/2006 当時も稼働していた。**「Clos-de-Bèze は négoce 瓶か」という問いに対して、登記は「法人としては可能だった」とだけ答える。**何が起きたかは答えない。** → §Canonical Conflict ③
>
> 🔴 **① OBP 2 行の「格」の刷り分けは、法令で決着した。両方とも正しい。**
> 🏛 **AOC Nuits-Saint-Georges cahier des charges（`Version n°2.2 du 20/09/2010`、実測 16 頁、per-page header 15/16 一致、本文の AOC 名は `Nuits-Saint-Georges` 17 回で単一）の premier cru 一覧に **`Aux Murgers`** が climat 名として載る。→ `Premier Cru` を刷る行は正しい。**
> 🏛 **AOC Morey-Saint-Denis cahier des charges（`Version n° 2.2 du 14/09/2010`、実測 16 頁、AOC 名 `Morey-Saint-Denis` 18 回で単一）の premier cru 一覧（20 climat）に **`Très Girard` は無い**。→ `Premier Cru` を刷らない行も正しい。**
> 🔴 **すなわち `_parts.rank` は 2 行とも法令と一致している。本バッチで珍しく、intake の格判定が両方当たっている事例である。**
>
> 🔴🔴 **② しかし `Les Murgers` は法令上の climat 名ではない。法令名は `Aux Murgers` である。**
> 🏛 **INAO の premier cru 表は `NOM DE CLIMAT` 欄・`LIEUDIT` 欄ともに `Aux Murgers`。**
> 🏢 **BIVB の生産者フィシュも `NUITS-SAINT-GEORGES 1ER CRU - Aux Murgers (wine red)` と書く。**
> ✅ **ところが造り手自身は `/les-appellations` で `Nuits-Saint-Georges "Les Murgers"` と書く。OBP のメニューも `'Les Murgers,'` と刷る。**
> 🔴 **つまり OBP の文字列は**法令名ではなく造り手のラベル名を正しく写している**。これは誤記ではない。3 層（🏛 法令 / 🏢 機関 / ✅ 造り手）が名前で割れており、メニューは造り手側に付いている。** → §Staff Notes 芯 ②・§Open Questions 2
>
> 🔴 **③ ラベルに 2 つの文字列が載ってよい根拠は、両 CDC の第 XII 章に同文で在る。しかも文字サイズの上限が 1er cru と村名で違う。**
> 🏛 **`Pour les vins issus de parcelles classées en premier cru […] lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation et imprimé en caractères dont les dimensions […] ne devront pas dépasser celles de l'appellation.`**
> 🏛 **`Pour les vins issus des autres parcelles […] ne devront pas dépasser la moitié de celles de l'appellation.`**
> 🔴 **すなわち `Les Murgers` はアペラシオンと同じ大きさまで刷れるが、`Très Girard` はアペラシオンの**半分まで**しか刷れない。OBP が両方を先頭に引用符付きで持ってきているのは、メニュー側の書式であってラベルの視覚的階層ではない。** → §Important Cuvées
>
> 🔴 **④ サイト真正性ゲート（`D-2026-08-05-09` / `CDX-93`）は通過した。ハードな一致は 1 つで十分すぎる。**
> ✅ **`www.domaine-ceciletremblay.fr` のフッター「Mentions légales」は PDF（md5 `fe968dd7b398c6adf41bc827fa53ebad`、159,303 B、1 頁）で、本文に `CÉCILE TREMBLAY / 1, rue de la Fontaine / 21700 VOSNE-ROMANÉE / SIRET 444 887 806 00016 / Activité : Culture de la vigne (0121Z) / Capital social : 7500 € / Forme juridique : EARL` と刷ってある。**
> 🏛 **INSEE/RNE の `CECILE TREMBLAY (DOMAINE CECILE TREMBLAY)` は SIREN `444887806` / **SIRET `44488780600016`** / NAF `01.21Z` / siège `1 RUE DE LA FONTAINE 21700 VOSNE-ROMANEE` / nature juridique `6597`（EARL）。**
> 🔴 **SIRET が 14 桁完全一致し、住所・NAF・法形態も一致する。加えて 🏢 BIVB の公式フィシュが連絡先として `http://www.domaine-ceciletremblay.fr` を掲げている。真正性の収束条件は 3 つ（SIRET / mentions légales / 機関による参照）満たされた。**
> ⚠️ **Lovable 型の痕跡（`lovable-uploads/`、`@lovable_dev`、共有 GA ID）は 1 つも無い。ホスティングは Wix、mentions légales は OVH と制作者（Joy GRIMAL、SIRET `818 703 191 00010`）まで開示している。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で 2 アクションとも challenge に遭った（`CDX-46` / `D-2026-08-08-02` に従い、basic search → `publicFormDisplay` の順で 1 回ずつ試して停止）。**「取得できなかった」であって「登録が無い」ではない。**ラベル現物の文字列・輸入者・承認日は取れていない。** → §Sources
> ⚠️ **② INAO の CDC は両アペラシオンとも `Version n° 2.2`（2010 年、全国異議申立手続版）しか取れていない。**この版は旧値と新値を並べて刷る**（`40 50 hectolitres`、`180 189 g/l` など）ため、収量・糖度の数値を 2018/2020 年産に当てていない。§Location では**版の別に依存しない条項だけ**を引く。** → §Open Questions 4
> ⚠️ **③ 2018 年産・2020 年産そのものの技術数値（収穫日・アルコール度・生産本数・新樽比率）はどの層からも取れていない。近接ヴィンテージの値を代入していない。**
> ⚠️ **④ 面積が 2 層で食い違う。✅ 造り手は `les quatre hectares de vignes que je cultive`、🏢 BIVB は `the 7 hectares of the family estate`。どちらかに丸めていない。** → §Open Questions 1
> ⚠️ **⑤ `Très Girard` が Morey-Saint-Denis の登記地籍 lieu-dit であることの一次確認（cadastre）は取れていない。CDC の premier cru 一覧に無いこと・🏛 登記が `8 RUE DE TRÈS GIRARD 21220 MOREY-SAINT-DENIS` を実在住所として持つこと・✅ 造り手が `LES VILLAGES` の下に置いていることの 3 点で村名級と判定した。**

---

## Identity

### 🏛 法人 —— 1 人の造り手が 5 つの登記に分かれている

🏛 `recherche-entreprises.api.gouv.fr` を実行して確定した（すべて 2026-08-08 取得）。⚠️ **NAF による事前絞り込みは行っていない（`CDX-95`）。**

| # | 🏛 SIREN | 登記名 | 法形態 / NAF | 所在 | 状態 / 設立 |
|---|---|---|---|---|---|
| ① | 🔴 **444887806** | 🔴 **CECILE TREMBLAY**（商号 **DOMAINE CECILE TREMBLAY**） | **6597（EARL）／ `01.21Z` ブドウ栽培** | **1 RUE DE LA FONTAINE 21700 VOSNE-ROMANÉE** | **A ／ `2003-01-15`** |
| ② | 🔴 **794517888** | 🔴 **C. TREMBLAY**（商号 **CECILE TREMBLAY ET F**） | **5499（SARL）／ `46.34Z` 飲料卸** | 🔴 **8 RUE DE TRÈS GIRARD 21220 MOREY-SAINT-DENIS** | **A ／ `2013-07-22`** |
| ③ | **490876927** | **GFA TREMBLAY** | **6534（GFA）／ `68.20B`** | **1 RUE DE LA FONTAINE 21700 VOSNE-ROMANÉE** | **A ／ `2006-05-20`** |
| ④ | **893652065** | 🔴 **LES CABOTTES** | **6597（EARL）／ `01.21Z`** | **24 GRANDE RUE 21220 MOREY-SAINT-DENIS** | **A ／ `2021-01-18`** |
| ⑤ | **841471568** | **GRANDE RUE** | **6534（GFA）／ `68.20B`** | **MOREY-SAINT-DENIS 21220** | **A ／ `2018-07-26`** |
| ⑥ | **539891333** | **LES SIONNIERES** | **6534（GFA）／ `68.20B`** | **MOREY-SAINT-DENIS 21220** | **A ／ `2012-01-25`** |

🏛 **役員（`dirigeants`）:**

| 法人 | 🏛 `qualite` |
|---|---|
| ① CECILE TREMBLAY | **`TREMBLAY CECILE ESTHER MARIE`（生年 `1977`）＝ `Gérant et associé indéfiniment responsable`** |
| ② C. TREMBLAY | **同人 ＝ `Gérant`** |
| ③ GFA TREMBLAY | 🔴 **`TREMBLAY JEROME EDOUARD`（`1971`）＝ `Gérant et associé indéfiniment responsable`、`TREMBLAY CECILE`（`1977`）と `TREMBLAY VINCENT GEORGES MAURICE`（`1973`）＝ `Associé indéfiniment responsable`** |
| ④ LES CABOTTES | 🔴 **`TREMBLAY CECILE` ＝ `Gérant et associé…`、`WEYGANDT PETER JOHN`（`1950`）と `WEYGANDT (METZLER) MARIA`（`1948`）＝ `Associé indéfiniment responsable`** |

🔴 **③ GFA TREMBLAY が本件の「相続の器」である。** 🏛 GFA（groupement foncier agricole）は**土地を保有して農業者に貸す**ための法形態であり、NAF は `68.20B`（不動産賃貸）。同一住所（1 rue de la Fontaine）に ① の栽培法人と並んで立ち、**兄弟 3 人（Jérôme 1971 / Vincent 1973 / Cécile 1977）が無限責任社員として名を連ねている**。⚠️ **持分比率は登記に出ない。**「相続で畑を得た」という物語の**構造**は登記に現れているが、**どの区画が誰から誰へ**は現れない。§Open Questions 3

🔴🔴 **④ LES CABOTTES に米国側の名前が入っている。** 🏛 `WEYGANDT PETER JOHN`（`1950`）・`WEYGANDT (METZLER) MARIA`（`1948`）が 2021 年設立の EARL（`01.21Z`、Morey-Saint-Denis）の無限責任社員である。✅ **同時に `Les Cabottes` は造り手自身が公開するキュヴェ名でもある（`Chambolle-Musigny "Les Cabottes"`）。**
⚠️ **本書はここから「Weygandt-Metzler が米国輸入者である」とは書かない。** 🏛 登記が示すのは**同姓同名の 2 名がフランスの農業法人の社員である**ことだけであり、米国の輸入業者との同一性は本 run で確認していない。⚠️ **ただし TTB COLA を将来引くときの `applicant` 候補として、この 2 名の姓は記録に値する。** → §Open Questions 5

⚠️ **② C. TREMBLAY（`46.34Z` 飲料卸、2013 年）はネゴシアン法人である。** 🔴 **したがって「Cécile Tremblay」名義の瓶が**常に**自社畑（ドメーヌ）由来だとは、登記だけからは言えない。**⚠️ **どのキュヴェがどちらの法人の瓶詰めかは、造り手も機関も公開していない。**⚠️ **なお ② の siège 住所 `8 rue de Très Girard` は、OBP 行のキュヴェ名 `Très Girard` と**同じ地名**である。これは偶然ではなく、Morey-Saint-Denis の同一地名の通りと lieu-dit である。**混同しないこと。** → §Staff Notes ⚠️ ③

### 🔴 ドメイン

| ドメイン | 🏛 RDAP | 現況 | 判定 |
|---|---|---|---|
| ✅ 🔴 **`domaine-ceciletremblay.fr`** | 🏛 **AFNIC 登録 `2019-01-09` / 失効 `2028-01-09` / registrar GANDI / registrant `Ano Nymous`（匿名代行）** | **HTTP 200・Wix・5 頁** | ✅ **公式。SIRET 一致で真正性確認済み** |
| ⚠️ **`domainececiletremblay.com`** | **RDAP 応答なし（未登録と見られる）** | **接続不可** | 📄 **2008-10-07 に 1 度だけ 301 が捕捉されている（digest `4IIX5X6UI5XZYYDNFPOPH5OGCEWFHESH`）。転送先は取得していない** |
| ❌ **`domaine-cecile-tremblay.com` / `cecile-tremblay.com` / `cecile-tremblay.fr` / `domaine-tremblay.fr` / `tremblay-vins.com`** | — | **CDX 0 件・接続不可** | ❌ **存在しない。推測ドメインは 1 つも当たらなかった** |

🔴 **教訓として記録する: ドメイン名の形から当てにいく探索は 6 連続で外れ、当たったのは 🏢 BIVB のフィシュが掲げていた実リンクだった。**（Batch 23 で Emmanuel Brochet が Brochet-Hervieux を返した罠と同型 —— **ドメイン文字列ではなく、機関が参照している URL と mentions légales の SIRET で帰属を決めること**。）

### ⚠️ 同名・近名（`_collision_risk: LOW` の実測検証）

🏛 **企業登録を `cecile tremblay` で引くと Côte-d'Or 内で `total_results: 8`。うち Tremblay 姓の実体は上表の 6 法人と、無関係の `SCI CHAMPS DU MOULIN`（état C）・`CENTRE DE CONSEIL ET DE SERVICE`（Nantes）。**
🏢 **BIVB の生産者フィシュ 1,167 件（sitemap 実測 4,194 `<loc>` から機械抽出）に `tremblay` は 3 生産者いる —— `Tremblay Cécile`（Vosne-Romanée 21700）・`Tremblay Gérard`（Chablis 89800）・`Bessin-Tremblay`（La Chapelle-Vaupelteigne 89800）。**
🏛 **HVE 公式 annuaire 25,330 行に Côte-d'Or の Tremblay は 0 件（うち 2 件の Tremblay ヒットはロワールの `SCEA TREMBLAY` とソーヌ・エ・ロワールの `BESSON FABRICE / LE TREMBLAY`）。**
🔍 **canonical 383 生産者に `Bessin-Tremblay` が実在する（`bessin-tremblay-chablis-2023` / `bessin-tremblay-valmur-2023`）。**

🔴🔴 **したがって `_collision_risk: LOW` は**測ると正しくない**。`Tremblay` 単独トークンなら canonical 側に `Bessin-Tremblay` が、機関側に `Tremblay Gérard` が待ち構えている。**本件が衝突しなかったのは `Cécile` が付いていたから**であって、姓が安全だからではない。⚠️ **`CDX-87`（曖昧一致に `exact` が刻印される欠陥）の発火条件が揃っている。** → §Canonical Conflict ①

### 🔍 THÉSEUS 内部の対応

| | |
|---|---|
| **OBP 印字（2 行）** | 🔍 **`source_producer_raw: "Cécile Tremblay"` ／ `normalized_producer: "cecile tremblay"` ／ `source_section: "FRANCE | RED > BURGUNDY"`** |
| **行 A** | 🔍 **`7dd190c5b0` ＝ `'Très Girard,' Morey-Saint-Denis` / `2020` / `1920` ／ `_parts.label: "Très Girard"` / `appellation: "morey saint denis"` / `rank: null`** |
| **行 B** | 🔍 **`558190c185` ＝ `'Les Murgers,' Nuits-Saint-Georges Premier Cru` / `2018` / `2640` ／ `_parts.label: "Les Murgers"` / `appellation: "nuits saint georges"` / `rank: "Premier Cru"`** |
| **evidence** | 🔍 ⚠️ **両行とも `canonical 384 生産者に一致・別名・近似いずれも無し: 'Cécile Tremblay'`。**「384」は誤り（`CDX-69`、実測 383）だが、**結論そのものは正しい**（canonical に 0 件）。** |
| **canonical** | 🔍 🔴 **0 件。`Cécile Tremblay` も `Tremblay` 単独も無い。近名は `Bessin-Tremblay` 2 件のみ** |
| **matcher** | 🔍 **`research/out/t-01/mapping.json` 768 行を全フィールド JSON 化して `tremblay` を当てた → **ヒット 0**** |
| **store 層** | 🔍 **`research/store/t-01/shells.json` 1,047 shell に `tremblay` は **0**** |

🔴 **すなわち本件は Batch 21 の Rieussec 型／Batch 22 の Jamet 型と同じ **absent everywhere** である。Leroy 型（canonical に正解が在るのに matcher が別を見た）ではない。**⚠️ **一方、書かなかった Burguet は Leroy 型そのものだった（§Canonical Conflict ③）。**

---

## Overview

✅ **Domaine Cécile Tremblay は、ヴォーヌ・ロマネ（Vosne-Romanée）に本拠を置き、モレ＝サン＝ドニに醸造・熟成の場を持つ、コート・ド・ニュイの小規模ドメーヌである。**🏛 **登記上の設立は `2003-01-15`（EARL、SIREN `444887806`）。**✅ **造り手自身は `Le Domaine Cécile Tremblay pratique la viticulture biologique et la biodynamie depuis sa création en 2003.` と書く。**

✅ **規模について造り手が書くのは 4 ha である —— `J'ai donc choisi de travailler en agriculture biologique et en biodynamie les quatre hectares de vignes que je cultive, dont une grande partie sont issues des terres familiales.`**
⚠️ 🔴 **🏢 BIVB は同じドメーヌについて `the 7 hectares of the family estate` と書く。**2 層が食い違う。**⚠️ **考えられる説明は複数ある（栽培面積 vs 家族所有面積、GFA 保有分の扱い、記述時点の差）。本書はどれも断定しない。** → §Open Questions 1

✅ **造り手が自ら公開している所有／耕作アペラシオンの全リスト（`/les-appellations`、2026-08-08 取得。**2020-08-04 のアーカイブ版と文字列が完全一致する**）:**

| 階層 | ✅ 造り手の表記 |
|---|---|
| **BOURGOGNE** | ✅ **`"La Croix Blanche"`** |
| **LES VILLAGES** | ✅ 🔴 **`Morey-Saint-Denis Très Girard`** ／ `Chambolle-Musigny "Les Cabottes"` ／ `Vosne-Romanée "Vieilles Vignes"` ／ `Nuits-Saint-Georges "Albuca"` |
| **PREMIERS CRUS** | `Chambolle-Musigny "Feusselottes"` ／ `Vosne-Romanée "Les Rouges du Dessus"` ／ `Vosne-Romanée "Les Beaumonts"` ／ ✅ 🔴 **`Nuits-Saint-Georges "Les Murgers"`** |
| **GRANDS CRUS** | `Chapelle Chambertin` ／ `Echezeaux "du Dessus"` |

🔴 **OBP の 2 行は、このリストの**2 行に正確に対応する**。片方は `LES VILLAGES` の下、もう片方は `PREMIERS CRUS` の下にある。メニューの格の刷り分けは造り手の自己記述とも法令とも一致している。**

🏢 **BIVB が独立に持つアペラシオン一覧（生産者フィシュ）:** `Bourgogne Côte d'Or` / `CHAMBOLLE-MUSIGNY` / `CHAMBOLLE-MUSIGNY 1ER CRU` / `CHAPELLE-CHAMBERTIN` / `ECHEZEAUX` / **`MOREY-SAINT-DENIS`** / `NUITS-SAINT-GEORGES` / **`NUITS-SAINT-GEORGES 1ER CRU - Aux Murgers`** / `VOSNE-ROMANEE` / `VOSNE-ROMANEE 1ER CRU` / `VOSNE-ROMANEE 1ER CRU - Les Beaux Monts`（すべて red）。
🔴 **2 層は**内容としては一致**するが、**climat 名の綴りで割れる**（`Aux Murgers` vs `Les Murgers`、`Les Beaux Monts` vs `Les Beaumonts`）。同じ割れ方が 2 箇所で起きている。**造り手はラベル名で、機関は法令名で書いている**と読むのが整合的だが、断定はしない。

🏢 **BIVB は輸出先も列挙する: `Singapore, Scotland, Brazil, Australia, Korea, Germany, Belgium, United States, Japan, Netherlands, United Kingdom, Switzerland, Canada, Denmark, Hong Kong, China, Ireland, Italy, Norway, Spain, Israel, Lebanon`。**🔴 **米国が含まれる → TTB COLA が存在する蓋然性は高い。取得できなかっただけである。**

---

## History

⚠️ **本節の一次資料は ✅ 造り手サイトと 🏛 登記だけである。第三者の歴史記述は採用していない。**⚠️ **フランスの登記は設立年しか示さず、家族史は示さない。したがって本節は他の生産者に比べて意図的に短い。**

- 🏛 **`2003-01-15` —— ① `CECILE TREMBLAY`（EARL、NAF `01.21Z`、Vosne-Romanée）設立。**✅ **造り手自身も `depuis sa création en 2003` と書く。**2 層が一致した唯一の年である。**
- 🏛 **`2005-08-04` —— Agence Bio `datePremierEngagement`（Ecocert France）。**🔴 **設立の 2 年半後。**
- 🏛 **`2006-05-20` —— ③ `GFA TREMBLAY` 設立（`68.20B`、同一住所）。**🔴 **兄弟 3 人が無限責任社員。土地保有の器。**
- 🏛 **`2012-01-25` —— ⑥ `LES SIONNIERES`（GFA、Morey-Saint-Denis）設立。**
- 🏛 **`2013-07-22` —— ② `C. TREMBLAY`（SARL、`46.34Z` 飲料卸、`8 rue de Très Girard`、Morey-Saint-Denis）設立。**🔴 **ネゴシアン機能と、モレ＝サン＝ドニへの拠点移動がここで登記に現れる。**
- 🏛 **`2018-07-26` —— ⑤ `GRANDE RUE`（GFA、Morey-Saint-Denis）設立。**
- 🏛 **`2019-01-09` —— `domaine-ceciletremblay.fr` を AFNIC に登録。**🔴 **ドメーヌ創設から 16 年後。それ以前に公式サイトが在った証拠は取れていない**（`domainececiletremblay.com` の 2008 年 301 が唯一の痕跡）。
- 📄 **`2020-05-15` —— Internet Archive の初捕捉。**📄 **`2020-08-04` に 5 頁すべてが捕捉され、`/les-appellations` の内容は 2026-08-08 現在と文字列一致する。**
- 🏛 **`2021-01-18` —— ④ `LES CABOTTES`（EARL、`01.21Z`、Morey-Saint-Denis）設立。Weygandt 姓の 2 名が無限責任社員。**
- 📄 **`2022-04-01` —— mentions légales PDF が捕捉される。**
- ✅ 🏢 **`2025-02-11` —— Wix sitemap の全 6 URL の `lastmod`。サイトは現に保守されている。**

⚠️ 🔴 **「一族の畑を相続して 2003 年にドメーヌを再構成した」という筋書きは、✅ 造り手の `dont une grande partie sont issues des terres familiales` と 🏛 GFA TREMBLAY の兄弟 3 名構成という**2 つの独立した痕跡**から強く示唆される。**⚠️ **しかし「誰から」「どの区画を」は、どの層からも取れていない。本書は先祖の名も、旧ドメーヌ名も書かない。** → §Open Questions 3・§Staff Notes ⚠️ ①

---

## Location

### Country / Region

🏛 **フランス、ブルゴーニュ（コート・ドール県 21）、コート・ド・ニュイ。**

### 🏛 Village —— 法人ごとに 2 つの村に分かれる

| 主体 | 🏛 コミューン | 🏛 出典 |
|---|---|---|
| ① **栽培・醸造（EARL）** | **VOSNE-ROMANÉE 21700・1 rue de la Fontaine** | **INSEE siège ／ ✅ mentions légales ／ 🏢 BIVB フィシュ（GPS `47.1573760, 4.9552353`）** |
| ② **ネゴシアン（SARL）** | **MOREY-SAINT-DENIS 21220・8 rue de Très Girard** | **INSEE siège ／ ✅ サイトの `businessLocationFormatted: "8 Rue de Très Girard, Morey-Saint-Denis, France"`（GPS `47.19483839999999, 4.966231600000015`）** |
| ④ **LES CABOTTES（EARL）** | **MOREY-SAINT-DENIS 21220・24 Grande Rue** | **INSEE siège** |

🔴 **✅ 造り手サイトが自ら宣言する事業所在地は Morey-Saint-Denis 側である。**🏢 **BIVB は Vosne-Romanée 側を掲げる。**⚠️ **どちらも正しい（法人が違う）。「Cécile Tremblay はどこの生産者か」と一言で言えない。**

### 🏛 AOC Morey-Saint-Denis —— 法令上の実体（行 A のアペラシオン）

🏛 **INAO cahier des charges（`Version n° 2.2 du 14/09/2010`。**per-page header 行を走査して 16 頁中 15 頁が同一 PNO ヘッダであることを確認、本文の `appellation d'origine contrôlée « … »` の中身は `Morey-Saint-Denis` 18 回・`MOREY-SAINT-DENIS` 2 回のみ = 単一 AOC 文書。`CDX-92` の束ね罠には当たっていない**）:

- 🏛 **`Seuls peuvent prétendre à l'appellation d'origine contrôlée « Morey-Saint-Denis », initialement reconnue par le décret du 8 décembre 1936`**
- 🔴 🏛 **`La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Morey-Saint-Denis`** —— **1 コミューンのみ**
- 🏛 **`Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine ou de la mention « premier cru » ou de l'un et de l'autre`**
- 🏛 **赤 = `cépage principal : pinot noir N`、副品種 `chardonnay B, pinot blanc B, pinot gris G` は**混植のみ・各区画 15 % まで****
- 🏛 **`densité minimale à la plantation de 9 000 pieds à l'hectare`、畝間 ≤1.25 m、株間 ≥0.50 m**
- 🏛 **アール・パルセレールは `séances du comité national compétent des 3 et 4 novembre 1982` の承認による（1er cru も同日）**
- 🔴 🏛 **premier cru の climat は **20**（`Les Genavrières` / `Monts Luisants` / `Les Chaffots` / `Clos Baulet` / `Les Blanchards` / `Les Gruenchers` / `La Riotte` / `Les Millandes` / `Les Faconnières` / `Les Charrières` / `Clos des Ormes` / `Aux Charmes` / `Aux Cheseaux` / `Les Chenevery` / `Le Village` / `Les Sorbès` / `Clos Sorbè` / `La Bussière` / `Les Ruchots` / `Côte Rotie`）。**🔴🔴 **`Très Girard` はこの一覧に無い。****
- 🏛 **`les vins ne sont mis en marché à destination du consommateur qu'après le 30 juin de l'année qui suit celle de la récolte`** → **2020 年産の最短市販開始は 2021-07-01**
- ⚠️ 🔴 **収量・糖度の数値は書かない。**取得版は取消線併記（`40 50 hectolitres par hectare`（赤）／`180 189 g/l`）であり、pdftotext は取消線を再現しない。2018/2020 年産に当たる値を本文だけで確定できない。**

⚠️ 🔴 **`Côte Rotie` が Morey-Saint-Denis の 1er cru 名として実在する（ローヌの AOC Côte-Rôtie とは無関係の同名 climat）。検索時の誤爆源として記録する。**

🏢 **BIVB による AOC Morey-Saint-Denis（2022 年時点・5 年平均 2017–2021）:**
- 🏢 **`Reds: 85.90 ha (including 37.96 ha Premier Cru)` ／ `Whites: 5.23 ha (including 1.56 ha Premier Cru)`**
- 🏢 **`Reds: 3,447 hl (including 1,617 hl Premier Cru)`**
- 🏢 **`This appellation includes 20 Premiers Crus Climats.` ／ `Producing commune: Morey-Saint-Denis.`**（🔴 **1er cru 数が 🏛 CDC の一覧と一致する**）
- 🏢 **`The commune of Morey-Saint-Denis also produces 5 Grands Crus`（Clos de Tart, Bonnes Mares, Clos de la Roche, Clos Saint-Denis, Clos des Lambrays）**
- 🏢 **`The appellation MOREY-SAINT-DENIS and MOREY-SAINT-DENIS PREMIER CRU may be followed on the label by the name of the Climat of origin.`**

### 🏛 AOC Nuits-Saint-Georges —— 法令上の実体（行 B のアペラシオン）

🏛 **INAO cahier des charges（`Version n°2.2 du 20/09/2010`。16 頁、per-page header 15/16 一致、AOC 名は `Nuits-Saint-Georges` 17 回・大文字 2 回のみで単一）:**

- 🏛 **`initialement reconnue par le décret du 11 septembre 1936`**
- 🏛 **`La récolte […] sur le territoire des communes suivantes du département de la Côte d'Or : Nuits-Saint-Georges et Premeaux-Prissey.`** —— **2 コミューン**
- 🏛 **赤 = `pinot noir N` 主品種、副品種は混植 15 % まで。`densité minimale […] 9000 pieds à l'hectare`**
- 🏛 **1er cru のアール・パルセレールは `séances […] des 5 et 6 novembre 1985`**
- 🔴🔴 🏛 **premier cru 一覧に **`Aux Murgers`**（`NOM DE CLIMAT` 欄・`LIEUDIT` 欄とも `Aux Murgers`）が載る。近傍には `Aux Boudots` / `Aux Cras` / `La Richemone (en partie)` / `Aux Vignerondes` / `Aux Chaignots` / `Aux Thorey`（lieudit 欄は `Aux Torey (en partie)`）が並ぶ。**
- 🏛 **`les vins ne sont mis en marché […] qu'après le 30 juin de l'année qui suit`** → **2018 年産の最短市販開始は 2019-07-01**
- ⚠️ **収量数値は Morey と同じ理由で書かない。**

🏢 **BIVB による AOC Nuits-Saint-Georges（2022 年時点）:**
- 🏢 **`Reds: 289.36 ha (including 130.44 ha Premier Cru)` ／ `Reds: 10,675 hl (including 4,442 hl Premier Cru)`**
- 🏢 **`This appellation includes 41 Premiers Crus Climats.` ／ `Producing communes: Nuits-Saint-Georges, Premeaux.`**
- 🏢 **`The appellation falls into two parts, divided by the town itself. The northern portion extends as far as the border of Vosne-Romanée, and the southern section lies partly in Nuits-Saint-Georges and partly in Premeaux.`**
- 🔴 **`Aux Murgers` は北部（ヴォーヌ・ロマネ寄り）の 1er cru 群に属する。**⚠️ **ただし「北部だから Vosne 的」という性格付けは 🏢 の一般記述であって、この造り手のこの区画の記述ではない。**

### ⚠️ Très Girard の位置づけ

🔴 **3 点の収束で「モレ＝サン＝ドニの村名級 lieu-dit」と判定した:**
1. 🏛 **CDC の 1er cru 20 climat に無い。**
2. 🏛 **登記上、`8 RUE DE TRÈS GIRARD 21220 MOREY-SAINT-DENIS` が実在住所として存在する（② C. TREMBLAY の siège）。**
3. ✅ **造り手が `LES VILLAGES` の見出しの下に置いている。**

⚠️ **地籍（cadastre）の lieu-dit 登録は本 run で取得していない。**「村名級である」は確定だが、「地籍上の lieu-dit 名が正確に `Très Girard` である」は上記 3 点からの強い推定である。** → §Open Questions 6

---

## Farming

✅ **造り手の一次記述（`/cecile-tremblay`。📄 2020-08-04 版と文字列一致）:**

- ✅ 🔴 **`Le Domaine Cécile Tremblay pratique la viticulture biologique et la biodynamie depuis sa création en 2003.`**
- ✅ **`L'objectif de cette démarche est d'assurer un état sanitaire impeccable des vignes, en créant des conditions de vie harmonieuses entre terre, plantes et environnement, afin de rendre les raisins les plus savoureux possible, d'assurer la pureté des vins et la précision des crus.`**
- ✅ **`L'exploitation vit au rythme de la nature et s'en inspire : influence astrale, préparation de « tisanes » à base de plantes pour revitaliser le végétal, dynamisation de l'eau pulvérisée sur les vignes…`**
- ✅ **`La taille varie en fonction des parcelles et un ébourgeonnage important est réalisé au printemps.`**
- ✅ **`Les vendanges sont manuelles`**

✅ **哲学（`/le-domaine`）:**
- ✅ **`Rendre chaque pied de vigne vivant et épanoui, puiser dans les contraintes du milieu la force et le caractère des vins que je produis.`**
- ✅ **`Dans cet esprit, je ne contrains pas la vigne, je l'accompagne. Je ne contrarie pas les terroirs, je les révèle.`**
- ✅ **`Les grappes de raisins sont mes roses anglaises et mon vignoble est un jardin. Certes un peu plus grand que d'autres.`**

### 🏛 有機認証 —— **2 つの OBP ヴィンテージの両方に届く**

🏛 **Agence Bio opendata を **SIRET で**照会した（`?siret=44488780600016`。`CDX-85` に従い名前照会は使っていない）:**

| 項目 | 🏛 実測値 |
|---|---|
| `numeroBio` | **106439** |
| `siret` | **44488780600016** |
| `datePremierEngagement` | 🔴 **2005-08-04** |
| `certificats[0].organisme` | **Ecocert France** |
| `certificats[0].etatCertification` | **ENGAGEE** |
| `certificats[0].dateEngagement` | **2005-08-04** |
| `certificats[0].dateSuspension` | 🔴 **null** |
| `certificats[0].dateArret` | 🔴 **null** |
| `productions` | **Raisin de cuve** |
| `activites` | **Production** |
| `mixite` | 🔴 **Non** |

🔴 **`CDX-76` / `CDX-90` の罠を明示的にチェックした: `dateSuspension` も `dateArret` も null である。すなわち 2005-08-04 以降、**中断なく**認証期間内である。**
🔴🔴 **したがって 2018 年収穫・2020 年収穫のどちらも、**認証開始から 13 年後・15 年後**であり、認証期間に完全に含まれる。「オーガニック（Ecocert 認証）」と言ってよい**（ただし §Staff Notes ⚠️ ② の限定付き）。
🏛 **登記側も独立に一致する: ① の `complements` に `est_bio: true`。**

⚠️ 🔴 **ビオディナミは「認証」ではない。** ✅ **造り手が書くのは `pratique […] la biodynamie` という**実践**であって、Demeter / Biodyvin などの認証取得ではない。**本 run で Demeter・Biodyvin の名簿は照会していない。**「ビオディナミ認証」とは言わない。** → §Open Questions 7・§Staff Notes ⚠️ ②

⚠️ 🔴 **② C. TREMBLAY（ネゴシアン、SIRET `79451788800010`）は Agence Bio に **0 件**である。**④ LES CABOTTES（`89365206500010`）も **0 件**。**すなわち有機認証を持つのは ① の栽培法人だけである。**⚠️ **OBP の 2 本がどちらの法人の瓶詰めかは確認できていないため、「この瓶は有機認証品である」と断定はできない。** → §Staff Notes ⚠️ ③

### 🏛 HVE —— 不在（陽性対照付き）

🔴 🏛 **HVE 公式 annuaire（`data.gouv.fr`、2025-06-01 版、3,240,226 B）を **Python で `decode('latin-1')` → `csv.reader(delimiter=';')`** で読んだ。`grep` は一切使っていない（`CDX-78` as corrected by `D-2026-08-08-10`）。**

| 測定 | 実測値 |
|---|---|
| **`csv.reader` 行数** | 🔴 **25,330** |
| **`splitlines()` 行数** | 🔴 **25,446**（差 **116** ＝ 引用フィールド内の裸 LF。Batch 23 の 2 エージェントの実測と一致） |
| **陽性対照（アクセント文字を含む行）** | 🔴 **6,890 行**（latin-1 デコードが機能している証拠） |
| **ヘッダ** | `Nom ou Raison sociale; Adresse; Code Postal; Région ; Département; Commune; Site internet; Activité principale animale; Activité principale végétale; Vente directe; Date de certification` |
| **Vosne-Romanée / Morey-Saint-Denis / Gevrey-Chambertin を含む行** | **9 行** |
| 🔴 **Côte-d'Or の Tremblay** | 🔴 **0 件** |

⚠️ **同 annuaire は掲載同意を出した事業者のみを収録する。不掲載は「未認証」の証明ではない。**⚠️ **加えて、有機認証（Ecocert）と HVE は別制度であり、片方の不在はもう片方に何も含意しない。**

---

## Winemaking

✅ **造り手の一次記述はこの 1 文がすべてである（`/cecile-tremblay`）:**

🔴 ✅ **`Les vendanges sont manuelles et les raisins sont vinifiés pendant trois semaines en cuve bois. Ils sont ensuite pressés puis mis en fût pendant quinze à dix-huit mois.`**

つまり確実に言えるのは 3 点だけである:
1. ✅ **手摘み**
2. ✅ **木桶（`cuve bois`）で **3 週間** の醸し**
3. ✅ **圧搾後、樽で **15〜18 か月** の熟成**

⚠️ 🔴 **以下は造り手からも機関からも 1 行も取れていない。推測で埋めていない:**
- ⚠️ **除梗率・全房比率**（`vinifiés en cuve bois` は容器の話であって除梗の話ではない）
- ⚠️ **酵母（野生 / 培養）**
- ⚠️ **ピジャージュ／ルモンタージュの別**
- ⚠️ **新樽比率・樽メーカー・樽サイズ**
- ⚠️ **SO2 添加量、清澄・濾過の可否**
- ⚠️ **キュヴェ別の差**（上記の「3 週間 / 15〜18 か月」は**ドメーヌ全体の記述**であり、村名と 1er cru で同じとは書かれていない）

⚠️ 🔴 **`quinze à dix-huit mois` は幅であって、2018 年産・2020 年産の実績値ではない。特定ヴィンテージの月数として引かない。**

---

## Style

⚠️ 🔴 **本件の 2 本について、造り手はテイスティング記述を 1 行も公開していない。以下はアペラシオンの一般的性格（🏢 BIVB）であって、この造り手・このヴィンテージの記述ではない。**

🏢 **AOC Morey-Saint-Denis（赤）—— 行 A のアペラシオン:**
- 🏢 **`its colour is usually a full, firm, bright ruby, carmine or intense garnet with purplish highlights.`**
- 🏢 **`The bouquet is partly of black fruits (blackcurrant, bilberry) and partly of red, pitted fruits such as cherries. Variants include bramble, violet, liquorice, and fruits conserved in liquor.`**
- 🏢 **`When older it often evokes the "wildwood" scents of game, leather, and moss, even truffle.`**
- 🏢 **`Sustained and structured, this wine lingers in the mouth without flinching - it has just the right balance between body and fruit. With its rounded tannins and mouth-filling generosity, it sings tenor, so to speak, in the Burgundian choir.`**
- 🏢 **`The appellation forms a bridge, between the wines of Gevrey-Chambertin and those of Chambolle-Musigny.`**
- 🏢 **提供温度 `13 to 15°C`。合わせ = `Feathered game, braised or roasted` / `a fine rib steak or a nice thick beef blade` / `Soft-centred cheeses`**

🏢 **AOC Nuits-Saint-Georges（赤）—— 行 B のアペラシオン:**
- 🏢 **`Their colour is an intense crepuscular crimson with a hint of mauve. The nose often features rose and liquorice. The young red wine has aromas of cherry, strawberry and blackcurrant, and when matured, leather, truffle, fur, game. Notes of macerated fruits (prune) complete the picture.`**
- 🏢 **`Muscular and vigorous, chewy and full-bodied, its structure is both well built and well-balanced and it is long in the mouth. It is most fully enjoyed after several years' laying down which rounds it out and underlines its sensuality and breeding.`**
- 🏢 **`powerful and strongly-built, this is the wine that confers on the Côte de Nuits its noble reputation of a sturdy character.`** 合わせ = `roast lamb, rib steak, or breast of fattened duck` / `carp in red-wine sauce` / `Epoisses, Langres or Soumaintrain`
- 🏢 **提供温度 `15 to 16°C`**

🔴 **2 本の温度指示が 🏢 の一般記述の段階で既に違う（13–15 ℃ と 15–16 ℃）。サービス側で使える数少ない実用差である。**
⚠️ **ただしこれはアペラシオン平均であり、この造り手のスタイル（4 ha・ビオディナミ・木桶 3 週間）を反映したものではない。**

---

## Important Cuvées

### 🔴 行 A — `'Très Girard,' Morey-Saint-Denis` / 2020 / $1920

| | |
|---|---|
| **メニュー印字** | 🔍 **`Cécile Tremblay` ／ `'Très Girard,' Morey-Saint-Denis` ／ `2020` ／ `1920`** |
| ✅ **造り手の表記** | ✅ **`Morey-Saint-Denis Très Girard`（`LES VILLAGES` の下）** |
| 🏛 **アペラシオン** | 🏛 **AOC Morey-Saint-Denis（村名）。生産コミューンは Morey-Saint-Denis 1 つのみ** |
| 🔴 **格** | 🔴 **村名。**`Très Girard` は CDC の premier cru 20 climat に**無い**。→ OBP が `Premier Cru` を刷っていないのは**正しい**** |
| 🏛 **品種** | 🏛 **`pinot noir N` 主品種（副品種は混植 15 % まで）** |
| 🏛 **ラベル表示規則** | 🏛 **村名区画の climat 名は「アペラシオン名の**後ろ**に置き、**アペラシオンの半分以下**の文字サイズ」** |
| 🏛 **最短市販開始** | 🏛 **2021-07-01（収穫翌年の 6/30 以降）** |
| 🔍 **canonical** | 🔍 **0 件** |

### 🔴 行 B — `'Les Murgers,' Nuits-Saint-Georges Premier Cru` / 2018 / $2640

| | |
|---|---|
| **メニュー印字** | 🔍 **`Cécile Tremblay` ／ `'Les Murgers,' Nuits-Saint-Georges Premier Cru` ／ `2018` ／ `2640`** |
| ✅ **造り手の表記** | ✅ **`Nuits-Saint-Georges "Les Murgers"`（`PREMIERS CRUS` の下）** |
| 🏢 **BIVB の表記** | 🏢 🔴 **`NUITS-SAINT-GEORGES 1ER CRU - Aux Murgers`** |
| 🏛 **法令上の climat 名** | 🏛 🔴 **`Aux Murgers`**（`NOM DE CLIMAT` 欄・`LIEUDIT` 欄とも） |
| 🔴 **格** | 🔴 **1er cru。→ OBP が `Premier Cru` を刷っているのは**正しい**** |
| 🏛 **ラベル表示規則** | 🏛 **1er cru の climat 名は「アペラシオン名の後ろ、**アペラシオンと同じ大きさまで**可」** |
| 🏛 **最短市販開始** | 🏛 **2019-07-01** |
| 🔍 **canonical** | 🔍 **0 件** |

### 🔴 `_parts.label` の判定 —— **2 行とも `present / 正しく抽出されている`**

🔴 **判定手順:**
1. 🔍 **節内対照。`FRANCE | RED > BURGUNDY` 節は **164 行**、うち `_parts.label` が非 null は **81 行**。非 null 側は `'Les Charmes,' Chambolle-Musigny Premier Cru` の型（引用符付き climat が先頭）。本件 2 行はどちらもこの型である。**
2. ✅ **造り手側の対照。造り手の公開キュヴェ一覧に、まさに `Très Girard` と `Les Murgers` が**そのままの綴りで**存在する。**
3. 🏛 **法令側の対照。両アペラシオンとも climat 名の付加を明文で許している（第 XII 章 2°）。**
4. 🔴 **結論: `_parts.label` は 2 行とも**正しい**。`unprinted` でも `section_carried` でもない。**⚠️ **ただし行 B の `Les Murgers` は**法令名ではなく造り手のラベル名**である。canonical 昇格時に法令名 `Aux Murgers` へ正規化するか、造り手表記を保つかは**設計判断**であり、本書は決めない。** → §Canonical Conflict ②

⚠️ 🔴 **限界: ラベル現物の画像は 1 枚も取得していない（TTB COLA が challenge、造り手サイトはラベル画像を掲載していない）。上記は節内 164 行の対照・造り手の公開一覧・法令の表示規則の 3 点で決めた判定であり、瓶に刷られた文字の直接確認ではない。**

### ✅ 参考 —— 造り手の他のキュヴェ（OBP 行には結び付かない）

✅ **`Bourgogne "La Croix Blanche"` ／ `Chambolle-Musigny "Les Cabottes"` ／ `Vosne-Romanée "Vieilles Vignes"` ／ `Nuits-Saint-Georges "Albuca"` ／ `Chambolle-Musigny 1er "Feusselottes"` ／ `Vosne-Romanée 1er "Les Rouges du Dessus"` ／ `Vosne-Romanée 1er "Les Beaumonts"` ／ `Chapelle Chambertin`（GC）／ `Echezeaux "du Dessus"`（GC）**

🔴 **`Les Cabottes` は 2021 年設立の EARL の登記名でもある（🏛 SIREN `893652065`）。キュヴェ名と法人名が同一である事例として記録する。**⚠️ **因果（キュヴェ名が先か法人名が先か）は不明。**
⚠️ 🔴 **`Les Beaumonts`（✅ 造り手）と `Les Beaux Monts`（🏢 BIVB / 法令側）も綴りが割れている。`Aux Murgers` / `Les Murgers` と**同じ割れ方が 2 箇所**で起きている。**

---

## Staff Notes

### 芯 3 点

🔴 **① 4 ヘクタール、2003 年、家族の畑から。**
✅ **造り手の言葉で言えば「私が耕す 4 ヘクタールの畑、その大部分は家族の土地から来ている」。**🏛 **登記もその構造を持っている —— 栽培する EARL（2003 年）とは別に、兄弟 3 人が無限責任社員として並ぶ土地保有の GFA（2006 年）が同じ住所に立っている。**🔴 **小さい。ヴォーヌ・ロマネに住み、モレ＝サン＝ドニで醸す。**

🔴 **② メニューの 2 行は、造り手自身が書いている 2 行そのままである。片方は村名、片方はプルミエ・クリュ。その刷り分けは法令とも一致している。**
🏛 **`Aux Murgers` はニュイ＝サン＝ジョルジュの 41 プルミエ・クリュの 1 つ。`Très Girard` はモレ＝サン＝ドニの 20 プルミエ・クリュには**入っていない**村名の区画。**
🔴 **ただし「Les Murgers」はドメーヌの言い方で、法令とブルゴーニュ委員会は「Aux Murgers」と書く。同じ畑である。**（客に聞かれたら「造り手はこう書きます」と言えばよい。「メニューの誤記」ではない。）

🔴 **③ 有機認証は 2005 年から途切れていない。2018 も 2020 も認証期間の中にある。**
🏛 **Ecocert France、`datePremierEngagement 2005-08-04`、中断（`dateSuspension`）も打ち切り（`dateArret`）も無し。**✅ **造り手は「2003 年の創設以来、有機とビオディナミ」と書く。**⚠️ **認証があるのは有機の方だけ。ビオディナミは造り手の実践であって認証ではない。**

### ⚠️ 言ってはいけないこと (must-not-say)

⚠️ 🔴 **① 誰から相続したか、どのドメーヌを継いだかを語らない。**
✅ **造り手が書いているのは `une grande partie sont issues des terres familiales`（大部分は家族の土地から）だけである。**🔴 **先代の名前も、旧ドメーヌ名も、分割の経緯も、本書はどの層からも取得していない。**🔴 **「〜家の畑を受け継いだ」「〜の孫娘」といった系譜の物語を**足さない**。** → §Open Questions 3

⚠️ 🔴 **② 「ビオディナミ認証」と言わない。「Demeter」「Biodyvin」と言わない。**
🏛 **確認できた認証は Ecocert の**有機**のみである。**✅ **ビオディナミは造り手の自称する**実践**である（`influence astrale`、`tisanes`、`dynamisation de l'eau`）。**🔴 **「ビオディナミ認証取得」は現時点で根拠が無い。**

⚠️ 🔴 **③ 「この瓶はドメーヌもの（自社畑）である」と断定しない。**
🏛 **`Cécile Tremblay` の名の下には、栽培法人（EARL、有機認証あり）と**ネゴシアン法人（SARL `46.34Z`、2013 年設立、有機認証なし）**の両方が登記されている。**🔴 **OBP の 2 本がどちらの瓶詰めかは、ラベルを見るまで分からない（COLA 未取得）。**⚠️ **「ドメーヌもの」と言い切らず、「本人のワイン」と言うのが安全である。**

⚠️ 🔴 **④ 面積を 1 つの数字で言い切らない。**
✅ **造り手 4 ha ／ 🏢 BIVB 7 ha。**⚠️ **どちらかに丸めた瞬間に、もう一方の公式ソースと矛盾する。「4 ヘクタールほどを本人が耕している」と造り手側を引くなら、出典を造り手だと明示する。**

⚠️ 🔴 **⑤ 醸造の細部を埋めない。**
✅ **取れているのは「手摘み」「木桶で 3 週間」「樽で 15〜18 か月」の 3 点だけである。**🔴 **全房か除梗か、新樽比率、野生酵母か —— **1 行も公開されていない**。ソムリエの一般知識で補完しない。**

⚠️ 🔴 **⑥ テイスティング・ノートを造り手のものとして語らない。**
⚠️ **§Style の記述はすべて 🏢 BIVB のアペラシオン一般記述である。この造り手のこの区画・このヴィンテージの記述は 0 行である。**

⚠️ **⑦ `Très Girard` を「モレ＝サン＝ドニのプルミエ・クリュ」と言わない。**村名である。🏛 **CDC の 20 climat 一覧に無い。**

---

## Akio's Insight

🖋 *（Akio 専用。本エージェントは記入しない。）*

---

## Canonical Conflict

🔴 **本節は**エスカレーションのみ**である。canonical・`REGISTER.md`・`research/out/`・`research/store/` を一切変更していない。**

### ① `_collision_risk: LOW` は実測で支持されない（`CDX-87` 型の発火条件）

🔍 **本件 2 行の `_collision_risk` は `LOW`。しかし実測すると:**
- 🔍 **canonical 383 生産者に `Bessin-Tremblay`（Chablis、2 件）が実在する。**
- 🏢 **BIVB の生産者フィシュ 1,167 件に Tremblay 姓の生産者が **3 者**（Cécile / Gérard / Bessin-Tremblay）。**
- 🏛 **HVE annuaire にロワールの `SCEA TREMBLAY` が実在する。**

🔴 **すなわち `Tremblay` は「ブルゴーニュ内に複数、フランス内に多数」の姓である。本件が衝突しなかったのは正規化トークンに `cecile` が残ったからにすぎない。**⚠️ **`Tremblay` 単独、あるいは `Domaine Tremblay` と刷られた行が将来来た場合、`Cécile Tremblay` / `Gérard Tremblay` / `Bessin-Tremblay` の 3 者が同時に候補になる。** 🔴 **`CDX-87`（曖昧一致に `exact` が刻印される）の再発点として escalate する。本書は解決しない。**

### ② 行 B の climat 名は 3 層で割れている（正規化方針の未決点）

| 層 | 表記 |
|---|---|
| 🏛 **INAO CDC（法令）** | **`Aux Murgers`** |
| 🏢 **BIVB（機関）** | **`Aux Murgers`** |
| ✅ **造り手** | **`Les Murgers`** |
| 🔍 **OBP メニュー** | **`Les Murgers`** |

🔴 **同型の割れが `Les Beaumonts`（造り手）vs `Les Beaux Monts`（BIVB）でも起きている。**
🔴 **canonical 昇格時に「法令名に正規化する」か「造り手表記を保持し法令名を別フィールドに持つ」かは設計判断であり、本書では決めない。**⚠️ **ただし**どちらか一方だけを保持すると、もう一方での照合が必ず落ちる**ことは測定済みの事実として escalate する。**

### ③ 🔴🔴 書かなかった Burguet 側に、canonical / matcher の**明白な取り逃し**がある

🔍 **OBP の Burguet 2 行（`d2b7001157` = 2006 / `27fc5c2455` = 2005）の evidence は `canonical 384 生産者に一致・別名・近似いずれも無し: 'Jean-Luc & Eric Burguet'`。**
🔍 🔴🔴 **しかし canonical には `burguet-clos-de-beze-2005`（`producer: "Alain Burguet"` / `name: "Chambertin-Clos de Bèze"` / `vintage: "2005"` / `classification: "Grand Cru"`）と `burguet-clos-de-beze-2006` が**実在する**。アペラシオンもヴィンテージも完全一致である。**
🔴 **matcher が落としたのは「`Jean-Luc & Eric Burguet`」と「`Alain Burguet`」がトークン集合として一致しないため（`{jean, luc, eric, burguet}` ≠ `{alain, burguet}`）と見られる。**🔴 **これは Leroy 型（canonical に正解が在るのに matcher が届かない）である。**⚠️ **世代交代で名義が変わる生産者一般に効く欠陥である。**
🔴 **さらに 🏛 登記が示す構造:**
- 🏛 **`ALAIN BURGUET`（SIREN `304408164`、個人事業、NAF `01.1G`、siège `date_debut_activite 2004-12-31`、**`etat_administratif: C`（cessée）・siège は `F`****）—— **2005/2006 当時に存在し、いま消えている法人**
- 🏛 **`DOMAINE ALAIN BURGUET`（SIREN `482595501`、EARL、`01.21Z`、**`date_creation 2005-01-01`**、Gérant `BURGUET JEAN-LUC PAUL YVON` 1975 年生）**
- 🏛 **`SARL DU DOMAINE ALAIN BURGUET`（SIREN `394303770`、**`46.34Z` 飲料卸**、`date_creation 1994-03-01`）—— **ネゴシアン法人。2005/2006 当時も稼働****
- 🏛 **`SCI ALAIN BURGUET`（`397545609`、`68.20B`、1994 年）／ `JLB`（`794528281`、`64.20Z` 持株、2013 年）**

🔴🔴 **すなわち Batch 23 の Georges Laval で観測された「対象ヴィンテージは今は存在しない前身法人の下で造られていた」が、Burguet でも**登記上そのまま成立している**（個人事業 `ALAIN BURGUET` が 2004-12-31 で終わり、EARL が 2005-01-01 で始まる —— **2005 年ヴィンテージはこの継ぎ目の上にある**）。**
⚠️ 🔴 **「Clos-de-Bèze をどう手に入れたか」は本書では**答えない**。登記が言えるのは「`46.34Z` のネゴシアン法人が同一住所に存在した」という**可能性の存在**だけであり、実際に何が起きたかは一次資料か現物ラベルでしか決まらない。** → Burguet を将来書く担当者への申し送り。

### ④ intake evidence テンプレートの「384」（`CDX-69` の再確認）

🔍 **本件 2 行の evidence 文字列は `canonical 384 生産者に…` と刷る。**🔍 **実測は 928 レコード / **383** 生産者。**⚠️ **結論（不一致）は正しいので実害は出ていないが、**刷られている母数が誤っている**。既知 `CDX-69` の再現として記録する。**

---

## Sources

### 🔴 Part-A プローブ（Internet Archive CDX）—— 全量

**クエリ形式:** `https://web.archive.org/cdx/search/cdx?url=<domain>&matchType=domain&output=text&fl=timestamp,original,statuscode,mimetype&collapse=urlkey&limit=1000`

| ドメイン | 帰属候補 | URL 数 | 判定 |
|---|---|---|---|
| `domaine-cecile-tremblay.com` | Tremblay | **0** | ❌ 不存在 |
| `cecile-tremblay.com` | Tremblay | **0** | ❌ |
| `cecile-tremblay.fr` | Tremblay | **0** | ❌ |
| `domainececiletremblay.fr` | Tremblay | **0** | ❌ |
| `domaine-tremblay.fr` / `tremblay-vins.com` | Tremblay | **0 / 0** | ❌ |
| `domainececiletremblay.com` | Tremblay | **1** | ⚠️ 2008-10-07 の 301 のみ |
| ✅ 🔴 **`domaine-ceciletremblay.fr`** | **Tremblay（確定）** | 🔴 **32** | ✅ **本物。2020-05-15 〜 2022-04-01** |
| `domaine-burguet.com` / `alain-burguet.com` / `domaine-alain-burguet.fr` / `alainburguet.com` / `domaine-burguet.fr` / `burguet-vins.fr` / `burguet-gevrey.com` / `mesfavorites.fr` | Burguet | **すべて 0** | ❌ |
| ⚠️ **`burguet.fr`** | ❌ **別事業者** | **55** | 🔴 **木質パネル製造業（`panneaux-marine` / `panneaux-menuiserie`）。ワインと無関係** |
| ⚠️ **`burguet.com`** | ❌ **別事業者** | **1000（上限）** | 🔴 **`amalio-burguet-taller…` ＝ スペインの家具工房。ワインと無関係** |
| ⚠️ 🔴 **`domainealainburguet.com`** | **Burguet（名義上）** | 🔴 **3（すべて 2025-07-11）** | 🔴 **Gandi のパーキング頁。RDAP 登録 `2025-04-02`。中身は一度も存在しない** |

🔴 **`burguet.fr` / `burguet.com` は、Batch 23 の Brochet-Hervieux 罠と同型の「ドメイン名だけが一致する別の実在事業者」である。cuvée 名も住所も一致しないことで排除した。**

### ✅ 造り手（一次）

| URL | 取得 | 内容 |
|---|---|---|
| ✅ `https://www.domaine-ceciletremblay.fr/` | **200 / 364,546 B** | トップ |
| ✅ `…/le-domaine` | **200 / 378,973 B** | 哲学・4 ha・ビオディナミ |
| ✅ `…/cecile-tremblay` | **200 / 378,748 B** | 農法・醸造（3 週間 / 15–18 か月） |
| ✅ 🔴 `…/les-appellations` | **200 / 373,055 B** | **キュヴェ全一覧（本書の中核）** |
| ✅ `…/contact` | **200 / 370,179 B** | `businessLocationFormatted: 8 Rue de Très Girard, Morey-Saint-Denis` / `domainetremblay@yahoo.fr` |
| ✅ `…/galerie` | **200 / 432,810 B** | 画像のみ |
| ✅ 🔴 `…/_files/ugd/425b2d_328f27c5b1fa4bfda68868de272d89e3.pdf` | **200 / 159,303 B ／ md5 `fe968dd7b398c6adf41bc827fa53ebad`** | **mentions légales（SIRET 一致の根拠）** |
| ✅ `…/sitemap.xml`（`pages-sitemap.xml`） | **200** | 全 6 URL・`lastmod 2025-02-11` |

### 📄 Internet Archive（同一ドメインの旧版）

| URL | 取得 | 所見 |
|---|---|---|
| 📄 `web.archive.org/web/20200804000700/…/les-appellations` | **200 / 375,458 B** | 🔴 **2026-08-08 現在の内容と文字列一致。`Très Girard` と `Les Murgers` が 2020-08-04 時点で既に published** |
| 📄 `…/20200804001446/…/le-domaine` | **200 / 380,790 B** | 同一 |
| 📄 `…/20200803230959/…/cecile-tremblay` | **200 / 378,760 B** | 同一 |

### 🏛 公的登録・法令

| 出典 | 取得内容 |
|---|---|
| 🏛 `recherche-entreprises.api.gouv.fr/search?q=cecile+tremblay&departement=21` | **`total_results: 8`。①〜⑥ の 6 法人を特定。NAF による事前絞り込みは**行っていない**（`CDX-95`）** |
| 🏛 同（`q=burguet&departement=21`） | **`total_results: 11`。7 Burguet 法人を特定（§Canonical Conflict ③）** |
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=44488780600016` | **`numeroBio 106439` / Ecocert / `2005-08-04` / `dateArret: null`。**SIRET 照会のみ、名前照会は不使用（`CDX-85`）**** |
| 🏛 同（`?siret=79451788800010` / `89365206500010` / `48259550100016` / `39430377000017`） | **すべて `nbTotal: 0`（陰性対照）** |
| 🏛 `static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv` | **3,240,226 B ／ latin-1 明示デコード ／ `csv.reader` 25,330 行 ／ 陽性対照 6,890 行 ／ Côte-d'Or の Tremblay 0 件** |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDC-MoreySaintDenis.pdf` | **440,659 B ／ 16 頁 ／ AOC 名 `Morey-Saint-Denis` 単一 ／ `Version n° 2.2 du 14/09/2010`** |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDCNuitsSaintGeorges.pdf` | **450,251 B ／ 16 頁 ／ AOC 名 `Nuits-Saint-Georges` 単一 ／ `Version n°2.2 du 20/09/2010`** |
| 🏛 AFNIC RDAP `domaine-ceciletremblay.fr` | **registration `2019-01-09T09:53:29Z` / expiration `2028-01-09` / GANDI / registrant 匿名代行** |
| 🏛 Verisign RDAP `domainealainburguet.com` | **registration `2025-04-02T12:30:49Z` / GANDI**（Burguet 側の判定根拠） |

🔴 **`D-2026-08-08-03` / `CDX-92` の適用結果:** 両 PDF とも `file` が PDF と認めたうえで、**per-page の先頭行を全 16 頁走査**し、15 頁が同一の PNO ヘッダであること、本文の `appellation d'origine contrôlée « … »` の中身が単一 AOC であることを確認した。**束ね（複数 AOC）でも別 AOC でもない。**⚠️ **なお Morey の CDC は `aire de proximité immédiate` に Côte-d'Or の多数コミューン（Chassagne-Montrachet、Brochon ほか）を列挙しており、**ブルゴーニュ全域に効く構造的デコイ**が本文中に現に存在する。名前の出現頻度で AOC を判定していたら誤判定していた。**

### 🏢 機関発行者（BIVB）

| 出典 | 取得内容 |
|---|---|
| 🏢 `bourgogne-wines.com/sitemap.xml` | **1,387,087 B ／ `<loc>` 実測 **4,194** ／ うち生産者フィシュ `passionate-men-and-women` **1,167** ／ 連絡フィシュ **1,123**** |
| 🏢 生産者フィシュ `tremblay-cecile-vosne-romanee-21700` | **200 / 89,579 B。アペラシオン 10 件・7 ha・輸出先 22 か国・GPS・公式サイトリンク** |
| 🏢 AOC 頁 `morey-saint-denis` | **200 / 94,100 B。85.90 ha / 20 1er cru / 5 GC / 官能記述** |
| 🏢 AOC 頁 `nuits-saint-georges` | **200 / 95,280 B。289.36 ha / 41 1er cru / 官能記述** |

🔴 **sitemap 全量列挙により、BIVB における Tremblay の存在は**証明された存在**であり、Burguet の存在も同様である（両者とも BIVB は代弁している）。**🔴 **これが `D-2026-08-08-09` の訂正が正しいことの本バッチでの実例である —— **機関はどちらも代弁しているのに、書けたのは一次発信が回収できた方だけ**だった。**

### ⚠️ TTB COLA —— 2 アクションとも challenge（`CDX-46` / `D-2026-08-08-02`）

| アクション | 結果 |
|---|---|
| **basic search（`publicSearchColasBasic.do`）** | **HTTP 200 / 47,193 B ／ 本文は `window["bobcmn"]` の bot challenge** |
| **`viewColaDetails.do?action=publicFormDisplay`** | **HTTP 200 / 51,901 B ／ 同じ challenge** |

🔴 **`D-2026-08-08-02` に従い、片方が challenge でももう片方を 1 回試した。両方 challenge だったので停止した。**
🔴🔴 **記録: **取得できなかった ≠ 登録が無い**。**🏢 **BIVB が米国輸出を明示している以上、COLA が存在する蓋然性は高い。**
⚠️ **`CDX-86`（ラベル画像 endpoint が前回の画像を返す）は本 run では発火していない —— **画像を 1 枚も取得していない**ため。md5 を報告すべき画像は 0 枚である。**
⚠️ **`CDX-87` 型のブランド検索分割（`TREMBLAY` / `DOMAINE CECILE TREMBLAY` / `CECILE TREMBLAY` を別々に引く）も、challenge のため実行できていない。** → §Open Questions 5

### 📋 意図的に取得しなかった URL

| URL / 対象 | 理由 |
|---|---|
| 🚫 **`https://www.domaine-ceciletremblay.fr/galerie?lightbox=dataItem-*`（CDX に 23 件）** | 🔴 **造り手自身の `robots.txt` が `Disallow: *?lightbox=` を明記（`D-2026-08-06-12`：拘束的）。live も archive も取得していない。**⚠️ **失ったのはギャラリー画像のキャプション（ラベル画像が含まれる可能性があった）。実測コスト = **23 URL**** |
| 🚫 **`fr.wikipedia.org/wiki/Morey-saint-denis_(AOC)`** | 🔴 **Wikipedia は全面禁止。検索結果に現れたが開いていない** |
| 🚫 **`en.wikipedia.org/wiki/Domaine_de_la_Romanée-Conti`** | 🔴 **同上** |
| 🚫 **`instagram.com/p/…`、`marcheauxvins.com`、`totalgrandcru.com`、`vosne-romanee.fr`** | ⚠️ **小売・SNS・非公式まとめ。一次でも機関でもない。方針により不使用** |

### 🔴 `CDX-45`（ToS vs robots.txt）—— **本件では発火しなかった。理由を明示する**

🔴 **`domaine-ceciletremblay.fr` の `robots.txt` は `User-agent: * / Allow: /` で、禁止は `*?lightbox=` の 1 パターンのみ。**
🔴 **「mentions légales」を全文読んだ（1 頁）。内容は**事業者の身元表示と制作者クレジットだけ**であり、**複製禁止条項も、自動取得／データマイニング禁止条項も、利用規約そのものも存在しない**。**
🔴 **したがって `CDX-45` の対立（ToS が禁じ robots.txt が許す）も、その逆（robots.txt が ToS より厳しい）も、本件では成立していない。**⚠️ **フランス式の `mentions légales` に**複製制限**が書かれている例（Batch 23 の指摘）とは異なる形であり、本件は「身元表示のみ」型である。**
🔴 **派生した未決問題（現サイトの ToS が複製を禁じるとき 📄 Archive 層を使ってよいか）について、本書の立場:** 🔴 **本件では**禁止が存在しないので Archive 層をフルに使った**（3 頁の本文を復元）。**⚠️ **したがって本書は当該ルールについて新しい証拠を提供しない。**⚠️ **ただし 1 点だけ測定として記録する —— **Archive 層から得た 3 頁は、live 層と文字列が完全一致した**。すなわち本件に限れば Archive 層の追加価値は「内容」ではなく「**日付**」だった（2020-08-04 時点で既に published だったという時制の証明）。**CDX index だけでは、この「straddle の証明」はできなかった**（index は URL と status しか持たない）。中間立場（index のみ・本文は取らない）を採っていたら、本書の中心的な主張である「造り手の声が 2018/2020 を挟む」の**内容側の確認**は落ちていた。** 🔴 **判断は Akio に委ねる。**

---

## Confidence

reached_70: YES
estimated_completeness: 84%
confidence: Medium

| 節 | 完成度 | 支配的レイヤー | 主な欠落 |
|---|---|---|---|
| **Identity** | **95%** | 🏛 登記 6 法人＋役員＋ RDAP ＋ SIRET 一致 | 持分比率（登記が公表しない）・Weygandt の米国側同一性 |
| **Overview** | **90%** | ✅ キュヴェ全一覧・🏢 BIVB 独立一覧 | 面積が 4 ha / 7 ha で割れる |
| **History** | **60%** | 🏛 登記 7 日付・📄 CDX 3 日付 | 🔴 **相続の中身が 0。家族史の一次資料が存在しない** |
| **Location** | **95%** | 🏛 CDC 2 本（頁単位検証済み）＋ 🏢 AOC 頁 2 本 | 収量数値（取消線併記のため不採用）・cadastre 未取得 |
| **Farming** | **90%** | ✅ 造り手＋🏛 Agence Bio（SIRET 照会・`dateArret: null` 確認）＋🏛 HVE 陰性（陽性対照付き） | ビオディナミ認証の有無 |
| **Winemaking** | **45%** | ✅ 1 文のみ | 🔴 **除梗・酵母・新樽比率・SO2・清澄濾過がすべて未公開** |
| **Style** | **35%** | 🏢 BIVB のアペラシオン一般記述のみ | 🔴 **造り手のテイスティング記述 0 行・ヴィンテージ記述 0 行** |
| **Important Cuvées** | **90%** | ✅ 造り手表記＋🏛 法令の climat 一覧＋🏛 表示規則 | ラベル現物（COLA challenge） |
| **Canonical Conflict** | **95%** | 🔍 canonical / mapping / shells を全走査 | — |
| **Sources** | **95%** | 全経路に陽性・陰性対照 | COLA のみ未到達 |
| 🔴 **総合** | 🔴 **84%** | ✅ **一次層が中核（Leroy が 📄 に依存したのと対照的に、本件は ✅ が現に生きている）** | **Winemaking と Style が天井を下げている。両方とも「造り手が書いていない」ことに起因し、埋める手段は現物ラベルか蔵元取材しかない** |

🔴 **bar（70%）を超えた根拠:** ✅ **造り手の一次発信が現存し、SIRET で真正性が確定し、OBP の 2 行に**そのまま対応するキュヴェ行**を持っていること。**🏛 **加えて法令が 2 行の格を両方とも裏書きし、認証がヴィンテージに届くことが日付で確定していること。**
⚠️ **Medium に留めた根拠:** 🔴 **Winemaking 45% / Style 35%。造り手が書いていないものは書けない。ラベル現物（COLA）が取れれば Important Cuvées と Winemaking が上がるが、本 run では届かなかった。**

---

## Open Questions

1. ⚠️ 🔴 **耕作面積は 4 ha か 7 ha か。** ✅ 造り手 `les quatre hectares de vignes que je cultive` ／ 🏢 BIVB `the 7 hectares of the family estate`。**栽培 vs 家族所有、あるいは記述時点の差と推測できるが、どちらも公式ソースであり丸められない。**
2. ⚠️ 🔴 **`Les Murgers` と `Aux Murgers` の関係を canonical でどう持つか。** 法令・機関は `Aux Murgers`、造り手とメニューは `Les Murgers`。同型の割れが `Les Beaumonts` / `Les Beaux Monts` でも起きている。**正規化方針は設計判断（§Canonical Conflict ②）。**
3. ⚠️ 🔴 **相続の中身。** 🏛 GFA TREMBLAY（2006 年、兄弟 3 名）の存在は構造を示すが、**どの区画がどこから来たか**はどの層にも無い。**一次資料が存在しない可能性が高い（造り手が書いていない）。**
4. ⚠️ **2018 年産・2020 年産の収穫時に**実際に効力を持っていた** CDC 版。** 取得できたのは両アペラシオンとも 2010 年の PNO 版（取消線併記）である。**収量・糖度の数値は本書では確定していない。**
5. ⚠️ 🔴 **TTB COLA。** 2 アクションとも challenge。**再試行時は `TREMBLAY` / `CECILE TREMBLAY` / `DOMAINE CECILE TREMBLAY` を**別クエリとして**引くこと（`CDX-87`：COLA のブランド検索は部分一致ではない）。applicant 候補として `WEYGANDT` 姓を試す価値がある（🏛 LES CABOTTES の社員）。**⚠️ **`D-2026-08-08-02`：承認から収穫までのラグは最大 11 年以上あるので、日付で絞らないこと。**
6. ⚠️ **`Très Girard` の地籍上の lieu-dit 名の一次確認（cadastre / IGN）。** 村名級であることは確定しているが、綴りの一次確認は未取得。
7. ⚠️ **ビオディナミ認証（Demeter / Biodyvin）の有無。** 本 run では両名簿を照会していない。**「無い」ではなく「調べていない」。**
8. ⚠️ 🔴 **OBP の 2 本が ① EARL（有機認証あり）と ② SARL ネゴシアン（認証なし）のどちらの瓶詰めか。** ラベルの `mise en bouteille` 表記でしか決まらない。**§Staff Notes ⚠️ ③ の制約の根。**
9. ⚠️ **`domainececiletremblay.com` の 2008-10-07 の 301 の転送先。** 本 run では取得していない。**2008 年に何らかのサイトが存在した可能性を示す唯一の痕跡である。**
