# Gatinois

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素・`json.load` で読み `producer` 異なり数 実測 383）に `Gatinois` を `producer` に持つレコードは実測 1 件**（`gatinois-tradition-grand-cru-brut`）。全文字列走査でも `gatinois` は同 1 レコードのみ。
> ⚠️ **`CDX-69` に従い「canonical 384 生産者」は引用しない。実測は 383。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`champagnegatinois.com`・下記手順 0 で認証済み） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・INAO cahier des charges・`geo.api.gouv.fr`（INSEE COG）・Agence Bio opendata・HVE annuaire (data.gouv)・TTB COLA） ／ `🏢` **機関発行者** ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:b0f9086f52` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `'Tradition,' Grand Cru Brut` | NV | $150 | `alias` **0.9**（`producer_state: exact` / `cuvee_state: alias` / `vintage_state: exact`） |
>
> ---
>
> 🔴🔴 **【本ドシエの中心】matcher は正しく当てた。当てた先の canonical レコードが、少なくとも 4 つのフィールドで別のキュヴェを記述している。**
>
> **ブリーフ規則 13 は `exact` / `1.0` の行に向けて書かれているが、本行は `alias` / `0.9` である。それでも規則 13 を適用した結果、`CDX-146`・`-150`・`-151` と同型の欠陥が出た。**
> 🔴 **すなわち「`confidence` が 1.0 でないこと」もまた、正しさについて何の情報も持たない。突合すべきは常にレコード自身の散文と数値である。**
>
> | canonical `gatinois-tradition-grand-cru-brut` の記載 | ✅ 造り手自身の記載（`champagnegatinois.com`） | 判定 |
> |---|---|---|
> | `grapes`: **`Pinot Noir ~90%` / `Chardonnay ~10%`** | 🔴 **Brut Tradition は `Pinot Noir (80%), Chardonnay (20%)`** | 🔴 **不一致。90/10 は同家の Brut Millésimé と Brut Rosé の数値である。** |
> | `dosage`: **`~6 g/L`** | 🔴 **Brut Tradition は `Dosage: Brut, 7g/l`** | 🔴 **不一致。6 g/l は同家の Brut Millésimé と Brut Rosé の数値である。** |
> | `aging`: **`Minimum 36 months on lees`** | 🔴 **Brut Tradition は `Aged "sur lattes": 2 years minimum`** | 🔴 **不一致。3 年（36 か月）は同家の Brut Réserve の数値である。** |
> | `description` / `description_en`: **「約 8 ヘクタール」/「roughly 8 hectares」** | 📄 **造り手自身の旧版サイトは `A 7 hectare domaine tended like a garden`**（2016-06-22 / 2019-04-07 の 2 捕捉で一致）。**現行サイトは面積を一切公表していない。** | ⚠️ **不一致。造り手が publish した唯一の数字は 7 ha。** |
> | `description` / `description_en`: **「モンターニュ・ド・ランスを代表するグラン・クリュ村・アイ」/「Aÿ, one of the most prestigious Grand Cru villages of the Montagne de Reims」** | 🔴 **造り手は「アイの畑は Côte des Blancs・Montagne de Reims・Vallée de la Marne の 3 地区の結節点にある」と書く。「モンターニュ・ド・ランスの村」とは書いていない。** | 🔴 **§Canonical Conflict `C-2`。canonical 自身が他の 5 レコードで `Aÿ Grand Cru — Vallée de la Marne` と書いており、内部矛盾している。** |
> | `description` / `description_en`: **「米国ではルイ/ドレスナー・セレクションズがインポーターを務めます」/「Imported in the US by Louis/Dressner Selections」** | 🏛 **TTB COLA 2015-08 → 2026-08 の全 22 件・US 許可番号 8 件を実名まで解決。`Louis/Dressner` は 1 件も無い。** | 🔴 **§Canonical Conflict `C-3`。** |
> | `description` / `description_en`: **「すべてがグラン・クリュ（エシェル 100%）に格付け」/「100% échelle des crus rating」** | 🏛 **現行 cahier des charges に `échelle` は 1 回しか出ず、それは `à l'échelle de la parcelle`（区画スケール）という無関係な用法である。** | ⚠️ **§Canonical Conflict `C-4`。法令はパーセント尺度を用いず、17 コミューンの列挙で `grand cru` を定めている。** |
> | `description`: **「ルイ・シュヴァル＝ガティノワ」** | 🏛 登記は **`CHEVAL LOUIS PAUL MARIE CAMILLE`（生 1980-01）**、✅ サイトは **`Louis CHEVAL`** | ⚠️ **`Cheval-Gatinois` という複合姓を裏づける一次資料を本調査は取得していない。** |
> | `winemaking`: **`...structural backbone unusual in blanc de noirs style`** | 🔴 Brut Tradition は **80/20 のアッサンブラージュであり blanc de noirs ではない。**（同家に blanc de noirs は存在しない） | ⚠️ 軽度。**用語の誤用。** |
> | `subregion`: **`Aÿ Grand Cru`** ／ `type` `Champagne` ／ `color` `Blanc` ／ `vintage` `NV` | ✅ **`Terroir: Aÿ Grand Cru 100%` / `Non-vintage blend`** | ✅ **一致。** |
>
> 🔴 **一致しているのはアペラシオン・色・ヴィンテージ区分・テロワール表記だけである。技術データは 3 つとも別キュヴェのものが入っている。**
> ✅ **これは「古い数字が残っている」型ではない。**📄 **2016-06-22 の捕捉から 📄 2026-04-13 の捕捉、そして 2026-08-09 のライブまで、Brut Tradition の技術データは `80/20・2 years minimum・7g/l` で一字も動いていない**（下記手順 0 の表）。**canonical の 90/10・6 g/L・36 か月は、この 10 年間 一度も Brut Tradition の数値であったことがない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> ✅ **造り手のドメインは、許された経路のうち「rule 11 による認証」で確定した。ドメイン文字列が正しく見えることを根拠にしていない。**
>
> | 認証テスト | 実測 |
> |---|---|
> | 🏛 **INSEE siège 住所との一致** | ✅ **サイトの `Contact Us` が刷る `Champagne Gatinois, 7 Rue Marcel Mailly` は、INSEE avis de situation（SIRET `44510266800016`）が刷る `7 RUE MARCEL MAILLY` と一致する。** |
> | 🏛 **登記 gérant との一致** | ✅ **`wp-sitemap-users-1.xml` が公開する著者 slug は `louischeval` / `jdcamus` / `juliendev`。`louischeval` は登記の gérant `CHEVAL LOUIS PAUL MARIE CAMILLE`（生 1980-01）と一致する。** |
> | **キュヴェ名との一致** | ✅ **`/vin/grand-cru-brut-tradition/` が OBP 印字 `'Tradition,' Grand Cru Brut` と対応する。** |
> | ⚠️ **RDAP registrant（経路③）** | 🔴 **使えなかった。**`rdap.verisign.com` は registrant 連絡先を返さない（GDPR 秘匿。registrar `IONOS SE`、登録 `2014-11-05`、`last changed 2025-11-06`）。**この経路単独では認証できなかったことを記録する。** |
> | 🚫 **ドメイン名の順列推測** | **一度も行っていない**（`D-2026-08-08-14`・通算 0/33）。 |
>
> | 項目 | 実測 |
> |---|---|
> | 📄 **CDX ユニーク URL** | 🔴 **1,273**（`200`:1,088 / `404`:64 / `301`:36 / `401`:28 / `500`:26 / `-`:21 / `400`:6 / `302`:3 / `405`:1） |
> | 📄 **日付幅** | **2016-01-12 → 2026-02-03** |
> | 📄 **MIME 内訳** | `image/jpeg` 334 / `text/css` 187 / `image/png` 178 / **`text/html` 140** / `application/json` 121 / `application/javascript` 98。**PDF は 1 本のみ**（フィシュ PDF は無い） |
> | ✅ **CDX 陽性対照（同一 endpoint・同一パラメータ）** | **`inao.gouv.fr*` → 返る。**対照は生存（`CDX-111`） |
> | ✅ **造り手の声が回収可能な URL 数** | 🔴 **多数**（現行サイト 11 頁 FR ＋ 9 頁 EN ＋ 商品 5 頁 ×2 言語。すべて本 run で本文取得済み） |
> | **辞退した URL（`CDX-45`）** | 🔴 **0 本。**`champagnegatinois.com/robots.txt` は **126 B・`User-agent: *` を含む真正の robots.txt**（`CDX-156` の殻ではない）で、**禁止は `/wp-admin/` のみ**。ToS による辞退も発生していない。 |
>
> ⚠️ **`CDX-155` の鏡像を観測した。**`https://www.champagnegatinois.com/` は **200 / 113,368 B**、`/en/` は **200 / 112,785 B**、しかし **`/fr/` は 404（53,055 B）** である。**FR は言語プレフィクス無しのルート側に置かれている。**`/fr` を叩いて 404 を得た者は「FR コンテンツが無い」と結論しかねない。
>
> 📄 **Brut Tradition 技術データの時系列（`CDX-140` 対策：数値が版をまたいで再利用されていないかを実測）**
>
> | 捕捉 | URL | 実測 | `PN/Chard` | `sur lattes` | `Dosage` |
> |---|---|---|---|---|---|
> | 📄 **2016-06-22** | `/en/portfolio/grand-cru-brut-tradition/` | 71,176 B・md5 `bf8660e3f0b91c496bd9a64f56c0838e` | **80% / 20%** | **2 years** | **7 g/l** |
> | 📄 **2019-04-07** | 同上 | 85,629 B・md5 `6fde65fe255dc4e3803ba1c46a157b23` | **80% / 20%** | **2 years** | **7 g/l** |
> | 📄 **2022-10-01** | `/en/vin/brut-tradition-grand-cru/` | 59,980 B | **80% / 20%** | **2 years minimum** | **7 g/l** |
> | 📄 **2026-04-13** | 同上 | 56,278 B | **80% / 20%** | **2 years minimum** | **7 g/l** |
> | ✅ **2026-08-09（ライブ）** | 同上 | 74,021 B | **80% / 20%** | **2 years minimum** | **7 g/l** |
>
> 🔴 **`CDX-86`（同一セッション内で前回のバイト列が返る機構）ではない。**5 捕捉は**バイト長も md5 も互いに異なり**、それでも技術データだけが不変である。**内容の安定は実在の安定であって、キャッシュの産物ではない。**
>
> ---
>
> 🔴🔴 **【`CDX-153` を指示どおり再測定した。完全に再現した。】**
>
> 🏛 cahier des charges 3 版すべてで、**`Aÿ` の生ヒットは 0、`Ay` は 3、ダイアクリティカルを剥がすと `Ay` は 3。**
> ✅ **抽出は生きている**（文書内対照語 `Champagne` 29–34 / `cahier des charges` 8–13 / `Ambonnay` 1 / `Bouzy` 1 / `Verzenay` 1）。
> ✅ **`\s*-\s*` 正規化の前後で全カウントが不変**（`CDX-132` のハイフン空白注入は本文書には起きていない）。
> 🔴 **したがって「法令に `Aÿ` は無い」は真だが、「法令にアイは無い」は偽である。ゼロから結論を引く前に、両綴りと正規化を必ず走らせること。**
>
> ⚠️ **本 run で新たに観測した近縁の罠**: 2019 年と 2026 年の PNO 版は引用符を **`“ grand cru “`（引用符の内側に空白）** で組む。**`"grand cru"` を引用符ごと検索すると 0 になる。**ハイフンだけでなく**引用符の周りにも空白が注入される。**
>
> ---
>
> 🔴🔴 **【`CDX-152` の指示は正しかった。法令本文がそれを明示している。】**
>
> 🏛 **cahier des charges「II - Dénominations géographiques, indication du millésime, mentions complémentaires」b)**（BO-AGRI 2016-09-15 版・md5 `14754ddf35d24b5523af49f758bbc98d`・267,716 B・18 頁・`pdftotext -layout` 80,090 字）:
>
> > `« En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions "grand cru" et "premier cru" pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`
>
> 🔴 **決定語は `récoltés`（収穫された）である。法令は登記 siège のコミューンを一言も参照しない。**
> ✅ **したがって本書は `Grand Cru` 表示を siège に対して検定していない。**
> ✅ **代わりに造り手自身の主張と突合した**: ✅ `Terroir: Aÿ Grand Cru 100%`（Brut Tradition 技術データ）／✅ `sourced exclusively from our family's vineyards in Aÿ`。**すなわち造り手は「果実の 100% がアイ産である」と主張しており、これは法令 II-b) の条件文と同じ土俵の主張である。**
> ⚠️ **本書は造り手の収穫申告（déclaration de récolte）を見ていない。「主張が法令と整合する」ことまでが本書の到達点である。**
>
> **法令 II-c) の `premier cru` 単独リスト**（同条）には `Avenay-Val-d'Or, Bergères-lès-Vertus, Bezannes, Billy-le-Grand, **Bisseuil**, Chamery, Champillon, Chigny-lès-Roses, Coligny (Val-des-Marais), Cormontreuil, Coulommes-la-Montagne, Cuis, Cumières, Dizy, Ecueil, Etrechy, Grauves, Hautvillers, Jouy-lès-Reims, Ludes, **Mareuil-sur-Ay**, Les Mesneux, Montbré, Mutigny, Pargny-lès-Reims, Pierry, Rilly-la-Montagne, Sacy, Sermiers, Taissy, Tauxières, Trépail, Trois-Puits, Vaudemanges, Vertus, Villedommange, Villeneuve-Renneville, Villers-Allerand, Villers-aux-Nœuds, Villers-Marmery, Voipreux et Vrigny` が並ぶ。**この 2 つのリストが、次項の理由で決定的になる。**
>
> ---
>
> 🔴🔴 **【本 run 最大の発見：法令のコミューン名は、INSEE がもう認めていない名前である】**
>
> | 🏛 実測（`geo.api.gouv.fr` = INSEE COG） | 結果 |
> |---|---|
> | `communes/51030` | **`{"nom":"Aÿ-Champagne","code":"51030","codesPostaux":["51150","51160"],"anciensCodes":["51064","51347"]}`** |
> | `communes?nom=Ay` | 🔴 **現行コミューン `Ay` は存在しない**（返るのは Aytré / Ayen / Aynac / Aydat） |
> | `communes?nom=Bisseuil` | 🔴 **`[]`（0 件）** |
> | `communes?nom=Mareuil-sur-Ay` | 🔴 **`[]`（0 件）** |
> | 🏛 INSEE SIRENE（`recherche-entreprises` / avis de situation） | siège の `libelle_commune` は **`AY-CHAMPAGNE`**、commune code **`51030`**、CP **`51150`** |
>
> 🔴🔴 **法令 II-b) が `grand cru` を与える `Ay`、および II-c) が `premier cru` を与える `Bisseuil` と `Mareuil-sur-Ay` の 3 つは、いずれも現在は単一のコミューン `Aÿ-Champagne`（`51030`）に統合されている。`anciensCodes` の `51064` = Bisseuil、`51347` = Mareuil-sur-Aÿ がそれを裏づける。**
> 🔴🔴 **すなわち、ひとつの現行コミューンの中に、法令上の grand cru 領域と premier cru 領域が同居している。**
> 🔴 **帰結（双方向）**:
> - **登記のコミューンから cru は決まらない。**`AY-CHAMPAGNE` に siège を置く事業者が grand cru 果実を持つとは限らない。
> - **その逆も決まらない。**`Aÿ` の grand cru 果実を持つ造り手の登記コミューンは `Ay` ではなく `Aÿ-Champagne` と刷られる。**法令の文字列と登記の文字列は、正規化してもダイアクリティカルを剥がしても一致しない**（`Ay` ≠ `Ay-Champagne`）。
> - ⚠️ **郵便番号も判別子にならない。**`Aÿ-Champagne` は **`51150` と `51160` の 2 つ**を持つ。🔴 **本 run の最初の照会 `code_postal=51160` は `total_results: 0` を返したが、これは不在ではなく私の誤ったパラメータであった。**（🏛 HVE annuaire も同一コミューン `AY-CHAMPAGNE` の 2 行に `51160` と `51150` を別々に刷っている。）
> - 🔴 **`Bisseuil` / `Mareuil-sur-Ay` を「現行コミューン」として照会する処理は、公的 API に対して恒久的に 0 を返す。**この 0 は不在ではない。
>
> ---
>
> 🔴 **【使えなかった／使えるようになった層】**
>
> ⚠️ **🏛 INAO extranet の `PNOCDC-<AOC>.pdf` 命名パターンは Champagne では成立しない。**
> `extranet.inao.gouv.fr/fichier/PNOCDC-Champagne.pdf`・`/CDCChampagne.pdf`・`/CDC-Champagne.pdf` の 3 本すべてが **HTTP 200 / `text/html` / 6,892–6,896 B** を返し、本文は **`Fichier non trouvé`** とログインフォームである。🔴 **拡張子が `.pdf` でも `file` にかけるまで PDF ではない**（`CDX-106` 系）。**正しい URL は INAO の製品ページ `inao.gouv.fr/produit/champagne-grand-cru-21055` の HTML から `href` を実測して得た。**
>
> 🔴🔴 **🏛 TTB COLA に第 4 の沈黙を観測した（`CDX-133` / `CDX-154` のどちらの判別子でも捕まらない）。→ `CDX-182`**
> 最初の照会 3 本は **HTTP 200 / 39,060–39,483 B**、**`Your support ID is:` は 0 回**、**`Please enter at least one search criterion.` も 0 回**、**md5 は 3 本とも相異なる**（`7b4d2075…` / `79ebe86e…` / `9e212d47…`）。**それでも検索は一度も走っていなかった。**
> 🔴 **実際に効いた判別子は `<div class="errorbox">` の本文であった**: `« The current Date Completed (From) thru Date Completed (To) is greater than 15 … »`。**日付幅が 15 か月を超えていたための検証エラーである。**
> ✅ **是正後、COLA は完全に機能した。**15 か月以内の窓に分割し、**陽性 signal を `Total Matching Records: N` の実在**に取った（`CDX-154` が要求する「陽性 signal」）。→ §Sources
> ⚠️ **陽性対照の選定でもう一度躓いた。**`CHAMPAGNE` をブランド名対照に使うと 2019–2020 窓・2021–2023 窓で 0 を返す（そもそも `CHAMPAGNE` をブランド名にする事業者がほぼ居ない）。🔴 **`BOLLINGER` に替えると全窓で 12 / 33 / 35 / 36 件を返し、対照として生きた。**`D-2026-08-08-15` の「対照は返ることを証明するまで対照ではない」が、対照語の選定そのものに効いた。

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Gatinois`** |
| **Canonical Name（本書の推奨）** | **`Gatinois`**（現行 canonical の `producer` と一致・変更不要） |
| ✅ **造り手の自称** | **`Champagne GATINOIS`** / **`Maison GATINOIS`**（サイト本文） |
| 🏛 **法人名（Dénomination）** | **`CHAMPAGNE GATINOIS`**（INSEE avis de situation 本文・180,162 B PDF・md5 `e1e1fb43cf161f4ed514436e835ac5a1`） |
| 🏛 **SIREN** | **`445102668`** ／ **TVA `FR02445102668`** |
| 🏛 **SIRET（siège・唯一）** | **`44510266800016`**（`nombre_etablissements: 1` / `nombre_etablissements_ouverts: 1`） |
| 🏛 **法形態** | **`6599` — Autre société civile**（⚠️ SARL でも EARL でもない） |
| 🏛 **NAF / APE** | **`01.21Z` Culture de la vigne**（NAF2025: `01.21Y`） |
| 🏛 **設立 / 状態** | **2003-01-01 ／ `A`（活動中）・`date_fermeture` なし**（`CDX-141` に従い一件レコードで確認。`date_mise_a_jour` `2026-08-08T09:32:01` / `date_mise_a_jour_rne` `2025-11-06T12:07:27`） |
| 🏛 **Gérant** | **`CHEVAL LOUIS PAUL MARIE CAMILLE`（生 1980-01）— `Gérant et associé indéfiniment responsable`** |
| 🏛 **その他の associés（無限責任）** | **`CHEVAL CAMILLE MICHELINE MONIQUE`（生 1976-12）／`CHEVAL MARIE CAMILLE FRANÇOISE`（＝`SENECAUT (CHEVAL)`・生 1974-09）／`CHEVAL (GATINOIS) MARIE-PAULE`（生 1948-04）** |
| 🏛 **Enseigne / nom commercial** | 🔴 **無し**（`liste_enseignes: null` / `nom_commercial: null`・INSEE avis 本文にも enseigne 欄なし） |
| 🏛 **雇用** | **`caractere_employeur: O`・`tranche_effectif_salarie: 02`（2023 年）** |
| 🏛 **労働協約** | **IDCC `7024`**（`convention_collective_renseignee: true`） |
| ✅ **公式サイト** | **`https://www.champagnegatinois.com/`**（手順 0 で siège 住所・gérant・キュヴェ名の 3 点により認証） |
| ✅ **カテゴリー** | **`Récoltant-Manipulant`（RM）** — ✅ `Champagne GATINOIS is produced using Pinot Noir and Chardonnay grapes grown on the family's vineyards ("Récoltant-Manipulant" Winegrower-producer status)` |
| 🏛 **有機事業者登録** | 🔴 **無し**（Agence Bio・`siret=` と `departements=51&nom=` の両方で 0。陽性対照生存） |
| 🏛 **HVE** | 🔴 **無し**（2025-06-01 版・陽性対照生存） |
| 🔍 **canonical id** | **`gatinois-tradition-grand-cru-brut`（1 件）** ⚠️ **§Canonical Conflict `C-1` を読むまで内容を信用してはならない** |

🏛 **同姓の別法人（混同禁止）**
- **`EMILE GATINOIS`／SIREN `321107062`／entrepreneur individuel（`1000`）／NAF `01.17`／`9 RUE MARCEL MAILLY 51150 AY-CHAMPAGNE`／設立 `1981-02-01`／🔴 `date_fermeture 1986-11-23`・état `C`。**→ §History
- **`MARIE-PAULE CHEVAL (GATINOIS)`／SIREN `851647941`／NAF `68.20B`（不動産賃貸）／`51150 AY-CHAMPAGNE`／設立 `2016-01-15`／`A`。**⚠️ **栽培法人ではない。**
- ⚠️ **`recherche-entreprises` の `q=gatinois`（全国）は `total_results: 273` を返す。**Marne 県以外の `GATINOIS` 姓法人（Vendée の不動産・Sarthe の農業・Ille-et-Vilaine の菓子製造など）が大量に混じる。🔴 **`departement=51` で絞らなければ本件は上位 10 件に一度も現れない。**

---

## Overview

🔴 **本ドシエは、`✅` 造り手の署名層・`📄` 同一ドメインの旧版・`🏛` 公的登記/法令/COLA の 3 層すべてが揃った、比較的珍しい形である。**

**①** ✅🏛 **`CHAMPAGNE GATINOIS`（SIREN `445102668`・société civile・NAF `01.21Z`）は、Marne 県 `Aÿ-Champagne` の `7 rue Marcel Mailly` に唯一の établissement を置く、活動中の RM（récoltant-manipulant）である。**現在の gérant は **`Louis CHEVAL`（生 1980-01）**。

**②** ✅ **造り手は「果実は 100% アイ産・自家畑のみ」と主張する。**🏛 **これは cahier des charges II-b) が `grand cru` 表示に課す条件（`raisins récoltés sur le territoire` の一つが `Ay`）と同じ土俵の主張であり、法令と整合する。** → 冒頭 `CDX-152` 節

**③** 🔴 **canonical の当該レコードは、アペラシオン・色・ヴィンテージ区分こそ正しいが、ブドウ比率・ドザージュ・熟成期間の 3 つがいずれも「同じ造り手の別のキュヴェ」の数値である。**さらに輸入元・地区（Montagne de Reims）・面積（8 ha）・エシェル 100% の 4 つが一次資料と食い違う。 → §Canonical Conflict

**④** 🏛 **TTB COLA は 2015-08 → 2026-08 に `GATINOIS` ブランドの承認 22 件を持ち、その US 許可保有者は 8 者。`Louis/Dressner` は 1 件も無い。**→ §Canonical Conflict `C-3`

**⑤** 🔴 **公的登録簿は有機・HVE いずれも記録していない**（陽性対照はいずれも生存）。**造り手自身も認証を主張しておらず、`sustainable and responsible practices` という無認証の表現を使う。** → §Farming

---

## History

🔴 **本節は 2 系統からなる。① ✅ 造り手が自ら語った家系（`A Family` 頁） ② 🏛 登記の日付。両者は矛盾しないが、①は登記が裏づけない部分を含む。**

### ✅ 造り手が語った沿革（`champagnegatinois.com/en/a-family/`）

| ✅ 年 | 出来事（**造り手の記述のまま**） |
|---|---|
| **1696** | `Nicolas LE CACHEUR` と `Françoise REMY` が結婚。**以来アイの丘に 12 世代・約 300 年。** |
| **20 世紀初頭** | 曽祖父 `Emile MICHEL-LE CACHEUR` がシャンパーニュの栽培者利益の擁護者として活動。**1911 年、現在の SGV（Syndicat Général des Vignerons）の創立メンバーの一人となる。** |
| **1921** | その娘 `Marie` が `Charles GATINOIS` と結婚。🔴 **「以来ボトルには GATINOIS の名が刷られている」。** |
| **第二次大戦後** | `Emile` と `Micheline GATINOIS` がドメーヌを継承。 |
| **1980 – 2010** | その娘 `Marie` と夫 `Pierre CHEVAL` が経営。**Pierre は Villa Bissinger（Institut International des Vins de Champagne）の創設者であり、シャンパーニュの景観協会を主宰して 2015 年の UNESCO 世界遺産登録に導いた。** |
| **2010** | 🔴 **`Louis CHEVAL` が継承。地質学者としての経歴の後に転じた。** |

### 🏛 登記の日付（**登記が述べたことだけ**）

| 🏛 日付 | 事実 |
|---|---|
| **1981-02-01** | **`EMILE GATINOIS`（SIREN `321107062`・個人事業・NAF `01.17`）が `9 rue Marcel Mailly` に登記される。** |
| **1986-11-23** | 🔴 **同社 閉鎖（`date_fermeture`・état `C`）。**⚠️ 唯一の établissement の `date_debut_activite` も同日であり、**INSEE 側のデータが薄い。創業年としては読めない。** |
| **2003-01-01** | 🔴 **`CHAMPAGNE GATINOIS`（SIREN `445102668`）設立。**siège は **`7 rue Marcel Mailly`**（`EMILE GATINOIS` の 9 番地の隣）。 |
| **2008-01-01** | 🏛 siège établissement の `date_debut_activite`。⚠️ **INSEE avis de situation 本文は `Etablissement actif depuis le 01/01/2003` と刷り、API の `date_debut_activite` は `2008-01-01` を刷る。2 つの公的経路が食い違う**（`CDX-159` の型）。→ `❓` Open Questions 3 |
| **2016-01-15** | `MARIE-PAULE CHEVAL (GATINOIS)`（SIREN `851647941`・NAF `68.20B` 不動産賃貸）登記。 |
| **2026-08-08 現在** | 🔴 **`CHAMPAGNE GATINOIS` は `A`。`date_fermeture` 無し。** |

🔴 **登記と造り手の記述の対応関係で、本書が言えること／言えないこと**
- ✅ **言える**: 登記上の associés に **`CHEVAL (GATINOIS) MARIE-PAULE`（生 1948-04）** が居る。✅ 造り手が「1980–2010 を担った `Marie`」と書く人物と、**登記の括弧書き `(GATINOIS)`（婚姻前姓）が整合する。**
- ✅ **言える**: **`EMILE GATINOIS` の個人事業が 1981 年に登記され 1986 年に閉じている**ことは、✅「戦後は Emile と Micheline、1980 年から Marie と Pierre」という世代交代の記述と時期が重なる。
- 🔴 **言えない**: **上記の血縁関係を登記は一つも記載していない。**「Marie は Emile の娘」「Louis は Pierre の息子」は**造り手の主張であって登記事実ではない。**（本書は ✅ 記号を付して造り手の主張として扱う。）
- 🔴 **言えない**: **`CHAMPAGNE GATINOIS` の設立日 `2003-01-01` は「ドメーヌの創業年」ではない。**造り手は 1696 年から数えて 12 世代と述べるが、**現行法人は 2003 年設立である。**この 2 つを混ぜてはならない。
- ⚠️ **`1921 年以来ボトルに GATINOIS の名` は造り手の主張であり、本調査はそれ以前のラベルを一枚も見ていない。**（🏛 COLA の画像は 1999 年以降のみ。）

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Champagne 🏛 |
| 🏛 **コミューン（現行・INSEE）** | 🔴 **`Aÿ-Champagne`（INSEE code `51030`・`codesPostaux: ["51150","51160"]`）** |
| 🏛 **旧コミューン（`anciensCodes`）** | 🔴 **`51064` Bisseuil ／ `51347` Mareuil-sur-Aÿ** |
| 🏛 **住所（siège・唯一）** | **7 RUE MARCEL MAILLY, 51150 AY-CHAMPAGNE** |
| ✅ **造り手が刷る住所** | **`Champagne Gatinois, 7 Rue Marcel Mailly, 51160 Aÿ – France` / Tél `03 26 55 14 26`** ⚠️ **CP が `51160`。**🔴 **これは矛盾ではない。**INSEE COG が `51030` に **`51150` と `51160` の両方**を割り当てている（HVE annuaire も同一コミューンの 2 行で両方を使っている）。 |
| 🏛 **座標（INSEE）** | **`49.055329546, 4.0042042201`** |
| 🏛 **人口（`51030`）** | **5,103** |
| ✅ **建物** | **`a traditional half-timbered winemaker's house`（アイ村内・伝統的な木組みの家）** |
| ✅ **区画名（造り手が公開しているもの）** | 🔴 **`Chaufour` / `Cheuzelle` / `la Croix Courcelles` / `le Han` / `Valnon` / `Vauregnier` / `Chatillon` / `Bonotte`** |
| 📄 **面積** | 🔴 **7 ha**（📄 2016-06-22 / 2019-04-07 の旧版ナビ `A 7 hectare domaine tended like a garden`）。⚠️ **現行サイトは面積を公表していない。**→ `❓` Open Questions 1 |

### 🏛 AOC `Champagne` の法的枠（BO-AGRI 2016-09-15 版 / 2015・2019・2024・2026 の PNO 版で照合）

| | 🏛 |
|---|---|
| **初回認定** | **`décret du 29 juin 1936`**（本文 I）／範囲は **`loi du 6 mai 1919` 第 17 条** |
| **色・種類** | 🔴 **`vins mousseux blancs ou rosés` のみ**（III） |
| **`grand cru` 表示** | **Marne 県 17 コミューンで収穫された果実**（II-b）。**`Ay` を含む。** |
| **`premier cru` 表示** | **上記 17 ＋ さらに 42 コミューン**（II-c）。**`Bisseuil`・`Mareuil-sur-Ay` を含む。** |
| **cépages（2016 版）** | `arbane B` / `chardonnay B` / `meunier N` / `petit meslier B` / `pinot blanc B` / `pinot gris G` / `pinot noir N` |
| **cépages（2026 PNO 版）** | 上記＋ **`Chardonnay rose Rs`**、および「適応目的の関心品種」 |
| **収量** | **12,400 kg/ha**（butoir **15,500 kg/ha**）（VIII-1°/2°） |
| **成熟度** | **果汁糖度 143 g/L 未満は良熟と認めない／最低自然アルコール 9 %**（VII-2°） |
| **圧搾** | 🔴 **`160 kg` の葡萄から `102 L` の débourbé 果汁まで**（VII-5°a）。bourbes は 1–4 % を除去 |
| **dégorgement** | 🔴 **tirage から `12 か月` 経過前は不可**（VIII/IX） |
| **消費者向け販売開始** | 🔴 **NV は tirage から `15 か月` 以上の élevage の後／millésimé は `36 か月` 以上**（IX-5°a） |
| **分析証明の保存** | 条件付け日から **60 か月** |

🔴 **`grand cru` / `premier cru` は「区画」ではなく「収穫コミューン」に紐づく。**climat 名を刷る制度はシャンパーニュの CDC に無い（ブルゴーニュとの最大の差）。
⚠️ **`échelle des crus`（パーセント尺度）は現行 cahier des charges に存在しない。**全文で `échelle` は 1 回、`à l'échelle de la parcelle` という無関係な用法のみ。→ §Canonical Conflict `C-4`

⚠️ **版のガバナンス**: 🏛 INAO 製品ページによれば、**現在の homologué 版は `arrêté du 31 juillet 2025`（JORF n°0180 du 5 août 2025・`AGRT2518163A`）であり、さらに `JORF n°0175 du 29 juillet 2026` で新たな PNO が開いている。**本書は **2025-07-31 の homologué 本文そのものを取得していない。**ただし **II-b) の条文は 2015・2016（homologué）・2019・2024・2026 の 5 版で一字一句同一**であり、この条項に限れば版差のリスクは極小である。→ `❓` Open Questions 4

---

## Farming

🔴 **`CDX-138` / ブリーフ規則 10 に従い、認証を「生産者レベルの真偽値」として扱わない。以下はすべて 機関 × 期間 × scope × 法人 で書いてある。**

### ✅ 造り手が主張していること（認証の主張は無い）

- ✅ `Meticulous care and attention are taken in the vineyards, involving **predominantly manual work**`
- ✅ `the vineyards are tended to as if they were a garden, using **sustainable and responsible practices**`
- ✅ `**The grapes are collected by hand** and carefully sorted in the vineyards`
- ✅ 🔴 `The Maison GATINOIS is one of the few remaining Champagne houses to **select only the grapes that fully deserve their place in the final blend. The other grapes are systematically discarded.**`
- ✅ 🔴 **区画選別**: `only those in the **heart of the terroir**, the oldest and the best situated, are retained by the Domaine`
- ✅ `The GATINOIS vineyards are characterised by their **great age**`（樹齢の具体値は無し）

🔴 **`sustainable and responsible` は認証語ではない。**造り手は **`bio` / `organique` / `biodynamie` / `HVE` / `Terra Vitis` のいずれも主張していない。**

### 🏛 ① Agence Bio 事業者レジストリ（`opendata.agencebio.org`）

| 照会 | 結果 |
|---|---|
| `?siret=44510266800016`（siège・`nombre_etablissements: 1` の全件） | 🔴 **`nbTotal: 0`** |
| `?departements=51&nom=GATINOIS` | 🔴 **`nbTotal: 0`** |
| ✅ **陽性対照（同一 endpoint・同一パラメータ形 `departements=51&nom=`）** | 🔴 **`nbTotal: 2` — `numeroBio 40211 COSMOS LECLAPART David` / `numeroBio 146508 Champagne david Leclapart`。生存。** |

🔴 **`CDX-137` に従い siège だけでなく登記が挙げる `nombre_etablissements` 分の SIRET をすべて引いた（本件は 1 件のみ）。**
🔴 **`CDX-137` の逆の罠（別パラメータで取った対照で `siret=` の不在を支えること）も避けるため、`nom=` 経路にも独自の対照を立てた。**

### 🏛 ② `recherche-entreprises` の `complements.est_bio`

| SIREN | 法人 | `est_bio` |
|---|---|---|
| `445102668` | **CHAMPAGNE GATINOIS** | 🔴 **`false`** |

（`liste_id_bio: null` / `est_rge: false` / `est_patrimoine_vivant: false` も同時に実測。）

### 🏛 ③ HVE — `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（data.gouv、`au 01/06/2025`）

🔴 **`CDX-98` に従い `grep` せず Python で読んだ。**`utf-8-sig` は **position 43 の `0xE9` で失敗** → `latin-1` で明示 decode、`csv.DictReader`（delimiter `;`）。**実測 25,329 行**（ファイル 3,240,226 B）。

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照 `SAS T.P.A.`**（`LEFLAIVE` は死んでいる・`D-2026-08-08-15`） | 🔴 **1 行。生存。**`21200 BEAUNE` |
| `Nom ou Raison sociale` に `GATINOIS`（全国） | 🔴 **0 行** |
| `Nom ou Raison sociale` に `CHEVAL`（全国） | **8 行以上。うち Marne 県の該当は 0**（返るのは `CHEVALIER` `CHEVALLIER` `CHEVALET` 等の別姓） |
| ✅ **コミューン `AY-CHAMPAGNE` の行**（**annuaire がこのコミューンを収録していることの証明**） | 🔴 **2 行 — `EI PASCAL HENIN`（`51160`・認証 `16/05/2025`）／`EARL CHAMPAGNE BENARD LOUIS`（`51150`・認証 `02/06/2024`）** |

✅ **したがって「annuaire がこのコミューンを見ていない」という説明は成り立たない。不在は有効な不在である。**
⚠️ **ただし HVE は opt-out（カバー率 ~29%）であり、`2025-06-01` 時点のスナップショットである。それ以前・以降について本書は何も言えない。**

### 🔴 結論（この節が主張できる最大値）

🔴 **3 つの独立した公的登録簿が一致して、`CHAMPAGNE GATINOIS`（SIREN `445102668`）に有機認証・HVE 認証を記録していない。陽性対照は 3 経路とも生存している。**
⚠️🔴 **これは「有機的な栽培をしていない」ことの証明ではない。認証は opt-in であり、登録の不在は実践の不在を意味しない。**
✅ **そして造り手自身も認証を主張していない。**造り手の言葉は `sustainable and responsible practices` にとどまる。**この 2 つが一致していることが、本節の到達点である。**

⚠️ **🏢 Comité Champagne の生産者ディレクトリは照会していない。**ブリーフ規則 10 のとおり **opt-in のエノツーリズム名簿であり、その不在は何の signal も持たない**ため、照会しても本書に書ける行が生まれない。
⚠️ **🏢 Demeter / Biodyvin も同様の理由で照会していない**（`CDX-123`）。

---

## Winemaking

✅ **本節は造り手自身の記述のみで構成されている（`Our Domaine` 頁）。**🏛 **法令の下限は、造り手の実践と混ぜずに別立てで示す。**

### ✅ 造り手の実践

| 工程 | ✅ 造り手の記述 |
|---|---|
| **収穫** | **手摘み・畑での選果。**「最終アッサンブラージュに値する葡萄だけを選び、**それ以外は systematically discarded**」 |
| **圧搾** | 🔴 **`traditional vertical DOLLAT press installed in 1984`（1984 年設置の伝統的垂直式 DOLLAT 圧搾機）。**「ゆっくりと精緻な圧搾を、**人の目と手で**制御する」「no artificial techniques」 |
| **ヴィニフィカシオン** | 🔴 **`Genuine parcel vinifications` — 区画別に `small vats`（小容量タンク）で醸造。** |
| **澱引き・瓶詰め** | **数回の慎重な racking の後、`bottled at around Easter time following the harvest`（収穫翌年の復活祭ごろ tirage）。** |
| **熟成** | ✅ **`sur lattes`（横置き）で 貯蔵。**キュヴェ別: **Tradition 2 年以上 ／ Réserve 3 年 ／ Rosé 3 年 ／ Millésimé 8 年** |
| **ルミアージュ** | ✅ **`riddling each bottle individually`（1 本ずつ手作業）** |
| **デゴルジュマン** | 🔴 ✅ **`à la volée`（volée 式・手作業）— `the family's traditional " à la volée" (by hand) method`。**⚠️ **氷結を使う `à la glace` ではない。**現代のシャンパーニュでは稀。 |
| **ドザージュ** | ✅ **`A small and subtle amount of "liqueur de dosage"`。**キュヴェ別: **Tradition 7 g/l ／ Réserve 7 g/l ／ Rosé 6 g/l ／ Millésimé 6 g/l** |
| **リザーヴワイン** | ✅ **Brut Tradition のアッサンブラージュに `a significant proportion of reserve wines (30%)`** |
| **Coteaux Champenois（赤）** | ✅ **全房除梗（`full destemming`）・低温での緩慢な浸漬と発酵・`manual pumping over`（手作業のルモンタージュ）・`ageing in oak barrels 18 months`。**「良い年のみ、通常収穫の半分の量」 |

### 🏛 法令が課す下限（造り手の実践ではない）

- 🏛 **圧搾**: `160 kg` の葡萄から **`102 L` の débourbé 果汁**まで（VII-5°a）。
- 🏛 **dégorgement**: `« Le dégorgement ne peut être effectué avant une période de douze mois à compter de la date de tirage »` — **tirage から 12 か月**。
- 🏛 **NV の販売開始**: `« Les vins ne sont mis en marché à destination du consommateur qu'à l'issue d'une période d'élevage de quinze mois minimum à compter de la date du tirage en bouteille. »` — **15 か月**。
- 🏛 **millésimé の販売開始**: **36 か月**。
- 🏛 **収量** 12,400 kg/ha（butoir 15,500）／**果汁糖度** 143 g/L 以上／**最低自然アルコール** 9 %。

🔴 **Brut Tradition の `2 years minimum sur lattes` は、法定下限 15 か月を約 9 か月上回る。**Brut Réserve の 3 年はさらに上回る。**この差は造り手の選択であって法令ではない。**

---

## Style

✅ **本節は造り手自身のテイスティングノートに限定する。第三者の点数は使わない。**

### ✅ ハウススタイル（`A unique style` 頁）

> ✅ `All of our champagnes are Grands Crus with a **generous, distinguished style**. The Pinot Noir from Aÿ is at the heart and soul of the GATINOIS blends and gives them their **powerful and structured backbone**. Chardonnay brings a **counter-balance of acidity and liveliness**.`
> ✅ `there is nonetheless a **family resemblance** across the range: the rich expression of **ripe fruit** followed by a sensation of **structure and body** with a **fresh, elegant and distinguished finish**.`

### ✅ Brut Tradition のノート（**OBP 掲載の当該ボトル**）

- ✅ **色**: `A deep golden hue with **coppery reflections**`（銅色を帯びた深い黄金色）
- ✅ **香り**: `fresh notes of **pears and lime blossom**` → `more intense, complex aromas and a **characteristic Pinot Noir vinosity**`
- ✅ **味わい**: `**fresh on entry**, a good balance between fruit and finesse, a **nice round structure** and ripe fruit aromas which **evolve into toasty notes**`
- ✅ **合わせ方（造り手）**: `aperitifs, accompanied by **foie gras toasts or sushi**. Try it with **seafood or a sea scallop carpaccio**.`

⚠️ **canonical の `tasting` / `tasting_en`（赤リンゴ・イチゴ・ブラックチェリー・ブリオッシュ・トーストアーモンド・チョーク・ドライフラワー・ホワイトペッパー…）は、造り手のノートと語彙がほとんど重ならない。**🔴 **本書はこれを「誤り」とは断定しない**（テイスティングノートは書き手により異なりうる）**が、造り手の言葉として提示してはならない。** → §Staff Notes ⚠️ ⑦

⚠️ **✅ サイトの `A Family` 頁は第三者評（Tyson Stelzer / Bettane+Desseauve / Gault & Millau / La Revue du Vin de France）を引用しているが、本書はこれを事実として扱わない。**造り手が選んで掲載した引用であり、原典を確認していない。

---

## Important Cuvées

### 🔍 OBP 掲載分（THÉSEUS intake より・**全 1 本**）

| # | row_id | 印字 | VT | 価格 | matcher | 🏛/✅ 整合 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:b0f9086f52` | **`'Tradition,' Grand Cru Brut`** | **NV** | **$150** | **`alias` 0.9** | ✅ **造り手の `Brut Tradition` に対応。**🏛 **`grand cru` 表示は II-b) が `Ay` 産果実に認めるもので、造り手は `Terroir: Aÿ Grand Cru 100%` と主張しており整合。**🔴 **ただし canonical レコードの技術データは §Canonical Conflict `C-1` を参照。** |

🔍 **`CDX-135` / `-136` / `-147` / `-148` の点検**: 本行は `unresolved` ではないため当該機構の対象外だが、念のため実測した。
- 🔍 **`CDX-149` を再確認**: canonical 928 レコードに **`source_section` フィールドは 0 件**（実測）。したがって「キュヴェ名が `source_section` に繰り上がる」機構は本件に適用されない。
- 🔍 **`classification` フィールドも走査した。**canonical の `Gatinois` レコードは `classification` を持たない。`subregion` は `Aÿ Grand Cru` で正しい。
- 🔍 **`Gatinois` を含む canonical レコードは 1 件のみ**であり、重複・取りこぼしのいずれも存在しない。

### ✅ 造り手のフルレンジ（**5 キュヴェ。OBP は 1 本のみ掲載**）

| ✅ キュヴェ | 種別 | ✅ セパージュ | ✅ `sur lattes` | ✅ ドザージュ | ✅ テロワール |
|---|---|---|---|---|---|
| 🔴 **`Brut Tradition`** | NV assemblage | **PN 80% / Ch 20%**・**リザーヴ 30%** | **2 年以上** | **7 g/l** | **Aÿ Grand Cru 100%** |
| **`Brut Réserve`** | NV assemblage | **PN 80% / Ch 20%** | **3 年** | **7 g/l** | **Aÿ Grand Cru 100%** |
| **`Brut Millésimé`** | ミレジム（良年のみ） | **PN 90% / Ch 10%**（✅ 記載は 2015 年について） | **8 年** | **6 g/l** | **Aÿ Grand Cru** |
| **`Brut Rosé`** | NV ロゼ（アッサンブラージュ） | **PN 90% / Ch 10%** ＋ 自家 Coteaux Champenois 赤 | **3 年** | **6 g/l** | **Aÿ Grand Cru 100%** |
| **`Coteaux Champenois`（赤）** | 🔴 **非発泡の赤**（別 AOC） | **PN 100%**・最古区画・白亜土壌 | — | — | **`Terroir: AY`**・**樽熟 18 か月** |

🔴🔴 **この表が §Canonical Conflict `C-1` の証拠である。**
**canonical が `Tradition` のレコードに書いた `90% / 10%` と `6 g/L` は Millésimé と Rosé の数値、`36 months` は Réserve の数値である。3 つの数値が 3 つとも「隣のキュヴェ」から来ている。**

✅ **Brut Rosé はアッサンブラージュ方式**（白ベースに自家 Coteaux Champenois の赤を加える）であり、**セニエではない**。赤は `petits Pinots d'Aÿ`（最古区画）から、日照の良い年のみ。
🏛 **`Coteaux Champenois` は AOC `Champagne` とは別の AOC であり、本書が読んだ cahier des charges の対象外である。**（III が定めるとおり AOC Champagne は `vins mousseux blancs ou rosés` のみ。）本書はその法的枠を確認していない。 → `❓` Open Questions 5

### 🏛 TTB COLA が示す US 流通の実体（2015-08 → 2026-08・全 22 件）

| 🏛 承認年 | 件数 | 🏛 US 許可番号 → 許可保有者（実名まで解決） |
|---|---|---|
| **2017** | 2 | `OR-I-15039` **COTE D'OR IMPORTS LLC**（Beaverton, OR） |
| **2018** | 3 | `OR-I-21032` **PRUFROCK WINES, LLC**（Portland, OR）— fanciful `TRADITION` / `RESERVE` |
| **2018** | 4 | `NY-I-1704` **DOUGLAS POLANER SELECTIONS, L.L.C.**（Mount Kisco, NY）— fanciful **`BRUT TRADITION`** / `BRUT RESERVE` / `BRUT ROSE` / `BRUT` |
| **2019** | 2 | `CA-I-4580` **VINITY WINE COMPANY, INC.**（Emeryville, CA） |
| **2019** | 1 | `CA-I-16248` **ENVOYER FINE WINES / Envoyer Imports, Inc.**（Irvine, CA） |
| **2021** | 4 | `SC-I-15000` **ADVINTAGE DISTRIBUTING / FIRST MIRACLE, LLC**（Ladson, SC） |
| **2024** | 3 | `CO-I-21227` **Willette Wine Company LLC**（Boulder, CO） |
| **2024** | 3 | `CO-I-21291` **Willette Wines / Willette Wine Wholesale LLC**（Denver, CO） |

🔴 **8 者すべてを実名まで解決した。`Louis/Dressner Selections` は 1 件も存在しない。** → §Canonical Conflict `C-3`
🏛 **全 22 件が `Class/Type: 84 SPARKLING WINE/CHAMPAGNE`・`Origin: 51 FRANCE`・`Status: APPROVED`。**`Grape Varietal(s)` は全件 `N/A`（スパークリングでは通常記入されない）。
⚠️ **不在窓の検定**: `2015-08→2016-11`・`2021-11→2023-02`・`2023-02→2024-05` の 3 窓は GATINOIS が 0 だが、**同一パラメータの陽性対照 `BOLLINGER` が同 3 窓で 35 / 33 / 36 件を返している。したがってこの 3 つの 0 は有効な不在である**（`CDX-111`）。
⚠️ **COLA のラベル画像は取得していない**（`CDX-86`: 画像 endpoint はセッションスコープで前回の画像を返す。1 枚 = 1 セッション + checksum が必要で、本 run の予算に見合わなかった）。→ `❓` Open Questions 2

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① アイ村のグラン・クリュ、自家畑だけのレコルタン・マニピュラン。**
「**シャンパーニュのアイ村の造り手**です。**買い葡萄を使わず、自分の家の畑の葡萄だけで造る『レコルタン・マニピュラン』**。**果実は 100% アイ産のグラン・クリュ**とご案内しています。」

**② ピノ・ノワールの村。このボトルは 80% がピノ・ノワール。**
「**アイはピノ・ノワールの村**です。**このトラディションはピノ・ノワール 80%、シャルドネ 20%。**
**リザーヴワインを 3 割ほど使い、瓶内で最低 2 年寝かせています**（法定は 15 か月）。**ドザージュは 7 g/l** です。」

**③ 家族の手仕事。デゴルジュマンまで手作業。**
「**1984 年設置の垂直式圧搾機**を今も使い、**動瓶は 1 本ずつ手作業**、**澱抜きも氷を使わない『ア・ラ・ヴォレ』**という古い手法です。**現当主のルイ・シュヴァルは、元は地質学者**でした。」

### 追加で使える一手

- **グラン・クリュの意味を正確に**: 「**シャンパーニュのグラン・クリュは、ブルゴーニュのような『畑』ではなく『村』の単位**です。**マルヌ県の 17 の村だけが名乗れて、アイはその一つ**。**法令上は『その村で収穫された葡萄から造った酒』という条件**です。」
- **レンジの説明**: 「**同じ家に、より長く寝かせた『ブリュット・レゼルヴ』（3 年）、ミレジム（8 年）、ロゼ、それに珍しい非発泡の赤『コトー・シャンプノワ』**があります。」
- **家系**: 「**1696 年から数えて 12 世代**とご自身で説明されています。**1921 年に婚姻でガティノワの名になり、以来ラベルにその名が刷られている**とのことです。」
- **区画名**: 「**シャフール、シューゼル、ラ・クロワ・クルセル、ル・アン、ヴァルノン…**といった区画名を公表しています。」
- **UNESCO の話に逃がす**: 「**先代のピエール・シュヴァルは、シャンパーニュの景観が 2015 年に UNESCO 世界遺産に登録される運動を主宰した人物**だと、ご自身のサイトに書かれています。」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が食い違う**）

1. 🔴🔴 **「ピノ・ノワール 90%、シャルドネ 10%」と言わない。**
   **それはこの家の『ミレジメ』と『ロゼ』の比率である。今夜のトラディションは 80/20。**（社内 DB の記載が誤り。§Canonical Conflict `C-1`）
2. 🔴🔴 **「ドザージュ 6 g/L」と言わない。トラディションは 7 g/l。**6 g/l はミレジメとロゼ。
3. 🔴🔴 **「澱と 36 か月以上」と言わない。トラディションは 2 年以上。**3 年は『ブリュット・レゼルヴ』の数字。
   ⚠️ **「最低でも 2 年」は言ってよい。造り手が `2 years minimum` と書いている。**
4. 🔴🔴 **「モンターニュ・ド・ランスの村」と言わない。**
   **造り手自身は「アイの畑は コート・デ・ブラン／モンターニュ・ド・ランス／ヴァレ・ド・ラ・マルヌ の 3 地区の結節点にある」と書いている。**⚠️ **社内 DB の他の 5 レコード（ボランジェ、フィリポナ、アンリ・ジロー等）は同じアイを `Vallée de la Marne` と書いており、DB 内部で矛盾している。**🔴 **安全な言い方は「アイ村」で止めること。**
5. 🔴🔴 **「輸入元はルイ／ドレスナー」と言わない。**
   🏛 **米国 TTB の label 承認 22 件・許可保有者 8 者を実名まで確認したが、ルイ／ドレスナーは一件も無い。**（2018 年は Polaner、2024 年は Willette。）**「輸入元は年により異なります」が正確。**
6. 🔴 **「エシェル・デ・クリュ 100%」と言わない。**
   🏛 **現行の cahier des charges にパーセント尺度は存在しない**（`échelle` の語は無関係な用法で 1 回だけ）。**「17 のグラン・クリュ村の一つ」が現行法令に即した言い方。**
7. 🔴 **社内 DB のテイスティングノート（赤リンゴ・ブラックチェリー・ブリオッシュ・チョーク・ホワイトペッパー）を「造り手の言葉」として読み上げない。**
   ✅ **造り手のノートは「洋梨と菩提樹の花 → ピノ・ノワール由来のヴィノジテ、トースト香へ」「銅色を帯びた深い黄金色」である。**
8. 🔴 **面積を「8 ヘクタール」と言わない。**
   📄 **造り手が publish した唯一の数字は 7 ha（2016・2019 年の自社サイト）であり、現行サイトは面積を公表していない。**🔴 **最も安全なのは面積を言わないこと。**
9. 🔴 **「創業 2003 年」と言わない。また「創業 1696 年」を確定事実として言わない。**
   🏛 **`2003-01-01` は現行法人 `CHAMPAGNE GATINOIS`（SIREN `445102668`）の設立日である。**✅ **12 世代・1696 年は造り手自身の説明であり、登記が裏づけるものではない。**「ご自身では 12 世代・300 年と説明されています」と出典を付けて言うこと。
10. 🔴 **「ブラン・ド・ノワール」と言わない。**
    **トラディションは 80/20 のアッサンブラージュであり、この家にブラン・ド・ノワールは無い。**
11. 🔴🔴 **「オーガニック」「ビオ」「ビオディナミ」「HVE」と言わない。**
    🏛 **Agence Bio（`siret=` / `nom=` とも 0・陽性対照生存）、`est_bio: false`、HVE annuaire 2025-06-01 版（0 行・陽性対照生存・同コミューンの他 2 軒は収録されている）——3 つの登録簿が一致して記録を持たない。**
    ✅ **造り手自身も認証を主張しておらず、`sustainable and responsible practices`（持続可能で責任ある実践）と書くにとどまる。**🔴 **これはそのまま訳して言ってよい。認証語に言い換えてはならない。**
    （**登録の不在は実践の不在の証明ではない。実践については何も言わない。**）
12. ⚠️ **「アイ村の畑だから 51160 番地の…」のような郵便番号の話をしない。**
    🏛 **`Aÿ-Champagne` は `51150` と `51160` の 2 つを持ち、登記は `51150`、造り手のサイトは `51160` と刷る。どちらも正しい。**
13. ⚠️ **樹齢・年産本数・区画面積を言わない。**造り手は「great age」としか書いていない。
14. 🔴 **第三者点数を言わない。**（サイトに評論引用はあるが、本調査は原典を確認していない。）

---

## Akio's Insight

---

## Canonical Conflict

🔴 **5 件を escalate する。いずれも本書では実行していない。canonical は読み取りのみ・無変更。**

### `C-1` — 🔴🔴 `gatinois-tradition-grand-cru-brut` の技術データ 3 件が、同じ造り手の**別のキュヴェ**のものである（`CDX-150` / `-151` の型・`confidence 0.9` 版）

① **canonical ID**: `gatinois-tradition-grand-cru-brut`（`producer: "Gatinois"` / `vintage: "NV"`）
② **なぜ衝突に見えるか**: 🔍 **matcher は `obp-beverage-2026-08:b0f9086f52` を `alias` / `confidence 0.9` でこのレコードに割り当てた。生産者もキュヴェもアペラシオンも色もヴィンテージ区分も正しい。**🔴 **しかし `grapes` / `dosage` / `aging` の 3 フィールドが、いずれもこの家の別キュヴェの値である。**
③ **証拠**:

| フィールド | canonical | ✅ 造り手（Brut Tradition） | 🔴 canonical の値が実際に属するキュヴェ |
|---|---|---|---|
| `grapes` | `Pinot Noir ~90%` / `Chardonnay ~10%` | **`Pinot Noir (80%), Chardonnay (20%)`** | **`Brut Millésimé` と `Brut Rosé`（両方とも 90/10）** |
| `dosage` | `~6 g/L` | **`Brut, 7g/l`** | **`Brut Millésimé` と `Brut Rosé`（両方とも 6 g/l）** |
| `aging` | `Minimum 36 months on lees` | **`Aged "sur lattes": 2 years minimum`** | **`Brut Réserve`（3 年）** |
| `description`（面積） | **約 8 ヘクタール / roughly 8 hectares** | ⚠️ **現行サイトは非公表。**📄 **旧版（2016-06-22・2019-04-07）は `A 7 hectare domaine`** | — |

🔴 **陳腐化ではないことの証明**: 📄 **2016-06-22 / 2019-04-07 / 2022-10-01 / 2026-04-13 の 4 捕捉（バイト長・md5 すべて相異なる）と 2026-08-09 のライブが、`80/20・2 years minimum・7 g/l` で完全に一致する。canonical の値は過去 10 年 一度も Brut Tradition の値であったことがない。**
④ **OBP への影響**: 🔴🔴 **高い。**`$150` のボトルについて、ソムリエがフロアで**セパージュ・ドザージュ・熟成期間の 3 つとも間違って**語ることになる。🔴 **しかも `confidence 0.9` と `producer_state: exact` が「確認済み」の外観を与えるため、検算されにくい。**
⑤ **推奨（未実行）**: **`grapes` を `Pinot Noir 80%` / `Chardonnay 20%`、`dosage` を `7 g/L`、`aging` を `Minimum 24 months sur lattes` に改める。面積は `description` から削除するか `7 ha`（2019 年時点の造り手公表値）に改める。**⚠️ **同時に `Brut Réserve` / `Brut Millésimé` / `Brut Rosé` が canonical に別レコードとして存在しないことを確認すること**（実測: 存在しない。`Gatinois` の canonical レコードは 1 件のみ）。**混入元のレコードが無いのに値だけが混入している点は、混入経路の調査を要する。**🔒 **本書は調査していない（ブリーフの実装禁止）。**
⑥ **Confidence**: 🔴 **High**（✅ ライブ + 📄 4 捕捉 + 同家 5 キュヴェの対照表がすべて一致）

### `C-2` — 🔴 canonical が `Aÿ` を `Montagne de Reims` に置いており、**canonical 自身の他の 5 レコードと矛盾する**

① **canonical ID**: `gatinois-tradition-grand-cru-brut`（`description` / `description_en`）
② **なぜ衝突に見えるか**: 当該レコードは **「モンターニュ・ド・ランスを代表するグラン・クリュ村・アイ」/「Aÿ, one of the most prestigious Grand Cru villages of the Montagne de Reims」** と書く。
③ **証拠**: 🔍 **canonical 内で `Aÿ` を含む 54 レコードを走査したところ、`Aÿ Grand Cru` を主産地とする他の 5 レコードはいずれも `Vallée de la Marne` 系に置いている** — `philipponnat-le-leon-2015`（`Aÿ Grand Cru — Vallée de la Marne`）／`bollinger-pn-ayc18`（同）／`bollinger-cote-aux-enfants-2013`（同）／`henri-giraud-esprit-nature`（`Aÿ Grand Cru — Grande Vallée de la Marne`）／`goutorbe-special-club-2012`（`Aÿ Grand Cru`）。🔴 **`Montagne de Reims` と書いているのは Gatinois レコードだけである。**
✅ **造り手自身は `The vineyards are situated at the heart of three important areas: the Côtes des Blancs, Montagne de Reims and Vallée de la Marne` と書き、「モンターニュ・ド・ランスの村」とは書いていない。**
⚠️ **本書は「アイの正しい下位地区名」を機関発行者の本文で確定していない。**🏢 Comité Champagne のサイトは該当頁が SPA で、本 run では地区帰属を刷る本文を取得できなかった。→ `❓` Open Questions 6
④ **OBP への影響**: 中。**地区名を誤って語ることになるが、`subregion` フィールド自体（`Aÿ Grand Cru`）は正しい。**
⑤ **推奨（未実行）**: **`Montagne de Reims` の語を `description` / `description_en` から外し、`Aÿ` 単独にとどめる**（造り手の記述と canonical 内の多数派の双方に安全）。⚠️ **`Vallée de la Marne` に書き換えるなら、先に 🏢 一次資料で確定すること。**
⑥ **Confidence**: **Medium-High**（canonical の内部矛盾と造り手の記述は High。ただし「正しい地区名」は未確定）

### `C-3` — 🔴🔴 canonical の輸入元記載が、🏛 TTB COLA の全記録と一致しない

① **canonical ID**: `gatinois-tradition-grand-cru-brut`（`description` / `description_en`）
② **なぜ衝突に見えるか**: **「米国ではルイ/ドレスナー・セレクションズがインポーターを務めます」/「Imported in the US by Louis/Dressner Selections」。**
③ **証拠**: 🏛 **TTB COLA を 2015-08 → 2026-08 の 8 窓（各 15 か月以内）に分けて全掃した。ブランド名 `GATINOIS` の承認は 22 件。US 許可番号は 8 種で、8 種すべての保有者名を COLA detail 頁の本文で解決した** — `OR-I-15039` COTE D'OR IMPORTS／`OR-I-21032` PRUFROCK WINES／`NY-I-1704` DOUGLAS POLANER SELECTIONS／`CA-I-4580` VINITY WINE／`CA-I-16248` ENVOYER FINE WINES／`SC-I-15000` ADVINTAGE DISTRIBUTING／`CO-I-21227` Willette Wine Company／`CO-I-21291` Willette Wines。🔴 **`Louis/Dressner` は 0 件。**
✅ **陽性対照 `BOLLINGER` が全窓で 12 / 33 / 35 / 36 件を返し、endpoint は生きている**（`CDX-111`）。
⚠️ **限界**: **COLA の許可保有者は「そのラベルの申請者＝記録上の輸入者」であり、全米総代理店が別に存在して他社経由で申請させる形態を排除しない。**本書は「Louis/Dressner が全く関与していない」とは言わず、**「COLA の記録上、Louis/Dressner が申請者であった label 承認は 2015–2026 に存在しない」**と述べる。
④ **OBP への影響**: 🔴 **中〜高。**ソムリエが輸入元を名指しすると誤りになる。**また輸入元が年により 8 者に分かれている事実は、テクニカルシートの入手経路にも影響する。**
⑤ **推奨（未実行）**: **輸入元の記載を削除するか、`⚠️ 年により複数（TTB COLA 2017–2024 実測）` に改める。**
⑥ **Confidence**: 🔴 **High**（22 件全件・許可 8 件全件を実名解決・陽性対照生存）

### `C-4` — ⚠️ `échelle des crus 100%` は現行 cahier des charges に存在しない制度である

① **canonical ID**: `gatinois-tradition-grand-cru-brut`（`description` / `description_en` / `terroir`）
② **なぜ衝突に見えるか**: **「すべてがグラン・クリュ（エシェル 100%）に格付け」/「all classified Grand Cru at the coveted 100% échelle des crus rating」**、および `terroir` フィールドの **`Aÿ Grand Cru is classified 100% on the Échelle des Crus — the top of the Champagne classification hierarchy`**。
③ **証拠**: 🏛 **AOC Champagne の cahier des charges 全文（3 版・80,090–87,670 字）で `échelle` は 1 回しか現れず、その用法は `la diversité des facteurs naturels est exploitée à l'échelle de la parcelle`（区画スケール）という無関係なものである。**🔴 **`grand cru` を定めるのは II-b) の 17 コミューン列挙であり、パーセント尺度は一切用いられていない。**
⚠️ **本書は「échelle des crus が歴史的に存在しなかった」とは言わない。**述べるのは **「現行法令はそれを用いていない」**という点のみである。→ `❓` Open Questions 7
④ **OBP への影響**: 低〜中。**「100% 格付け」という表現自体は誤りではないが、現行の法的根拠を持たない。**
⑤ **推奨（未実行）**: **`terroir` の当該文を「マルヌ県 17 のグラン・クリュ・コミューンの一つ（cahier des charges II-b）」に置き換える。**
⑥ **Confidence**: **Medium-High**（法令本文の実測は High。制度史の断定は避けている）

### `C-5` — ⚠️ `producer` 名の別名設計（将来のリスク・現時点で衝突なし）

① **canonical ID**: 該当なし
② **なぜ衝突に見えるか**: 🏛 **`recherche-entreprises` の `q=gatinois`（全国）は `total_results: 273` を返し、その大半はワインと無関係な同姓法人である。**🏛 **Marne 県内だけでも `CHAMPAGNE GATINOIS`・`EMILE GATINOIS`（閉鎖）・`MARIE-PAULE CHEVAL (GATINOIS)`（不動産）・`BRIGITTE GATINOIS`・`PASCAL GATINOIS` など複数が登記されている。**
③ **証拠**: 上記すべて実測。
④ **OBP への影響**: 🔴 **`Cheval` 単独を alias にしてはならない。**登記の代表者姓であり、HVE 全国名簿だけでも `CHEVALIER` `CHEVALLIER` `CHEVALET` 等と大量に衝突する。⚠️ **`Cheval-Gatinois` という複合姓は一次資料に無い**（canonical `description` のみが使用）ため、alias に入れる根拠が無い。
⑤ **推奨（未実行）**: **canonical producer は `Gatinois` のまま。alias は `Champagne Gatinois` を追加するにとどめ、`Cheval` / `Cheval-Gatinois` は入れない。**
⑥ **Confidence**: **High**

---

## Sources

✅ **`✅`（造り手自身の一次資料）は本ドシエの主要層である。以下すべて実測。**

| 資料 | 発行者 | 実測 | 取得した情報 |
|---|---|---|---|
| ✅ `champagnegatinois.com/robots.txt` | 造り手 | **126 B / `text/plain` / `User-agent:` 1 件** | **真正の robots.txt。禁止は `/wp-admin/` のみ → `CDX-45` の辞退 0 件** |
| ✅ `champagnegatinois.com/wp-sitemap.xml` ＋ 6 サブサイトマップ | 造り手 | 770 B ＋ 6 本 | **FR 11 頁・EN 9 頁・商品 5×2・著者 3（`louischeval` を含む）の完全な URL 集合** |
| ✅ `/en/vin/brut-tradition-grand-cru/` | 造り手 | **74,021 B** | 🔴 **Brut Tradition の全技術データ（80/20・リザーヴ 30%・2 年以上・7 g/l・Aÿ GC 100%）とテイスティングノート** |
| ✅ `/en/vin/brut-reserve-champagne/` `/brut-millesime-champagne/` `/brut-rose-grand-cru/` `/coteaux-champenois-champagne/` | 造り手 | 71,936–74,329 B | **残り 4 キュヴェの技術データ（§Important Cuvées の対照表）** |
| ✅ `/en/a-family/` | 造り手 | 80,708 B | **12 世代・1696 年・1911 年 SGV・1921 年 Gatinois 名・1980–2010 Pierre Cheval・2010 年 Louis Cheval・RM ステータス** |
| ✅ `/en/our-domaine/` | 造り手 | 77,568 B | **区画名 8 件・手摘み・DOLLAT 垂直圧搾機 1984・区画別醸造・復活祭ごろ tirage・手動ルミアージュ・`à la volée` デゴルジュマン** |
| ✅ `/en/a-grand-cru/` | 造り手 | 73,236 B | **アイの歴史・「17 のグラン・クリュ村の一つ」・3 地区の結節点・白亜と石灰岩** |
| ✅ `/en/a-unique-style/` `/en/contact-us/` `/en/les-mains-du-terroir/` | 造り手 | 66,275–79,127 B | **ハウススタイル・住所 `7 Rue Marcel Mailly, 51160 Aÿ`・電話・`Les Mains du Terroir` 加盟** |
| 📄 `web.archive.org/cdx?url=champagnegatinois.com*` | Internet Archive | **1,273 ユニーク URL・2016-01-12 → 2026-02-03** | プローブ（手順 0）。**陽性対照 `inao.gouv.fr*` 生存** |
| 📄 `…/20160622140832id_/…/en/portfolio/grand-cru-brut-tradition/` | Internet Archive | **71,176 B・md5 `bf8660e3f0b91c496bd9a64f56c0838e`** | 🔴 **`80/20・2 years・7 g/l` ＋ `A 7 hectare domaine`** |
| 📄 同 `20190407111138` / `20221001024352` / `20260413084908` | Internet Archive | 85,629 / 59,980 / 56,278 B | **技術データの 10 年間の不変を確認（`CDX-86` ではないことの証明）** |
| 🏛 `recherche-entreprises.api.gouv.fr/search?q=gatinois&departement=51` ほか | DINUM / INSEE-RNE | `q=gatinois` 全国 **273** / `departement=51` **20** | **`CHAMPAGNE GATINOIS` の特定・同姓別法人の切り分け** |
| 🏛 同 `q=445102668&limite_matching_etablissements=100` | 同 | 4,031 B | **SIREN・TVA・SIRET 全 1 件・NAF `01.21Z`・`6599`・設立・`date_fermeture: null`・dirigeants 5 名・`est_bio: false`・IDCC `7024`・座標** |
| 🏛 同 `q=321107062` | 同 | 3,046 B | **`EMILE GATINOIS`（9 rue Marcel Mailly・1981-02-01 → `date_fermeture 1986-11-23`）** |
| 🏛 `api-avis-situation-sirene.insee.fr/identification/pdf/44510266800016` | **INSEE** | **180,162 B PDF・md5 `e1e1fb43cf161f4ed514436e835ac5a1`・1 頁** | **Dénomination `"CHAMPAGNE GATINOIS"`／`6599 - Autre société civile`／`01.21Z`／`Entreprise active depuis le 01/01/2003`／enseigne 欄なし** |
| 🏛 `info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-fc0f1954-4b40-4e61-a291-93b955aa1410/telechargement` | **INAO / 農業省 BO-AGRI** | **267,716 B・md5 `14754ddf35d24b5523af49f758bbc98d`・18 頁・抽出 80,090 字** | 🔴 **homologué CDC（décret 2010-1441、arrêté du 10 août 2016 で改正）。II-b) の 17 グラン・クリュ・コミューン／II-c) の premier cru／III 色／V 品種／VII 圧搾・成熟度／VIII 収量／IX 熟成・販売開始** |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDCChampagne.pdf` | INAO | 244,863 B・md5 `c80ddf3e02590ef00d85b6b4eae58047`・28 頁 | **2015-11-05 PNO 版。II-b) 同一** |
| 🏛 同 `/PNOCDCAOC-Champagne-20190619.pdf` | INAO | 568,833 B・md5 `73501cc16856b42aece0d6e88252a6b1`・28 頁 | **2019-06-19 PNO 版。II-b) 同一（引用符内空白の異体あり）** |
| 🏛 同 `/CDCPNOChampagne20240911.pdf` / `/pno-CDC-Champagne-cn260618.pdf` | INAO | 854,591 B・29 頁 / **1,035,185 B・31 頁** | **2024-09-11 / 2026-06-18 PNO 版。II-b) 同一。2026 版は `Chardonnay rose Rs` を追加** |
| 🏛 `inao.gouv.fr/produit/champagne-grand-cru-21055` | INAO | **745,965 B HTML → 抽出 82,491 字** | **現行 homologué 版が `arrêté du 31 juillet 2025`（JORF n°0180・`AGRT2518163A`）であること／2026-07-29 に新 PNO が開いていること／ODG は `Syndicat des Vignerons de Champagne`（SIRET `78038586000025`）** |
| 🏛 `geo.api.gouv.fr/communes/51030` ほか | **INSEE COG / DINUM** | — | 🔴 **`Aÿ-Champagne` `51030`・CP `["51150","51160"]`・`anciensCodes ["51064","51347"]`／`Ay`・`Bisseuil`・`Mareuil-sur-Ay` は現行コミューンとして存在しない** |
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=44510266800016` / `?departements=51&nom=GATINOIS` | **Agence Bio** | **`nbTotal: 0` ×2** | 有機登録の不在 |
| 🏛 同 `?departements=51&nom=LECLAPART`（**陽性対照**） | Agence Bio | 🔴 **`nbTotal: 2`。生存。** | 上の不在を有効化 |
| 🏛 `annuaire-des-exploitations-hve-juin-2025.csv` (static.data.gouv.fr) | 農業省 / data.gouv | **3,240,226 B・25,329 行**（`latin-1` 明示 decode・`csv.DictReader`・delimiter `;`。`utf-8-sig` は position 43 の `0xE9` で失敗） | **`GATINOIS` 0 行／陽性対照 `SAS T.P.A.` 生存／コミューン `AY-CHAMPAGNE` は 2 行収録（CP は `51160` と `51150` の両方）** |
| 🏛 `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` ×8 窓 ＋ `viewColaDetails.do` ×10 | **TTB（米財務省）** | 🔴 **`GATINOIS` 承認 22 件・US 許可 8 件を実名解決。陽性対照 `BOLLINGER` 12/33/35/36 件で生存** | **§Important Cuvées の輸入元表・`C-3` の証拠** |
| 🏛 `rdap.verisign.com/com/v1/domain/champagnegatinois.com` | Verisign RDAP | 2,711 B | **登録 2014-11-05・registrar IONOS SE・`last changed 2025-11-06`。**⚠️ **registrant 秘匿のため認証には使えなかった** |

**🔴 ブロックされた／使用しなかった資料（記録として残す）**
- 🔴 **`extranet.inao.gouv.fr/fichier/PNOCDC-Champagne.pdf` / `CDCChampagne.pdf` / `CDC-Champagne.pdf`** — **3 本とも HTTP 200 / `text/html;charset=UTF-8` / 6,892–6,896 B、本文は `Fichier non trouvé` ＋ ログインフォーム。**🔴 **`.pdf` 拡張子でも PDF ではない。使用していない。**
- 🔴 **`champagne.fr`（🏢 Comité Champagne）** — `robots.txt` は真正（`User-agent: *`、`/core/*` を Allow）で**辞退事由は無い**が、`/en/terroir-appellation/…/champagne-wine-region` は **HTTP 200 / 160,002 B に対し本文抽出 3,290 字**の SPA ナビ殻で、**アイの下位地区帰属を刷る本文を取得できなかった**（`CDX-106` 型）。FR 版 URL は **HTTP 404 / 140,942 B**。🔴 **したがって `C-2` の「正しい地区名」は未確定のままにした。**
- ⚠️ **🏢 Comité Champagne 生産者ディレクトリ** — **照会していない。**ブリーフ規則 10 のとおり **opt-in のエノツーリズム名簿であり、不在は signal を持たない。**
- ⚠️ **🏛 TTB COLA のラベル画像** — **取得していない**（`CDX-86`: セッションスコープ。1 枚 = 1 セッション + checksum が必要）。
- ⚠️ **`les-mains-du-terroir.fr`** — ✅ 造り手が自ら加盟を明記するが、**本 run では本文を取得しておらず、本書は加盟の事実（✅ 造り手の自己申告）以上を主張しない。**
- 🚫 **小売・輸入元マーケティング・アグリゲータ・ブログ・Wikipedia** — 検索結果に多数現れたが**一件も使用していない**（`official_sources_only`）。⚠️ **検索エンジンの要約が「Aÿ は grand cru コミューンの一つ」と述べていたが、本書はそれを採らず、cahier des charges 本文 II-b) を自分で読んで確認した。**⚠️ **同じ要約が「7 ha」とも述べていたが、本書はそれを採らず、📄 造り手自身の旧版サイトで確認した。**

**canonical / OBP（🔍 THÉSEUS DB。読み取りのみ・無変更）**
🔍 **canonical: 928 レコード・生産者異なり 383（`json.load` で実測）。`Gatinois` レコードは 1 件（`gatinois-tradition-grand-cru-brut`）。`source_section` フィールドは 0/928（`CDX-149` 再確認）。**
🔍 **OBP: 1 本（`alias` 0.9・`FRANCE | SPARKLING > CHAMPAGNE | BLENDS`・NV・$150）。**

---

## Confidence

| 節 | % | Confidence | 理由 |
|---|---|---|---|
| **Identity** | **97%** | **High** | 🏛 SIREN・SIRET・NAF・法形態・設立・状態・dirigeants 5 名・TVA・IDCC・enseigne の不在まで INSEE 本文で確定。✅ 公式サイトを 3 点で認証 |
| **Overview** | **92%** | **High** | 3 層すべてが揃い、確定領域と未確定領域を明示 |
| **History** | **85%** | **High** | ✅ 造り手の沿革 6 期 ＋ 🏛 登記 6 件。⚠️ **血縁は造り手の主張として扱い、登記事実と分離した** |
| **Location** | **93%** | **High** | 🏛 コミューン・旧コミューン 2 件・座標・CP 2 種・AOC 法的枠 12 項目。✅ 区画名 8 件。📄 面積 7 ha。❓ **区画面積・樹齢は 0** |
| **Farming** | **60%** | **Medium** | 🏛 3 登録簿 × 陽性対照 3 本すべて生存。不在は有効。✅ 造り手の実践記述 6 件（手摘み・選果・区画選別）。⚠️ **認証は無く、栽培の詳細（被覆作物・処理・耕耘）は 0** |
| **Winemaking** | **88%** | **High** | ✅ 圧搾機の型式と設置年・区画別醸造・tirage 時期・手動ルミアージュ・`à la volée` デゴルジュマン・キュヴェ別熟成/ドザージュ。🏛 法令下限を分離して併記 |
| **Style** | **82%** | **High** | ✅ ハウススタイル ＋ 当該キュヴェの色/香り/味わい/合わせ方を造り手の言葉で。⚠️ 第三者点数は不使用 |
| **Important Cuvées** | **95%** | **High** | ✅ 全 5 キュヴェの技術データ対照表 ＋ 🏛 COLA 22 件・許可 8 件の実名解決。❓ **ラベル画像未取得** |
| **Staff Notes** | **93%** | **High** | 芯 3 点 ＋ ⚠️ 14 項目。**⚠️ の 1・2・3・5・11 はいずれも canonical をそのまま読むと誤る箇所である** |
| **Canonical Conflict** | **97%** | **High** | 5 件・6 フィールド完備。うち 3 件は一次資料で完全に決着 |
| 🔴 **総合** | 🔴 **88%** | **High** | バー超 |

reached_70: YES

🔴 **バー（「ソムリエがフロアで嘘を言わずに語れる」）を大きく超えた。ただし本ドシエの価値の重心は「語れること」ではなく「社内 DB をそのまま読むと 5 か所で嘘になる」ことを一次資料で確定した点にある。**
🔴🔴 **とりわけ重要なのは、この行の matcher スコアが `alias` / `0.9` だったことである。**`CDX-146` / `-150` / `-151` は `exact` / `1.0` の行で発見された。**本件は、規則 13 が `1.0` の行だけの問題ではないことを示す 4 バッチ目に続く 5 例目である —— 突合すべきは confidence ではなく、レコード自身の散文と数値である。**

⚠️ **`Farming` 60% は埋めていない。**造り手は栽培について 6 文しか書いておらず、認証も無い。**一般論で水増ししていない**（`D-2026-08-08-14`）。

---

## Open Questions

1. 🔴 **現在の畑面積は何 ha か。**
   📄 **造り手自身の旧版サイト（2016-06-22・2019-04-07）は `A 7 hectare domaine`。現行サイトは面積を一切公表していない。**canonical は「約 8 ha」と書く。
   → **造り手への直接照会、または 🏛 déclaration de récolte / CVI（要認証）。**
2. 🔴 **ラベル実物には何が刷られているか（RM 番号・アルコール度数・正確な表示名）。**
   🏛 **COLA に 22 件の承認があり画像も 1999 年以降は存在するが、`CDX-86`（画像 endpoint のセッションスコープ）のため本 run では 1 枚も取得していない。**
   → **1 画像 = 1 セッション + checksum の手順で別 run。**⚠️ **`Louis/Dressner` 問題（`C-3`）はこれで完全決着はしない（COLA の申請者欄は既に読めている）。**
3. ⚠️ **siège établissement の活動開始日は 2003-01-01 か 2008-01-01 か。**
   🏛 **INSEE avis de situation 本文は `Etablissement actif depuis le 01/01/2003`、`recherche-entreprises` API の `date_debut_activite` は `2008-01-01`。2 つの公的経路が食い違う**（`CDX-159` の型）。**本書は両方を記載し、どちらかを採用していない。**
4. ⚠️ **2025-07-31 homologué 版（`AGRT2518163A`）の本文を取得していない。**
   **本書が引用した II-b) は 2015・2016・2019・2024・2026 の 5 版で一字一句同一であり、この条項に関する版差リスクは極小だが、`homologué` 本文そのものは読んでいない。**⚠️ **さらに 2026-07-29 に新たな PNO が開いている。**
5. 🔴 **AOC `Coteaux Champenois` の cahier des charges を読んでいない。**
   **同家は Coteaux Champenois 赤（PN 100%・樽 18 か月）を造り、それが Brut Rosé の構成要素でもある。**⚠️ **`PNOCDC-<AOC>.pdf` パターンは Champagne では成立しなかったため、別経路が要る。**
6. 🔴 **アイの正しい下位地区名は何か（`C-2` の決着に必要）。**
   ✅ **造り手は「3 地区の結節点」と書き、🔍 canonical の他 5 レコードは `Vallée de la Marne` / `Grande Vallée de la Marne` と書く。**🏢 **Comité Champagne の該当頁は SPA で本文を取得できなかった。**
   → **🏢 Comité Champagne の PDF 刊行物、または ODG（`Syndicat des Vignerons de Champagne`・SIRET `78038586000025`）の刊行物。**
7. ⚠️ **`échelle des crus` はいつ、どの法令行為で現行 CDC から外れたのか。**
   **本書が確定したのは「現行 CDC が用いていない」ことのみで、制度史は追っていない。**
8. 🔴 **区画（`Chaufour` / `Cheuzelle` / `la Croix Courcelles` / `le Han` / `Valnon` / `Vauregnier` / `Chatillon` / `Bonotte`）の面積・樹齢・向き。**
   ✅ **名前だけが公表されており、それ以上は一次資料が無い。**（🏛 シャンパーニュの CDC には climat 制度そのものが無いため、法令側からは決して埋まらない。）
9. ⚠️ **`Les Mains du Terroir` の加盟者名簿と規約。**
   ✅ **造り手が加盟を明記しているが、本 run では当該サイト本文を取得していない。**
10. 🔴 **`Gatinois` を canonical で更新する際、`C-1`〜`C-4` の 4 件をまとめて適用すること。**
    🔒 **本書は canonical を一切書き換えていない。**⚠️ **とりわけ `C-1` は「混入元のレコードが canonical に存在しないのに、別キュヴェの値だけが混入している」形であり、混入経路の調査は本書の担当範囲外（ブリーフの実装禁止）。**
