# Philipponnat

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 12 件存在する。928 レコードの export 全体を機械走査し、
> レコード全文（JSON 全体）への部分一致で文字列 `philippon` を持つのはこの 12 件であることを実測した。OBP は 2 行。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.philipponnat.com` 本体・同ドメイン配信の公式 PDF とボトル画像）
> `📄` **生産者著作だが現行サイトから消えている資料** —— **Internet Archive 経由で取得した蔵の旧 fiche technique**
> `🏛` **公的登録簿／規制一次資料** —— **INAO 公示 AOC Champagne 明細書／Commission 委任規則 (EU) 2019/33 附属書 III／
>    `recherche-entreprises.api.gouv.fr`（INSEE・RNE）／Agence Bio opendata（Ecocert France FR-BIO-01）／
>    農水省 HVE 認証事業者名簿（data.gouv.fr）／DGFiP-Etalab 地籍（commune 51030）／Verisign RDAP**
> `🏢` **親会社自身の公表資料** —— **`lanson-bcc.com`。生産者資料ではないが、所有権については当事者の一次資料である**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.philipponnat.com/`**
> 走査元: **`robots.txt` → `sitemap_index.xml` → 下位サイトマップ 4 本（`post` 126 / `page` 35 / `gamme` 18 / `visite` 15）を
> 全列挙し、重複除去後 **193 URL** を機械確定した（FR 85 / EN 65 / JA 43）。**
> **フランス語 85 頁を全取得（本文合計 380,485 字）。そこから fiche technique PDF の URL を機械抽出し、
> FR 版 29 件・EN 版 2 件を全取得した。さらに Internet Archive CDX で旧 `/documents/` 配下の全 fiche を列挙し、
> 現行サイトから消えている 📄 **`CUVEE_1522_ROSE_MILL_2012_FR.pdf`** を回収した。**
> 🔴 **`robots.txt` は `Disallow: /wp-admin/` ＋ `Allow: /wp-admin/admin-ajax.php` ＋ `Sitemap:` の 3 行のみ。
> `Crawl-delay` 無し。ClaudeBot / GPTBot を名指しする記述も、AI エージェント宛の指示文も 0 件である。**
> 🔴 **`/mentions-legales/` にデータマイニング／ロボット禁止条項は**存在しない**（`robot` `moisson` `extraction` `fouille` `aspiration` すべて 0 件）。
> 知的財産条項は「複製・翻案・翻訳・他サイトへの転載の禁止」のみ。よって `CDX-45`（ToS が robots.txt より厳しい場合）は
> **本件では成立しない**。本書は蔵の文章を長文引用していない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— 行 1 の 3 方向 `candidate` は、蔵自身の資料で**決着した**。**
> 🔴 **matcher は `Clos des Goisses` が canonical の 3 キュヴェ（`Extra Brut` / `Juste Rosé Extra Brut` / `Long Vieillissement`）に
> 同程度に該当すると判定し、「キュヴェが candidate のため vintage 階層は評価しない」と明記して停止した。**
> ✅ 🔴 **ところが蔵の `/long-vieillissement/` は L.V. の出荷規則を自ら明文で公表している ——
> 「**vingt ans après leur vendange, et vingt-cinq ans pour le Clos des Goisses**」。**
> 🔴 **すなわち Clos des Goisses の L.V. は収穫の **25 年後**に出る。2014 年産の L.V. は 2039 年ごろの話であり、**2026 年時点で存在しない**。
> canonical の L.V. レコードが `1999`（＝1999+25=2024）1 件だけであることも、この規則と整合する。**
> → 🔴 **`Long Vieillissement` は状況証拠ではなく**蔵の出荷規則**によって排除される。3 方向は 2 方向に落ちる。**
>
> 🔴 **残る 2 つ（`Clos des Goisses` blanc 2014 と `Clos des Goisses Juste Rosé` 2014）は**両方とも実在する**。**
> ✅ **蔵は両方の 2014 年 fiche technique を配信している ——
> `2024-09-ft-philipponnat-clos-des-goisses-2014-fr.pdf` と `ft-philipponnat-cdg-juste-rose2014-fr.pdf`。**
> 🔴 **分離の根拠は 2 つあり、性格が違う：**
> **① ✅ **蔵の正式キュヴェ名は `Clos des Goisses Juste Rosé` であって `Clos des Goisses` ではない。**
> 600 dpi 実読したボトルのフロントラベルも、blanc は `Clos des Goisses / Extra-Brut 2014`。ロゼには `Juste Rosé` が入る。
> OBP の印字は `'Clos des Goisses,' Extra Brut` であり、`Juste Rosé` を含まない。→ **これは名称による直接証拠である。**
> **② 🔍 **メニューの節が `BLENDS` であり、同じメニューは `ROSÉ` 節を別に持ち、行 2 をそこに置いている。
> → **これは構造による**状況証拠**であり、単独では決め手にしない。**
> → 🔴 **本書の判定：**①が名称の直接一致（`Juste Rosé` の不在）であるため、**`Clos des Goisses Extra Brut 2014`
> （`philipponnat-clos-des-goisses-2014`）に確定してよい**。②は補強にすぎない。
> ⚠️ 🔴 **Batch 12 型の「状況証拠でフラッグシップに寄せる」誤りは犯していない —— 決め手は蔵の出荷規則と正式名称である。**
>
> 🔴 **`V-2`/`V-3` 形状の判定：Philipponnat は**該当する**。**
> ✅ 🔴 **`L.V.` は Blanc de Blancs / Blanc de Noirs / 1522 / Clos des Goisses の**同じベース・ヴィンテージ**を
> 20〜25 年後に別途デゴルジュマンして出す。「数百本／ヴィンテージ／キュヴェ」と蔵自身が書く。**
> 🔴 **したがって `producer × cuvée × vintage` の 3 キーでは `Clos des Goisses 2014` と `Clos des Goisses L.V. 2014`（将来）が
> 衝突する。Laurent-Perrier `Les Réserves` と同型であり、**degorgement state（または `L.V.` フラグ）が第 4 のキーとして必要**である。**
> 🔒 **`REGISTER.md` には一切書いていない。判定の報告のみ。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— 行 2 の `Grand Cru` は**メニュー側の誤り**である。ラベルを実読して確定した。**
> ✅ 🔴 **OBP 行 2 の印字は `'1522,' Grand Cru Extra Brut`（ROSÉ 節・2012）。canonical は `Premier Cru` を提案する。両立しない。**
> ✅ 🔴 **📄 蔵の `CUVEE_1522_ROSÉ MILLÉSIME 2012` fiche に載る**その年のボトル**のフロントラベルを 600 dpi で実読した ——
> 左下に `Premier Cru`、右下に `Extra-Brut Rosé 2012`。**
> ✅ 🔴 **対照実験として 1522 **Blanc** 2018 のボトル画像も 600 dpi で実読した —— 左下は `Grand Cru`、右下は `Extra-Brut 2018`。**
> → 🔴 **同じ `1522` でも、Blanc は `Grand Cru`、Rosé は `Premier Cru` と刷り分けられている。
> メニューは Rosé の行に Blanc 側の階級語を載せている。**
> ✅ 🔴 **しかも蔵は理由まで自分で書いている ——「**1522 Rosé est un Premier Cru. En effet sa couleur est due à l'inclusion
> dans l'assemblage de vin de Mareuil rouge ou rosé de saignée issu de vignes du Clos des Goisses.**」（`/gamme/1522/`）**
> 🏛 🔴 **そして INAO 公示の AOC « Champagne » 明細書 第 I 章 II 項が逐語でこう定める ——
> `grand cru` `premier cru` を名乗れるのは「**pour les vins issus de raisins récoltés sur le territoire des communes suivantes**」であり、
> その列挙に **Ay / Mailly-Champagne / Le Mesnil-sur-Oger / Oger / Verzy** は入るが、**Mareuil-sur-Ay は入らない**。
> Mareuil-sur-Ay は次の c) 項の **`premier cru` のみ**の列に入る。**
> 🔴 **📄 2012 年の fiche の組成は `62% Pinot Noir（Le Léon d'Ay ＋ Mailly）＋ 27% Chardonnay（Verzy）＋
> **11% Pinot Noir vinifiés en rouge, issu de nos vignobles de Mareuil-sur-Ay**`。
> → **その 11% が Premier Cru 村の果実である以上、この 1 本は `Grand Cru` を名乗れない。** 実ラベルもそう刷っている。**
> → 🔴 **Batch 16 Gaston Chiquet の教訓（階級は**収穫した村**に付き、蔵の所在地には付かない）が、条文の文言レベルで再確認された。**
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— canonical の格納値は、2 行とも **dosage と品種比率が誤っている**。**
> 🔴 **そして蔵の dosage は 2008 年から 2019 年まで、Clos des Goisses も 1522 も **4,25 g/l で一定**である（実測）。**
>
> | 欄 | canonical | ✅/📄 蔵の fiche | 判定 |
> |---|---|---|---|
> | **`philipponnat-clos-des-goisses-2014` `grapes`** | `Pinot Noir 65% / Chardonnay 35%` | ✅ **`71% de Pinot Noir et 29% de Chardonnay`** | 🔴 **誤り（6 pt ずれ）** |
> | **同 `dosage`** | `Extra Brut — 3 g/L` | ✅ **`Dosage Extra-Brut (4,25 g/l)`** | 🔴 **誤り** |
> | **同 `aging`** | `7+ years sur lie` | ✅ **`Vieillissement prolongé de **neuf ans** sur les lies`** | 🔴 **誤り（9 年）** |
> | **`philipponnat-1522-2012` `grapes`** | `Pinot Noir 80% / Chardonnay 20%` | 📄 **PN 62%＋11%＝**73%** / Chardonnay **27%**** | 🔴 **誤り（7 pt ずれ）** |
> | **同 `dosage`** | `Extra Brut — 5 g/L` | 📄 **`4,25 g de sucre/litre`** | 🔴 **誤り** |
> | **同 `aging`** | `8+ years sur lie` | 📄 **`Vieillissement de huit ans`** | ✅ **正しい** |
> | **同 `classification`** | `Premier Cru Extra Brut` | ✅ **ラベル実読 `Premier Cru` / `Extra-Brut Rosé 2012`** | ✅ **正しい（メニューの方が誤り）** |
>
> 🔴 **Billecart-Salmon 19 件・Roederer の偽 `saignée`・Laurent-Perrier の品種比率誤り・Krug の `6 g/L` に続き、
> シャンパーニュの canonical レコードで **dosage が最も汚染された欄**であることが、本件でも再現した。**
>
> ⚠️ 🔴 **`CDX-30` の検証結果 —— 本件では Darioush 型の隠しレイヤーは**存在しなかった**。**
> 🔴 **OBP 2 行に対応する 2 件の PDF（`…clos-des-goisses-2014-fr.pdf` と 📄 `CUVEE_1522_ROSE_MILL_2012_FR.pdf`）について、
> ①`pdftotext -layout` によるテキスト抽出 ②150 dpi での可視面レンダリング目視 を両方行い、
> 組成・dosage・熟成年数・収穫日・生産本数のすべてが一致することを確認した。別ワインのデータ層は 0 件である。**
> 🔴 **Roumier 型（記載ヴィンテージとボトル写真の年がずれる）も検証した —— 2014 blanc の写真ラベルは `Extra-Brut 2014`、
> 2012 rosé の写真ラベルは `Extra-Brut Rosé 2012`。いずれも本文のヴィンテージと一致する。**
> 🔴 **さらに Batch 8 Coulée de Serrant 型（EN 版が別の数字を持つ）も検証した —— Clos des Goisses 2014 の EN 版
> （`09-clos-des-goisses-2014-en.pdf`）は `71% / 29%`・`4.25 g/litre`・`13 to 25 September`・`19,984 bottles 2,433 magnums 200 jeroboams` で
> FR 版と**完全一致**する。本件は劣化翻訳の実例では**ない**。**
> → 🔴 **`CDX-30` はまた 1 件のクリーンな反証例を得た。**
>
> 🔴 **所有権 —— Lanson-BCC。ただし蔵は**一言も書かない**。Cheval Blanc 型の完全な沈黙である。**
> 🔴 **フランス語 85 頁 380,485 字を機械検索した：`Lanson` **0 件** / `BCC` **0 件** / `Boizel` **0 件** / `Chanoine` **0 件** /
> `Paillard` **0 件** / `actionnaire` **0 件** / `filiale` **0 件** / `cotée` **0 件** / `bourse` **0 件**。**
> 🏛 🔴 **一方 `recherche-entreprises.api.gouv.fr` は `SA CHAMPAGNE PHILIPPONNAT (CPSA)`（SIREN `335580874`）の
> `dirigeants` に **`PAILLARD BRUNO REMI`（1953-03 生）／qualité `Administrateur`** を持つ。**
> 🏢 🔴 **そして親会社自身の `lanson-bcc.com/en/group/organization` が
> 「**Bruno Paillard — Chairman, Chief Executive Officer and Director of LANSON-BCC / Director of Champagne Boizel,
> Champagne Chanoine Frères, **Champagne Philipponnat**, Champagne De Venoge, Maison Burtin**」と書き、
> `…/group/profile` が「**Champagne Philipponnat, Maison founded 1910 with a tradition dating back to 1522, Mareuil sur Aÿ,
> **owner of Clos des Goisses****」と書く。**
> → 🔴 **3 経路（蔵の沈黙・公的登録簿・親会社の自己記述）が一貫する。所有関係は確定するが、**蔵の言葉ではない**。**
>
> 🔴 **農法 —— 「bio 認証」は**醸造所側だけ**であり、しかも **2023 年**からである。2012 年産にも 2014 年産にも及ばない。**
> 🏛 🔴 **Agence Bio opendata（SIRET `33558087400048`）：`datePremierEngagement` = **`2023-07-12`**、
> 認証機関 `Ecocert France`（`FR-BIO-01`）、`etatCertification` = `ENGAGEE`、
> 🔴 **`activites` = `[{"nom": "Préparation"}]` の 1 件のみ**（＝`Production végétale` は無い）。**
> ✅ 🔴 **蔵の記述もぴったり一致する ——「**Notre installation et toutes nos procédures de vinification sont aujourd'hui certifiées bio.**」
> （`/nos-engagements/`）。**畑ではなくカーヴ**である。**
> ✅ 🔴 **さらに 2025 年の記事で蔵は自分でこう書く ——「**cultiver l'ensemble du vignoble selon les principes de l'agriculture biologique,
> **sans pour autant entrer en conversion officielle****」（＝公式転換には入っていない）。**
> 🏛 🔴 **HVE 認証事業者名簿（`data.gouv.fr` / 2025-06-01 版・25,330 行）には **2 法人**が載る ——
> `SAS CHAMPAGNE PHILIPPONNAT (CPSA)` と 🔴 **`SCEA PHILIPPONNAT`**、いずれも `13 RUE DU PONT`、認証日 **`29/02/2024`**。**
> → 🔴 **Batch 10 のルールが発動する：**取得できたすべての認証の起点（bio 2023-07-12・HVE 名簿の 2024-02-29）は
> **2012 年産と 2014 年産の収穫より後**である。**この 2 本については、いずれの方向にも農法認証を主張してはならない。**
> （Famille Moussé / Krug と同じ扱い。）
>
> 🔴 **`CDX-43` が 2 度発動した。「Philipponnat」は生産者キーではない。**
> 🏛 🔴 **① 最も自然な検索語 `champagne philipponnat` が返す第 1 位は SIREN **`335780441`** の `CHAMPAGNE PHILIPPONNAT` であり、
> これは **1992-06-02 に閉鎖された法人**（`etat_administratif: C`）である。正しいのは SIREN **`335580874`**。**数字が 1 桁違いで紛らわしい**。**
> 🏛 🔴 **② `13 rue du Pont` には現在 **2 法人**が同居する —— `SA CHAMPAGNE PHILIPPONNAT (CPSA)`（SIRET `33558087400048`・NAF `11.02A`）と
> `PHILIPPONNAT - LES DOMAINES ASSOCIES`（SIREN `338777378`・SIRET `33877737800021`・NAF `46.34Z` 飲料卸）。
> さらに HVE 名簿には `SCEA PHILIPPONNAT`（同住所）が載るが、これは `recherche-entreprises` の検索に出てこない。**
> 🏛 ⚠️ **姓 `Philipponnat` の法人は登録簿全体で **51 件**。うち Ay-Champagne 圏だけでも別人が複数いる。
> 極めつけは `CHAMPAGNE EMILE HAMM ET FILS` の登記住所が **`16 RUE NICOLAS PHILIPPONNAT`** であること —— **通り名が罠になる**。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **行 1 `Philipponnat` ／ 🔴 行 2 `Philipponat`（`n` 一文字の脱字。`source_quality_flags: ["producer_spelling"]`）** |
| **Canonical Name** | 🔍 **`Philipponnat`**（12 レコードすべての `producer` 欄。表記ゆれ 0） |
| 🔴 **蔵の正式表記** | ✅ **`Philipponnat`（`n` は 2 つ）。**全頁の `<title>`（`Champagne d'exception \| Philipponnat`）／著作権表示 `© Philipponnat 2026`／
`/mentions-legales/` の法人名／fiche technique のレターヘッド／🔴 **ボトルのフロントラベル（600 dpi 実読）**がすべて一致する |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`PHILIPPONNAT`（セリフ体・大）の上に紋章＋`1522`、下に `CHAMPAGNE`（レタースペースつき小）。2 本とも共通**<br>🔴 **Clos des Goisses は続いてスクリプト体 `Clos des Goisses`、右下に `Extra-Brut 2014`**<br>🔴 **1522 Rosé は続いて大書 `1522`、左下 `Premier Cru`、右下 `Extra-Brut Rosé 2012`** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 ✅ 🔴 **`SA CHAMPAGNE PHILIPPONNAT (CPSA)`**<br>🏛 **SIREN `335580874` ／ **SIRET `33558087400048`**（siège・`etat A`）／ NAF `11.02A`（Champagne 製造）／ nature juridique `5710`／ `date_creation` `1955-01-01` ／ 開設事業所 1・総事業所 3**<br>✅ **蔵の `/mentions-legales/`（`01 avril 2025` 付）の自己申告：「**SA CHAMPAGNE PHILIPPONNAT (CPSA) / Société par actions simplifié au capital de 12 430 460 euros / Immatriculée au RCS de Reims sous le numéro 335 580 874 / N°TVA : FR 04 335 580 874 / N° Siret : 335 580 874 00048**」——🔴 **登録簿と完全一致する**<br>🔴 **`CDX-40` チェック：canonical の producer 文字列 `Philipponnat` は、蔵のラベル・`<title>`・mentions légales・SIRET のすべてに実在の証拠経路を持つ。Batch 17 で 3/6 に起きた「証拠経路の無い producer 文字列」は本件では**発生していない**** |
| ⚠️ 🔴 **同名の別法人（`CDX-43`）** | 🏛 🔴 **`CHAMPAGNE PHILIPPONNAT` SIREN `335780441` / SIRET `33578044100010` / **1992-06-02 閉鎖**。同住所。検索語 `champagne philipponnat` の第 1 位で返る**<br>🏛 **`PHILIPPONNAT - LES DOMAINES ASSOCIES` SIREN `338777378` / NAF `46.34Z`（卸）・同住所・稼働中**<br>🏛 🔴 **`SCEA PHILIPPONNAT`（HVE 名簿に実在・同住所）は `recherche-entreprises` に出ない。**⚠️ **この農業法人の SIREN/SIRET は未取得**<br>🏛 **姓 `Philipponnat` の法人は登録簿全体で 51 件** |
| 🔴 **所在** | ✅ 🏛 🔴 **`13 rue du Pont, Mareuil-sur-Ay, CS 60002, 51160 Ay-Champagne, France` ／ `+33 (0)3 26 56 93 00` ／ `contact@philipponnat.com`**<br>🔴 **①全頁フッター ②全 fiche technique のフッター（`Clos des Goisses ~ 13 rue du Pont ~ Mareuil-sur-Ay ~ CS60002 ~ 51160 Ay-Champagne`）③🏛 INSEE の siège 住所、の 3 経路が一致**<br>⚠️ 🔴 **ただし 🏛 HVE 名簿だけ郵便番号を `51150` と書く（INSEE・蔵はいずれも `51160`）。第三者名簿側の記載ゆれとして記録する** |
| 🔴 **代表** | ✅ 🏛 **`Charles Philipponnat` —— 蔵の `/mentions-legales/` は `Directeur de Publication : Charles Philipponnat – Président`。**🏛 **登録簿の `dirigeants` は `PHILIPPONNAT, CHARLES ANDRE JEAN`（1962-11 生）／`Président du conseil d'administration`**<br>✅ **サイト本文での言及 24 件。`/la-vision/` `/la-maison/` の署名者** |
| 🔴 **Chef de Caves** | ✅ 🔴 **`Thierry Garnier`。**「**vous êtes Chef de Caves chez Philipponnat depuis **août 1993**：vous avez fêté récemment vos trente années de Maison**」（`/30-ans-de-maison/` 相当頁）<br>🔴 **すなわち **2012 年産も 2014 年産も彼が造っている**。OBP 2 本の醸造責任者は同一人物である**<br>✅ **サイト本文での言及 13 件** |
| 🔴 **所有** | 🏢 🏛 🔴 **LANSON-BCC グループ。**🏛 **登録簿の `Administrateur` に `PAILLARD BRUNO REMI`**<br>🏢 **`lanson-bcc.com/en/group/organization`：`Bruno Paillard — … Director of … Champagne Philipponnat …`／`Evelyne Roques-Boizel — Director of LANSON-BCC, Director of Champagne Philipponnat`**<br>🏢 **`…/group/profile`：「**LANSON-BCC is a group built around eight Maisons … Champagne Philipponnat, Maison founded 1910 with a tradition dating back to 1522, Mareuil sur Aÿ, owner of Clos des Goisses**」**<br>🔴 **蔵側の言及は **0 件**（FR 85 頁 380,485 字を機械検索）。Cheval Blanc 型の完全な沈黙であり、Joseph Phelps 型（自ら告知する）とは正反対である** |
| ✅ **家系** | ✅ **`Apvril Le Philipponnat`（フリブール出身のスイス人隊長）が Marie d'Ambonnay と婚姻し Mareuil と Ay に畑を得る。**1522 年の Dom Jean Royer の遺言書に Ay の所有者として記載されるのが「1522」の由来<br>✅ **1696 年に家紋をフランス紋章院に登録。この紋章が現在も全ボトルに入る（ラベル最上部・キャップシールとも実読）**<br>✅ **`16 générations`。現世代の言及として `/nouvelle-generation-francois-philipponnat/`** |
| 🔍 **canonical id** | 🔍 **12 件。**`philipponnat-clos-des-goisses-2014` / `-2015` / `-juste-rose-2014` / `-lv-1999` / `philipponnat-1522-2012` / `-blanc-de-blancs-2018` / `-blanc-de-noirs-2019` / `-la-remissonne-2015` / `-le-leon-2015` / `-reserve-perpetuelle-brut` / `-reserve-perpetuelle-non-dose` / `-rose-brut`<br>🔴 **OBP 2 行に対して canonical は 12 件。過少ではなく**過大**な側である** |
| 🏛 **ドメイン** | 🏛 **`PHILIPPONNAT.COM` — Verisign RDAP：登録 `2003-10-06`／満了 `2026-10-06`／最終更新 `2025-08-25`**<br>⚠️ **`philipponnat.fr` は DNS 解決せず（NXDOMAIN）。`champagne-philipponnat.com` は SSL 証明書のホスト名不一致で到達不能 —— **なりすまし可能性の判断材料は得られていない**（アクセスしていない）**<br>🔴 **サイト真正性は `/mentions-legales/` の RCS・SIRET・TVA が 🏛 登録簿と完全一致することで確定した（`D-2026-08-05-09` 準拠）** |

---

## Overview

✅ **フランス、シャンパーニュ地方、マルヌ川右岸の「グランド・ヴァレ・ド・ラ・マルヌ」。
本拠は **Mareuil-sur-Ay**（2016 年に Ay-Champagne へ合併、コミューヌ・デレゲ）の `13 rue du Pont`。**
✅ **フィリポナ家は 16 世紀初頭から Ay に定着し、1522 年の古文書に土地所有者として現れる。
1910 年に Auguste と Pierre のフィリポナ兄弟が会社を興し、Château de Mareuil のカーヴを取得して近代的な事業に転換した。**
🔴 **そして 1935 年、Pierre Philipponnat が Clos des Goisses を取得する。これがこの蔵の中心的な事実である。**

✅ 🔴 **蔵の自己規定（`/savoir-faire/`）：**
✅ **「**Le style de la Maison Philipponnat naît de son enracinement au cœur de la Champagne. Il repose sur trois piliers.
D'abord l'intensité du Pinot Noir des coteaux Sud de la « Grande Vallée » de la Marne … Ensuite la tension minérale des sols de craie
des Premiers et Grands crus. Enfin un savoir-faire précis …**」**

### 🔴 製品体系（✅ `gamme` サイトマップ 6 頁の機械列挙から確定）

| 階層（`/gamme/…`） | 中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **`clos-des-goisses`** | 🔴 **`Clos des Goisses`（blanc）と `Clos des Goisses Juste Rosé` の **2 本のみ**。ヴィンテージのみ** | 🔴 **単一畑（クロ）を頂点に置く階層。**🔴 **OBP 行 1 はここ。**🔴 **`Juste Rosé` は別キュヴェであり、`Clos des Goisses` の一形態ではない** |
| ✅ 🔴 **`1522`** | 🔴 **`1522 Blanc` と `1522 Rosé` の 2 本。ヴィンテージのみ** | 🔴 **OBP 行 2 はここ。**🔴🔴 **Blanc は `Grand Cru`、Rosé は `Premier Cru`。同じ階層で階級が違う** |
| ✅ **`parcellaires`** | ✅ **`Le Léon`（Ay・Grand Cru）／`La Remissonne`／`Les Cintres`** | ✅ **区画別（parcellaire）。canonical は `le-leon-2015` `la-remissonne-2015` を保持** |
| ✅ **`millesimes`** | ✅ **`Blanc de Blancs` ／ `Blanc de Noirs`（ヴィンテージ）** | ✅ **canonical は `blanc-de-blancs-2018` `blanc-de-noirs-2019` を保持** |
| ✅ **`reserve-perpetuelle`** | ✅ **`Réserve Perpétuelle` Brut ／ Non Dosé** | ✅ **旧称 `Royale Réserve`。蔵は改称を `/la-vision/` で自ら説明する** |
| ✅ **`rose`** | ✅ **`Royale Réserve Rosé` ほか** | ✅ **canonical は `rose-brut` を保持** |
| ✅ 🔴 **`L.V.`（Long Vieillissement）** | 🔴 **専用ページのみで `gamme` 階層に入らない。**Blanc de Blancs / Blanc de Noirs / 1522 / Clos des Goisses の**遅延デゴルジュマン版** | 🔴 **「millésimé の 20 年後、Clos des Goisses は 25 年後」。数百本／年。**🔴 **canonical は `clos-des-goisses-lv-1999` を保持** |

🔴 **`Clos des Goisses` は「キュヴェか、畑か、ブランドか」——本件の答えは明確である。**
🔴 **①**畑の名前**である（Mareuil-sur-Ay の壁で囲われたクロ・5,83 ha） ②**ラベル中央のキュヴェ名**でもある
③蔵はこれを `/gamme/` の第 1 階層に置き、**傘下に blanc と Juste Rosé の 2 本を抱える** ④さらに `L.V.` 版が別に走る。**
→ 🔴 **本書の判定：`Clos des Goisses` は**畑名であり、かつ 2 本を抱える小さなレンジ**である。
`Insignia`（Joseph Phelps・傘下 1 本）とも `Signature`（Darioush・ラベルに無い）とも違う第 3 の型である。**

🔍 **THÉSEUS における状態は「2 行に対して 12 レコード、うち 2014 年の `Clos des Goisses` 名を持つものが 2 件」。**

---

## History

⚠️ **前置き。蔵は年表頁を持たないが、`/la-maison/` `/clos-des-goisses/` `/savoir-faire/` `/gamme/1522/` が年を明示する記述を持つ。
本節はそれらの記述だけで構成する。空白を第三者の記述で埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| **16 世紀初** | **`Apvril Le Philipponnat`（フリブール州出身のスイス人隊長）がフランス王の軍務に就きシャンパーニュに定着。`Marie d'Ambonnay` と婚姻し Mareuil と Ay に畑を得る** | ✅ **`/la-maison/`** |
| 🔴 **1522** | 🔴 **Hautvillers 最後の正規修道院長 `Dom Jean Royer` の遺言書に、Apvril が Ay の所有者として記載される。**🔴 **蔵はこの年を「シャンパーニュ定着の象徴的な年」として採用し、キュヴェ名と紋章の年号にした** | ✅ **`/la-maison/` `/gamme/1522/`** |
| **1696** | **子孫（しばしば Ay の「Maires Royaux」）がフランス紋章院に家紋を登録。**🔴 **この紋章が現在も全ボトルに入る（実読）** | ✅ **`/la-maison/`** |
| **19 世紀半ば** | **フィリポナ家のラベルが、発泡性シャンパーニュに署名した最初期のものの一つになる** | ✅ **`/la-maison/`** |
| 🔴 **1910** | 🔴 **`Auguste` と `Pierre` のフィリポナ兄弟が会社を設立し、`Château de Mareuil` のカーヴを買い取る** | ✅ **`/la-maison/`**<br>🏢 **`lanson-bcc.com` も `Maison founded 1910` と書く** |
| ✅ **1920 年代** | ✅ **当時の chef de caves で生物学者でもあった `Louis Bolland` が、シャンパーニュで選抜酵母による接種を最初期に実施** | ✅ **`/nos-engagements/`** |
| 🔴🔴 **1935** | 🔴 **`Pierre Philipponnat` が Clos des Goisses を取得。**フィロキセラ危機・第一次大戦・1930 年代の大恐慌でほぼ放棄されていた急斜面。<br>🔴 **「**négligeant le conseil amical de ses collègues négociants de rester fidèle à l'assemblage. Il créa ainsi le premier « mono-cru » de la Champagne**」**（＝当時のネゴシアン仲間の助言に反して単一クリュを作った） | ✅ **`/clos-des-goisses/`** |
| ✅ **1946** | ✅ **`Réserve Perpétuelle` の開始 ——「**Depuis 1946, Champagne Philipponnat assemble chaque année les vins de la nouvelle vendange avec une part de l'assemblage de l'année précédente.**」** | ✅ **`/savoir-faire/`** |
| 🏛 **1955-01-01** | 🏛 **`SA CHAMPAGNE PHILIPPONNAT (CPSA)`（SIREN `335580874`）の `date_creation`** | 🏛 **INSEE / RNE** |
| 🔴 **1988** | 🔴 **Clos des Goisses が毎年生産されるようになる ——「**Comme les Grands Vins d'autres régions, Clos des Goisses est produit tous les ans depuis 1988.**」**🔴 **すなわち 2014 年に blanc が存在することは、蔵の一般方針からも保証される** | ✅ **`/gamme/clos-des-goisses/`** |
| ✅ **1993-08** | ✅ **`Thierry Garnier` が Chef de Caves に就任（2023 年に 30 周年）** | ✅ **`/30-ans-de-maison/` 相当頁** |
| 🔴 **1999** | 🔴 **`Clos des Goisses Juste Rosé` の初ヴィンテージ ——📄 **「**Clos des Goisses Juste Rosé 2014 est la **dixième** cuvée rosée du Clos des Goisses **depuis 1999**.**」**（2014 が 10 番目＝毎年ではない） | ✅ **`ft-philipponnat-cdg-juste-rose2014-fr.pdf`** |
| 🏛 **2003-10-06** | 🏛 **`PHILIPPONNAT.COM` 登録** | 🏛 **Verisign RDAP** |
| 🔴 **2012** | 🔴 **OBP 行 2 のヴィンテージ。**📄 **収穫は 9/13〜9/24。9/15 に中断し 9/18 に再開（完熟を待つため）。冬・春の霜、開花直後の低温と花ぶるいで収量が制限された** | 📄 **`CUVEE_1522_ROSE_MILL_2012_FR.pdf`** |
| 🔴 **2014** | 🔴 **OBP 行 1 のヴィンテージ。**✅ **収穫は 9/13〜9/25。暖冬多雨→好天の春→非常に雨の多い夏→8 月末から秋の気温。灰色かびは少なく、うどんこ病・べと病は房に不在** | ✅ **`…clos-des-goisses-2014-fr.pdf`** |
| ⚠️ **2015 前後** | ⚠️ 🔴 **「**La Maison Philipponnat avait déjà été, **il y a une dizaine d'années**, une des premières exploitations à se voir certifier Haute Valeur Environnementale (niveau 3) avant de recevoir le label Viticulture Durable en Champagne ce qui lui avait valu d'être le Champagne servi au dîner de gala de la **COP21**.**」**<br>🔴 **COP21 は 2015 年 12 月。したがって HVE 取得は 2015 年以前、VDC はその後。**⚠️ **蔵は取得年も証書番号も書いていない** | ✅ **`/nos-engagements/`** |
| 🏛 **2023-07-12** | 🏛 🔴 **Agence Bio の `datePremierEngagement`。`Ecocert France`（`FR-BIO-01`）。**🔴 **活動区分は `Préparation` のみ（＝カーヴ側）** | 🏛 **Agence Bio opendata** |
| 🏛 **2024-02-29** | 🏛 **HVE 認証日（`SAS CHAMPAGNE PHILIPPONNAT (CPSA)` と `SCEA PHILIPPONNAT` の 2 法人とも同日）** | 🏛 **農水省 HVE 名簿（2025-06-01 版）** |
| 🔴 **2025** | 🔴 **「**L'autre particularité de l'année est qu'elle nous a permis de cultiver l'ensemble du vignoble selon les principes de l'agriculture biologique, **sans pour autant entrer en conversion officielle**.**」**（＝畑は公式転換に入っていない） | ✅ **`/vendanges-2025/`** |

⚠️ 🔴 **蔵が年を書いていないこと：**Clos des Goisses の壁の築造年、1988 年より前の Clos des Goisses の生産年一覧、
`1522` キュヴェの初ヴィンテージ、`Le Léon` `La Remissonne` `Les Cintres` の区画別キュヴェ開始年、
Lanson-BCC への参加時期（**蔵は所有関係そのものに沈黙している**）、HVE / VDC の取得年と証書番号。

---

## Location

| | |
|---|---|
| **Country** | **France** |
| **Region** | **Champagne** |
| 🔴 **蔵の所在** | ✅ 🏛 **`13 rue du Pont, Mareuil-sur-Ay`（現 `51160 Ay-Champagne`）** |
| 🔴 **ラベル上の産地表示** | ✅ 🔴 **2 本とも `CHAMPAGNE` のみ（600 dpi 実読）。**🔴 **`Mareuil-sur-Ay` も `Ay` も村名としてはフロントラベルに刷られていない**<br>🔴 **1522 Rosé だけが階級語 `Premier Cru` を、1522 Blanc だけが `Grand Cru` を刷る** |
| 🏛 **その階級表示の法源** | 🏛 🔴 **INAO 公示 AOC « Champagne » 明細書 第 I 章 II 項 b)・c)。**b) が `grand cru` と `premier cru` の両方を名乗れる 17 村（`Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, **Mailly-Champagne**, **Le Mesnil-sur-Oger**, **Oger**, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay, **Verzy**`）、c) が `premier cru` のみの 41 村（`Avenay-Val-d'Or … **Mareuil-sur-Ay** …`）を列挙する<br>🔴 **条文は「**pour les vins issus de raisins **récoltés** sur le territoire des communes suivantes**」と書く —— **収穫した村**に付く。蔵の所在地には付かない**（Batch 16 Gaston Chiquet と同一結論） |
| 🔴 **蔵が公表する畑の規模** | ✅ 🔴 **`vingt hectares`。**「**L'essentiel des vingt hectares de vignes que nous cultivons à **Ay, Mareuil-sur-Ay et Avenay-Val-d'Or** se trouvent dans le triangle d'or des Premiers et Grands Crus.**」（`/nos-engagements/`）<br>✅ **`/la-maison/` も「**un vignoble de Premiers et Grands Crus de vingt hectares**」と書く（2 頁一致）**<br>⚠️ 🔴 **`Ay` は Grand Cru 村、`Mareuil-sur-Ay` と `Avenay-Val-d'Or` は Premier Cru 村である。「Premiers et Grands Crus」という蔵の表現は正確である**<br>⚠️ **蔵は買いブドウにも依存する ——「**tout en entretenant des relations privilégiées avec les viticulteurs partenaires qui lui confient leur production**」（`/la-maison/`）** |

### 🔴🔴 Clos des Goisses —— 地籍で裏を取る（Batch 16 `Vauzelle Terme` と同じ手順）

| 出典 | 値 |
|---|---|
| ✅ **蔵の fiche（2014）** | 🔴 **`Le vignoble de **5,83 ha** ceints de murs`** |
| ✅ **蔵の `/gamme/clos-des-goisses/`** | 🔴 **`Avec ses **5,83 hectares**`** |
| ✅ **蔵の `/clos-des-goisses/`** | 🔴 **`La pente de ses **presque six hectares** en **quatorze parcelles** varie de **35 à 45°**`** |
| ✅ **同（傾斜の別記述）** | 🔴 **fiche は `Sa pente à **45°**`、`/pratiques-vertueuses/` は「東・南東斜面の区画」にも触れる（＝全面が真南ではない）** |
| 🏛 🔴 **DGFiP / Etalab 地籍** | 🔴 **コミューヌ `51030`（Ay-Champagne）の lieux-dits 390 件を全列挙し、`LES GOISSES` を 1 件同定した（`created 2009-01-27` / `updated 2016-11-29`）**<br>🔴 **その字（lieu-dit）ポリゴンの内側に重心を持つ地番は **5 筆**：`510303470E0180`（25,407 m²）・`E0178`（4,032）・`E0177`（2,470）・`E0179`（581）・`E0181`（364）。**🔴 **`contenance` 合計 = **32,854 m² = 3,285 ha**** |
| 🏛 **地番の読み方** | 🔴 **接頭 `51030` ＝ Ay-Champagne、`347` ＝ 旧コミューヌ Mareuil-sur-Ay（`com_abs`）、`E` ＝ section。**🔴 **すなわち地籍上も「Mareuil-sur-Ay の E 区」に属する** |

⚠️ 🔴 **食い違いは解消しない。両方を残す。**
🔴 **蔵は `5,83 ha` / 14 筆、地籍の字 `LES GOISSES` は `3,285 ha` / 5 筆である。**
🔴 **本書は「蔵が水増ししている」とは**一切主張しない**。**理由は 2 つある ——
①フランスの地籍における lieu-dit（字）の境界は所有区画の境界ではなく、クロが隣接する字にまたがることは普通にある
（実際、字の外側すぐ北に `E0160`（18,863 m²）と `E0504`（6,797 m²）という大きな地番が隣接している）
②**地籍に所有者情報は公開されていない**ため、どの地番が Philipponnat のものかを本書は確認できない。**
→ 🔴 **確定したのは「Mareuil-sur-Ay の section E に `LES GOISSES` という字が実在し、そこに 5 筆・3,285 ha が登録されている」までである。
蔵の `5,83 ha` を否定も肯定もしない。**

### ✅ Clos des Goisses について蔵が言うこと（すべて逐語の要約）

✅ **マルヌ川を見下ろす急斜面。小さな石垣（murets）と階段（escaliers）で区切られる。**
✅ **「**Gois**」は古シャンパーニュ語で「非常に急な斜面」の意（fiche `Une confidence` 欄）。**
✅ **「**Elle est la plus prononcée de toute la Champagne sur une surface aussi grande.**」（同規模の面積ではシャンパーニュで最も急）**
✅ **真南向き（`plein sud`）＋急斜面が「地方で最も日射の強い」ミクロクリマを作る。白亜（craie）がほぼ露出（`presque affleurante`）。**
✅ **UNESCO 世界遺産に登録されたテロワールの中心にある、と蔵は書く。**
✅ **蔵の最初の parcellaire ——「**le premier terroir de la Maison à être vendangé et vinifié avec une approche parcellaire**」。**
✅ **1522 Rosé と Juste Rosé の赤／saignée 用ピノ・ノワールもこの畑から来る。**

⚠️ 🔴 **`monopole` という語を蔵は **1 度も使っていない**（FR 85 頁 380,485 字で 0 件）。**
🔴 **蔵の言い方は「**Propriété de la Maison depuis bientôt un siècle**」（`/gamme/clos-des-goisses/`）と
「**C'est ainsi qu'il en fit l'acquisition en 1935**」（`/clos-des-goisses/`）の 2 つである。**
🏢 **親会社は `owner of Clos des Goisses` と書く。**
→ 🔴 **canonical の `tags` に入る `Monopole` は、生産者資料に語としては存在しない。** → §Canonical Conflict ④

❓ **公式に無い**: 各区画の土壌断面・標高・樹齢・植栽密度・台木・剪定方式・収量（ha あたり）、
14 筆それぞれの名称、Ay の `Le Léon` の面積、買いブドウ供給者の村と比率、Clos des Goisses 以外の自社畑の一覧。

---

## Farming

### ✅ 蔵が自分で書いていること（**Joseph Phelps とは逆に、非常に詳しい**）

✅ **`/nos-engagements/` の逐語（要点のみ）：**
- ✅ **「**Depuis plus de trente ans, Philipponnat n'apporte que des **engrais organiques** à ses vignes.**」**
- ✅ **「**Depuis la même époque, nous n'utilisons plus d'**insecticides** et avons **réenherbé** nos vignes, remplaçant tout désherbant par le travail mécanique**」**
- ✅ 🔴 **急斜面では機械が入らない ——「**les tracteurs n'y entrent pas, et les chenillards pas toujours. Nous travaillons alors avec de petits **chevaux de trait**, ou au **treuil**, et même à la main avec des **raclettes**.**」**
- ✅ 🔴 **「**Concernant les traitements, notre cahier des charges est le « **biocontrôle** » à **100%**.**」**
- ✅ **`entre-plantation`（補植）を `arrachage`（引き抜き）より優先する**
- ✅ **カーヴ側：**キュヴェ（第一プレス）のみ使用 ／ 静置デブルバージュ ／ シャンパーニュ産選抜酵母で接種 ／ **無清澄（`Aucun collage`）** ／ 粘土またはセルロースによる軽い濾過 ／ **補酸・除酸を一切行わない** ／ マロラクティックの抑制は**冷却**によるもので亜硫酸添加ではない
- ✅ **「**Leur taux [de sulfites] dans nos vins terminés est conforme aux **normes bio** et a diminué de moitié en trente ans.**」**

✅ 🔴 **`/pratiques-vertueuses/`：ビオディナミの「調剤に着想を得た」浸剤 ——
「**Remplacer les produits chimiques par des **tisanes inspirées de la biodynamie** dicte les interventions : les équipes concoctent
des tisanes d'osier et des huiles essentielles.**」（柳の浸剤と精油をべと病・うどんこ病・灰色かびの予防に葉面散布）**
✅ **マサル・セレクションとクローン選抜を歴史的区画で継続。ドローン／トラクター搭載カメラによる撮影監視システム（`Chouette`）で
樹勢・水ストレス・一部の病害をマッピング。**

### 🏛 🔴 公的登録簿による照合（**陽性対照つき**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio opendata**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=33558087400048` | 🔴 **1 件ヒット。`SA CHAMPAGNE PHILIPPONNAT` / `numeroBio 55444` / `gerant: Charles Philipponnat` / `codeNAF 11.02A`**<br>🔴 **`certificats`：`FR-BIO-01` / `Ecocert France` / `etatCertification: ENGAGEE` / **`dateEngagement: 2023-07-12`** / `dateNotification: 2023-07-20`**<br>🔴🔴 **`activites`：**`[{"nom": "Préparation"}]` のみ**。`Production végétale` は無い。`productions`：`Vins de raisin` / `etatProduction: AB` / `anneeReferenceControle 2026`**<br>→ 🔴 **`est_bio: true` は🏛 `recherche-entreprises` 側でも立っているが、その中身は**醸造（preparation）だけ**である**<br>🔴 **陽性対照：同 API に `nom=drappier` を投げると 3 件（`DRAPPIER-HERARD` / `DRAPPIER TERRE NATURE` / `SAS CHAMPAGNE ANDRE DRAPPIER`）を SIRET つきで返す。到達失敗ではない** |
| 🏛 🔴 **HVE 認証事業者名簿**<br>`data.gouv.fr` `annuaire-des-exploitations-hve-juin-2025.csv`（25,330 行） | 🔴 **2 法人ヒット：**<br>🔴 **`SAS CHAMPAGNE PHILIPPONNAT (CPSA)` / `13 RUE DU PONT BP 2` / `51150` / MARNE / AY-CHAMPAGNE / Viticulture / 認証日 **`29/02/2024`****<br>🔴 **`SCEA PHILIPPONNAT` / `13 RUE DU PONT CS 60002` / 同 / Viticulture / 認証日 **`29/02/2024`****<br>🔴 **陽性対照：同名簿は郵便番号 `51160` 圏だけで 78 行（`AY-CHAMPAGNE` `AVENAY VAL D'OR` `MUTIGNY` などの栽培家）を正しく返す**<br>⚠️ 🔴 **名簿は**現在有効な認証日**を持つのみで、初回取得年は載っていない。蔵の「il y a une dizaine d'années」を否定も確認もしない** |
| 🏛 ⚠️ **Viticulture Durable en Champagne（VDC）** | ⚠️ 🔴 **公開の事業者名簿を本調査では特定できなかった。**✅ **蔵の自己申告（`/nos-engagements/`・COP21 の記述つき）が唯一の情報源である。**🔴 **「取得していない」とは一切言わない** |
| 🏛 ⚠️ **Demeter France** | ⚠️ **照会していない。**🔴 **理由：蔵は `biodynamie` を「**tisanes **inspirées de** la biodynamie**」という 1 件の言い回しでしか使っておらず（FR 85 頁で `biodynam` の出現は 1 件のみ）、認証を主張していない。主張の無い認証を登録簿で潰す作業は本件では優先しない**<br>⚠️ **「Demeter でない」ことの証明はしていない** |
| 🏛 ⚠️ **TTB COLA（米国輸入ラベル）** | ⚠️ 🔴 **取得できなかった。**§Sources の「取得できなかったもの」に詳述。🔒 **回避は一切行っていない** |

### 🔴🔴 したがって本書の立場（OBP 2 本への当てはめ）—— Batch 10 ルールの発動

🔴 **取得できたすべての認証の起点は、この 2 本の収穫より**後**である：**

| 認証 | 起点 | 2012 年収穫 | 2014 年収穫 |
|---|---|---|---|
| 🏛 **Ecocert / AB（`Préparation` のみ）** | **2023-07-12** | 🔴 **11 年前** | 🔴 **9 年前** |
| 🏛 **HVE（名簿の現行認証日）** | **2024-02-29** | 🔴 **12 年前** | 🔴 **10 年前** |
| ⚠️ **HVE 初回・VDC（蔵の自己申告）** | ⚠️ **「une dizaine d'années」前＋COP21（2015-12）** | 🔴 **後** | ⚠️ 🔴 **前後不明。年が公表されていない以上、確定できない** |

→ 🔴 **この 2 本については、農法認証を**どちらの方向にも主張してはならない**。
「オーガニックのシャンパーニュです」も駄目だし、「当時は認証がありませんでした」も（HVE 初回年が不明なので）駄目である。**
🔴 **Famille Moussé と Krug で確立した扱いを、そのまま適用する。**

🔴 **言ってよい（＝収穫年に左右されない、蔵の恒常的な実践）：**
**「30 年以上前から有機質肥料だけを使い、殺虫剤をやめ、除草剤を機械作業に置き換えています。
クロ・デ・ゴワスの急斜面はトラクターが入らないので、馬とウインチ、そして手作業のスクレーパーで耕します。
防除は 100% バイオコントロール。カーヴでは清澄剤を使わず、補酸も除酸もしません。」**

🔴 **言わない：**
**「オーガニック（ビオ）です」——認証は **2023 年からの醸造工程だけ**であり、畑ではない。しかも 2012/2014 年産には及ばない。**
**「ビオディナミです」——蔵は「ビオディナミに**着想を得た**浸剤」としか書いていない（実測 1 件）。**
**「HVE のシャンパーニュです」——名簿上の認証日は 2024 年である。この 2 本には当てはまらない。**

❓ **公式に無い**: 被覆作物の草種、堆肥の内容、耕起回数、灌漑の有無、収量制限の数値、
HVE / VDC の取得年と証書番号、買いブドウ供給者側の農法（蔵は「短期的に自社の cahier des charges に従わせることが目標」と書くにとどまる）。

---

## Winemaking

### 🔴 ✅ OBP 2 本の per-vintage データ（**蔵の fiche technique をテキスト抽出と可視面レンダリングの両方で実読**）

| 項目 | 🔴 **2014 Clos des Goisses**（行 1） | 🔴 **2012 Cuvée 1522 Rosé**（行 2） |
|---|---|---|
| 🔴 **取得元** | ✅ **`https://www.philipponnat.com/wp-content/uploads/2024/11/2024-09-ft-philipponnat-clos-des-goisses-2014-fr.pdf`**（134,207 B・1 頁・2026-08-07 取得） | 📄 🔴 **現行サイトから**削除済**。Internet Archive CDX で旧 `/documents/` を全列挙して発見し、`https://web.archive.org/web/20240630064228if_/https://www.philipponnat.com/documents/CUVEE_1522_ROSE_MILL_2012_FR.pdf` から回収（111,146 B・1 頁）** |
| 🔴 **組成** | ✅ **`71% de Pinot Noir et 29% de Chardonnay`** | 📄 **`62% de Pinot Noir de notre vignoble du « Léon » d'Ay et Mailly` ＋ `27% de Chardonnay de Verzy` ＋ 🔴 **`11% de Pinot Noir vinifiés en rouge, issu de nos vignobles de Mareuil-sur-Ay`**<br>🔴 **合計 100%。ピノ合計 73% / シャルドネ 27%** |
| 🔴 **産地（村）** | ✅ 🔴 **Mareuil-sur-Ay 単一畑（Clos des Goisses）100%。**🏛 **Mareuil-sur-Ay は `premier cru` のみの村** | 📄 🔴 **Ay（Le Léon・🏛 Grand Cru）＋ Mailly-Champagne（🏛 Grand Cru）＋ Verzy（🏛 Grand Cru）＋ **Mareuil-sur-Ay（🏛 Premier Cru）11%**** |
| 🔴 **ロゼの造り** | — | 📄 **`Couleur rosée obtenue par l'adjonction, à l'assemblage originel, d'un vin de Pinot Noir tranquille provenant habituellement du Clos des Goisses`**<br>🔴 **＝**赤ワインの添加**（assemblage）であって saignée ではない。**⚠️ **Juste Rosé の方は saignée（下記）。同じ蔵で 2 方式が併存する** |
| 🔴 **木樽比率** | ✅ **`Sa vinification partielle (**64%**) sous bois`** | 📄 ⚠️ **`Fermentation sous bois d'une partie du vin`（比率の数字なし）**<br>🔴 **参考：2018 年版の fiche は `(24%)` と数字を出す。2012 年版は出していない** |
| 🔴 **マロラクティック** | ✅ 🔴 **`Sans fermentation malolactique`（完全に不実施）** | 📄 **`sans fermentation malolactique`**<br>🔴 **参考：2018 年版は `sans fermentation malolactique (**67%**)` と部分実施を明記する。2012 年版に比率はない** |
| 🔴 **Dosage** | ✅ 🔴 **`Dosage Extra-Brut (**4,25 g/l**)`** | 📄 🔴 **`en extra-brut, avec seulement **4,25 g de sucre/litre**, soit le tiers du dosage champenois brut classique`** |
| 🔴 **熟成** | ✅ 🔴 **`Vieillissement prolongé de **neuf ans** sur les lies de prise de mousse en bouteille, à température constante (12°C) dans les caves historiques de la Maison à Mareuil-sur-Ay`** | 📄 **`Vieillissement de **huit ans**`**（「この年齢なら鮮度が残り、澱熟成の恩恵は最適化されている」） |
| 🔴 **収穫** | ✅ **`La vendange commence le **13 septembre** et se termine le **25 septembre**`** | 📄 🔴 **`les vendanges ont duré du **13 au 24 septembre**. Elles s'étaient **interrompues le 15 pour reprendre le 18** afin de rechercher la maturité idéale`** |
| 🔴 **作柄（蔵の逐語要旨）** | ✅ **暖かく雨の多い秋冬 → 乾燥した暑い好天の春で萌芽が非常に早い → **夏が特に多雨**、8 月末から秋の気温。それでも衛生状態は良好（灰色かび少・うどんこ／べと病は房に不在）。速い収穫と厳しい選果で入荷品質は非常に良く、房の重さのおかげで収量も満足** | 📄 **冬・春の霜、開花直後の低温と花ぶるい（coulure）で収量が制限された。7 月の湿気で除草作業（**完全に機械的**：インターセップ付トラクター、輓馬、手押しの草かき）に手を要した。**ピノ・ノワールの糖度が高く（11,5°〜12°超）、酸も十分。リンゴ酸の比率が高い** |
| 🔴 **生産本数** | ✅ 🔴 **`19 984 Bouteilles / 2 433 Magnums / 200 Jéroboam`** | ⚠️ 🔴 **記載なし** |
| ⚠️ **アルコール・pH・TA** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし**（作柄欄の「潜在アルコール 11,5–12°」は**もろみの糖度**であって製品の度数ではない） |
| ⚠️ **デゴルジュマン日** | ⚠️ 🔴 **公表なし**（`L.V.` についてのみ「上市の 6〜9 か月前」と一般則を書く） | ⚠️ 🔴 **公表なし** |
| ⚠️ **蔵元価格** | ⚠️ 🔴 **取得していない。**蔵の EC（`La Boutique`）は別系統であり、本調査では価格・在庫を一切収集していない | ⚠️ **同左** |
| 🔍 **OBP 価格** | 🔍 **$1,080** | 🔍 **$800** |

### 🔴 蔵の dosage は「4,25 g/l」で**固定**である —— 実測

🔴 **取得した Clos des Goisses の fiche 全 8 ヴィンテージ（2008・2009・2010・2011・2012・2013・2014・2015・2016）と
1522 の全 fiche（2012 rosé・2015 rosé・2018 blanc・2018 rosé・2019 blanc）を機械検索した結果、
**dosage はすべて `4,25 g/l`** である。**
⚠️ 🔴 **ただし蔵のサイト本文は丸めて書く ——`/clos-des-goisses/` は「**faiblement dosé (4 g/l)**」、
`/gamme/1522/` は「**dosée en extra-brut (4g/l)**」。**
→ 🔴 **蔵自身の中で `4 g/l`（サイト）と `4,25 g/l`（fiche）が併存する。**fiche technique を優先する**
（ブリーフ規則 5：技術資料は web copy に優先する）。**

### 🏛 🔴 `Extra Brut` の法定糖分帯 —— 条文で確認した

🏛 🔴 **委任規則 (EU) 2019/33 附属書 III A 部（第 47 条(1)）を EUR-Lex から実取得。逐語：**
🏛 **「**extra brut, extra herb, ekstra briutas, … If its sugar content is **between 0 and 6 grams per litre**.**」**
🏛 **（参考：`brut nature` は 3 g/l 未満かつ二次発酵後の糖添加なし、`brut` は 12 g/l 未満。）**

| | 実測 dosage | 帯 | 判定 |
|---|---|---|---|
| **2014 Clos des Goisses** | ✅ **4,25 g/l** | 🏛 **0–6 g/l** | ✅ 🔴 **`Extra-Brut` の表示は法定帯に**適合する**** |
| **2012 Cuvée 1522 Rosé** | 📄 **4,25 g/l** | 🏛 **0–6 g/l** | ✅ 🔴 **同上** |

🔴🔴 **そして本件は Krug と決定的に違う。**
🔴 **Krug では OBP が刷った `Brut` が公式資料に **0 回**しか出ず、ラベルの糖分表示が未検証だったため「メニュー欠陥とは呼べない」と判定した。**
🔴 **本件は逆で、①`Extra-Brut` が**実ラベル上に 600 dpi で確認**でき ②その根拠となる dosage が fiche に数値で載り
③その数値が法定帯の中にある。**3 段すべてが埋まった。**
→ ✅ 🔴 **OBP 2 行の `Extra Brut` は**正しい**。これは本バッチで数少ない「メニューが完全に正しい欄」である。**

### 🔴 `Juste Rosé` は別の造りである（行 1 の分離に効く）

✅ **`ft-philipponnat-cdg-juste-rose2014-fr.pdf` 逐語：**
- ✅ **`80% de Pinot Noir et 20% de Chardonnay`**（blanc 2014 は 71/29 ——**組成が違う**）
- ✅ **`La vinification partielle et traditionnelle sous bois (**70%**)`**（blanc 2014 は 64% ——**違う**）
- ✅ 🔴 **`Pour le millésime 2014, **30% de vins ont été vinifiés en rosé de saignée**, avec une macération pré-fermentaire à froid`**
- ✅ **`Le dosage très bas (**4,5 g/l**)`** ——🔴 **Juste Rosé だけ 4,5 g/l であり、蔵の 4,25 g/l 標準から外れる**
- ✅ 🔴 **`**2 820 bouteilles et 258 magnums** en 2014`**（blanc は 19,984 本 ——**7 倍の差**）
- ✅ **`Clos des Goisses Juste Rosé 2014 est la **dixième** cuvée rosée du Clos des Goisses depuis 1999`**

→ 🔴 **2 本は組成・木樽比率・saignée の有無・dosage・生産量のすべてが違う。**同一ワインの色違いではない。**

---

## Style

🔴 **以下はすべて蔵自身の公式テイスティングノートの逐語（要旨）。第三者の評は 1 件も使っていない。**

### ✅ 2014 Clos des Goisses（行 1）

| | 蔵の記述 |
|---|---|
| **色** | ✅ **`Belle robe dorée avec un joli cordon persistant.`**（美しい黄金色、持続する泡の帯） |
| **香り** | ✅ **`Premier nez très expressif et frais … notes de fruits jaunes, de mirabelle et de prune Reine Claude. En s'aérant il dévoile des notes florales : fleur de vigne et fleur d'acacia. La finale est légèrement grillée.`**（黄色い果実、ミラベル、レーヌ・クロード＝グリーンゲージ。開くとブドウの花とアカシアの花。わずかにトースト） |
| **味わい** | ✅ **`Fruité et intense, avec une texture enveloppante, des notes de fruits frais, de miel et de tilleul. La finale présente une tension minérale et une agréable finale saline.`**（包み込む質感、蜂蜜と菩提樹、ミネラルの張りと塩気のフィニッシュ） |
| 🔴 **提供上の指示** | ✅ 🔴 **`Il mérite, pour l'aérer, d'être **carafé** avant d'être servi.`** —— **蔵自身がデカンタージュを推奨している** |
| **合わせ** | ✅ **`des poissons iodés, du homard ou encore des fromages à pâte molle dans quelques années`**（ヨード感のある魚、オマール、数年後には白カビ系チーズ） |
| **蔵の位置づけ** | ✅ **`Très grand vin avant d'être un très grand Champagne`**（偉大なシャンパーニュである前に偉大なワインである） |

### 📄 2012 Cuvée 1522 Rosé（行 2）

| | 蔵の記述 |
|---|---|
| **色** | 📄 **`Rose pâle légèrement cuivrée, brillante.`**（わずかに銅を帯びた淡いピンク） |
| **香り** | 📄 **`Nez très intense et sucré … notes de pâtisserie, de chocolat au lait, de chocolat blanc, de pâte d'amandes et de kirsch.`**（パティスリー、ミルクチョコ、ホワイトチョコ、マジパン、キルシュ） |
| **味わい** | 📄 **`Bouche gourmande et très fruitée. Notes de fruits rouges et de soupe de fraises. Fraîcheur finale avec une très belle minéralité et des agréables notes de mandarine.`**（赤い果実とイチゴのスープ、ミネラルとマンダリンの余韻） |
| **合わせ** | 📄 **`l'agneau cuit à basse température`／`les fruits de mer et particulièrement les crustacés`／デザートには `fraises et framboises`** |
| **温度** | 📄 🔴 **`8 à 9°C à l'apéritif, et 10 à 12°C au moment du repas`** —— 🔍 **canonical の `serving_temp: "10–12°C"` は**食中の値**に一致する** |
| **保管** | 📄 **`se conserve au moins dix ans`** |

🔴 **蔵の「三本柱」宣言（`/savoir-faire/`）が両方に効いている ——
①グランド・ヴァレ・ド・ラ・マルヌ南向き斜面のピノ・ノワールの強度 ②Premier / Grand Cru の白亜土壌のミネラルの張り
③第一プレス（キュヴェ）のみを使う純度。**
🔴 **「**Le style Philipponnat est un paradoxe dynamique fait d'intensité, de tension minérale et de pureté.**」**

⚠️ 🔴 **`points`（canonical は 97 / 95）は第三者評価であり、本書では扱わない。蔵の資料に評点は 1 件も無い。**

---

## Important Cuvées

### 🔍 OBP 該当行（2 行）

#### 行 1 — `obp-beverage-2026-08:86010a32fb`

| | |
|---|---|
| **節** | 🔍 **`FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS`** |
| **印字** | 🔍 **`Philipponnat` / `'Clos des Goisses,' Extra Brut` / `2014`** |
| **価格** | 🔍 **`$1,080`**（本バッチ最高額） |
| **状態** | 🔍 🔴 **`match_state: candidate` / `producer_state: exact` / `cuvee_state: candidate` / `vintage_state: candidate` / `confidence 0.0`** |
| **evidence（逐語）** | 🔍 **①`正規化トークン集合一致: 'Philipponnat' ≡ 'Philipponnat'` ②🔴 `ラベル 'Clos des Goisses' が canonical の 3 キュヴェに同程度に該当し一意に決まらない: Clos des Goisses Extra Brut, Clos des Goisses Juste Rosé Extra Brut, Clos des Goisses Long Vieillissement` ③🔴 `キュヴェが candidate のため vintage 階層は評価しない`** |
| **`_parts`** | 🔍 **`label = "Clos des Goisses"` / `appellation_display = "Extra Brut"` / `style = "extra brut"` / `rank = null`** |

🔴🔴 **本書の判定：`philipponnat-clos-des-goisses-2014`（`name: Clos des Goisses Extra Brut`）に確定してよい。**

| 候補 | 蔵の資料が言うこと | 判定 |
|---|---|---|
| ✅ **`Clos des Goisses Extra Brut`** | ✅ **2014 年 fiche が実在（`…clos-des-goisses-2014-fr.pdf`）。ラベル実読 `Clos des Goisses` ＋ `Extra-Brut 2014`。1988 年以降毎年生産** | 🔴 **これ** |
| ⚠️ **`Clos des Goisses Juste Rosé Extra Brut`** | ✅ **2014 年 fiche も実在する（＝存在では排除できない）**<br>🔴 **しかし蔵の正式名は `Clos des Goisses **Juste Rosé**` であり、OBP の印字にはこの語が無い**<br>🔍 **かつ OBP は `ROSÉ` 節を別に持ち、この行は `BLENDS` 節にある** | 🔴 **排除。**根拠は**名称**（直接証拠）。節の位置は補強にすぎない |
| 🔴 **`Clos des Goisses Long Vieillissement`** | ✅ 🔴 **蔵の出荷規則：`L.V.` は Clos des Goisses について**収穫の 25 年後**。2014 年産の L.V. は 2026 年時点で**存在しない****<br>🔍 **canonical 側の L.V. も `1999` の 1 件のみ（1999+25=2024）** | 🔴 **排除。**根拠は**蔵の出荷規則**（直接証拠） |

🔴 **matcher の停止理由「キュヴェが candidate のため vintage 階層は評価しない」は、本件では**逆効果**だった。**
🔴 **canonical 側の 3 キュヴェのヴィンテージ保有は `Extra Brut: 2014, 2015` / `Juste Rosé: 2014` / `L.V.: 1999` である。
**ヴィンテージ 2014 を先に評価していれば、その時点で L.V. は落ちて 3 → 2 に絞れていた。**** → §Canonical Conflict ①

⚠️ 🔴 **`V-2`/`V-3` 形状の報告：Philipponnat は該当する。**`L.V.` は同一キュヴェ・同一ヴィンテージを 20〜25 年後に別途出すため、
`producer × cuvée × vintage` の 3 キーでは将来必ず衝突する。**degorgement state（または `L.V.` フラグ）が第 4 キーとして要る。**
🔒 **`REGISTER.md` には書いていない。**

#### 行 2 — `obp-beverage-2026-08:5b621b0ab0`

| | |
|---|---|
| **節** | 🔍 🔴 **`FRANCE \| SPARKLING > CHAMPAGNE \| ROSÉ`** |
| **印字** | 🔍 🔴 **`Philipponat`（`n` 一文字脱字）/ `'1522,' Grand Cru Extra Brut` / `2012`** |
| **価格** | 🔍 **`$800`** |
| **状態** | 🔍 **`match_state: alias` / `producer_state: alias` / `cuvee_state: alias` / `vintage_state: exact` / `confidence 0.9` / `source_quality_flags: ["producer_spelling"]`** |
| **canonical 提案** | 🔍 **`Cuvée 1522 Rosé Extra Brut Premier Cru`（`cuvee:philipponnat-cuvee-1522-rose-extra-brut-premier-cru`）** |
| **`_parts`** | 🔍 🔴 **`label = "1522"` / `rank = "Grand Cru"` / `style = "extra brut"`** |

✅ 🔴 **本書の判定：canonical の提案（`Premier Cru` の 1522 Rosé 2012）は**正しい**。OBP の `Grand Cru` は**メニュー側の誤り**である。**

| 検証 | 結果 |
|---|---|
| 🔴 **2012 年の 1522 Rosé は実在するか** | ✅ 📄 **実在する。**蔵の `CUVEE_1522_ROSÉ MILLÉSIME 2012` fiche を Internet Archive 経由で回収した。⚠️ **現行サイトの `/gamme/1522/` は 2018 と 2015 しか載せておらず、2012 は落ちている** |
| 🔴🔴 **ラベルは `Grand Cru` か `Premier Cru` か** | ✅ 🔴 **`Premier Cru`。**その 2012 年の fiche に載るボトル写真のフロントラベルを 600 dpi で実読 —— 左下 `Premier Cru`、右下 `Extra-Brut Rosé 2012` |
| 🔴 **対照実験（Blanc 側）** | ✅ 🔴 **1522 **Blanc** 2018 のボトル画像を 600 dpi で実読 —— 左下 `Grand Cru`、右下 `Extra-Brut 2018`。**🔴 **同じ `1522` で刷り分けられている** |
| 🔴 **蔵の説明** | ✅ **`/gamme/1522/`：「**1522 Rosé est un Premier Cru. En effet sa couleur est due à l'inclusion dans l'assemblage de vin de Mareuil rouge ou rosé de saignée issu de vignes du Clos des Goisses.**」**（Blanc 側は「**L'assemblage de Grands Crus qui les compose…**」） |
| 🏛 🔴 **条文の裏づけ** | 🏛 **INAO 公示 AOC « Champagne » 明細書：`grand cru`／`premier cru` は「**récoltés sur le territoire des communes suivantes**」で決まる。**Ay / Mailly-Champagne / Verzy / Le Mesnil-sur-Oger / Oger は b) 項（両方可）、**Mareuil-sur-Ay は c) 項（`premier cru` のみ）**<br>📄 **2012 年の組成には Mareuil-sur-Ay 産が **11%** 含まれる。→ **`Grand Cru` を名乗れない**** |
| ⚠️ **代替仮説の検討** | ⚠️ 🔴 **「実は 1522 **Blanc** 2012（`Grand Cru` は正しい）が `ROSÉ` 節に誤配置された」という読み方も論理的には成立する。**<br>🔴 **しかし ①OBP は節を `ROSÉ` としており ②canonical も Rosé を提案し ③`vintage_state: exact` で 2012 が canonical に実在する。**<br>🔴 **さらに 📄 1522 Blanc 2012 の fiche（`07_CUVEE_1522_2012_FR.pdf`）も Archive 上に実在するため、**存在では両者を分離できない**。**<br>→ ⚠️ 🔴 **本書は「`Grand Cru` の誤り」を第 1 の読みとするが、「Blanc の節誤り」の可能性を**消してはいない**。卓上では現物のラベルを見て確認すること。** → Open Questions 2 |

🔴 **綴りについて：`Philipponat`（`n` 1 つ）は誤り。正しくは `Philipponnat`（`n` 2 つ）。**
✅ **蔵の `<title>`・`/mentions-legales/` の法人名・fiche のレターヘッド・ボトルラベル（600 dpi 実読）のすべてが `PHILIPPONNAT`。**
🔍 **intake の `source_quality_flags: ["producer_spelling"]` と evidence（「同一メニュー内に正綴り『Philipponnat』が存在。n 一文字の脱字」）は
**正確**である。matcher の挙動に問題はない。**

### 🔴 canonical が持つ他の 10 件（OBP 外・参考）

🔍 **`clos-des-goisses-2015` / `clos-des-goisses-juste-rose-2014` / `clos-des-goisses-lv-1999` / `blanc-de-blancs-2018` /
`blanc-de-noirs-2019` / `la-remissonne-2015` / `le-leon-2015` / `reserve-perpetuelle-brut` / `reserve-perpetuelle-non-dose` / `rose-brut`。**
🔴 **これらは OBP に無い。すなわち canonical はこの生産者について**メニューより広い**。**
⚠️ 🔴 **抽出して確認できた範囲でも `clos-des-goisses-2015` の `dosage: 4.5 g/L` は fiche の `4,25 g/l` と食い違う。
`grapes: Pinot Noir 78% / Chardonnay 22%` は fiche の `78% / 22%` と**一致する**。**
🔒 **OBP 外のレコードの全面検証は本書の範囲外とし、着手していない（ブリーフ規則 14）。**

---

## Staff Notes

### ✅ 言ってよいこと

1. ✅ **「マルイユ＝シュル＝アイの蔵で、フィリポナ家は 16 世紀初めからシャンパーニュにいます。ラベルの `1522` はその年号です。」**
2. ✅ 🔴 **「クロ・デ・ゴワスは 1935 年にピエール・フィリポナが買った、壁で囲まれた畑です。当時は放棄されかけていました。
   蔵はこれを『シャンパーニュ最初のモノクリュ』と呼んでいます。」**
3. ✅ 🔴 **「傾斜は 35 度から 45 度、真南向き。蔵の言い方では『同じ広さの区画としてはシャンパーニュで最も急』。
   トラクターが入らないので、馬とウインチと手作業で耕しています。」**
4. ✅ 🔴 **「2014 年のクロ・デ・ゴワスは、ピノ・ノワール 71%、シャルドネ 29%。64% を木樽で仕込み、マロラクティックはゼロ。
   ドサージュは 4.25 グラム。澱の上で **9 年**寝かせています。19,984 本しか造られていません。」**
5. ✅ 🔴 **「収穫は 9 月 13 日から 25 日。2014 年は夏が非常に雨がちでしたが、房の衛生状態は良く、選果を速く厳しくやったと蔵は書いています。」**
6. ✅ 🔴 **「蔵自身がデカンタージュを勧めています —— 『空気に触れさせるためにカラフに移す価値がある』と。」**
7. ✅ 🔴 **「1522 ロゼは **プルミエ・クリュ**です。色を出すために、クロ・デ・ゴワスのマルイユの赤を混ぜているからです。
   マルイユはプルミエ・クリュ村なので、混ぜた瞬間にグラン・クリュを名乗れなくなる。ラベルにもそう刷ってあります。」**
8. ✅ 🔴 **「同じ 1522 でも、白の方は **グラン・クリュ** です。アイ、マイィ、ヴェルジー、ル・メニル＝シュル＝オジェのようなグラン・クリュ村だけで造るからです。
   白とロゼで階級が違う、珍しいペアです。」**
9. ✅ 🔴 **「2012 年の 1522 ロゼは、アイの『ル・レオン』とマイィのピノ 62%、ヴェルジーのシャルドネ 27%、
   マルイユの赤 11%。ドサージュ 4.25 グラム、8 年熟成です。」**
10. ✅ **「醸造長のティエリ・ガルニエは 1993 年 8 月から。この 2 本はどちらも彼が造っています。」**
11. ✅ 🔴 **「ドサージュはどのキュヴェも 4.25 グラムで揃えています。蔵は『シャンパーニュの慣習的なブリュットの 3 分の 1』と言います。」**
12. ✅ **「30 年以上前から有機質肥料だけ、殺虫剤なし、除草剤なし。防除は 100% バイオコントロール。
    カーヴでは清澄剤を使わず、補酸も除酸もしません。」**
13. ✅ **「L.V.（ロング・ヴィエイスマン）という遅れて出るシリーズがあります。クロ・デ・ゴワスなら収穫の 25 年後。数百本だけです。」**

### ⚠️ Must-Not-Say（言ってはならないこと）

1. 🔴🔴 **「1522 のグラン・クリュです」——** ロゼは **プルミエ・クリュ**である。ラベルにそう刷ってある（実読済）。
   メニューの `Grand Cru` は誤り。**訂正して出すこと。**
2. 🔴 **「オーガニックのシャンパーニュです」／「ビオです」——** 認証は **2023 年 7 月から**、しかも **醸造工程（Préparation）だけ**である。
   畑は蔵自身が「**公式転換には入っていない**」と書いている。2012 年産にも 2014 年産にも及ばない。
3. 🔴 **「ビオディナミです」——** 蔵の記述は「ビオディナミに**着想を得た**浸剤」1 件のみ。認証も主張もない。
4. 🔴 **「HVE のシャンパーニュです」——** 公的名簿の認証日は **2024 年 2 月 29 日**。この 2 本には当てはまらない。
   （蔵は「10 年ほど前に取得」と書くが、年を公表していないので確定できない。）
5. 🔴 **「モノポール（単独所有畑）です」——** 蔵は `monopole` という語を **1 度も使っていない**（実測 0 件）。
   言うなら蔵の言い方に合わせて「1935 年に取得し、以来 100 年近く蔵が所有している畑」と言う。
6. 🔴 **「ランソン＝BCC グループのシャンパーニュです」——** 事実ではあるが、**蔵は自分では一言も言っていない**（実測 0 件）。
   卓上で持ち出す必要はないし、蔵の物語としては語られていない。聞かれたら「グループに属していますが、
   蔵は自分の資料でそれを説明していません」と正確に答える。
7. 🔴 **「クロ・デ・ゴワスのロゼです」（行 1 について）——** 行 1 は **白**（blanc）である。
   ロゼ版は `Clos des Goisses **Juste Rosé**` という別キュヴェで、組成も saignée の有無も生産量も違う。
8. 🔴 **「サニェ（血抜き）で造ったロゼです」（行 2 について）——** 1522 ロゼは**赤ワインの添加**（assemblage）である。
   saignée なのは `Clos des Goisses Juste Rosé` の方（2014 年は 30%）。**2 本を取り違えない。**
9. 🔴 **「ドサージュ 3 グラムです」／「5 グラムです」——** canonical の値であって蔵の値ではない。**両方とも 4.25 グラム**である。
10. 🔴 **「ピノ 65%／シャルドネ 35% です」（2014 クロ・デ・ゴワス）——** canonical の値。蔵の fiche は **71% / 29%**。
11. 🔴 **「ピノ 80%／シャルドネ 20% です」（2012 の 1522 ロゼ）——** canonical の値。蔵の fiche は **ピノ計 73% / シャルドネ 27%**。
12. 🔴 **「7 年熟成です」（2014 クロ・デ・ゴワス）——** canonical の値。蔵は「**neuf ans**（9 年）」と書く。
13. ⚠️ **「アルコール度数は○%です」／「pH は」——** 蔵は 2 本とも一切公表していない（機械検索で 0 件を確認済）。
14. ⚠️ **「97 点です」「95 点です」——** canonical の `points` は第三者評価であり、蔵の資料には評点が 1 件も無い。
    本書は評点を検証していない。
15. ⚠️ **「1522 年創業です」——** 蔵の会社設立は **1910 年**（親会社もそう書く）。1522 は**家系がシャンパーニュにいた記録の年**であって創業年ではない。

---

## Akio's Insight

🖋 **Akio 専用。他者は書かない・書き換えない。**

---

## Canonical Conflict

### 🔴 ① matcher が vintage 階層を評価しないため、排除できたはずの候補が残った

🔍 **行 1 の evidence 逐語：`キュヴェが candidate のため vintage 階層は評価しない`。**
🔍 🔴 **canonical 側の 3 候補のヴィンテージ保有：`Clos des Goisses Extra Brut` = 2014・2015 ／
`Clos des Goisses Juste Rosé Extra Brut` = 2014 ／ `Clos des Goisses Long Vieillissement` = **1999**。**
🔴 **メニューの印字は `2014` である。ヴィンテージを先に見れば `L.V.` はその場で落ち、3 方向は 2 方向になった。**
🔴 **`confidence 0.0` は「決められなかった」ではなく「**決めようとしなかった**」に近い。**
→ 🔴 **`CDX-新規`（提案）：`cuvee_state = candidate` のとき vintage 階層の評価を停止する現行の順序は、
候補の絞り込みに使える情報を捨てている。ヴィンテージによる候補フィルタは cuvée 確定の前に走らせられる。**
🔒 **matcher は開いていない。挙動の記述にとどめる（ブリーフ規則 14）。**

### 🔴 ② canonical の格納値を生産者資料と突き合わせた —— OBP 2 行とも dosage と品種比率が誤り

🔍 🔴 **`confidence 0.9`（行 2）は「canonical が一致した」であって「canonical が正しい」ではない（Batch 15 の教訓）。**

| レコード | 欄 | canonical | ✅/📄 生産者資料 | 判定 |
|---|---|---|---|---|
| **`philipponnat-clos-des-goisses-2014`** | **`producer`** | `Philipponnat` | ✅ **ラベル・`<title>`・SIRET すべて一致** | ✅ **正しい（`CDX-40` 陰性）** |
| | **`name`** | `Clos des Goisses Extra Brut` | ✅ **ラベル `Clos des Goisses` ＋ `Extra-Brut 2014`** | ✅ **正しい** |
| | 🔴 **`grapes`** | 🔴 **`Pinot Noir 65% / Chardonnay 35%`** | ✅ **`71% de Pinot Noir et 29% de Chardonnay`** | 🔴 **誤り（6 pt）** |
| | 🔴 **`dosage`** | 🔴 **`Extra Brut — 3 g/L`** | ✅ **`4,25 g/l`**（蔵の全ヴィンテージで固定） | 🔴 **誤り** |
| | 🔴 **`aging`** | 🔴 **`7+ years sur lie`** | ✅ **`Vieillissement prolongé de **neuf ans** sur les lies`** | 🔴 **誤り** |
| | ⚠️ **`subregion`** | `Mareuil-sur-Aÿ — Marne Valley` | ✅ **蔵は `Mareuil-sur-Ay` と `Grande Vallée de la Marne` を使う** | ✅ **妥当** |
| | ⚠️ **`classification`** | `Extra Brut Single Vineyard` | ✅ **ラベルは `Extra-Brut` のみ。`Single Vineyard` はラベルに無い（蔵の記述としては正しい）** | ⚠️ **ラベル準拠ではないが記述としては正しい** |
| **`philipponnat-1522-2012`** | 🔴 **`grapes`** | 🔴 **`Pinot Noir 80% / Chardonnay 20%`** | 📄 **PN 62+11=**73%** / Chardonnay **27%**** | 🔴 **誤り（7 pt）** |
| | 🔴 **`dosage`** | 🔴 **`Extra Brut — 5 g/L`** | 📄 **`4,25 g de sucre/litre`** | 🔴 **誤り** |
| | **`aging`** | `8+ years sur lie` | 📄 **`Vieillissement de huit ans`** | ✅ **正しい** |
| | 🔴 **`classification`** | 🔴 **`Premier Cru Extra Brut`** | ✅ 🔴 **ラベル実読 `Premier Cru` / `Extra-Brut Rosé 2012`** | ✅ 🔴 **正しい。**メニューの `Grand Cru` の方が誤り |
| | ⚠️ **`subregion`** | ⚠️ **`Mareuil-sur-Aÿ`** | 📄 🔴 **果実は Ay（Le Léon）＋ Mailly ＋ Verzy が 89%、Mareuil-sur-Ay は 11% にすぎない** | ⚠️ 🔴 **蔵の所在地であって果実の産地ではない。誤解を招く** |
| | ⚠️ **`serving_temp`** | `10–12°C` | 📄 **`8 à 9°C à l'apéritif, et 10 à 12°C au moment du repas`** | ✅ **食中の値と一致** |

→ 🔴 **`CDX-新規`（提案）：シャンパーニュの canonical レコードにおいて **`dosage` は最も汚染された欄**である。
Billecart-Salmon（19 件）・Roederer（偽 `saignée`）・Laurent-Perrier（品種比率）・Krug（`6 g/L`）に続き、
本件でも 2 レコードとも誤っていた。しかも蔵は全ヴィンテージで **4,25 g/l 固定**という単純な事実を公表している。**
🔒 **canonical は読み取りのみ。修正していない。**

### 🔴 ③ `_parts.rank = "Grand Cru"`（行 2）は **誤り**である。ラベルで確定した。

🔍 **行 2 の `_parts`：`{"label": "1522", "rank": "Grand Cru", "style": "extra brut", "appellation_display": "Extra Brut"}`。**

| `_parts` 欄 | 値 | 🔴 物理ラベル上の実際 |
|---|---|---|
| ✅ **`label`** | `1522` | ✅ **ラベル中央に大書。正しい** |
| 🔴 **`rank`** | 🔴 **`Grand Cru`** | 🔴🔴 **誤り。2012 年ロゼの実ラベルは `Premier Cru`（600 dpi 実読）。**🔴 **`Grand Cru` は同じ蔵の 1522 **Blanc** のラベル語である** |
| ✅ **`style`** | `extra brut` | ✅ **ラベルに `Extra-Brut Rosé 2012`。正しい。かつ 🏛 (EU) 2019/33 の 0–6 g/l 帯に適合（実測 4,25 g/l）** |

🔴 **これは `_parts` のパース欠陥ではなく、**メニュー原本の誤植**である。パーサはメニューを正しく読んでいる。**
🔴 **`source_quality_flags` には `producer_spelling` しか立っていない。**階級語の誤りは検出されていない。**
→ 🔴 **`CDX-新規`（提案）：`_parts.rank` が canonical の `classification` と矛盾する行にフラグを立てる検査が無い。
本件は `rank = "Grand Cru"` と canonical `classification = "Premier Cru Extra Brut"` が同一行で真っ向から対立しているのに
`confidence 0.9` が付いた。**

### 🔴 ④ `tags` の `Monopole` は生産者資料に語として存在しない

🔍 **canonical は `clos-des-goisses-2014` / `-2015` / `-juste-rose-2014` / `-lv-1999` の 4 件に `Monopole` タグを付ける。**
✅ 🔴 **蔵の FR 85 頁 380,485 字に `monopole` は **0 件**である。**
🔴 **蔵の言い方は「**Propriété de la Maison depuis bientôt un siècle**」「**il en fit l'acquisition en 1935**」。**
🏢 **親会社は `owner of Clos des Goisses`。**
→ ⚠️ 🔴 **`Monopole` が**事実として誤り**だとは本書は言わない（所有の事実は一致する）。
言うのは「**その語は生産者資料に無い**」という 1 点である。卓上で蔵の言葉として使ってはならない。**

### ⚠️ ⑤ canonical は OBP より広い —— 12 レコード対 2 行

🔍 🔴 **canonical はこの生産者について 12 件を保持し、OBP は 2 行しかない。**
🔴 **Krug / Dom Pérignon で観測された「intake の evidence が canonical の実保有量を**過少**に述べる」型は本件では発生していない ——
行 1 の evidence は「3 キュヴェに同程度に該当」と書き、実際 canonical の `Clos des Goisses` 系は 3 種である（正確）。**
🔴 **むしろ問題は逆方向で、**OBP に無い 10 件が誰にも検証されないまま canonical に残る**ことである。
本書が抽出した範囲でも `clos-des-goisses-2015` の `dosage: 4.5 g/L` は fiche の `4,25 g/l` と食い違う。**
🔒 **OBP 外レコードの全面検証は本書の範囲外（ブリーフ規則 14）。**

### ⚠️ ⑥ 蔵自身のサイトと fiche が食い違う（生産者内部の矛盾）

| 項目 | サイト本文 | fiche technique |
|---|---|---|
| **Clos des Goisses の dosage** | ✅ **`faiblement dosé (4 g/l)`** | ✅ **`4,25 g/l`** |
| **1522 の dosage** | ✅ **`dosée en extra-brut (4g/l)`** | ✅ **`4,25 g/l`** |
| **Clos des Goisses の熟成** | ✅ **`vieilli de neuf à onze ans en cave`** | ✅ **2014 は 9 年、2015・2016・2013・2012 は 8 年** |
| **Clos des Goisses の面積** | ✅ **`5,83 hectares`（`/gamme/`）と `presque six hectares`（`/clos-des-goisses/`）** | ✅ **`5,83 ha`** |
| ⚠️ 🔴 **1522 Rosé 2014 EN の組成** | — | ⚠️ 🔴 **`82% Pinot Noir … and 17% Chardonnay … to which 8% Pinot Noir was added` ＝ **107%**。蔵自身の算術誤り**（FR 版が存在しないため FR で検算できない） |

🔴 **サイトの丸め（4 g/l）は許容範囲だが、**fiche を優先する**（ブリーフ規則 5）。**
⚠️ 🔴 **1522 Rosé 2014 EN の 107% は、蔵の資料にも誤りがありうることの実例である。Batch 16 の「生産者自身の資料が自己矛盾」の再現。**

---

## Sources

### ✅ 生産者著作（本体ドメイン `www.philipponnat.com`）

- ✅ **`/robots.txt`** — `Disallow: /wp-admin/` のみ。`Crawl-delay` 無し。AI エージェント宛の指示文 0 件
- ✅ **`/sitemap_index.xml`** → `post-sitemap.xml`(126) / `page-sitemap.xml`(35) / `gamme-sitemap.xml`(18) / `visite-sitemap.xml`(15)。重複除去後 **193 URL**
- ✅ **フランス語 85 頁を全取得**（本文合計 380,485 字）。主要頁：`/la-vision/` `/la-maison/` `/savoir-faire/` `/nos-engagements/`
  `/pratiques-vertueuses/` `/clos-des-goisses/` `/long-vieillissement/` `/mareuil-sur-ay/` `/parcelle-originelle/`
  `/historiques-parcelles/` `/vendanges-2025/` `/une-cave-vertueuse/`（Thierry Garnier インタビュー）
- ✅ **`/gamme/clos-des-goisses/` `/gamme/1522/` `/gamme/millesimes/` `/gamme/parcellaires/` `/gamme/rose/` `/gamme/reserve-perpetuelle/`**
- ✅ **`/mentions-legales/`（`01 avril 2025` 付）** — 法人名・RCS・SIRET・TVA・代表者
- ✅ 🔴 **fiche technique（FR）29 件を全取得。**うち本書が精読したもの：
  `2024-09-ft-philipponnat-clos-des-goisses-2014-fr.pdf`（**行 1**）／`ft-philipponnat-cdg-juste-rose2014-fr.pdf`／
  `ft-philipponnat-cdg-2015-fr.pdf`／`ft-philipponnat-2025-fr-cdg2016.pdf`／`ft-philipponnat-cdg-2012-fr.pdf`／
  `09-clos-des-goisses-2013-fr.pdf`／`ft-philipponnat-1522-rose-2015-fr.pdf`／`ft-philipponnat-1522-rose-extra-brut-2018-fr.pdf`／
  `ft-philipponnat-2025-1522-2018-fr.pdf`／`ft-philipponnat-1522-extra-brut-2019-fr.pdf`
- ✅ **fiche technique（EN）2 件** — `09-clos-des-goisses-2014-en.pdf`（FR と完全一致を確認）／`08-cuvee-1522-rose-2014-en.pdf`
- ✅ 🔴 **ボトル画像 4 点**（`cdg-2016.png` `cdg-juste-rose.png` `1522-rose.png` `1522-exta-brut-2018-2.png`）。
  **`1522-rose.png` と `1522-exta-brut-2018-2.png` を 4〜6 倍に拡大して階級語を実読した**

### 📄 生産者著作だが現行サイトから消えている（Internet Archive 経由）

- 📄 🔴 **`CUVEE_1522_ROSE_MILL_2012_FR.pdf`（行 2 の該当ヴィンテージ）** —
  `https://web.archive.org/web/20240630064228if_/https://www.philipponnat.com/documents/CUVEE_1522_ROSE_MILL_2012_FR.pdf`
  🔴 **現行 `/gamme/1522/` は 2018 と 2015 しか載せない。CDX で旧 `/documents/` 配下を全列挙して発見した**
- 📄 **CDX 走査で確認した旧 fiche の一覧**（未取得を含む）：`07_CUVEE_1522_*`（2004–2015）／`08_CUVEE_1522_ROSE_*`（2006–2009）／
  `17_CUVEE_1522_ROSE_2012_*`／`CLOS_DES_GOISSES_JUSTE_ROSE_2012_*`／`09_CLOS_DES_GOISSES_*`。
  🔴 **FR / EN / IT / JP の 4 言語で配信されていた**

### 🏛 公的登録簿・規制一次資料

- 🏛 🔴 **INAO 公示 AOC « Champagne » 明細書** — `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（25 頁・928,728 B）
  ＋ `PNOCDCAOC-Champagne-20190619.pdf`（28 頁）＋ `PNOCDCChampagne.pdf`（28 頁）の 3 版を取得
  🔴 **⚠️ Batch 8/9 の教訓を再現確認した：推測ファイル名（`CDC-Champagne.pdf` 等）は **HTTP 200 で HTML を返す**。
  `file` コマンドで本体が PDF であることを毎回検証した**
  🔴 **`grand cru` / `premier cru` の村リストは 2015 / 2019 / 2022 の 3 版で**同一**であることを確認した**
  ⚠️ 🔴 **取得できた 3 版はいずれも「Procédure nationale d'opposition」（国内異議申立手続）の版である。
  官報公示済の最終在効版そのものは取得できていない。ただし当該条項は 3 版で不変であり、判断は変わらない**
- 🏛 **委任規則 (EU) 2019/33 附属書 III A 部**（`extra brut` = 0–6 g/l） — EUR-Lex `CELEX:32019R0033`
- 🏛 **`recherche-entreprises.api.gouv.fr`** — SIREN `335580874`（正）／`335780441`（閉鎖・同名）／`338777378`（同住所の卸）。
  姓 `Philipponnat` の法人 51 件を列挙
- 🏛 **Agence Bio opendata** — `?siret=33558087400048`。`numeroBio 55444` / `Ecocert France` `FR-BIO-01` / `dateEngagement 2023-07-12` /
  `activites: [Préparation]`。**陽性対照 `?nom=drappier` が 3 件を正しく返す**
- 🏛 **HVE 認証事業者名簿**（`data.gouv.fr` dataset `61a92b5148113b5780a01cfb` / `annuaire-des-exploitations-hve-juin-2025.csv` / 25,330 行）
  — `SAS CHAMPAGNE PHILIPPONNAT (CPSA)` と `SCEA PHILIPPONNAT` の 2 件。**陽性対照：郵便番号 51160 圏で 78 行を返す**
- 🏛 **DGFiP / Etalab 地籍** — `cadastre.data.gouv.fr` コミューヌ `51030` の `lieux_dits`（390 件）と `parcelles`（16,151 件）を全取得。
  `LES GOISSES` を同定し、点内包判定で 5 筆・32,854 m² を算出
- 🏛 **Verisign RDAP** — `PHILIPPONNAT.COM`（登録 `2003-10-06` / 満了 `2026-10-06`）
- 🏛 **Internet Archive CDX API** — `philipponnat.com*` の全履歴から `1522` / `goisses` / `cdg` を含む 125 URL を列挙

### 🏢 親会社の自己公表資料（生産者資料ではない）

- 🏢 **`lanson-bcc.com/en/group/profile`** — 「Champagne Philipponnat, Maison founded 1910 … owner of Clos des Goisses」
- 🏢 **`lanson-bcc.com/en/group/organization`** — 取締役会。`Bruno Paillard`（Director of Champagne Philipponnat）／
  `Evelyne Roques-Boizel`（同）

### ⚠️ 取得できなかったもの / 読めなかったもの —— **到達不能は不在の証拠ではない**

| 対象 | 結果 |
|---|---|
| 🔴🔴 **TTB Public COLA Registry** | ⚠️ 🔴 **取得できなかった。**<br>🔴 **ブリーフの訂正（Batch 18 で CAPTCHA 無しに取得できた）に従って**正しく試行した** —— ①`publicSearchColasBasic.do` を GET してセッション Cookie を取得 ②`Referer` を付け ③`searchCriteria.dateCompletedFrom/To` を **15 年以内**（2012-01-01〜2026-12-31）に収め ④`receivedCodeArray` と `classTypeDesired` を含む完全な form body を `publicSearchColasBasicProcess.do` へ POST した。**<br>🔴 **結果：3 回とも HTTP 200 だが、本体は **Imperva の CAPTCHA チャレンジ**（`Please enable JavaScript to view the page content. Your support ID is: 5964387807088105562.` ＋ base64 の音声 CAPTCHA）である。**<br>🔒 🔴 **回避は一切行っていない（ブリーフ規則 10）。**<br>🔴 **報告：本セッションでは `CDX-46` が**再現した**。ブリーフの訂正と矛盾する。挑戦の出方が IP／セッション依存である可能性が高く、`CDX-46` は「常に CAPTCHA」でも「常に通る」でもない**<br>🔴 **したがって本書は「COLA が無い」とは**一切言わない**。「取得できていない」だけである。**⚠️ **併せて、訂正が警告する `publicViewAttachment.do` の取り違えリスク（同一セッションで直前の COLA の添付が返る）にも**一切曝露していない**（1 件も取得していない）** |
| ⚠️ **Viticulture Durable en Champagne（VDC）** | ⚠️ 🔴 **公開の認証事業者名簿を特定できなかった。**蔵の自己申告のみが情報源である。**「取得していない」とは言わない** |
| ⚠️ **HVE の初回取得年** | ⚠️ 🔴 **名簿は現行認証日（`29/02/2024`）しか持たない。蔵の「il y a une dizaine d'années」を裏づける公的記録は取れていない** |
| ⚠️ 🔴 **`SCEA PHILIPPONNAT` の SIRET** | ⚠️ 🔴 **HVE 名簿に実在するが `recherche-entreprises.api.gouv.fr` の検索に出てこない（`SCEA PHILIPPONNAT` で `total_results: 0`）。**🔴 **`D-2026-08-05-08` の SIRET 粒度分離が**この法人については完了していない**。畑を持つのがどちらの法人かは未確定** |
| ⚠️ **Clos des Goisses の所有区画** | ⚠️ 🔴 **フランスの公開地籍に所有者情報は含まれない。蔵の `5,83 ha / 14 筆` と字 `LES GOISSES` の `3,285 ha / 5 筆` の差を埋められない** |
| ⚠️ **官報公示済の在効 AOC 明細書** | ⚠️ **取得できたのは PNO 版 3 種。ただし当該条項は 3 版で同一** |
| ⚠️ **1522 Blanc 2012 の fiche** | ⚠️ 🔴 **CDX 上に `07_CUVEE_1522_2012_FR.pdf` の存在は確認したが、本書では**取得していない**。行 2 の代替仮説（Blanc の節誤り）を潰すには必要である** → Open Questions 2 |
| ⚠️ **裏ラベル・輸入者表示** | ⚠️ **未確認。蔵のボトル画像はフロントのみ。COLA が塞がっているため米国輸入ラベルも取れていない** |
| ⚠️ **`champagne-philipponnat.com`** | ⚠️ **SSL 証明書のホスト名不一致で到達せず。なりすまし・類似ドメインの判定材料は得ていない（アクセスしていない）** |

⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
⚠️ **intake の `evidence` 文字列にある `canonical 384 生産者` は誤り（実測 383）。本書は 384 を一度も引用していない。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~88%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 🔴 **法人同定が **SIRET 粒度**で完結した（`33558087400048`）。しかも蔵の `/mentions-legales/` の RCS・SIRET・TVA が登録簿と**完全一致**し、サイト真正性も同時に確定した**<br>🔴 **`CDX-43` が 2 度発動 —— ①最も自然な検索語が 1992 年に閉鎖された同名法人を第 1 位で返す ②同住所に 3 法人が同居 ③通り名 `RUE NICOLAS PHILIPPONNAT` という罠。すべて特定して分離した**<br>🔴 **`CDX-40` 陰性：canonical の `Philipponnat` はラベル・`<title>`・登記のすべてに証拠経路を持つ**<br>⚠️ **減点は `SCEA PHILIPPONNAT` の SIRET が取れていない 1 点のみ** |
| 🔴 **Overview** | 🔴 **High** | 🔴 **製品体系を `gamme` サイトマップ 6 頁＋`/long-vieillissement/` の機械列挙から確定。**🔴 **`Clos des Goisses` が「畑名であり、かつ 2 本を抱える小レンジ」という第 3 の型であることを、傘下ワインの実数と `L.V.` の階層外性から決着させた** |
| ⚠️ **History** | ⚠️ **Medium-High** | ✅ 🔴 **1522（文書記載）・1696（紋章登録）・1910（会社設立）・1935（クロ取得）・1946（Réserve Perpétuelle）・1988（クロの毎年生産化）・1993-08（Garnier 就任）・1999（Juste Rosé 初年）が一次資料で確定**<br>🏛 **1955-01-01（法人設立）・2003-10-06（ドメイン）・2023-07-12（bio）・2024-02-29（HVE）が登録簿で確定**<br>⚠️ 🔴 **減点：Lanson-BCC への参加時期が**まったく取れない**（蔵が沈黙し、親会社も時期を書かない）。HVE / VDC の初回取得年も不明。壁の築造年も不明** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **本節の核心は 2 つ。**①**INAO 明細書の村リストを条文から実取得し、`Ay/Mailly/Verzy/Oger/Le Mesnil` が Grand Cru 可、`Mareuil-sur-Ay` が Premier Cru のみであることを 3 版で確認した**（Batch 8/9 の HTTP 200-HTML 罠も再現確認して回避）<br>②**🏛 地籍で `LES GOISSES` 字を同定し、地番と面積まで機械算出した**（Vauzelle Terme と同手順）<br>⚠️ **蔵の `5,83 ha` と地籍字の `3,285 ha` の差は埋まらない。**両方を残し、どちらも主張していない**<br>⚠️ **自社 20 ha の内訳（村別・区画別）を蔵は書いていない** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **蔵の記述が非常に厚い（有機質肥料のみ 30 年超・殺虫剤なし・除草剤なし・biocontrôle 100%・馬とウインチ・無清澄・補酸除酸なし）**<br>🏛 🔴 **そして 2 つの登録簿（Agence Bio・HVE 名簿）が**両方とも陽性対照つきで開通し、両方とも蔵の主張を精密化した** —— bio は「醸造だけ・2023 年から」、HVE は「2 法人・2024 年」<br>🔴 **Batch 10 ルールの発動条件（認証の起点が収穫より後）を**数値で確定**し、2 本について両方向の主張を封じた**<br>⚠️ **VDC の公開名簿だけ特定できず** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴 **本ドシエで最も強い節。**✅ 📄 **OBP 2 行**ちょうど**に per-vintage の fiche technique が存在し（1 件は Archive から回収）、組成・木樽比率・マロラクティック・dosage・熟成年数・収穫日・生産本数を確定した**<br>🔴 **蔵の dosage が 2008–2019 の全 fiche で `4,25 g/l` 固定であることを機械検証し、canonical の 3 g/L・5 g/L・4.5 g/L をすべて否定した**<br>🏛 **`extra brut` = 0–6 g/l を (EU) 2019/33 附属書 III から実取得して当てはめ、Krug と違い 3 段すべてが埋まることを示した**<br>⚠️ **分析値（アルコール・pH・TA）とデゴルジュマン日は 2 本とも 0 件（機械検索で確認）** |
| 🔴 **Style** | 🔴 **High** | 🔴 **2 本とも蔵の公式テイスティングノートを逐語で取得。**🔴 **さらに蔵自身のカラフ推奨（Clos des Goisses）と食前／食中の温度分け（1522 Rosé）という、卓上でそのまま使える指示まで取れた**<br>⚠️ **第三者の評点は著作者を理由に一切使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **本ドシエ最大の成果。**①**3 方向 `candidate` を蔵の**出荷規則**（L.V. は 25 年後）と**正式名称**（`Juste Rosé` の不在）という 2 つの直接証拠で決着させた ——状況証拠に寄りかかっていない**<br>②**行 2 の `Grand Cru` を、**その年のボトルのラベルを 600 dpi で実読**して否定し、対照実験（Blanc = `Grand Cru`）まで取った**<br>③**`V-2`/`V-3` 形状の該当を判定した（`L.V.` により degorgement state が第 4 キーとして必要）**<br>⚠️ **減点：行 2 の代替仮説（1522 Blanc 2012 の節誤り）を潰し切れていない。`07_CUVEE_1522_2012_FR.pdf` 未取得** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **格納値を欄ごとに突き合わせ、2 レコード合計で **5 欄の誤り**（品種比率 2・dosage 2・熟成 1）と **1 欄の正しさ**（`Premier Cru`）を個別に判定した**<br>🔴 **matcher の順序欠陥（vintage を評価しないため候補が絞れない）を evidence の逐語から特定した**<br>🔴 **`_parts.rank` と canonical `classification` の真っ向対立が無検出であることを特定した**<br>🔴 **`Monopole` タグが生産者資料に語として 0 件であることを実測した** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **13 の言ってよいこと、**15 の Must-Not-Say**。🔴「グラン・クリュです」「オーガニックです」「ビオディナミです」「HVE です」「モノポールです」「ランソン=BCC です」「ロゼです（行 1）」「サニェです（行 2）」「ドサージュ 3g/5g」「ピノ 65%/80%」「7 年熟成」「1522 年創業」の 12 の誤りを個別に塞いだ** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（16 世紀からの家系・1910 年の会社設立・1935 年のクロ取得・自社 20 ha・SIRET `33558087400048`・Chef de Caves は 1993 年から Thierry Garnier）、OBP 2 行が**どのワインか**（行 1 = Clos des Goisses blanc 2014・行 2 = 1522 Rosé 2012）、その 2 本の組成・木樽比率・マロラクティック・dosage・熟成・収穫日・生産本数、ラベルに何と印字されているか（600 dpi 実読）、`Extra Brut` が法定帯に適合すること、そして `Grand Cru` が誤りで `Premier Cru` が正しい**法的理由**。**<br>🔴 **言えないこと：米国輸入ラベルの内容（COLA が CAPTCHA で塞がっている）、アルコール度数も pH もデゴルジュマン日も（1 件も公表なし）、Lanson-BCC 参加時期（蔵の完全な沈黙）、HVE / VDC の初回取得年、Clos des Goisses の所有区画（地籍に所有者情報が無い）、`SCEA PHILIPPONNAT` の SIRET。**<br>🔴 **本ドシエの性格：Joseph Phelps が「per-vintage 資料が濃く、法人同定だけ塞がっている」型だったのに対し、本件は「**per-vintage 資料も法人同定も登録簿照合もすべて開通し、塞がっているのは米国側（COLA）だけ**」型である。**<br>🔴 **そして本ドシエ最大の価値は 3 点にある —— ①3 方向 `candidate` を**状況証拠に一切寄りかからずに**決着させたこと（蔵の出荷規則と正式名称という 2 つの直接証拠）②`Grand Cru` vs `Premier Cru` を**その年のボトルのラベル実読**と**条文の村リスト**の両方で二重に確定し、対照実験まで取ったこと ③canonical の dosage が**シャンパーニュで 5 生産者連続して誤っている**ことを、蔵の「全ヴィンテージ 4,25 g/l 固定」という単純な事実で示したこと。** |

---

## Open Questions

1. 🔴 **`SCEA PHILIPPONNAT` の SIRET と、どちらの法人が畑を持つか。**
   🏛 🔴 **HVE 名簿には `SAS CHAMPAGNE PHILIPPONNAT (CPSA)` と `SCEA PHILIPPONNAT` が同住所・同一認証日（`29/02/2024`）で並ぶ。
   ところが `recherche-entreprises.api.gouv.fr` は `SCEA PHILIPPONNAT` を返さない。**
   **確認すべき点：① SCEA の SIREN/SIRET ② Clos des Goisses の 14 筆を保有するのは SAS か SCEA か
   ③ Agence Bio の `Préparation` 認証が SAS 側だけなのは、栽培が SCEA 側にあるからか。**
   🔴 **`D-2026-08-05-08` の SIRET 粒度分離が、この生産者については**未完**である。**

2. 🔴🔴 **行 2 は「1522 Rosé 2012 の階級語誤り」か「1522 Blanc 2012 の節誤り」か。**
   🔍 **OBP は `ROSÉ` 節に置き、canonical も Rosé を提案し、`vintage_state: exact`。**
   ✅ **その 2012 年ロゼの実ラベルは `Premier Cru` であり、メニューの `Grand Cru` と矛盾する。**
   ⚠️ 🔴 **一方、📄 `07_CUVEE_1522_2012_FR.pdf`（Blanc の 2012 年 fiche）も Internet Archive 上に**実在する**。
   すなわち 1522 Blanc 2012 も存在しうる。存在では両者を分離できない。**
   **本書は第 1 の読み（階級語誤り）を採るが、第 2 の読みを消していない。**
   → 🔴 **決着には ① `07_CUVEE_1522_2012_FR.pdf` の取得（Blanc 2012 の実在と組成の確認）
   ② 卓上での現物ラベル確認（`Premier Cru` か `Grand Cru` か、`Rosé` の語があるか）の 2 つ。**
   🔴 **①は本書で未着手。次回の作業対象として明示的に残す。**

3. 🔴 **Clos des Goisses の `5,83 ha / 14 筆` と地籍字 `LES GOISSES` の `3,285 ha / 5 筆` の差。**
   🏛 🔴 **字ポリゴンの北に隣接して `510303470E0160`（18,863 m²）と `E0504`（6,797 m²）という大きな地番があり、
   これらを含めると 5.8 ha 前後になる。**
   ⚠️ 🔴 **ただしフランスの公開地籍に**所有者情報は無い**ため、本書はこの推測を裏づけられない。
   「クロが字境界をまたいでいる」のか「蔵の面積が別の基準で数えられている」のかは確定できない。**
   → **蔵への直接照会案件（14 筆の地番一覧）。第三者資料では埋めない。**

4. 🔴 **Lanson-BCC 参加の時期と、蔵の沈黙の性格。**
   🔴 **蔵の FR 85 頁 380,485 字に `Lanson` `BCC` `Paillard` `actionnaire` `filiale` はいずれも **0 件**。**
   🏢 **親会社は Philipponnat を自社 8 メゾンの 1 つとして掲げ、Bruno Paillard を Director として明記する。**
   🏛 **登録簿も `PAILLARD BRUNO REMI / Administrateur` を持つ。**
   ⚠️ **参加年は 3 経路のどこにも無い。**
   **これは Cheval Blanc 型（蔵が言わない）と Joseph Phelps 型（蔵が自ら告知する）の中間ではなく、
   **完全な Cheval Blanc 型**である。卓上でどう扱うかは §Staff Notes ⚠️6 に書いたとおり。**

5. 🔴 **HVE / VDC の初回取得年。**
   ✅ **蔵は「**il y a une dizaine d'années … une des premières exploitations à se voir certifier Haute Valeur Environnementale
   (niveau 3) avant de recevoir le label Viticulture Durable en Champagne … le Champagne servi au dîner de gala de la COP21**」と書く。**
   🏛 **公的名簿の認証日は `29/02/2024`（現行認証）。初回年は載っていない。**
   🔴 **これが判れば、2014 年産について「当時すでに HVE だった」と言えるかどうかが決まる。
   現状は**言えない**（Batch 10 ルール）。**
   → **蔵への直接照会案件（証書番号と初回取得年）。**

6. 🔴 **`L.V.` と canonical のキー設計（`V-2`/`V-3` 形状）。**
   ✅ **蔵の規則：millésimé は収穫の 20 年後、Clos des Goisses は 25 年後に別途デゴルジュマンして出す。数百本／年。**
   🔴 **したがって `Clos des Goisses 2014` と（2039 年に出る）`Clos des Goisses L.V. 2014` は
   `producer × cuvée × vintage` の 3 キーで衝突する。Laurent-Perrier `Les Réserves` と同型である。**
   🔴 **本書の報告：**degorgement state（または `L.V.` フラグ）を第 4 キーとして持つ必要がある。**
   🔒 **`REGISTER.md` には書いていない。設計判断であり本書では決めない。**

7. ⚠️ 🔴 **TTB COLA の再試行。**
   🔴 **ブリーフの訂正（Batch 18 で CAPTCHA 無しに取得できた）に従って正しい POST 仕様で試行したが、
   本セッションでは 3 回とも Imperva の CAPTCHA が返った（`support ID` つき）。🔒 **回避していない**。**
   🔴 **挑戦の出方が IP／セッション依存である可能性が高い。日を改めた再試行、あるいは別経路からの試行に価値がある。**
   🔴 **取れれば ①米国輸入ラベルの `Premier Cru` 表示 ②輸入者 ③ vintage 表示 が確認でき、行 2 の代替仮説（Open Questions 2）も潰せる。**
   ⚠️ 🔴 **その際は訂正が警告する `publicViewAttachment.do` の取り違え（同一セッションで直前の COLA の添付が返る）に注意すること。
   本書は添付を 1 件も取得していないため、この汚染には**曝露していない**。**

8. ⚠️ **`1522 Rosé 2014 EN` の 107%。**
   ⚠️ 🔴 **`08-cuvee-1522-rose-2014-en.pdf` は `82% Pinot Noir … 17% Chardonnay … to which 8% Pinot Noir was added` と書き、
   合計が 107% になる。FR 版が現行サイトにも Archive にも見当たらないため、FR で検算できない。**
   🔴 **2015 年 FR 版の書式（`83% PN et 17% Ch` ＝ 内訳 `75% + 17% + 8%`）から見て、
   EN の `82%` は「ピノ合計」を「ル・レオン等由来分」の位置に置いた誤りである可能性が高いが、**推測である**。**
   → **蔵への照会案件。canonical に取り込む前に確認が要る。**

9. ⚠️ **canonical の OBP 外 10 レコード。**
   🔍 🔴 **canonical はこの生産者について 12 件を持ち、OBP は 2 行しかない。残り 10 件は誰にも検証されていない。**
   🔴 **本書が偶発的に確認できた範囲でも `clos-des-goisses-2015` の `dosage: 4.5 g/L` は fiche の `4,25 g/l` と食い違う。**
   🔴 **蔵は fiche を 29 件公開しているので、`blanc-de-blancs-2018` `blanc-de-noirs-2019` `la-remissonne-2015` `le-leon-2015`
   `reserve-perpetuelle-*` はすべて検証可能である。**
   🔒 **本書ではブリーフ規則 14 に従い着手していない。次回の作業対象として残す。**
