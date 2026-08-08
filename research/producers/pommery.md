# Pommery

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical に `producer == "Pommery"` のレコードは **0 件**である。928 レコードの export 全体を機械走査し、
> レコード全文への部分一致で文字列 `pommery` を持つのは **1 件**、その 1 件の `producer` 欄は
> **`Y by Yoshiki × Pommery`** であって `Pommery` ではない。したがって
> **「生産者 Pommery」という実体は canonical に存在しない**。OBP は 1 行。**
> 🔍 **canonical の distinct producer 数は実測 **383**（`CDX-69`。intake evidence が刷る 384 は使わない）。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— `www.maisonpommery.com`（グループ本体）／`www.champagnepommery.com`（ブランドサイト）／
>    `shop.maisonpommery.com`（蔵直営 E-shop）／`www.yoshiki-pommery.com`（コラボ公式サイト）／
>    `pommery.jp`・`www.vranken-japan.co.jp`（**ヴランケン ポメリー ジャパン株式会社 ＝ グループの日本法人**）
> `📄` **生産者著作だが消えている資料** —— Internet Archive CDX（本書では **到達履歴の計数**にのみ使用）
> `🏛` **公的登録簿／規制一次資料** —— `recherche-entreprises.api.gouv.fr`（INSEE/RNE）／Agence Bio opendata／
>    委任規則 (EU) 2019/33 附属書 III A 部（EUR-Lex `CELEX:32019R0033`・**本セッションで実取得**）／
>    🔒 **TTB COLA は CAPTCHA により到達できていない**（下記）
> `🏢` **親会社／グループの公表資料** —— 🔴 **本件の最大の資産**。**Euronext Paris / Bruxelles 上場**のため
>    **URD（Universal Registration Document）2024 英語版 PDF（18,645,198 B・md5 `be4a351e0c1fe2106d2ec5539e079cd6`）**と
>    **規制情報にあたる財務プレスリリース PDF** を一次資料として直接読んでいる
> `⚠️` 出典間で食い違い／出典が沈黙している／未確認　`🔍` THÉSEUS canonical / OBP intake から機械的に導出
> `❓` 未解決　`🖋` Akio's Insight（**Akio 専用**）
>
> 更新: **2026-08-08**（すべての取得は同日 UTC 14:08〜14:25）
>
> ---
>
> ## 🔴🔴 本ドシエの主要判定（4 つ）
>
> **① canonical の生産者欄 `Y by Yoshiki × Pommery` は、法人でもドメーヌでもない。「商品名が生産者欄を占拠している」。**
> 🏛 **フランス商業登記簿を `q=yoshiki` で全件照会した。12 件が返るが、**ワイン関連の NAF を持つ法人は 0 件**である
> （最上位の `MAISON YOSHIKI` SIREN `978537173` は NAF `46.42Z`＝衣料卸・Paris。無関係）。
> **`Y by Yoshiki` という名の法人はフランスに存在しない。**」
> ✅ 🏢 **一方、この 1 本を実際に造り・詰め・法的に責任を負う側は 3 経路で一意に確定する（§Identity・§Important Cuvées）。**
> → 🔴 **したがって canonical のこのレコードは、**生産者フィールドにブランド名（商品名）を入れている**。
> これは値の誤りではなく **モデルの欠陥**である。`_collision_risk: HIGH` が指摘するとおり、
> Pommery の他キュヴェ（Brut Royal / Cuvée Louise / Apanage / POP …）を今後 canonical に入れると、
> **すべてがコラボ実体の下にぶら下がる**ことになる（→ §Canonical Conflict ①）。
> 🔒 **本書はスキーマを提案しない。欠陥を記述するにとどめる。**
>
> **② 🏢 親会社は 2026 年に社名を変えた。所有者は変わっていない。ただし「変わりかけた」。**
> 🏢 ✅ **グループ IR 頁の逐語：「**Les actions de **VRANKEN MONOPOLE, devenue Maison Pommery & Associés en 2026**, ont été
> introduites le 3 Avril 1998 au Second Marché de la Bourse de Paris.**」→ **`Vranken-Pommery Monopole` → `Maison Pommery & Associés`
> への**改称**であって、法人の交代ではない（RCS Reims **348 494 915** が改称前後で同一。§Identity）。**
> 🏢 🏛 **支配は動いていない —— URD 2024 の資本構成表：**`Compagnie Vranken` が 6,339,306 株 ＝ 資本の **70.933%**、
> 議決権の **82.427%**（2024-12-31 現在）。同 URD 脚注の逐語：「**As of 31 December 2024, Paul-François Vranken and his family
> directly owned 99.99% of the Compagnie Vranken holding company.**」**
> 🔴🔴 **ただし 2026 年に**支配権移転の交渉が実際にあり、成立しなかった**。グループ自身の 2 本のプレスリリース（実取得・PDF）：**
> - 🏢 **2026-06-02：「**Maison Pommery & Associés … announces that it is entering into **exclusive negotiations with Henkell
>   International** for a two-month period regarding a proposed strategic combination that would include **Henkell International
>   becoming a majority shareholder in Maison Pommery & Associés**.**」**
> - 🏢 🔴 **2026-08-05（**3 日前**）：「**As of July 31, 2026 … the exclusive discussions have now come to a preliminary end and
>   **have not resulted in an agreement at this stage**.**」同じ文書が、**Reims 商事裁判所が同日承認した conciliation 合意**
>   （2026-07-29 開始）と、**`SAS Pommery` の株式に対する質権設定**（「**pledges over the shares of SAS Pommery**」）を公表している。**
> → 🔴 **「現在の所有者」として言えるのは **Compagnie Vranken（Paul-François Vranken と家族が 99.99%）** までである。
> **Henkell International を現オーナーとして言ってはならない**（交渉は不成立）。（→ §Staff Notes Must-Not-Say）
>
> **③ 🔴 ドザージュ —— シャンパーニュ生産者 **6 軒連続**で canonical が誤っている。しかも Batch 19 仮説では説明できない。**
> ✅ 🏢 **生産者側の実数値：**`ドサージュ：10g /L`**（ヴランケン ポメリー ジャパン ＝ グループ日本法人が公表）。
> 🔍 **canonical は `dosage: "Brut — 8 g/L"`。→ **誤り**（→ §Canonical Conflict ②）。**
> 🔴 **Batch 19 の仮説（「EN 頁から作られ、FR 頁は別の数字を出す」）は、**本件では成立しない**。
> 実測：**Pommery のブランドサイトは FR 版でも EN 版でもドザージュ数値を 1 件も公表していない**
> （到達できた 2 キュヴェ × 2 言語 = 4 頁。数値は `40 villages / 40 selected villages` と `6 mois / six months` のみで、
> **両言語は数値上完全に一致する**）。**きれいな陰性である。**
> 🔴 **代わりに本件が示すのは第 3 の型 ——「**数値は生産者の**日本法人**だけが公表しており、FR/EN 本体は沈黙している**」。
> そして canonical の `8 g/L` は **FR にも EN にも JA にも一致しない**。Leclerc Briant の `6 g/L` と同型（既定値の疑い）。**
>
> **④ 🔴 メニューの `Brut` は瑕疵ではない。**ラベルにそう刷ってある**。Krug 先例の正しい適用。**
> ✅ 🔴 **蔵公表のボトル画像を実読（5〜9 倍拡大）。ボトル本体に直接印刷されたフロント表示は逐語で ——
> `Y`（モノグラム）／`by YOSHIKI` ／ `×` ／ `CHAMPAGNE` ／ `POMMERY` ／ 罫線 ／ **`BRUT`** ／ **`A Reims France`**。**
> 🏛 **委任規則 (EU) 2019/33 附属書 III A 部（EUR-Lex 実取得・逐語）：`brut` = 「**If its sugar content is less than 12 grams
> per litre.**」／`extra brut` = 「**If its sugar content is between 0 and 6 grams per litre.**」。
> 実測 **10 g/L** は `brut` の帯に入り、`extra brut` の帯には**入らない**。→ **`Brut` は法的に正しく、かつ唯一正しい表示である。****
>
> ---
>
> ## ⚠️ 到達できなかった経路（先に明記する）
>
> 🔒 🔴 **TTB COLA —— 2 アクションとも CAPTCHA。**本ランで新規にプローブし、何も継承していない**。**
> - `publicSearchColasBasic.do?action=search` → **HTTP 200 / 44,794 B**、本文は Incapsula 型のボット検査ページ。
>   逐語で **`support ID is: 5964387807086419675`**。
> - `viewColaDetails.do?action=publicFormDisplay&ttbid=…` → **HTTP 200 / 49,070 B**、同型。
>   逐語で **`support ID is: 5964387807084870041`**。
> 🔴 **すなわち Batch 21 で報告された 3 番目のシグネチャ（**HTTP 200 + CAPTCHA 本文 + support ID、両アクション**）と一致する。
> 「HTTP 000 / connection reset」型では**なかった**。**
> 🔒 **CAPTCHA の解決・回避は一切試みていない。この経路は**その場で放棄**した。
> **本書は COLA について「登録が無い」とは一言も述べない。「取得できていない」だけである。**
>
> 🔴 **その結果、**ラベル上の CIVC 職業番号（`NM` / `RM` / `CM` …）は取得できていない**。試した経路と結果：**
> ① 🔒 TTB COLA（ラベル画像経路）→ CAPTCHA。
> ② ✅ 蔵公表のボトル画像 2 枚（Brut / Rosé）を実読 → **フロント面と首カセに職業番号は刷られていない**（拡大実読済み）。
> ③ ✅ 蔵の 4 サイト（`maisonpommery.com` / `champagnepommery.com` / `shop.maisonpommery.com` / `yoshiki-pommery.com`）に
>    **バックラベル画像は 1 枚も存在しない**（sitemap 全件列挙の範囲）。
> ④ 🏢 URD 2024（全文 1,710,519 字）に `NM`・`CIVC 番号`の記載 **0 件**。
> ⑤ ⚠️ **小売／輸入業者の商品頁が最も高い確率でバックラベル写真を持つが、ブリーフの規則に従い **1 件も fetch していない**。
>    URL は `_sources/pommery/IMPORTER_urls_not_ingested.txt` に隔離した。**
> → 🔴 **職業番号は **not retrieved**。ただし §Important Cuvées のとおり、**職業番号が無くても生産者の同定は 3 経路で成立する**。**

---

## Identity

| | |
|---|---|
| 🔍 **OBP 印字** | 🔍 **producer heading `Pommery`／wine `'Y by Yoshiki,' Brut`／vintage `null` → 正規化 `NV`／price `675`**<br>🔍 **intake の生ログ（`research/out/t-01/inventory.json` 行 227）逐語：`original_raw_line: "\t\t'Y by Yoshiki,' Brut\t\t\t\t\t\t\t675"` ／ `producer_heading: "Pommery"` ／ `product_name: "Y by Yoshiki"` ／ `classification_text: "Brut"` ／ `section_path: ["CHAMPAGNE \| BLENDS"]` ／ `layout: "producer_heading"` ／ `flags: []`**<br>🔴 **重要：**メニューは生産者を `Pommery` と印字している**。`Y by Yoshiki × Pommery` と印字してはいない** |
| 🔍 **Canonical Name** | 🔍 🔴 **`producer: "Y by Yoshiki × Pommery"` ／ `name: "Y by Yoshiki Brut"` ／ `id: y-by-yoshiki-pommery` ／ `vintage: "NV"` ／ `subregion: "Reims"`**<br>🔍 🔴 **canonical 383 生産者のうち、`×` を名前に含むのは**この 1 件だけ**である（実測）。すなわちこの表記はモデル内で**孤立した例外**であって、確立された規約ではない** |
| 🔴 **ラベル上のブランド表記（実読）** | ✅ 🔴 **蔵公表画像（`pommery.jp/uploads/YoshikibottleforHP.jpg` 1678×1030、5 倍拡大実読）。**紙ラベルではなく瓶体への直接印刷**。上から：<br>**`Y`（ゴシック体モノグラム・大）／`by YOSHIKI`／`×`／`CHAMPAGNE`／`POMMERY`／罫線／`BRUT`／`A Reims France`**<br>✅ **首カセ（9 倍拡大実読）：`by YOSHIKI` ／ `×` ／ `CHAMPAGNE` ／ `POMMERY`**<br>✅ **ロゼ（`yoshikirose.jpg` 2456×1442・6 倍拡大実読）：同一版面で `BRUT ROSE` ／ `A Reims France`**<br>🔴 **→ ラベルが名指しするシャンパーニュ・ハウスは **`CHAMPAGNE POMMERY` 一者のみ**である。`Y by YOSHIKI` は `by`（〜による）で前置される**冠名**であり、`CHAMPAGNE` の語を持たない**<br>🔴 **`A Reims France` ＝ 瓶詰業者所在地の法定表示。**Reims** である（YOSHIKI 側の所在地ではない）** |
| 🔴🔴 **実際に造り・詰めている法人** | 🏢 🔴 **URD 2024 §1.3 逐語：「**THE TOURS-SUR-MARNE WINERY IN CHAMPAGNE … **This is where the Pommery, Vranken, Demoiselle, Diamant, Charles Lafitte and Heidsieck & Co Monopole champagnes are made.**」／同頁「**Capacity: 25,000,000 bottles** / 9 production lines (2 for disgorgement, 1 for tirage and 6 for packaging **all the Group's brands**)**」**<br>🏛 **`VRANKEN-POMMERY PRODUCTION` SIREN **337280911** ／ SIRET siège **33728091100120**（`Villa Demoiselle, 56 Boulevard Henry Vasnier, 51100 REIMS`）／ NAF **`11.02A`（Fabrication de vin de raisin）** ／ SAS ／ `date_creation 1972-01-01` ／ **`etat A`** ／ 事業所 19（稼働 12）／ **2024 CA 275,931,000 € ／ 純利益 59,000 €** ／ `est_patrimoine_vivant: true`**<br>🔴 **→ **醸造・瓶詰の主体は `Vranken-Pommery Production` SAS** である。「Y by Yoshiki × Pommery」ではない** |
| 🔴 **ブランド `Pommery` を担う法人** | 🏛 **`POMMERY` SIREN **441990132** ／ SIRET siège **44199013200025**（`5 Place du Général Gouraud, 51100 REIMS`）／ NAF **`11.02A`** ／ SAS ／ **`date_creation 2002-05-14`** ／ `etat A` ／ 事業所 3（稼働 1）／ **2024 CA 4,870,000 € ／ 純利益 3,348,000 €**<br>🏛 **役員：`VRANKEN, PAUL FRANCOIS`（1947 年生・**Président de SAS**）／`VRANKEN (NOYAL), NATHALIE JEANNE MARIE ODILE`（1964 年生・**Directeur Général**）**<br>🏢 **URD 2024 連結範囲表：**`POMMERY SAS / SIRET No. 441 990 132 00025 / 100.00%`**（％ interest・％ control とも 2023・2024 で 100.00%）**<br>⚠️ 🔴 **CA が 487 万 € しかない。**この法人は 2.76 億 € を売る生産会社ではない**。設立日 2002-05-14 は Vranken による Pommery ブランド取得の年に一致する。**機能は本書からは断定できない**（⚠️ 定款・目的の一次資料は未取得）。URD 連結注記に **「Includes mainly the **Pommery business goodwill of €2,500,000**」**とあることから、**ブランド／営業権の保有体**である可能性が高いが、**本書は断定しない**<br>🔴 **2026-08-05 のグループ公表文は逐語で「**pledges over the shares of **SAS Pommery**」と書く。すなわちこの法人の株式が金融債権者に**質入れされている**（→ §History） |
| 🔴 **上場親会社（🏢 の根拠）** | 🏛 ✅ 🔴 **`MAISON POMMERY & ASSOCIES` SIREN **348494915** ／ SIRET siège **34849491500054** ／ NAF **`46.34Z`**（siège 事業所は `70.10Z`）／ 法形態 **5599（SA à conseil d'administration）** ／ `date_creation 1988-11-01` ／ `etat A` ／ 事業所 10（稼働 4）／ **2024 CA 304,004,000 € ／ 純利益 827,000 €**<br>✅ **蔵の `/mentions-legales/` 逐語：「**La société **MAISON POMMERY & ASSOCIÉS**, Société anonyme au capital de **134 056 275 Euros**, enregistrée au registre du commerce et des sociétés de **REIMS sous le numéro 348.494.915**, donc le siège principal est **5 place Général Gouraud – 51100 REIMS** … Le numéro de TVA de la société est le **FR.363.484.949.15**.**」／`Directeur de la publication : **Nathalie VRANKEN**`**<br>🏢 **URD 2024 表紙逐語：「**French listed company (société anonyme) with share capital of **€134,056,275** / Head office: **5 place Général Gouraud – BP 1049 – 51689 Reims Cedex 2** / **Reims Trade and Companies Register 348 494 915**」／「**filed on 16 April 2025 with the AMF**」／同 URD の連結範囲表では社名がまだ **`SA VRANKEN-POMMERY MONOPOLE`****<br>🔴 **→ **RCS 番号・資本金・住所の 3 つが、蔵の法務頁・🏛 登記・🏢 AMF 提出書類で完全一致**。サイト真正性ゲート通過（`D-2026-08-05-09` 準拠）。同時に **2024 年提出時 `Vranken-Pommery Monopole` → 2026 年 `Maison Pommery & Associés`** の改称が、同一 RCS 番号で追跡できる** |
| 🔴 **所有の連鎖（🏢 上場親会社の自己開示）** | 🏢 **URD 2024 資本構成表：**`Compagnie Vranken` 6,339,306 株 ＝ 資本 **70.933%** / 議決権 **82.427%**（3 期とも同株数）**<br>🏢 **同脚注逐語：「**As of 31 December 2024, **Paul-François Vranken and his family directly owned 99.99% of the Compagnie Vranken** holding company.**」**<br>✅ **IR 頁 `/investisseurs-medias/actionnariat/` 逐語：「**La **COMPAGNIE VRANKEN** est une société holding contrôlée directement ou indirectement par **Monsieur Paul-François VRANKEN et sa famille à hauteur de 99,99%** au 31 décembre 2024**」／「**Au 31 décembre 2024, les actionnaires individuels et investisseurs institutionnels détiennent **28,394%** du capital**」**<br>🏛 **`COMPAGNIE VRANKEN` SIREN **489394601** ／ NAF `64.20Z`（持株会社）／ `MONTMORT-LUCY` ／ 2006-03-17 設立 ／ `etat A`**<br>🔴 **→ **Bollinger 先例の裏返しが成立した**。フランスの公開登記は株主を公開しないが、**上場親会社は公開する**。
本件では**支配株主・持株比率・議決権比率・最終受益者まで一次資料で追える**。THÉSEUS の生産者ドシエで**この深さに到達したのは初めてである** |
| 🔴 **上場の事実** | ✅ 🏢 **Euronext Paris（Second Marché / Eurolist compartiment B）＋ Euronext Bruxelles。ISIN **`FR0000062796`**（Paris）／`NSCBE0002798`（Bruxelles）。ティッカー **`POMRY`**。発行済株式 **8,937,085**、額面 15 €。パリ上場 **1998-04-03**、ブリュッセル上場 **1999-06-09**。株主名簿管理 Uptevia**<br>⚠️ **IR 頁の「Date d'introduction en Bourse」欄は **9 juin 1999** と書くが、同じ頁の本文は Paris を **3 Avril 1998** とする。**同一頁内の不整合**として記録する（判断には影響しない）** |
| 🔴 **同名の別法人（`CDX-43` チェック）** | 🏛 **`q=pommery` は **1,016 件**を返す。NAF で絞ると：**<br>🏛 **NAF `11.02A`（ワイン製造）→ **ちょうど 2 件**。`POMMERY` `441990132` と `VRANKEN-POMMERY PRODUCTION` `337280911`。**どちらもグループ内・Reims**。衝突なし**<br>🏛 **NAF `46.34Z`（飲料卸）→ **2 件**。`MAISON POMMERY & ASSOCIES` `348494915` と `VRANKEN-POMMERY DEUTSCHLAND&OSTERR. GMBH` `817708548`。どちらもグループ内**<br>🏛 **NAF `01.21Z`（ブドウ栽培）→ 19 件返るが、**社名に `Pommery` を含むのは `VRANKEN-POMMERY VIGNOBLES` `314208125` の 1 件のみ**。残り 18 件（`INDIVISION RETTEL` / `HERVE GRUSON` / `CHAMPAGNE EMMANUEL PITHOIS` 等）は **API のあいまい検索が返したノイズ**であって `Pommery` を含まない。**ヒットではなく衝突として別勘定にする****<br>⚠️ 🔴 **姓としての `Pommery`**：`SEVERIN DE POMMERY` `808665509`（68.20A）／`AURELIEN DE POMMERY` `914464508`／`PHILIPPE DE POMMERY` `804566206`／`VINCENT DE POMMERY` `480996032`／`MATHIEU POMMERY` `943659540`／`ROBERT POMMERY` `508984945` ほか多数。**いずれもワイン系 NAF ではない**。衝突として記録**<br>⚠️ 🔴 **マスタードの `Pommery`**：**NAF `10.84Z`（調味料製造）で `q=pommery` は **0 件**である**。すなわち「ポメリー・マスタード」は**ブランド名であって法人名ではない**ため、登記検索には現れない。ブランドを持つ法人は 🏛 **`LES ASSAISONNEMENTS BRIARDS` SIREN `828135939` / NAF `10.84Z` / `NANTEUIL-LES-MEAUX`**（Meaux ＝マスタードの産地）である。**登記層では衝突しないが、Web 検索層では確実に衝突する**<br>🔴 **→ `CDX-43` は**登記層では発動しない**。`Pommery` を NAF `11.02A` に限れば同名法人は 2 件で、いずれも同一グループである** |
| ⚠️ **ドメイン（4 本 ＋ 死んでいる 2 本）** | ✅ **`https://www.maisonpommery.com/` ＝ **グループ本体**（HTTP 200）。`vrankenpommery.com` → `www.vrankenpommery.com` → **`www.maisonpommery.com`** の 301 二段（実測）**<br>✅ **`https://www.champagnepommery.com/` ＝ **ブランドサイト**（HTTP 200）。⚠️ **`sitemap.xml` の `lastmod` は全 URL が `2019-07-04`**。**2022 年の Y by Yoshiki より古い****<br>✅ **`https://shop.maisonpommery.com/` ＝ **蔵直営 E-shop**（`shop.vrankenpommery.com` から 301）**<br>✅ **`https://www.yoshiki-pommery.com/` ＝ **コラボ公式サイト**（HTTP 200・Nuxt SPA・日本語）**<br>⚠️ 🔴 **`pommery.com` / `www.pommery.com` は本セッションから **HTTPS で 2 回とも 20 秒タイムアウト**。HTTP では **301 → `http://www.vrankenpommery.fr/`** に飛び、その先も **25 秒タイムアウト**。**蔵の歴史的ドメインが現在死んでいる**（📄 Internet Archive CDX は `pommery.com` で **4,787 行**、最古 **2000-07-11**、最新 2011 年）** |
| ⚠️ **サイトの技術的性格** | ⚠️ **`maisonpommery.com` は WordPress（Rank Math SEO）。**`robots.txt` は HTTP **404** を返しながら本文は正規のディレクティブを返す**（WordPress の仮想 robots）。内容は `Disallow: /wp/wp-admin/` と `Allow: /wp/wp-admin/admin-ajax.php` のみ。**機械可読の禁止経路は実質 0****<br>⚠️ 🔴 **`champagnepommery.com` は**大半が壊れている** —— sitemap 記載のキュヴェ頁 9 本 × 2 言語 = 18 リクエストのうち **14 が HTTP 500**（874〜878 B のエラー頁）。到達できたのは `cuvee-brut-royal` と `cuvee-brut-apanage` の 2 本のみ。**本書のブランドサイト側の否定的計数はすべて「到達できた 2 キュヴェ × 2 言語の範囲」と読むこと****<br>⚠️ **`yoshiki-pommery.com` は Nuxt 静的 SPA。本文は `/_nuxt/static/1782975029/state.js`（8,047 B）の i18n オブジェクトに全部入っている。`robots.txt` は HTTP **404**（SPA の 404 頁 2,814 B）** |
| 🔴 **`CDX-45`（ToS が robots.txt より厳しい）** | 🔴 **本件で**再発した**。3 バッチ連続・Bollinger / Leclerc Briant と同型。**<br>🔴 **`robots.txt` の `Disallow` は `/wp/wp-admin/` のみ。一方 `/mentions-legales/` は逐語で ——「**Toute représentation, reproduction, retranscription, adaptation, traduction, imitation, diffusion, rediffusion, **partielle ou totale** de ce Site et de son Contenu sur quelque support ou par tout procédé que ce soit est **strictement interdite sans autorisation préalable expresse écrite** de MAISON POMMERY & ASSOCIÉS et constituerait une contrefaçon sanctionnée par les articles **L. 335-2** et suivants du Code de la Propriété Intellectuelle.**」／同頁「**les dénominations, logos, **étiquettes**, habillages, bouteilles ainsi que les slogans sont … protégés par des droits de propriété industrielle et/ou intellectuelle**」**<br>🔒 **本書は法的解釈を一切行わない。条項をデータとして記録し、`CDX-45` は **Akio 未決**であると述べるにとどめる。**<br>🔴 **保守側への運用措置と、その実測コスト：**①長文引用を避け、事実部分のみを短く引く ②本文の一括ダンプを保存せず、必要頁のみ取得（`maisonpommery.com` は **461 件のプレスリリース URL のうち 3 件のみ取得**）③`champagnepommery.com` の DE 版（第 3 言語）を**取得していない** → **コスト：ドザージュの言語間比較が FR/EN の 2 言語に限定され、DE 版での検証ができていない**（→ §Open Questions 3）** |

---

## Overview

✅ 🏢 **フランス、シャンパーニュ。本拠は **Reims の `5 place du Général Gouraud`**（＝ Domaine Pommery）。
ブランド `Pommery` は **1836 年創業**、`Maison Pommery & Associés`（旧 `Vranken-Pommery Monopole`）グループの旗艦ブランドである。**

🏢 **URD 2024 §1.3.6 逐語（Pommery Brut Royal の定義）：「**• Traditional Champagne blend: **Chardonnay, Pinot Noir, Meunier**
• **A selection of 40 crus** • A historic brand founded in **1836** • **Pommery: creator of Brut in 1874**
• The essence of Pommery: **lively, fresh, refined** • Tasting notes: **citrus, white flowers and small red berries**
• Blue Pommery, also called Blue of France or Royal Blue, an emblematic and chic colour**」**

🔴 **この 2 点 ——「40 crus」と「Chardonnay / Pinot Noir / Meunier の伝統的ブレンド」—— が、
そのまま **Y by Yoshiki Brut の生産者側記述**でもある（§Important Cuvées）。**

### 🏢 グループの規模（URD 2024 ＋ IR 頁・すべて連結ベース）

| 指標 | 値 | 出典 |
|---|---|---|
| **連結売上高 2024** | **304,004 千 €**（2023: 338,395 千 €） | 🏢 IR `/chiffres-cles/` ＋ 🏛 INSEE `finances` が一致 |
| **営業利益（ROC）2024** | **35,733 千 €**（売上比 12%） | 🏢 IR |
| **純利益 2024** | **827 千 €**（2023: 6,104 千 €） | 🏢 IR ＋ 🏛 INSEE 一致 |
| **総資産 2024** | **1,340,970 千 €** ／ 自己資本 **406,679 千 €**（30%） | 🏢 IR |
| **在庫 2024** | **658,164 千 €**（総資産の **49%**） | 🏢 IR |
| **純有利子負債 2024** | **654,287 千 €** | 🏢 IR |
| **輸出比率** | **70%**（シャンパーニュ売上に占める） | 🏢 IR |
| 🔴 **Pommery ＋ Vranken の比重** | 🔴 **68%**（シャンパーニュ売上に占める） | 🏢 IR |
| **従業員** | **634 名**・海外子会社 10 社 | 🏢 IR |
| 🔴 **シャンパーニュの自社畑** | 🔴 **288 ha** | 🏢 URD 2024 §ESRS E4-5 の実数表 |
| **買いブドウ** | **40 ha 分の供給**（`40 hectares of grape supplies`） | 🏢 URD 2024 §1.3.1 |
| **他産地** | Camargue **1,502.16 ha** ／ Provence **283.7 ha** ／ Douro **212 ha** ／ Hampshire **40 ha** | 🏢 URD 2024 |
| **醸造拠点** | **Tours-sur-Marne**（55,000 m² 超・**能力 2,500 万本**・9 ライン・80,000 hl 超のタンク室） | 🏢 URD 2024 §1.3 |

⚠️ 🔴 **重要な粒度の注意：**288 ha も 2,500 万本も **グループ全体（Pommery / Vranken / Demoiselle / Diamant / Charles Lafitte 等）の数字**である。
**`Pommery` ブランド単独の作付面積・生産本数を、グループは公表していない**（URD 全文 1,710,519 字の範囲で 0 件）。
→ **「ポメリーは 288 ha を持っています」と言ってはならない**（→ §Staff Notes Must-Not-Say）。**

---

## History

### ✅ ブランドの歴史（蔵／グループの自己申告）

| 年 | 出来事 | 経路 |
|---|---|---|
| **1836** | Reims で Pommery 創業 | 🏢 URD 2024「**A historic brand founded in 1836**」／✅ コラボ公式サイト「**1836年シャンパーニュの中心都市ランスに設立されたポメリー**」 |
| **1874** | 🔴 **Madame Pommery が「史上初の Brut」を造る** | 🏢 URD 2024「**Pommery: creator of Brut in 1874**」／✅ JA 公式「**マダム・ポメリーは1874年にシャンパーニュ史上初のブリュット（辛口）を造り出し**」 |
| ⚠️ **表記の揺れ** | ⚠️ 🔴 **コラボ公式サイト（JA）は「**史上初の**ブリュットナチュール**（辛口）シャンパーニュを誕生させ**」と書き、**`ブリュット` ではなく `ブリュットナチュール`** としている。🏢 URD と 🏢 蔵 JA 頁の別箇所は **`Brut` / `ブリュット`**。**同一グループの資料内で 2 通り**。→ §Staff Notes Must-Not-Say |

### 🏛 🏢 法人としての歴史（本書が確証できる範囲）

| 日付 | 出来事 | 経路 |
|---|---|---|
| **1972-01-01** | 🏛 `VRANKEN-POMMERY PRODUCTION`（`337280911`）設立 | 🏛 INSEE/RNE |
| **1978-01-01** | 🏛 `VRANKEN-POMMERY VIGNOBLES`（`314208125`）設立 | 🏛 INSEE/RNE |
| **1988-11-01** | 🏛 **上場親会社（`348494915`）設立** | 🏛 INSEE/RNE ／ 🏢 URD |
| **1998-04-03** | 🏢 パリ証券取引所 Second Marché に上場 | 🏢 IR `/actionnariat/` |
| **1999-06-09** | 🏢 ブリュッセル Premier Marché に上場 | 🏢 IR |
| 🔴 **2002-05-14** | 🏛 **`POMMERY` SAS（`441990132`）設立** | 🏛 INSEE/RNE。⚠️ **「Vranken が Pommery ブランドを取得した」という記述は、本セッションで取得した一次資料には**無い**。設立日の一致は状況証拠にとどまる** |
| **2006-03-17** | 🏛 `COMPAGNIE VRANKEN`（`489394601`）設立 | 🏛 INSEE/RNE |
| **2019〜** | ✅ YOSHIKI と Pommery が新キュヴェの検討を開始 | ✅ コラボ公式「**2019年からYOSHIKIとPOMMERYはこの新しいシャンパーニュのDNAについて何度も検討を重ね**」 |
| 🔴 **2022-09-01** | ✅ **`Y by YOSHIKI × CHAMPAGNE POMMERY Brut` を**日本で世界先行発売**** | ✅ `pommery.jp/news/yoshikibrut`（2022-09-01）「**9月1日に全世界に先駆け、日本で … ファーストリリース致します**」／📄 CDX：`yoshiki-pommery.com` の初回キャプチャは **2022-08-30**（発売 2 日前） |
| 🔴 **2023-12-06** | ✅ **ロゼを日本先行発売** | ✅ `pommery.jp/news/yoshikirose`（2023-12-11）。⚠️ **同記事は発売日を「2023年12月6日(**水**)」、コラボ公式サイトは「2023年12月6日(**木**)」と書く。曜日が食い違う**（2023-12-06 は水曜） |
| **2025-06-05** | 🏢 総会が 2024 年度配当 0.80 €/株を承認（支払 2025-09-22） | 🏢 IR |
| 🔴 **2026 年（月不明）** | 🔴🔴 **`Vranken-Pommery Monopole` → **`Maison Pommery & Associés`** に改称** | 🏢 IR 逐語「**VRANKEN MONOPOLE, devenue Maison Pommery & Associés en 2026**」。⚠️ **正確な発効日は本書では取れていない**。📄 CDX：`maisonpommery.com` の最古キャプチャは **2026-01-13**（944 行）。**改称は 2026 年前半とみられる** |
| 🔴 **2025-10-01 ころ** | 🏢 **`Heidsieck & Co Monopole` を売却**（2026-08-05 文書が「**the proceeds from the disposal of Heidsieck & Co Monopole**」と過去形で言及。グループは 2025-10-01 付の専用 PDF を公開している） | 🏢 プレスリリース一覧 |
| 🔴 **2026-06-02** | 🔴🔴 **Henkell International と**独占交渉**開始（同社が過半数株主となる案）** | 🏢 `Press-Release-Strategic-partnership-EN.pdf`（実取得・md5 `1412763d316d5f5954399fae7ce59d34`） |
| 🔴 **2026-07-29** | 🔴 **Reims 商事裁判所で **conciliation 手続開始**** | 🏢 `Communique-05082026-EN.pdf` 脚注 2 |
| 🔴 **2026-07-31** | 🔴🔴 **独占期間満了。**合意に至らず**** | 🏢 同上 |
| 🔴 **2026-08-05（3 日前）** | 🔴🔴 **conciliation 合意を裁判所が承認。**2027-06-19 までの流動性を確保**。**`SAS Pommery` 株式への質権設定**を含む** | 🏢 同上 |

### 🔴 2026-08-05 公表文の要点（逐語・グループ自身の言葉）

🏢 **「**Maison Pommery & Associés and **nine of its subsidiaries** have reached an agreement with their main financial partners
to meet their financing requirements through **19 June 2027** … with the possibility of an extension until June 2028**」**
🏢 **脚注 1 に子会社 9 社が列挙される：**Vranken-Pommery Production, Grands Domaines du Littoral, Vranken-Pommery Vignobles,
BMT Vignobles, René Lallement, Domaine du Montchenois, SAS des Vignobles Vranken, VPHV, SC du Péquigny**」**
🏢 🔴 **「**The granting by Maison Pommery & Associés and its subsidiary Vranken-Pommery Production of security interests over
certain Group assets in Champagne, including **pledges over the shares of SAS Pommery**…**」**
🏢 **「**€42.8 million in additional financing**」／「**the €50 million loan granted by Natixis**」／
「**the €45 million bond issued on 14 May 2019 (ISIN: BE0002654359)**」／
在庫削減目標「**an annual reduction of 2.5 million bottles in 2027 and 2028**」／
非戦略資産売却「**approximately €100 million**」**
🏢 **「**Maison Pommery & Associés will publish its **2025 Universal Registration Document on 7 September 2026** … The General
Meeting of Shareholders will be held on **Monday, 19 October 2026** … The dividend amount will be **significantly lower than
the €0.80 per share** announced on 30 March 2026.**」**

🔒 **本書はこの状況について一切の評価・予測を行わない。日付つきの事実として記録するにとどめる。**
🔴 **ただし接客上の含意は 1 つだけある：**「Henkell が買った」と言ってはならない**（→ §Staff Notes Must-Not-Say）。**

---

## Location

| | |
|---|---|
| **Country** | ✅ 🏛 🏢 **France** |
| **Region** | ✅ 🏛 🏢 **Champagne**（✅ ラベル実読 `CHAMPAGNE` ／ ✅ JA 公式 `格付：AOCシャンパーニュ`） |
| **City（本拠）** | ✅ 🏛 🔴 **Reims**。`5 place du Général Gouraud, 51100 REIMS`（＝ Domaine Pommery）。**🔍 canonical の `subregion: "Reims"` は正しい**<br>✅ **ラベル実読 **`A Reims France`** —— 瓶詰業者所在地の法定表示も Reims** |
| 🔴 **醸造の場所** | 🏢 🔴 **`Tours-sur-Marne`（51150）。URD 2024 逐語「**THE TOURS-SUR-MARNE WINERY IN CHAMPAGNE … This is where the **Pommery** … champagnes are made**」**<br>🔴 **→ **ブランドの家は Reims、酒を造る工場は Tours-sur-Marne** である。この 2 つは 25 km 離れている。canonical の `terroir` が「ランスに拠点を置くポメリーの広大なチョーク地下セラー（キャーヴ・ポメリー）で熟成」と書くのは、**熟成については妥当だが醸造については誤導的**（→ §Canonical Conflict ③）** |
| 🔴 **畑（グループ全体）** | 🏢 **Champagne **288 ha**（2024 実数表）。うち有機は **8 ha**（2023 年値・「to be confirmed for 2024」）、転換中 **0 ha**。Natura 2000 区域 20 ha**<br>🏢 **買いブドウ **40 ha 分**（`40 hectares of grape supplies`）**<br>⚠️ 🔴 **Pommery ブランド単独の面積は非公表**（URD 全文で 0 件） |
| 🔴 **ブドウの出所（本行のワインについて）** | ✅ 🔴 **蔵日本法人の公表逐語：「**ブドウはシャルドネ、ピノ・ノワール、ムニエからなる伝統的なシャンパーニュのブレンドであり、**主にコート・デ・ブランとモンターニュ・ド・ランスの40の厳選された村のブドウ**を使用しています**」**<br>✅ **Pommery ブランドサイトの `Brut Royal` も逐語で同じことを言う ——「**From **40 selected villages** in the **Côte des Blancs and Montagne de Reims** and other areas in the Champagne region**」／FR 版「**Il provient de **40 villages sélectionnés** de la **Côte des Blancs**, de la **Montagne de Reims** et d'autres régions champenoises**」**<br>🔴🔴 **→ **Y by Yoshiki Brut の出所記述は、Pommery Brut Royal の出所記述と**語レベルで同一**である。**これは本行の性格を決める最重要事実である（→ §Important Cuvées）**<br>🔴 **→ canonical の `terroir`「**ポメリー所有のグラン・クリュおよびプルミエ・クリュ区画からの果実**」は**生産者資料と矛盾する**。生産者は「所有区画」ではなく「**40 の厳選された村**」と言っている（→ §Canonical Conflict ③）** |

---

## Farming

### 🏢 グループが自分で書いていること（URD 2024・CSRD 対応章）

🏢 **§1.3.1 の CHAMPAGNE 欄 逐語：「**• ISO 9001, 14001 and 22000 and IFS Food certified production site
• ISO 9000-14001 certified vineyard • **HVE (High Environmental Value) certified**
• **Sustainable viticulture-certified in Champagne** • Very high quality sourcing**」**
🏢 **§4 逐語：「**In line with its commitment to **organic viticulture in Provence, Camargue and Portugal**, and to
**sustainable viticulture in Champagne**…**」／「**Developing organic viticulture or **Sustainable Viticulture in Champagne (VDC)**
on all our estates.**」**

🔴 **→ グループの設計は明示的に地域で分かれている：**Camargue / Provence / Portugal ＝ 有機、Champagne ＝ HVE ＋ VDC**。**

### 🏛 公的登録簿による照合（**陽性対照つき**）

| SIRET | 法人 | Agence Bio の結果 | 判定 |
|---|---|---|---|
| **44199013200025** | 🔴 **`POMMERY` SAS** | 🔴 **`nbTotal: 0`。登録なし** | 🔴 **ブランド法人は有機登録されていない** |
| **33728091100120** | `VRANKEN-POMMERY PRODUCTION` | 🏛 **`numeroBio 15904` ／ 認証機関 **Ocacia** ／ `datePremierEngagement` **2020-08-17** ／ 生産物 `Raisin de cuve` `Vins de raisin` ／ ⚠️ **`mixite: "Oui"**** | ⚠️ **有機と非有機が**混在**する事業者である** |
| **31420812500067** | `VRANKEN-POMMERY VIGNOBLES` | 🏛 **`numeroBio 15891` ／ Ocacia ／ **2020-08-17** ／ `Raisin de cuve` ／ `mixite: "Non"`** | ✅ |
| **34849491500054** | `MAISON POMMERY & ASSOCIES` | 🏛 **`numeroBio 163439` ／ **Bureau Veritas Certification France** ／ **2011-11-09** ／ 生産物は `Commerce de gros non spécialisé de denrées alimentaires, boissons et tabac` のみ** | ⚠️ **卸売の有機認証であって、ワインの生産認証ではない** |

🏛 **陽性対照：同一 API・同一パラメータで 4 SIRET を投げ、**3 件が `nbTotal 1` を SIRET つきで正しく返した**。
到達失敗ではない。`POMMERY` SAS の `nbTotal 0` は**真の不在**である。**

### 🔴🔴 したがって本書の立場（OBP 1 行への当てはめ）—— `CDX-76` の発動

🔴 **① **有機は本件のボトルに届かない**。理由は 4 経路が一致する：
 ①🏢 URD が「Champagne は HVE / VDC、有機は Provence・Camargue・Portugal」と**明示的に地域で切り分けている**
 ②🏢 URD の実数表で **Champagne 288 ha 中、有機はわずか 8 ha**（転換中 0 ha）
 ③🏛 Agence Bio で生産法人は `mixite: Oui`（＝混在。**全量ではない**）
 ④✅ 生産者側の Y by Yoshiki の商品概要（JA 公式・pommery.jp・2 経路）に **`有機` `bio` `organic` の語は 1 件も無い**。
🔴 **→ **「このシャンパーニュは有機です」とは言ってはならない**（→ §Staff Notes Must-Not-Say）。**
🔴 **② **HVE / VDC も、この 1 本については言えない**。理由：HVE と VDC は🏢 URD が**グループの Champagne 事業について**述べる語であり、
**特定キュヴェへの帰属を示す資料を本書は 1 件も取得していない**。しかもこの 1 本は **40 の村からの買いブドウを含む**（下記③）。
`CDX-76`（認証はキュヴェ単位で与えられ、生産者単位で保存される）の典型例である。
🔴 **③ **買いブドウを含む**。🏢 URD が `40 hectares of grape supplies` を明記し、生産者側は「**40 の厳選された村**」と書く。
**288 ha の自社畑だけで 2,500 万本の能力は説明できない。**「自社畑のブドウです」は言えない。**
⚠️ **④ ビオディナミ：🏢 URD 全文にも生産者頁にも `biodynam` 系の語は **0 件**（取得範囲）。**主張されていないので否定も肯定もしない**。**

---

## Winemaking

### ✅ 🏢 生産者側が公表している数値（本行のワインについて）

| 項目 | 値 | 出典 |
|---|---|---|
| **格付** | **AOC Champagne** | ✅ JA 公式 `格付：AOCシャンパーニュ` |
| **タイプ** | **白（辛口 Brut）** | ✅ JA 公式 |
| **ヴィンテージ** | **NV** | ✅ JA 公式 |
| **品種** | 🔴 **シャルドネ、ピノ・ノワール、ムニエ（**比率の公表なし**）** | ✅ JA 公式 ＋ ✅ `pommery.jp` 記事、**2 経路とも比率を書かない** |
| 🔴 **ドザージュ** | 🔴🔴 **`10 g /L`** | ✅ 🏢 **`pommery.jp/news/yoshikibrut` 逐語「**ドサージュ：10g /L**」** |
| 🔴 **製造方法／熟成** | 🔴 **`瓶内二次発酵　最低瓶内熟成42ヶ月`** | ✅ JA 公式サイト ＋ ✅ `pommery.jp` 記事、**2 経路一致** |
| **容量** | **750 ml** | ✅ JA 公式 |
| **醸造責任者** | 🔴 **Clément PIERLOT（クレマン・ピエルロー）「ポメリー最高醸造責任者」** | ✅ `pommery.jp/news/yoshikirose` に本人談話。🏛 **登記で裏取り済（下記）** |

🔴🔴 **`Clément PIERLOT` は、🏛 登記上 **Pommery グループの役員**である ——
`MAISON POMMERY & ASSOCIES`（`348494915`）の **`Directeur général délégué`**、
`VRANKEN-POMMERY VIGNOBLES`（`314208125`）の **`Directeur Général`**、
`VRANKEN-POMMERY PRODUCTION`（`337280911`）の **`Administrateur`**（いずれも 1980-07 生・同一人物）。
→ **このワインをブレンドした人物は、Pommery グループの登記役員である。YOSHIKI 側の人間ではない。****

✅ **同氏の逐語（JA 訳・蔵日本法人公表）：「**このキュヴェは**ポメリーメゾンの歴史的なスタイルを守りながら**、
YOSHIKI の感性と感情にインスパイアされ、YOSHIKI の音楽作品に合うように考案されました**」**
🔴 **→ 生産者側の自己記述からして、これは **Pommery のスタイルの内側にある製品**である。別ブランドの別ワインではない。**

### ⚠️ 生産者が公表していないもの（取得範囲を明示）

⚠️ **セパージュ比率 **0 件**（JA 公式サイト ＋ `pommery.jp` 記事 2 本の範囲）／MLF の有無 **0 件**／
リザーヴワイン比率 **0 件**／樽の使用 **0 件**／デゴルジュマン時期 **0 件**／ロット番号の刷り込み **0 件**／
アルコール度数 **0 件**／生産本数 **0 件**（⚠️ **初回リリースが 1 万本であったという記述は、本セッションで取得した
生産者資料には**無い**。検索結果のスニペットにあるが、**その出典は fetch していない**）。**

### 🔴 FR / EN の数値比較（Batch 19 仮説の検証 —— **陰性**）

🔴 **`champagnepommery.com` で到達できた 2 キュヴェを FR / EN 両版で取得し、数値を機械抽出して比較した：**

| キュヴェ | FR 版の数値 | EN 版の数値 | 一致 |
|---|---|---|---|
| **Brut Royal** | `40 villages sélectionnés` | `40 selected villages` | ✅ **一致** |
| **Brut Apanage** | `**6 mois** supplémentaires` | `a further **six months**` | ✅ **一致**（EN は綴り字表記） |
| **両キュヴェ・両言語** | **ドザージュ数値 0 件** | **ドザージュ数値 0 件** | ✅ **一致（どちらも沈黙）** |

🔴 **→ **Batch 19 の識別仮説（「canonical は蔵の EN 頁から作られ、FR 頁は別の数字を出す」）は本件では成立しない。**
**FR と EN は数値上まったく食い違っていない。**きれいな陰性である。**
⚠️ **唯一の言語差は**散文**にある —— Brut Royal の Nez で FR は「**Notes d'agrumes et de fleurs blanches associées à celles de
petits fruits rouges.**」を持つが、EN 版はこの一文を**落としている**。数値ではない。**
🔴 **本件が示す型は別である：**数値（10 g/L・42 ヶ月）は**日本法人だけ**が公表し、FR/EN 本体は沈黙している**。
そして canonical の `8 g/L` / `36+ months` は **3 言語のどれとも一致しない**。
→ **Leclerc Briant の `6 g/L` と同じく「スタイル語からの逆算既定値」仮説を支持する**（→ §Canonical Conflict ②）。**

---

## Style

🔴 **`Pommery` のハウススタイルは、グループ自身の語で 3 語に固定されている ——
🏢 URD 2024 逐語「**The essence of Pommery: **lively, fresh, refined**」／
✅ ブランドサイト FR「**le cœur du style Pommery : **vivacité, fraîcheur, finesse**」／
✅ JA 公式「**エレガントな香りとフレッシュかつ快活な味わい、そして魅力的な長い余韻**」。
**3 言語・2 サイト・1 提出書類が一致する。**これは本書で最も堅い記述である。**

### ✅ 本行のワインのテイスティング（生産者の言葉・逐語）

✅ **「**グリーンのハイライトをおびた淡いゴールドイエロー。素晴らしい輝きと繊細な泡立ち。
エレガントで明るく快活なファーストノートから、**小さな赤い果実**を思わせる魅力的な香り。
口の中で丸く広がる**繊細で豊潤な**味わい。長く続く余韻も楽しめます。**」**
（✅ JA 公式サイトと ✅ `pommery.jp` 記事で**逐語同一**。2 経路一致）

🔴 **注目：「**小さな赤い果実**」は、🏢 URD が **Brut Royal** のテイスティングノートとして挙げる
「**small red berries**」と同じである。FR ブランドサイトの Brut Royal も「**petits fruits rouges**」。
→ **味の記述もまた Brut Royal 系列の語彙で書かれている。****

🔴 **ドザージュ **10 g/L** は、シャンパーニュの `Brut` としては**中庸からやや高め**である。
19 キュヴェの中央値が 2.4 g/L だった Leclerc Briant とは設計思想が正反対で、
**これは「低ドザージュを誇る蔵」ではない**。接客でそう説明してはならない。**

---

## Important Cuvées

### 🔍 OBP 該当行（1 行）

#### 行 1 — `obp-beverage-2026-08:29fdc74d70`

**1. メニューが印字しているもの**

🔍 `source_section: FRANCE | SPARKLING > CHAMPAGNE | BLENDS` ／ `source_producer_raw: "Pommery"` ／
`source_wine_raw: "'Y by Yoshiki,' Brut"` ／ `source_vintage_raw: null` → 正規化 `NV` ／ `source_price_raw: 675`
🔍 `_parts`: `label: "Y by Yoshiki"` / `appellation: ""` / `appellation_display: "Brut"` / `style: "brut"`
🔍 `match_state: candidate` ／ **`producer_state` / `cuvee_state` / `vintage_state` も全部 `candidate`** ／ `confidence: 0.0`
🔍 `source_quality_flags: ["canonical_model_note"]` ／ `_collision_risk: "HIGH: Pommery の他キュヴェが将来コラボ実体にぶら下がる"`
🔍 **intake 側の同一行（`research/store/t-01/annotations.json`）：`entry_id ra:c688f4adb86d931d` ／
`status: research_pending` ／ `published: false` ／ `excluded_from_recommendations: true` ／
`linked_to.kind: "review_item"` ／ `unresolved_reason: "fuzzy_candidate"`。
`research/out/t-01/review.json` の候補は `cuvee:y-by-yoshiki-pommery-y-by-yoshiki-brut` / `score 0.8276` /
逐語 `why: "fuzzy name, producer unknown"`。**

**2. 🔴🔴 中心問題 —— このワインの「生産者」は誰か**

🔴 **答え：**Champagne Pommery である。より正確には、Pommery ブランドの下で `Vranken-Pommery Production` SAS が造り、
`Maison Pommery & Associés` グループが法的責任を負う。`Y by Yoshiki × Pommery` は**製品名**であって、生産者ではない。**

証拠は 5 経路。**どれ 1 つを取っても結論は変わらない。**

| # | 経路 | 証拠 |
|---|---|---|
| **①** | 🏛 **登記の不在（陽性対照つき）** | **`q=yoshiki` で商業登記全体を照会 → 12 件。ワイン系 NAF（`11.02A` / `01.21Z`）を持つ法人は **0 件**。**`Y by Yoshiki` という法人はフランスに存在しない****<br>**陽性対照：同一 API に `q=pommery` を投げると 1,016 件、`q=vranken` で 65 件を SIREN つきで正しく返す。到達失敗ではない** |
| **②** | ✅ 🔴 **ラベル実読** | **瓶体印刷は `by YOSHIKI` **×** `CHAMPAGNE POMMERY` ／ `BRUT` ／ **`A Reims France`**。<br>🔴 **`CHAMPAGNE` の語を持つのは `POMMERY` の側だけ**である。`Y by YOSHIKI` は `by` で前置される**冠名**にすぎない<br>🔴 **法定の所在地表示は `A Reims France` ＝ **Pommery の本拠**。YOSHIKI 側の所在地は 1 文字も刷られていない** |
| **③** | 🏢 🏛 **醸造の場所と主体** | **URD 2024 逐語「**This is where the **Pommery** … champagnes are made**」（Tours-sur-Marne）。<br>この工場を運営するのは 🏛 `VRANKEN-POMMERY PRODUCTION` SAS（NAF `11.02A` ＝ワイン製造）。<br>**コラボ側の法人はこの連結範囲表に 1 行も現れない**（URD 連結範囲は全 24 社を列挙。実読）** |
| **④** | 🔴 **人（登記で裏が取れる）** | **ブレンドしたのは **Clément PIERLOT**、「ポメリー最高醸造責任者」。<br>🏛 **同名同生年（1980-07）の人物が、上場親会社の `Directeur général délégué`、`Vranken-Pommery Vignobles` の `Directeur Général`、`Vranken-Pommery Production` の `Administrateur` として登記されている**<br>🔴 **すなわち**この人はグループの役員である**。ワインを造ったのは Pommery 側の人間である** |
| **⑤** | ✅ **問い合わせ窓口** | **コラボ公式サイトの「商品に関するお問合せ」は **ヴランケン ポメリー ジャパン株式会社**（`105-0001 東京都港区虎ノ門1-2-20 第3虎の門電気ビル8階`）＝ 🏢 **グループの日本法人**。<br>⚠️ **`pommery.jp` の 2022 / 2023 年記事では窓口が **株式会社ヴァンクロス**（Vin-X・渋谷）だった。**窓口は日本の販売代理から蔵の日本法人へ移っている**（時系列で記録するにとどめる）** |

🔴 **一方、コラボが「実体」であるかのように読める記述も確かに存在する。公平に記録する：**
✅ **JA 公式サイト逐語：「**新たなシャンパーニュブランド「Y by YOSHIKI × CHAMPAGNE POMMERY」を**設立し、共同運営を行う**ことを、発表致しました。**」**
🔴 **ただし逐語で**「ブランドを設立し」**であって、「会社を設立し」ではない。そして 🏛 登記に対応する法人は無い。
→ **設立されたのは**ブランド**であって**法人ではない**。**
🔴 **さらに 🏢 URD 2024（全文 1,710,519 字）に **`Yoshiki` の語は 0 件**である。
**上場親会社の年次提出書類は、この製品を独立した事業体として扱っていない。****

🔴🔴 **結論：canonical の `producer: "Y by Yoshiki × Pommery"` は、**実在する法的生産者を指していない**。
**製品名が生産者フィールドを占拠している。**これは値の誤りではなく **canonical のモデル欠陥**である（→ §Canonical Conflict ①）。**

**3. 🔴 `_parts.label` の分類 —— 四分類は**適用されない**。第 5 の状態である**

🔴 **`CDX-62` / `CDX-73` の四分類（`absent` / `unprinted` / `section_carried` / `unknown`）は、
**`label = null` のときの分類**である。本行の `_parts.label` は **`"Y by Yoshiki"` という値を持っている**。**
🔴 **判定：**`present_and_correct`** —— キュヴェ名は実在し、メニューが正しく印字し、パーサが正しく抽出した。**
証拠：✅ **ラベル実読で `Y`／`by YOSHIKI` がキュヴェ名の位置（`BRUT` の上）に刷られている** ／
✅ **生産者側の「商品名」欄が逐語で `Y by YOSHIKI × CHAMPAGNE POMMERY Brut`** ／
🔍 **メニューが `'Y by Yoshiki,'` と**引用符つき**で印字している（＝メニューもこれを固有名と扱っている）。**

🔴🔴 **ではなぜ解決しなかったのか —— Hébrart との違いはここにある。**
🔴 **Hébrart（`section_carried`）：**キュヴェ名が `source_section` に落ちていて `_parts.label` が空だった**。情報が別欄にあった。**
🔴 **本件：**`_parts.label` は完全に正しい。壊れているのは `producer` の側である**。
review.json の逐語が**それを正確に述べている** ——「**生産者が未確定のため、銘柄が一致しても確定しない**」
「**fuzzy name, producer unknown**」（score **0.8276**）。
→ 🔴 **すなわち matcher は**正しく動いている**。**キュヴェは 0.83 で当たっているのに、親（生産者）が確定しないので子を確定させない**、
という設計どおりの挙動である。evidence 逐語「**生産者が candidate のため下位階層は評価しない（未確定の親に依存させない）**」は**妥当**である。**
🔴 **したがって本行の `confidence: 0.0` は **matcher の失敗ではない**。**canonical のモデル欠陥が matcher に伝播した結果**である。
これは Batch 19 の「誤 `exact`」「誤 `unresolved`」とは**別種**であり、**より上流**の問題である。**

**4. 🔴 `_parts.appellation` が空で `appellation_display` が `Brut` である件**

🔴 **`Brut` は**法定のドザージュ・カテゴリ**であって、アペラシオンでもキュヴェ名でもない。**
🏛 **委任規則 (EU) 2019/33 附属書 III A 部（EUR-Lex `CELEX:32019R0033`・本セッション実取得・606,835 B）逐語：**
- **`brut, herb, briutas, bruts, tvrdé, bruto, zelo suho, bardzo wytrawne, брют` = 「If its sugar content is **less than 12 grams per litre**.」**
- **`extra brut …` = 「If its sugar content is **between 0 and 6 grams per litre**.」**
- **`brut nature …` = 「If its sugar content is **less than 3 grams per litre**…」**
✅ 🔴 **蔵の公表値は **10 g/L**。→ `brut` の帯（<12）に**入る**。`extra brut` の帯（0〜6）には**入らない**。
**`Brut` は法的に正しく、しかも唯一正しい表示である。****

🔴 **Krug 先例の適用：「蔵が刷っていないからメニューの `Brut` は瑕疵だ」とは**言えない**。
本件では**逆に確認できた** —— ✅ **ボトル本体に `BRUT` が印刷されている**（拡大実読）。
→ **メニューの `Brut` はラベルの写しである。瑕疵ではない。****

🔴 **ただし `_parts` の**格納先**には問題がある。3 点：**
🔍 **① `appellation: ""` は**空**だが、AOC は失われていない —— `source_section` が `CHAMPAGNE | BLENDS` を持っている。
**これは Hébrart 型の `section_carried` が、`label` ではなく `appellation` 欄で起きている形**である。
`CDX-73` が指摘した「情報は `source_section` にあるが誰も読まない」の**別の面**である。**
🔍 **② `appellation_display` に `Brut` が入っている。**アペラシオン欄にドザージュ用語を入れている**（型の誤り）。
なお `style: "brut"` に**同じ情報が既に入っている**ので、`appellation_display` の値は**冗長かつ誤った位置**である。**
🔍 **③ intake の生ログはこれを**正しく分けていた** —— `inventory.json` は `classification_text: "Brut"` という
**専用の欄**に格納している。すなわち**情報は intake の段階では正しく型付けされており、`_parts` へ落とす過程で
アペラシオン欄に移った**。（🔒 **これはエンジニアリング所見である。本書は記録のみ行い、調査しない。**）**

**5. 🔴 evidence 文字列の検証**

| evidence（逐語） | 判定 |
|---|---|
| **「canonical に生産者 Pommery は無く、コラボ実体『Y by Yoshiki × Pommery』のみが生産者として登録されている。」** | ✅ 🔴 **完全に真**。928 レコードを機械走査：`producer == "Pommery"` は **0 件**、文字列 `pommery` を含むレコードは **1 件**のみ、その `producer` は `Y by Yoshiki × Pommery`。**部分一致の偽陽性は 0 件**（他生産者の散文に `Pommery` を含むレコードは無い）。**この evidence は珍しく完全に正確である** |
| **「対象行は NV 'Y by Yoshiki' Brut $675 でその実体そのものだが、生産者＝コラボ名というモデルの歪み。」** | ✅ 🔴 **真であり、しかも本書の調査は**この一文を全面的に裏づけた**。「モデルの歪み」という自己診断は正しい。<br>🔴 **本書が付け加えられるのは、**歪みの向き**である —— 歪んでいるのは canonical の `producer` 欄であって、メニューではない。**メニューは `Pommery` と正しく印字している**（intake 生ログ `producer_heading: "Pommery"`）** |
| **「生産者が candidate のため下位階層は評価しない（未確定の親に依存させない）」（×2）** | ✅ **妥当な設計判断**。§3 参照。**matcher を責める材料は本件に無い** |
| 🔍 **`_collision_risk: "HIGH: Pommery の他キュヴェが将来コラボ実体にぶら下がる"`** | 🔴 **予測として正しい。しかも**現に迫っている**：✅ 蔵直営 E-shop の sitemap 全 227 URL を機械列挙した結果、FR 版だけで **キュヴェ頁 18 本（うち大瓶 2 本を除くと**16 キュヴェ**）／SKU 頁 60 本**が存在する（Brut Royal / Brut Rosé Royal / Royal Elixir / Royal Blue Sky / Blanc de Blancs / Blanc de Noirs / Grand Cru Royal / Apanage Brut・Rosé・Blanc de Blancs 1874 / POP・Pink Pop・Gold Pop / Louise Parcelles 2005・Rosé 2004・Brut Nature 2006）。<br>🔴 **これらを canonical に入れると、**16 キュヴェすべてが `Y by Yoshiki × Pommery` の下にぶら下がるか、`Pommery` という新しい生産者が別に生まれて 1 ブランドが 2 生産者に割れるか、どちらかになる**。`HIGH` は妥当な評価である** |

**6. 🔴 本行を「解決」させるために本書が提供できる材料（実行はしない）**

✅ **`Y by YOSHIKI × CHAMPAGNE POMMERY Brut` は**実在し、一意である**。同名の別製品は無い。
兄弟製品は `Brut Rosé`（2023-12-06 発売・¥32,000）1 本のみで、**メニューの `Brut` は白の方を指す**（セクションも `BLENDS`、`ROSÉ` ではない）。**
✅ **canonical レコード `y-by-yoshiki-pommery` の `name`（`Y by Yoshiki Brut`）・`vintage`（`NV`）・`region`（Champagne）・
`subregion`（Reims）・`color`（Blanc）・`classification`（Brut）は**すべて生産者資料と整合する**。**
🔴 **壊れているのは `producer` 欄と、下記 §Canonical Conflict ②〜④ の内容欄だけである。**

**7. 今日、ソムリエが安全に言えること**

✅ **「シャンパーニュ・ポメリーが、YOSHIKI さんと組んで造ったキュヴェです。**造っているのはポメリーです**」**
 —— 🔴 **これが最も重要な一言。**「YOSHIKI さんのシャンパン」と紹介すると、生産の実態を誤って伝える。**
✅ **「ポメリーは 1836 年ランス創業。**1874 年に史上初のブリュットを造った**メゾンです」**（🏢 URD ＋ ✅ 蔵 JA の 2 経路）
✅ **「シャルドネ、ピノ・ノワール、ムニエの伝統的な 3 品種ブレンドです」**（⚠️ **比率は言わない** —— 生産者が公表していない）
✅ **「コート・デ・ブランとモンターニュ・ド・ランスを中心に、**40 の厳選された村**のブドウです」**（✅ 2 経路一致）
✅ **「瓶内熟成は**最低 42 か月**です」**（✅ 2 経路一致。🔴 **canonical の「36ヶ月以上」より長い。42 と言ってよい**）
✅ **「ドザージュは **10 g/L**。ブリュットとして中庸のバランスです」**（✅ 蔵日本法人の公表値）
✅ **「ブレンドしたのは**ポメリーの最高醸造責任者クレマン・ピエルロー**です」**（✅ 本人談話 ＋ 🏛 登記で裏取り）
✅ **「ボトルは瓶体に直接印刷されたゴールドで、`Y` のモノグラムが入ります。ロゼは同じデザインの赤です」**（✅ 実読）
⚠️ **「ノン・ヴィンテージです」** —— 🔴 **この蔵は Leclerc Briant のようなバックラベル代理キーを**持っていない**
（フロント面に収穫年・デゴルジュマン・ロットの印字は**無い**。実読）。**「裏を見ましょう」は本件では使えない。**

---

## Staff Notes

### ✅ 言ってよいこと（すべて証拠経路つき）

| 言ってよい | 経路 |
|---|---|
| **「1836 年、ランス創業のポメリー」** | 🏢 URD 2024 ＋ ✅ 蔵 JA 頁の 2 経路 |
| 🔴 **「シャンパーニュ史上初の**ブリュット**を造ったメゾンです（1874 年）」** | 🏢 URD 逐語「**Pommery: creator of Brut in 1874**」＋ ✅ 蔵 JA。**この 1 本が `Brut` であることと美しく噛み合う最強の接客カード** |
| **「造っているのはポメリーです。YOSHIKI さんとの共同ブランドです」** | ✅ 🏛 🏢 **5 経路（§Important Cuvées 2）** |
| **「ブレンドはポメリーの最高醸造責任者クレマン・ピエルロー」** | ✅ 本人談話 ＋ 🏛 登記（3 社の役員） |
| **「シャルドネ、ピノ・ノワール、ムニエの 3 品種」** | ✅ 2 経路。**比率は付けない** |
| **「40 の厳選された村のブドウ」** | ✅ 蔵日本法人 ＋ ✅ ブランドサイト FR/EN（Brut Royal と同じ表現） |
| **「最低 42 か月の瓶内熟成」** | ✅ 2 経路一致 |
| **「ドザージュ 10 g/L」** | ✅ 蔵日本法人の公表値。🏛 EU 規則の `brut`（<12 g/L）に適合 |
| **「ポメリーのスタイルは lively / fresh / refined です」** | 🏢 URD ＋ ✅ FR ブランドサイト ＋ ✅ JA の 3 言語一致 |
| **「ボトルはガラスに直接印刷、`Y` のモノグラム入りです」** | ✅ 蔵公表画像の実読 |
| **「親会社はユーロネクスト・パリとブリュッセルに上場しています」** | 🏢 IR ＋ 🏢 URD（ISIN `FR0000062796`・ティッカー `POMRY`） |
| ⚠️ **「ロゼもあります」** | ✅ **2023-12-06 発売・希望小売 ¥32,000（税別）。ドザージュ **9 g/L 程度**、同じ 3 品種**。⚠️ 在庫の有無は店側で確認 |

### ⚠️ Must-Not-Say（言ってはならないこと）

| 🔴 言ってはならない | なぜ |
|---|---|
| 🔴🔴 **「YOSHIKI さんのシャンパーニュ・メゾンです」／「YOSHIKI さんが造っています」** | 🏛 **`Y by Yoshiki` という法人はフランスに存在しない**（登記全件照会・陽性対照つき）。✅ **ラベルで `CHAMPAGNE` の語を持つのは `POMMERY` だけ**。🏢 **URD 全文 1,710,519 字に `Yoshiki` は 0 件**。造っているのは Pommery である |
| 🔴🔴 **「有機です／ビオです／サステナブル認証のブドウです」** | 🏢 **URD が「有機は Provence・Camargue・Portugal、Champagne は HVE / VDC」と地域で切り分けている**。🏢 **Champagne 288 ha 中、有機は 8 ha のみ・転換中 0 ha**。🏛 **生産法人は `mixite: Oui`**。🏛 **`POMMERY` SAS 自体は Agence Bio に `nbTotal 0`**。✅ **生産者側のこの製品の商品概要に有機の語は 0 件**。**`CDX-76`（認証はキュヴェ単位）** |
| 🔴 **「HVE です／VDC です」** | 🏢 **HVE / VDC は URD が**グループの Champagne 事業**について述べる語。**このキュヴェへの帰属を示す資料を 1 件も取得していない**。しかも 40 の村からの買いブドウを含む |
| 🔴 **「自社畑のブドウです」／「ポメリー所有のグラン・クリュ区画から」** | 🔴 **canonical `terroir` の記述だが、**生産者は違うことを言っている** ——「**40 の厳選された村**」。🏢 URD も `40 hectares of grape supplies`（買いブドウ）を明記。**canonical の記述は生産者資料と矛盾する**（→ §Canonical Conflict ③） |
| 🔴 **「ポメリーは 288 ヘクタール持っています」** | 🏢 **288 ha は**グループ全体**の Champagne 自社畑であり、Vranken / Demoiselle / Charles Lafitte などを含む。**Pommery ブランド単独の面積は非公表**（URD 全文 0 件） |
| 🔴 **「ドザージュは 8 g/L です」** | 🔴 **canonical の値。生産者の公表値は **10 g/L**。**FR・EN・JA のどの生産者資料にも 8 は無い**（→ §Canonical Conflict ②） |
| 🔴 **「シャルドネ 60%、ピノ・ノワール 30%、ムニエ 10% です」** | 🔴 **canonical の値。**生産者は比率を一切公表していない**（JA 公式 ＋ `pommery.jp` 記事 2 本の範囲で 0 件）。証拠経路が無い |
| 🔴 **「シュール・リー 36 か月以上です」** | 🔴 **canonical の値。生産者は「**最低瓶内熟成 42 ヶ月**」と 2 経路で書く。**36 は過小である**。42 と言う方が正しく、かつ蔵に有利 |
| 🔴 **「マロラクティック発酵をしています」** | 🔴 **canonical `winemaking` の記述。✅ **生産者資料に MLF の言及は 0 件**（取得範囲）。証拠経路が無い |
| 🔴 **「リゼルヴワインをブレンドしています」** | 🔴 **canonical の記述。✅ **この製品について生産者は一言も書いていない**（Apanage 1874 には 🏢 URD が「Perpetual reserve」と書くが、**別キュヴェである**） |
| 🔴🔴 **「Henkell グループが買いました／新しいオーナーは Henkell です」** | 🏢 🔴 **2026-08-05 のグループ公表文の逐語：「**the exclusive discussions have now come to a preliminary end and **have not resulted in an agreement at this stage**.**」**交渉は不成立である**。現在の支配株主は **Compagnie Vranken（70.933%・議決権 82.427%）**、その 99.99% は Paul-François Vranken と家族 |
| ⚠️ **「Vranken-Pommery Monopole です」** | ⚠️ **2026 年に **`Maison Pommery & Associés`** へ改称済み（🏢 IR 逐語）。旧名は 2024 年の URD までの表記。⚠️ **ただし蔵のサイト内には旧名が大量に残っている**（ホスピタリティ・メニューの「Visites domaines **Vranken-Pommery**」、E-shop の `<title>` が「**Vranken-Pommery** E-shop」、メール `comfi@vrankenpommery.fr`）。**移行途中である**。どちらの名でも通じるが、**新名が正しい** |
| ⚠️ **「史上初のブリュット・ナチュールを造った蔵です」** | ⚠️ 🔴 **同一グループの資料内で表記が割れている** —— 🏢 URD と ✅ ブランドサイトは **`Brut`（1874）**、✅ コラボ公式 JA サイトだけが **「ブリュット**ナチュール**（辛口）」**と書く。**`Brut` と `Brut Nature` は 🏛 EU 規則上まったく別のカテゴリ**（<12 g/L と <3 g/L）。**多数派かつ提出書類側の `Brut` を採る**。`Brut Nature` とは言わない |
| ⚠️ **「初回 1 万本が 10 分で完売しました」** | ⚠️ **本セッションで取得した**生産者資料にこの記述は無い**。検索結果のスニペットにはあるが、**その出典（PR ワイヤー）は fetch していない**。**言わない** |
| ⚠️ **「ボトルは美術品として価値があります」** | ⚠️ 🔴 **canonical `obp_note` の文言だが、**生産者はこう書いていない**。✅ 生産者が書くのはデザインの経緯（「味や色味、そしてボトルのデザインまで、数年かけて…こだわった」）まで。**「美術品としての価値」は評価の主張であり、証拠経路が無い** |
| 🔴 **「グロワー・シャンパーニュです」** | 🏢 **Tours-sur-Marne で年間 2,500 万本の能力を持つ大手ネゴシアン系メゾンである**。⚠️ **ただしラベル上の CIVC 職業番号は本書では**取得できていない**ため、「NM です」と番号を根拠に断定することも**しない**。**「大手メゾンです」で止める** |

### 🔴 接客の核心（3 点）

🔴 **① 主語を間違えない。** 「YOSHIKI さんの」ではなく「**ポメリーが YOSHIKI さんと**」。
$675 の価値の大半は **1836 年創業・1874 年に Brut を発明したメゾンの技術**にある。**造り手を主語にする方が、話が強くなる。**
🔴 **② `Brut` の話をこの蔵でするのは、偶然ではなく最高の一致である。** 「**そもそもブリュットという辛口を発明したのがポメリーです（1874 年）。
この 1 本もドザージュ 10 g/L のブリュットです**」—— 🏢 提出書類で裏の取れた事実 2 つを 1 文で繋げられる。
🔴 **③ 数字は「42 か月」と「10 g/L」だけ言う。** 品種比率・区画・MLF は**生産者が公表していない**。
canonical に書いてある数字を読み上げると、**その 3 つすべてで外す。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

### 🔴🔴 ① 生産者フィールドに製品名が入っている —— **値の誤りではなく、モデルの欠陥**

1. **ID**: `y-by-yoshiki-pommery`（`producer: "Y by Yoshiki × Pommery"`）
2. **なぜ衝突か**: `Y by Yoshiki × Pommery` は**法人でもドメーヌでもブランド保有者でもない**。
   生産者名の位置に**製品ブランド名**が入っている。結果として、
   **canonical には「Pommery」という生産者が存在しない**（383 生産者中 0 件）。
3. **証拠**:
   🏛 **フランス商業登記 `q=yoshiki` 全件（12 件）にワイン系 NAF の法人 0 件**（陽性対照：`q=pommery` 1,016 件 / `q=vranken` 65 件が正常に返る）／
   ✅ **ラベル実読 —— `CHAMPAGNE` を冠するのは `POMMERY` のみ、所在地表示は `A Reims France`**／
   🏢 **URD 2024 の連結範囲表（全 24 社）にコラボ側の法人は 1 行も無い。全文 1,710,519 字に `Yoshiki` の語は 0 件**／
   🏢 **URD 逐語「This is where the **Pommery** … champagnes are made」（Tours-sur-Marne / `Vranken-Pommery Production` SAS）**／
   🏛 **ブレンド責任者 `Clément Pierlot` はグループ 3 社の登記役員**。
4. **OBP への影響**: 🔴 **本行が `candidate` / `confidence 0.0` で止まっている**直接の原因**である。
   review.json の逐語「**生産者が未確定のため、銘柄が一致しても確定しない**」は、matcher の失敗ではなく
   **canonical のモデル欠陥の伝播**を記述している。
   🔴 **さらに `_collision_risk: HIGH` が正しい：蔵の E-shop 実測で Pommery の現行ラインアップは **16 キュヴェ / 60 SKU**（FR 版）あり、
   これらを canonical に入れると全部がコラボ実体にぶら下がるか、1 ブランドが 2 生産者に割れる。**
5. **推奨解決（実行しない）**: 🔒 **本書はスキーマを提案しない。** 記述にとどめる ——
   「生産者は Pommery（法人としては `Maison Pommery & Associés` グループ、醸造は `Vranken-Pommery Production` SAS）であり、
   `Y by Yoshiki × Pommery` はその**製品名**である」。
6. **確度**: **High**（5 経路。うち 2 経路は公的提出書類）

### 🔴🔴 ② `dosage` が誤り —— **シャンパーニュ 6 軒連続**。ただし Batch 19 仮説では説明できない

1. **ID**: `y-by-yoshiki-pommery`（`dosage: "Brut — 8 g/L"`）
2. **なぜ衝突か**: 生産者側の公表値は **`10 g/L`**。
3. **証拠**: ✅ 🏢 **`pommery.jp/news/yoshikibrut` 逐語「**ドサージュ：10g /L**」**（ヴランケン ポメリー ジャパン ＝ グループ日本法人）。
   ⚠️ **ロゼの方は「**ドサージュ：9g /L程度**」であり、`8` はどちらでもない。**
4. **OBP への影響**: 数値がそのまま表示に出れば、**生産者の公表値と 2 g/L ずれた説明**になる。
   カテゴリ（`Brut`）自体は 🏛 EU 規則上正しいので、実害は数値の精度に限られる。
5. **🔴 汚染源の識別（本件の最大の情報量）**:
   🔴 **Batch 19 仮説（EN 頁由来・FR 頁と不一致）は**本件では棄却される** ——
   実測で **FR 版と EN 版は数値上完全に一致**し（`40 villages` / `40 selected villages`、`6 mois` / `six months`）、
   しかも **どちらもドザージュ数値を 1 件も公表していない**（到達できた 2 キュヴェ × 2 言語）。
   🔴 **本件の型は第 3 のものである：**数値は生産者の日本法人だけが公表し、FR/EN 本体は沈黙している**。
   そして canonical の `8 g/L` は **FR・EN・JA のどれとも一致しない**。
   🔴 **→ Leclerc Briant の `Brut — 6 g/L` と**同型**である（生産者値が取れなかったときスタイル語から逆算した既定値の疑い）。
   Billecart-Salmon / Roederer / Laurent-Perrier / Krug / Philipponnat と合わせて **6 例目**。**
6. **確度**: **High**（数値の誤り）／**Medium-High**（既定値仮説）

### 🔴 ③ `terroir` / `winemaking` が生産者資料と矛盾する

| canonical の記述 | ✅ 生産者の実際の記述 | 判定 |
|---|---|---|
| 🔴 **「ポメリー所有のグラン・クリュおよびプルミエ・クリュ区画からの果実」** | ✅ **「主に**コート・デ・ブランとモンターニュ・ド・ランスの 40 の厳選された村**のブドウ」**（＋🏢 URD が買いブドウ `40 hectares of grape supplies` を明記） | 🔴 **矛盾**。「所有区画」とは書かれていない |
| 🔴 **「36ヶ月以上のシュール・リー熟成」** | ✅ **「**最低瓶内熟成42ヶ月**」**（2 経路一致） | 🔴 **過小**。42 が正しい |
| 🔴 **「シャルドネ 60% / ピノ・ノワール 30% / ピノ・ムニエ 10%」** | ✅ **「シャルドネ、ピノ・ノワール、ムニエ」—— **比率の公表なし**** | 🔴 **証拠経路なし**（否定はできないが、肯定する材料も無い） |
| 🔴 **「マロラクティック発酵あり」** | ✅ **言及 0 件**（取得範囲） | 🔴 **証拠経路なし** |
| 🔴 **「リゼルヴワインをブレンド」** | ✅ **言及 0 件**（この製品について） | 🔴 **証拠経路なし** |
| ⚠️ **「ランスに拠点を置くポメリーの広大なチョーク地下セラーで熟成」** | 🏢 **醸造は Tours-sur-Marne。Reims の Crayères は本拠かつ UNESCO 世界遺産（URD が言及）** | ⚠️ **熟成については妥当、醸造については誤導的**。断定しない |
| ⚠️ **`serving_temp: "8–10°C"`** | ✅ **蔵の `/mentions-legales/` 逐語「**Le Champagne se sert frais mais non glacé, **idéalement entre 6 et 8°C**.**」** | ⚠️ **蔵の推奨は 6〜8°C。canonical は 8〜10°C。**重ならない**（境界の 8 のみ共有）** |

**確度**: **High**（terroir と熟成月数）／**Medium**（比率・MLF・リゼルヴは「経路が無い」であって「誤り」の証明ではない）

### 🔴 ④ `points: 90` と `obp_note` の評価的記述に経路が無い

1. **ID**: `y-by-yoshiki-pommery`（`points: 90`、`obp_note` の「**ボトル自体が美術品として価値があります**」）
2. **なぜ衝突か**: **どちらも評価の主張**であり、生産者資料にも公的資料にも対応する記述が無い。
   `points: 90` の**評価機関名が canonical に記録されていない**（誰の 90 点か不明）。
3. **証拠**: ✅ **生産者は「美術品」に相当する語を書いていない**（JA 公式 ＋ `pommery.jp` 2 記事の範囲）。
   🔍 **canonical レコードに評価者フィールドが存在しない。**
4. **OBP への影響**: `obp_note` は**接客用の読み上げ文**である。証拠経路の無い評価が現場で断定される。
5. **確度**: **Medium-High**

### ⚠️ ⑤ `_parts` の型の誤り（intake 側・エンジニアリング所見）

🔍 **`appellation_display: "Brut"` —— アペラシオン欄にドザージュ・カテゴリが入っている。
同じ情報は `style: "brut"` に既に入っており、**冗長かつ位置が誤っている**。
一方 intake の生ログ（`inventory.json`）は同じ値を **`classification_text` という専用欄**に正しく格納している。
🔍 **`appellation: ""` は空だが、AOC（`CHAMPAGNE`）は `source_section` に存在する。
`CDX-73` の「情報は `source_section` にあるが誰も読まない」が、**`label` ではなく `appellation` 欄で**再現している。**
🔒 **本書は記録のみ行い、調査しない（ブリーフ §8）。**

---

## Sources

**すべて 2026-08-08（UTC 14:08〜14:25）に実取得。キャッシュは `research/producers/_sources/pommery/`。**

### ✅ 生産者／グループ自身のサイト

| URL | HTTP | サイズ | 備考 |
|---|---|---|---|
| `https://vrankenpommery.com/` → `https://www.vrankenpommery.com/` → **`https://www.maisonpommery.com/`** | 301→301→**200** | 2,067,149 B | 🔴 **リダイレクト連鎖を実測**。`<title>` = **`Maison Pommery & Associés – L'excellence des terroirs`** |
| `https://www.maisonpommery.com/robots.txt` | **404**（本文はディレクティブ） | 131 B | `Disallow: /wp/wp-admin/` のみ |
| `https://www.maisonpommery.com/sitemap_index.xml` | 200 | 1,378 B | 8 本の子 sitemap |
| `…/page-sitemap.xml` / `general-meeting-` / `sustainable-` / `domains-` / `press-release-sitemap1..3` | 200 | — | **プレスリリース URL 461 件を機械列挙**（うち 3 件のみ取得） |
| `https://www.maisonpommery.com/mentions-legales/` | 200 | 115,217 B | 🔴 **RCS 348.494.915 / 資本 134 056 275 € / TVA FR.363.484.949.15 / Directeur de la publication: Nathalie VRANKEN**。`CDX-45` の条項 |
| `https://www.maisonpommery.com/en/legal-notice/` | 200 | 113,736 B | EN 版 |
| `https://www.maisonpommery.com/investisseurs-medias/actionnariat/` | 200 | 120,733 B | 🔴 **「VRANKEN MONOPOLE, devenue Maison Pommery & Associés en 2026」／Compagnie Vranken 99,99%** |
| `https://www.maisonpommery.com/en/investor-relations/shareholding/` | 200 | 119,389 B | EN 版 |
| `https://www.maisonpommery.com/chiffres-cles/` ／ `/en/key-figures/` | 200 | 133,982 / 133,176 B | 連結財務 |
| `https://www.maisonpommery.com/la-maison/` ／ `/investisseurs-medias/` | 200 | 134,829 / 134,768 B | — |
| `https://www.maisonpommery.com/nos-domaines/champagne-pommery/` ／ `/en/…` | 200 | 73,144 / 72,293 B | — |
| `https://www.champagnepommery.com/robots.txt` | 200 | 23 B | **`User-agent: * / Disallow:`（空＝制限なし）** |
| `https://www.champagnepommery.com/sitemap.xml` | 200 | 14,513 B | **全 URL の `lastmod` が `2019-07-04`** |
| `https://www.champagnepommery.com/cuvees/brut/cuvee-brut-royal`（FR） | 200 | 23,765 B | 🔴 **FR/EN 数値比較の実測対象** |
| `https://www.champagnepommery.com/wines/brut/cuvee-brut-royal`（EN） | 200 | 23,004 B | 同上 |
| `https://www.champagnepommery.com/cuvees/brut/cuvee-brut-apanage`（FR） / `/wines/…`（EN） | 200 | 23,498 / 22,843 B | 同上（`6 mois` / `six months`） |
| ⚠️ **`cuvee-brut-rose-royal` / `-blanc-de-blancs` / `-grand-cru` / `-bluesky` / `louise-*` の FR・EN 計 14 URL** | **500** | 874〜878 B | 🔴 **ブランドサイトの大半が壊れている。本書の同サイト側の否定的計数はこの範囲に限る** |
| `https://shop.vrankenpommery.com/robots.txt` → `https://shop.maisonpommery.com/robots.txt` | 301→200 | — | `Disallow: /404` のみ |
| `https://shop.maisonpommery.com/sitemap.xml` | 200 | 46,640 B | 🔴 **全 227 URL を列挙。`yoshiki` / `y-by` は **0 件**。Pommery 現行 SKU 23 件を確認** |
| `https://shop.maisonpommery.com/champagne-pommery/gamme-royal/brut-royal/` 他 5 頁（FR/EN） | 200 | 108,644〜114,764 B | **技術情報なし（価格のみ）** |
| `https://www.yoshiki-pommery.com/` | 200 | 29,866 B | コラボ公式（Nuxt SSR） |
| `https://www.yoshiki-pommery.com/_nuxt/static/1782975029/state.js` | 200 | 8,047 B | 🔴 **商品概要の全データ（i18n オブジェクト）** |
| `https://www.yoshiki-pommery.com/robots.txt` | **404** | 2,814 B | SPA の 404 頁 |
| `https://www.yoshiki-pommery.com/carousel/1..7.jpg` | 200 | 60,018〜214,582 B | **ラベルは写っていない**（実読） |
| `https://www.vranken-japan.co.jp/` | 200 | 17,821 B | 🏢 **グループ日本法人**。ブランド一覧に **Y by Yoshiki は無い** |
| `https://pommery.jp/` | 200 | 72,879 B | 🏢 同社運営のブランドサイト |
| `https://pommery.jp/lineup` | 200 | 13,132 B | 🔴 **「Seven Lines」に Y by Yoshiki は**含まれない**** |
| 🔴 `https://pommery.jp/news/yoshikibrut` | 200 | 14,014 B | 🔴🔴 **`ドサージュ：10g /L` ／ `最低瓶内熟成42ヶ月` ／ `40の厳選された村`** |
| 🔴 `https://pommery.jp/news/yoshikirose` | 200 | 14,748 B | 🔴 **ロゼ `9g /L程度` ／ Clément Pierlot 談話** |
| 🔴 `https://pommery.jp/uploads/YoshikibottleforHP.jpg` | 200 | 65,293 B | 🔴 **1678×1030。ラベル実読（5 倍・9 倍拡大）** |
| 🔴 `https://pommery.jp/uploads/yoshikirose.jpg` | 200 | 105,339 B | 🔴 **2456×1442。ロゼのラベル実読（6 倍拡大）** |
| ⚠️ `https://pommery.com/` `https://www.pommery.com/` `https://www.pommery.fr/` | **000** | 0 B | **20 秒タイムアウト ×2**。HTTP では 301 → `http://www.vrankenpommery.fr/`（**これも 25 秒タイムアウト**） |
| ⚠️ `https://champagnepommery.fr/` | **000** | — | **DNS 解決不可** |

### 🏢 親会社の公表資料（PDF・md5 記録）

| URL | HTTP | サイズ | md5 |
|---|---|---|---|
| 🔴 `https://www.maisonpommery.com/wp-content/uploads/2025/12/URD-VPM-2024-GB.pdf` | 200 | **18,645,198 B** | `be4a351e0c1fe2106d2ec5539e079cd6` |
| 🔴 `…/2026/06/Press-Release-Strategic-partnership-EN.pdf` | 200 | 315,727 B（1 頁） | `1412763d316d5f5954399fae7ce59d34` |
| 🔴 `…/2026/08/Communique-05082026-EN.pdf` | 200 | 388,660 B（3 頁） | `58a8b4058813aac0a5e312e10c999ea4` |

**`file` による検証：3 件とも `PDF document`。`pdftotext -layout` で本文抽出（URD 本文 1,710,519 字）。
URD の表紙で発行体名・RCS 番号・AMF 提出日（2025-04-16）を確認済み（＝ INAO 型「別文書が返る」事故のチェックに相当）。**

### 🏛 公的登録簿・規制一次資料

| URL / クエリ | HTTP | 結果 |
|---|---|---|
| `recherche-entreprises.api.gouv.fr/search?q=pommery&per_page=25` | 200 | **1,016 件**（130,863 B） |
| 同 `&activite_principale=11.02A` | 200 | 🔴 **2 件のみ**（`POMMERY` / `VRANKEN-POMMERY PRODUCTION`） |
| 同 `=01.21Z` / `=46.34Z` / `=10.84Z` | 200 | 19 件（うち社名一致 1）／ 2 件 ／ **0 件** |
| `…?q=441990132` / `348494915` / `314208125` / `337280911` | 200 | 各社の役員・財務・事業所を取得 |
| `…?q=yoshiki` | 200 | 🔴 **12 件。ワイン系 NAF は 0 件** |
| `…?q=vranken&per_page=25` | 200 | **65 件**（`COMPAGNIE VRANKEN` `489394601` を含む） |
| `…?q=assaisonnements briards` | 200 | `LES ASSAISONNEMENTS BRIARDS` `828135939` / `10.84Z`（マスタード衝突の実体） |
| `opendata.agencebio.org/api/gouv/operateurs/?siret=…` ×4 | 200 | 🔴 **`POMMERY` SAS は `nbTotal 0`。他 3 社は 1 件ずつ（陽性対照成立）** |
| 🏛 `eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019R0033` | 200 | **606,835 B。附属書 III A 部を逐語取得** |
| 📄 `web.archive.org/cdx/…` ×5 ドメイン | 200 | `vrankenpommery.com` **21,109 行**（最古 2006-09-13）／`champagnepommery.com` **21,002 行**（最古 2002-01-09）／`pommery.com` **4,787 行**（最古 2000-07-11・最新 2011）／**`maisonpommery.com` 944 行（最古 2026-01-13）**／**`yoshiki-pommery.com` 306 行（最古 2022-08-30）** |
| 🔒 `ttbonline.gov/colasonline/publicSearchColasBasic.do?action=search` | **200** | 🔒 **CAPTCHA 本文・`support ID is: 5964387807086419675`。放棄** |
| 🔒 `ttbonline.gov/colasonline/viewColaDetails.do?action=publicFormDisplay&ttbid=…` | **200** | 🔒 **CAPTCHA 本文・`support ID is: 5964387807084870041`。放棄** |

### 🚫 意図的に取得しなかった URL（理由つき）

| URL 群 | 理由 |
|---|---|
| **小売・輸入業者・マーケットプレイス 8 URL**（Selfridges / Vivino / Wine Chateau / Wine Watch / Century Liquor / Liquor Cave / luxuryformen / PR Newswire） | 🔴 **ブリーフ「importer marketing prose does NOT resolve facts」（Moncuit・`CDX-27`・Hubert Lamy 先例）。**1 件も HTTP リクエストしていない**。URL は `_sources/pommery/IMPORTER_urls_not_ingested.txt` に隔離。⚠️ **これらがバックラベル写真（＝ CIVC 職業番号）を持つ可能性が最も高いが、取りに行かなかった**。**これが `CDX-45` 保守運用の実測コストである** |
| `champagnepommery.com` の **DE 版**（第 3 言語） | 🔴 `CDX-45` 保守措置（取得量の最小化）。**コスト：ドザージュの言語間比較が FR/EN の 2 言語に限定された** |
| `maisonpommery.com` のプレスリリース **458 件**（461 件中 3 件のみ取得） | 同上 |
| `ttbonline.gov` の残りの全アクション | 🔒 **CAPTCHA 検出時点でこのホストへの追加リクエストを停止した** |

---

## Confidence

reached_70: YES
estimated_completeness: 86%
confidence: Medium-High

| レイヤー | 充足 | 根拠 |
|---|---|---|
| **Identity** | **95%** | 🏛 登記 4 社 ＋ 🏢 AMF 提出書類 ＋ ✅ 蔵法務頁が RCS / 資本金 / 住所で完全一致。ラベル実読済み。`CDX-43` は NAF 単位で決着 |
| **所有の連鎖（🏢）** | **95%** | 🔴 **上場親会社ゆえに支配株主・持株比率・議決権比率・最終受益者まで一次資料で追える**。改称・交渉・不成立も日付つき |
| **Overview / 規模** | **85%** | 🏢 URD の実数表を採用。⚠️ **Pommery ブランド単独の数字は非公表**という限界を明記済み |
| **History** | **75%** | 法人の歴史は 🏛 で堅い。⚠️ **ブランドの歴史（1836 / 1874 / 2002 年の取得）は蔵の自己申告か状況証拠にとどまる** |
| **Location** | **90%** | 本拠・醸造地・ブドウの出所を 🏢 ＋ ✅ の 2 層で確定 |
| **Farming** | **85%** | 🏛 Agence Bio 4 SIRET（陽性対照つき）＋ 🏢 URD の実数表。**`CDX-76` を明示的に適用し、この 1 本に届かないことを 4 経路で示した** |
| **Winemaking** | **75%** | ドザージュ・熟成月数・品種・出所は生産者値で確定。⚠️ **比率・MLF・リゼルヴは生産者が沈黙**。FR/EN 比較は完了 |
| **Style** | **85%** | 3 言語・3 経路一致 |
| **Important Cuvées（OBP 1 行）** | **95%** | 🔴 **中心問題（生産者は誰か）を 5 経路で決着。`_parts` の 3 欄すべてに判定を与えた。`Brut` の法的適合を 🏛 EU 規則で確認** |
| **Staff Notes ＋ Must-Not-Say** | **90%** | 言ってよいこと 12 項・言ってはならないこと 15 項、すべて経路つき |
| **Canonical Conflict** | **90%** | 5 件。うち①は本バッチで最も構造的な発見 |
| 🔴 **ラベル上の CIVC 職業番号** | **0%** | 🔒 **COLA が CAPTCHA。生産者側にバックラベル画像なし。小売経路は意図的に不使用。not retrieved** |
| ⚠️ **`POMMERY` SAS（`441990132`）の機能** | **40%** | 登記・URD からは「100% 子会社・NAF 11.02A・CA 487 万 €・営業権 250 万 €・株式が質入れ」までしか分からない。**定款目的は未取得** |

**判定根拠**：Identity / Overview / Location / Farming / Important Cuvées / Staff Notes（Must-Not-Say 含む）/ Sources /
Open Questions / Confidence がすべて**取得経路つきの証拠**で埋まっており、70% の棒は明確に超える。
🔴 **本ドシエの強みは 🏢 レイヤーにある** —— 上場親会社の URD と規制情報プレスリリースを一次資料として直接読めたため、
所有・法人構造・面積・醸造拠点が**推測なしで**確定した。THÉSEUS の生産者ドシエでこの層に到達したのは本件が初である。
🔴 **弱みは 2 点** —— ① **CIVC 職業番号が取れていない**（`NM` と推定はできるが**断定しない**）
② **`Y by Yoshiki` 単独の技術情報が薄い**（生産者が比率・MLF・生産本数を公表していない。これは取得失敗ではなく**真の沈黙**である）。

---

## Open Questions

1. 🔴🔴 **ラベル上の CIVC 職業番号は何か（`NM` か、それとも別か）。**
   本書は取得できていない。🔒 COLA は CAPTCHA、生産者側にバックラベル画像なし、小売経路は不使用。
   **解決経路**：①別セッションで COLA を再プローブ（`CDX-46` は action 単位・日単位で挙動が変わる）
   ②店の現物のバックラベル最下段を読む（**1 本で決着する**）。
   ⚠️ **それまで「NM です」と番号を根拠に断定しない。**「大手ネゴシアン系メゾンです」で止める。

2. 🔴 **`POMMERY` SAS（SIREN `441990132`）は何をする会社か。**
   NAF は `11.02A`（ワイン製造）だが CA は 487 万 € にすぎず、URD 注記は「Pommery **business goodwill** of €2,500,000」と書く。
   **ブランド／営業権の保有体**とみられるが、**定款目的を取得していない**。
   🔴 **2026-08-05 にこの会社の株式が質入れされた**ため、実務上の重要度は上がっている。
   **解決経路**：INPI / RNE の定款（`data.inpi.fr`。⚠️ **Leclerc Briant の回では HTTP 403 だった**）。

3. ⚠️ **`champagnepommery.com` の DE 版はドザージュ数値を持つか。**
   `CDX-45` の保守措置として取得しなかった。**FR/EN が 2 言語とも沈黙**しているため、
   DE が持っている可能性は低いが、**Batch 19 仮説の検証としては 3 言語目があった方が強い**。
   ⚠️ **これは方法論上の欠落であって、事実の欠落ではない。**

4. ⚠️ **`Vranken-Pommery Monopole` → `Maison Pommery & Associés` の改称の**正確な発効日**。**
   グループは「2026 年」としか書かない。📄 CDX の最古キャプチャは 2026-01-13。
   **解決経路**：🏛 登記の変更履歴、または 🏢 2025 年度 URD（**2026-09-07 公表予定**とグループが公表済み）。

5. ⚠️ **canonical の `points: 90` は誰の評価か。**
   評価者フィールドが canonical に存在しない。⚠️ **本書は評価スコアの出所を追う権限も経路も持たない**。

6. ⚠️ **メニューの $675 は 750 ml のスタンダードボトルか。**
   生産者の希望小売は日本で ¥21,000（税別・2026 年時点）／発売時 ¥16,500。
   **フォーマットはメニューからも canonical（`obp_format: "By the bottle"`）からも 750 ml と断定できない**。
   ⚠️ **ギフトボックス入り（¥26,000）である可能性も排除できない。店で確認。**

7. ⚠️ **1874 年に Pommery が造ったのは `Brut` か `Brut Nature` か。**
   🏢 URD ＋ ✅ ブランドサイトは `Brut`、✅ コラボ公式 JA サイトのみ「ブリュットナチュール」。
   🏛 EU 規則上この 2 語は別カテゴリ（<12 g/L と <3 g/L）である。
   **本書は多数派かつ提出書類側の `Brut` を採るが、蔵自身の資料が割れていることを記録する。**
