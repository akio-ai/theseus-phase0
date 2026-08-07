# Gaston Chiquet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
>
> 🔴🔴 **本ドシエは「生産者自身の資料を 1 行も使っていない」ドシエである。使えなかったのではなく、使うことが禁じられていた。**
> 🔴 **`https://www.gastonchiquet.com/robots.txt` は全 78 バイトで、内容は次の 3 行がすべてである。**
>
> ```
> User-agent: *
> Disallow: /
> Sitemap: https://www.gastonchiquet.com/sitemap.xml
> ```
>
> 🔴 **`User-agent: *` に対する `Disallow: /` —— すなわち全クローラ・全パスの拒否である。ClaudeBot も当然含まれる。**
> 🔒 **Akio の Phase 16 裁定（2026-08-06）により `robots.txt` は binding。したがって本調査は生産者ドメイン上のページを 1 枚も取得していない。**
> 🔴 **これは「資料が無い」のではない。資料は**確実に存在する**。実測で 35 本の PDF がドメイン上に存在したことが分かっており、その中には
> `FR SC13.pdf` / `FR_7_SC14.pdf` / `GB FT SC11.pdf`（＝ Spécial Club のフィッシュ・テクニック）や
> `Certificat HVE Niveau 3 2015 Champagne Gaston Chiquet.pdf` まで含まれる。**
> 🔴 **本ドシエが 70% に届かない原因は、ただ 1 点、この `Disallow: /` である。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— 🔴 **本書では 0 件。1 件も無い。`robots.txt` により取得が禁じられているため**
> `🏛` **公的登録簿／規制一次資料** —— **INSEE-SIRENE（`recherche-entreprises.api.gouv.fr`）／Agence Bio opendata／
>    INAO 公式 cahier des charges PDF（`extranet.inao.gouv.fr`）／DGFiP-Etalab 地籍 lieux-dits（`cadastre.data.gouv.fr`）／
>    IGN apicarto 地籍 parcelle API／geo.api.gouv.fr／Verisign RDAP**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料** —— 🔴 **本書では 0 件。**
>    ⚠️ **Club Trésors de Champagne の会員プロフィールは「生産者提供と思われる」が、著作を立証できないため `📄` に格上げしていない**
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**（Club Trésors 由来のものはすべてここ）
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: 🔴 **無し（生産者ドメインは `Disallow: /`）**
> 代替経路: **INSEE-SIRENE ／ INAO cahier des charges AOC Champagne ／ 地籍 lieux-dits ／ Agence Bio ／
> Club Trésors de Champagne 公式サイト（`clubtresorsdechampagne.com`・`robots.txt` は `Allow: /`）**
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— `Vauzelle` は実在する。フランス公式地籍の小字（lieu-dit）であり、しかも Aÿ にある。**
> 🏛 🔴 **DGFiP-Etalab 地籍の lieux-dits データ（`cadastre-51030-lieux_dits.json.gz`, 373 件を全列挙）に
> `VAUZELLE` ／ `VAUZELLE  TERME` ／ `VAUZELLE   CROHAU` の 3 件が実在する。commune コードは `51030`。**
> 🏛 **`geo.api.gouv.fr/communes/51030` → `Aÿ-Champagne`（郵便番号 51150・51160、人口 5,103）。**
> 🏛 🔴 **`VAUZELLE  TERME` のポリゴン重心（`3.97688, 49.063897`）を IGN apicarto の地籍 parcelle API に投げると
> `{"nom_com":"Aÿ-Champagne","code_insee":"51030","section":"0B","numero":"1780","idu":"510300000B1780","contenance":7550}` が返る。**
> 🔴 **さらに隣接する 3 つの旧コミューヌの lieux-dits を全列挙して `VAUZEL` を機械検索した結果、**
> **Dizy（`51210`, 43 件）0 件 ／ Mareuil-sur-Aÿ（`51353`, 22 件）0 件 ／ Bisseuil（`51065`, 56 件）0 件。**
> → 🔴 **`Vauzelle Terme` は Aÿ 本体の小字であって、Dizy でも Mareuil でも Bisseuil でもない。**
> → §Location・§Important Cuvées 行 3
>
> 🔴 **本ドシエ最大の収穫 ② —— メニューの `Grand Cru` と `Premier Cru` の食い違いは、法的に正しい。**
> 🏛 🔴 **INAO の AOC Champagne cahier des charges（実 PDF・`%PDF-` マジックバイト確認済）第 I 章 II 項を逐語で取得した。**
> 🏛 **b) 「grand cru」と「premier cru」の両方を名乗れるコミューヌ（マルヌ県、17 村）：
> **Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger,
> Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.**
> 🏛 **c) 「premier cru」のみを名乗れるコミューヌ（42 村）：… **Cumières, Dizy, Ecueil, Etrechy, Grauves, Hautvillers**,
> … **Mareuil-sur-Ay** …**
> 🔴 **したがって： Aÿ = Grand Cru ／ Dizy = Premier Cru ／ Hautvillers = Premier Cru ／ Mareuil-sur-Aÿ = Premier Cru。**
> 🔴 🏛 **そして決定的なのは、cru の表示が「生産者の所在地」ではなく「ブドウを収穫したコミューヌ」に紐づくことである。**
> **Gaston Chiquet の本拠は Dizy（Premier Cru）だが、Aÿ 産のブドウで造った酒は `Grand Cru` を名乗ってよい。**
> → 🔴 **OBP の 3 行が「2 行が Premier Cru・1 行（Vauzelle）が Grand Cru」であることは、矛盾ではなく整合である。**
> → §Location・§Canonical Conflict ②
>
> 🔴 **本ドシエ最大の収穫 ③ —— `CDX-21`（Spécial Club 問題）の**反例**が取れた。Chiquet は Club の現会員である。**
> ⚠️ 🔴 **Club Trésors de Champagne 公式サイトの会員名簿（`/le-club-tresors-de-champagne/les-vignerons-du-club/`）を全文取得し、
> 25 会員を全列挙した。その中に `Champagne Gaston CHIQUET  Dizy` が実在する。**
> 🔴 **Batch 10 の Famille Moussé は名簿に**居なかった**。Chiquet は**居る**。同じ `CDX-21` の両側が揃った。**
> ⚠️ 🔴 **かつ Club 自身が `Spécial Club` を「**label**」と呼び、「**Exclusivement réservée à ses membres**」と定義している。
> すなわちこれは**生産者のキュヴェ名ではなく、25 者が共有する集団的ラベル**である。`CDX-21` は反例が出ても崩れない。**
> → §Important Cuvées・§Canonical Conflict ③
>
> 🔴 **本ドシエ最大の欠落 —— 行 1（2016）と行 2（2015）が何のワインなのか、確定できない。しかも「2015 と 2016 で事情が違う」。**
> 🔴 **`label = null` の 2 行について候補集合を組んだ結果、**
> **2015 は候補 1 件に絞れる可能性があるが、2016 は少なくとも 2 件ある。**
> 🔴 **生産者は `Or Premier Cru` という別のミレジメを持っており、その名称は**メニューの印字 `Premier Cru Brut` により近い**。
> そして `Or Premier Cru 2016` の存在は確認できるのに、`Spécial Club 2016` は確認できない。**
> → 🔴 **ブリーフの指示どおり、候補集合が 1 でない以上、本書はワイン名を指定しない。** → §Important Cuvées 行 1・行 2

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Gaston Chiquet`**（3 行とも同一） |
| **Canonical Name** | 🔍 **`Gaston Chiquet`**（canonical 1 レコード） |
| 🔴 **法人名** | 🏛 🔴 **`CHAMPAGNE GASTON CHIQUET`（SIREN `304879315` / SIRET `30487931500014`）**<br>🏛 **INSEE-SIRENE：法形態コード `5710` = **SAS**（société par actions simplifiée）／`912 AVENUE DU GENERAL LECLERC 51530 DIZY`／設立 `1975-01-01`／活動開始 `2008-01-01`／主要活動 `01.21Z`（ブドウ栽培）／状態 `A`（活動中）／事業所 **1 件のみ**／従業員規模区分 `11`（2023 年）／IDCC `7024`（シャンパーニュ地方農業）／座標 `49.068761, 3.965362`**<br>⚠️ 🔴 **`liste_id_bio` は `null`** —— §Farming |
| 🔴 **代表者** | 🏛 🔴 **`CHIQUET NICOLAS GASTON MICHEL MARIE`（1965 年 12 月生）—— `Président de SAS`。SIRENE の `dirigeants` に**この 1 名のみ**。RNE 更新 `2024-07-10`**<br>⚠️ **Club Trésors の会員プロフィールは「**Antoine et Nicolas Chiquet assurent aujourd'hui la continuité**」と 2 名を挙げる。🔴 SIRENE 上の役員は Nicolas 1 名であり、Antoine は SAS の役員として登記されていない** |
| 🔴 **関連法人（本ドシエ固有の発見）** | 🏛 🔴 **`GFA DE VAUZELLE`（SIREN `428095996` / SIRET `42809599600016`）**<br>🏛 **`890 AVENUE DU GENERAL LECLERC 51530 DIZY` —— 蔵の `912` 番地の**隣**。設立 `1999-11-15`。法形態 `6534` = **GFA**（groupement foncier agricole ＝ 農地保有組合）。NAF `68.20B`（不動産賃貸）**<br>🔴 **`Gérant` は `CHIQUET NICOLAS`（1965-12）—— `CHAMPAGNE GASTON CHIQUET` の président と生年まで一致する同一人物である**<br>🔴 **`Associé indéfiniment responsable` に Chiquet 姓が 11 名（Antoine 1958 / Christophe 1955 / Julien 1980 / Pierre 1982 / Raphaël Gaston 1984 / Marion 1985 / Clémence 1990 / Zoé 1991 / Olga 2005 ほか）**<br>→ 🔴 **公的登記の上で「Vauzelle」は Chiquet 一族の**農地保有法人の名**である。キュヴェ名の証明ではないが、`Vauzelle` と一族の結びつきは 🏛 で確定する** |
| 🔴 **ラベル上のブランド名** | ❓ 🔴 **未確認。**🔴 **本調査は公式ボトルショットを 1 枚も読めていない。**`robots.txt` が全パスを拒否しており、生産者ドメイン上の画像も取得していない<br>🔴 **Batch 15（Rodez）・Batch 16（Geoffroy）で決定打となった「ラベル実読」が、本件では原理的に実行不能である** → Open Questions 1 |
| **Aliases** | 🔍 **`Gaston Chiquet`**（OBP 印字・canonical）／🏛 **`CHAMPAGNE GASTON CHIQUET`**（登記）／⚠️ **`Champagne Gaston CHIQUET`**（Club Trésors 名簿の表記） |
| 🔴 **所在** | 🏛 🔴 **`912 Avenue du Général Leclerc, 51530 Dizy, France`**<br>⚠️ **Club Trésors 会員頁も同一表記 ＋ `info@gastonchiquet.com` ＋ `+33 (0)3 26 55 22 02`**<br>🔴 **番地・郵便番号・コミューヌが 🏛 SIRENE と ⚠️ Club Trésors の 2 経路で完全一致する** |
| ⚠️ **創業** | ⚠️ 🔴 **「Maison fondée en 1935」（Club Trésors 会員頁）。**⚠️ **SIRENE の `date_creation` は `1975-01-01` であり、これは**現法人 SAS の登記日**であって創業年ではない。両者は矛盾しない**<br>⚠️ **同頁の沿革：`1746` 年に Nicolas Chiquet が最初の樹を植え、`1919` 年に Fernand & Gaston Chiquet がブドウを自家シャンパーニュ化して販売開始、`1935` 年に **Gaston Chiquet ブランドが登場**、その後 Aÿ と Hautvillers に畑を広げた**<br>🔴 ⚠️ **これらはすべて第三者ドメイン（Club Trésors）の記述であり、生産者著作を立証できない。本書は `⚠️` を外さない** |
| 🔴 **canonical id** | 🔍 🔴 **`chiquet-special-club-2015`（1 件のみ）** |
| 🏛 **ドメイン** | 🏛 **`GASTONCHIQUET.COM` —— Verisign RDAP：登録 `2001-10-19`／満了 `2026-10-19`／最終更新 `2025-10-14`／レジストラ `NordNet SA`（仏 ISP）／NS `SERV1.CELUGA.FR`・`SERV5.CELUGA.FR`・`WEB2.CELUGA.FR`（仏ホスティング）**<br>🔴 **25 年の継続登録。フランスのレジストラ・フランスの NS・フランスのホスト。なりすまし用の新規ドメインではない**<br>✅ **DNS 解決しなかった候補：`gastonchiquet.com`（apex・`www` のみ生存）／`gaston-chiquet.com` ／ `www.gaston-chiquet.com` ／ `champagne-gaston-chiquet.com` ／ `gastonchiquet.fr`** |

---

## Overview

🏛 **フランス、シャンパーニュ、マルヌ県ディジー（Dizy, 51530）。ヴァレ・ド・ラ・マルヌ。
法人は `CHAMPAGNE GASTON CHIQUET`（SAS、SIREN 304879315）、代表は Nicolas Chiquet（1965 年生）。**

🔴 **本節は、通常なら生産者の自己規定（Rodez の「3 logiques」のような）を置く場所である。本件にはそれが無い。**
🔴 **生産者は自社サイトを持ち、そこに仏・英・伊の 3 言語でキュヴェ体系を掲載しているが、`robots.txt` によって読むことを禁じられている。**

⚠️ **代わりに置けるのは、Club Trésors de Champagne の会員プロフィールに載る数字だけである（すべて `⚠️`）：**

| 項目 | ⚠️ Club Trésors 会員頁の記載 |
|---|---|
| **Terroirs** | 🔴 **`Hautvillers (1e Cru)` / `Dizy (1e Cru)` / `Aÿ (Grand Cru)` / `Mareuil-Sur-Aÿ (1e Cru)` / `Crugny` / `Nanteuil-La-Foret`** |
| **Surface viticole** | **`23 hectares`** |
| **Encépagement** | 🔴 **`50% Chardonnay` / `20% Pinot Noir` / `30% Meunier`** |
| **Style de la Maison** | **`La mise en valeur du terroir`** |

🔴 **この 3 行だけで、canonical の記述との差がすでに 2 つ見える：**
🔴 **① 蔵の作付は Chardonnay が最大（50%）で、Meunier が Pinot Noir より多い（30% > 20%）。**
🔴 **② 蔵は 6 コミューヌに畑を持つ。canonical の `subregion: "Dizy Premier Cru"` は蔵の本拠地であって、酒の出所ではない。**
→ §Canonical Conflict ④

🏛 **付随して確定した規制事実：Club が挙げる 6 コミューヌのうち、`Crugny` と `Nanteuil-la-Forêt` は
INAO の cahier des charges の grand cru リストにも premier cru リストにも**一切現れない**（両文字列とも全文 0 件）。**
🔴 **すなわち蔵の 23 ha は「grand cru 1 村 ＋ premier cru 3 村 ＋ 無格付 2 村」に散っている。**

🔍 **THÉSEUS における状態：OBP 3 行に対し canonical 1 レコード。producer は `exact` で解決済、cuvée は 3 行とも `unresolved`・`confidence 0.0`。**

---

## History

⚠️ 🔴 **前置き。本節は生産者資料をまったく使えていないため、構造的に薄い。**
🔴 **年つきで言えることは、公的登記から取れる 3 点と、Club Trésors の沿革記述（`⚠️`）だけである。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| ⚠️ **1746** | **「**les origines de la maison prennent leurs racines en 1746 lorsque Nicolas Chiquet planta son premier cep de vigne**」** | ⚠️ **Club Trésors 会員頁。生産者著作は立証できない** |
| ⚠️ **1919** | **「**Fernand & Gaston Chiquet prendront l'initiative de conserver leur raisin, de le champagniser et de le commercialiser**」** —— ブドウ売りから自家元詰めへの転換 | ⚠️ 同上 |
| ⚠️ 🔴 **1935** | 🔴 **「**La marque Gaston Chiquet apparaitra alors en 1935**」—— ブランド `Gaston Chiquet` の登場年。以後 Aÿ と Hautvillers に畑を拡張** | ⚠️ 同上（会員頁の見出しも `Maison fondée en 1935`） |
| **1971** | ⚠️ **Club Trésors de Champagne 創設年。Club の œnothèque が保管する最古の Spécial Club が 1971 年（＝協会最初のミレジム）** | ⚠️ **Club Trésors `/qui-sommes-nous/`。**🔴 **Chiquet の初 Spécial Club が何年かは不明** |
| 🏛 **1975-01-01** | 🏛 **`CHAMPAGNE GASTON CHIQUET` の法人登記日（SIRENE `date_creation`）。法形態 SAS（`5710`）** | 🏛 **INSEE-SIRENE** |
| 🏛 **1999-11-15** | 🏛 🔴 **`GFA DE VAUZELLE`（農地保有組合）の設立。Dizy 890 番地。gérant は Nicolas Chiquet** | 🏛 **INSEE-SIRENE** |
| 🏛 **2001-10-19** | 🏛 **`gastonchiquet.com` の初回登録** | 🏛 **Verisign RDAP** |
| 🏛 **2008-01-01** | 🏛 **SIRENE の `date_debut_activite`（現事業所の活動開始日）** | 🏛 **INSEE-SIRENE** |
| ⚠️ **2015** | ⚠️ 🔴 **`Certificat HVE Niveau 3 2015 Champagne Gaston Chiquet.pdf` と `Certificat VDC 2015 Champagne Gaston Chiquet .pdf` が生産者ドメイン上に存在した**（2021-04-17 に索引）<br>🔴 ⚠️ **これは**ファイル名**の観測であって、証書本体は読んでいない（`Disallow: /`）。ファイル名は証書ではない** | ⚠️ **Internet Archive CDX のメタデータのみ** → §Farming |

❓ **公式に無い / 取得できていない**: 世代数、現当主の就任年、畑の取得史、初 Spécial Club のヴィンテージ、
Club Trésors への入会年、醸造設備の更新史、受賞歴。

---

## Location

| | |
|---|---|
| **Country** | **France**（Champagne, Marne） |
| **Region** | **Champagne** ／ **Vallée de la Marne**（⚠️ Club Trésors は Chiquet を `Nos vignerons de la Vallée de la Marne` に分類） |
| 🔴 **本拠コミューヌ** | 🏛 🔴 **`Dizy`（INSEE `51210`、郵便番号 51530）。座標 `49.068761, 3.965362`**（SIRENE 事業所） |
| 🔴 **本拠の cru 格付** | 🏛 🔴 **`Premier Cru`。**INAO cahier des charges 第 I 章 II-c の 42 村リストに `Dizy` が明記される。**🔴 grand cru リスト（17 村）には無い** |
| 🔴 ⚠️ **保有テロワール** | ⚠️ 🔴 **6 コミューヌ ——`Hautvillers`・`Dizy`・`Aÿ`・`Mareuil-sur-Aÿ`・`Crugny`・`Nanteuil-la-Forêt`**（Club Trésors 会員頁）<br>🏛 **各村の法的地位を INAO 条文で個別に照合した：**<br>🏛 **`Aÿ` = **grand cru ＋ premier cru** 可（II-b の 17 村）**<br>🏛 **`Dizy` / `Hautvillers` / `Mareuil-sur-Ay` = **premier cru のみ**可（II-c の 42 村）**<br>🏛 🔴 **`Crugny` / `Nanteuil-la-Forêt` = **どちらのリストにも無い**（両文字列とも CDC 全文 0 件）→ cru 表示不可** |
| 🔴 **面積** | ⚠️ **`23 hectares`**（Club Trésors 会員頁）<br>🔴 ⚠️ **生産者自身の数字ではない。村ごとの内訳・区画数・樹齢・植栽密度はいずれも不明** |
| 🔴 **`Vauzelle Terme` の地理的同定** | 🏛 🔴 **本ドシエで最も強い 1 件。**<br>🏛 **DGFiP-Etalab 地籍 lieux-dits（`cadastre-51030-lieux_dits.json.gz`）に `VAUZELLE  TERME` が実在。commune `51030`**<br>🏛 **`geo.api.gouv.fr/communes/51030` → `Aÿ-Champagne`**<br>🏛 **重心 `3.97688, 49.063897` を IGN apicarto 地籍 parcelle API に投げた結果：`nom_com: "Aÿ-Champagne"` / `code_insee: 51030` / section `0B` / numéro `1780` / `idu: 510300000B1780` / `contenance: 7550`（㎡）**<br>🏛 🔴 **近隣 3 コミューヌの lieux-dits を全列挙して `VAUZEL` を機械検索：Dizy（`51210`, 43 件）**0**／Mareuil-sur-Aÿ（`51353`, 22 件）**0**／Bisseuil（`51065`, 56 件）**0****<br>🔴 **Mareuil-sur-Aÿ と Bisseuil は commune déléguée として**独自の lieux-dits ファイルを持つ**ため、`51030` のファイル（373 件）は Aÿ 本体を指す。したがって `Vauzelle Terme` は Aÿ 本体の小字である**<br>🏛 **同ファイルには `VAUZELLE`（単独）と `VAUZELLE   CROHAU` も存在する。⚠️ 3 つのうちどれが当該ワインの区画かは未確定** |
| 🔴 🏛 **cru 表示は「所在地」ではなく「収穫地」に紐づく** | 🏛 🔴 **CDC 逐語：「**Le nom de la commune peut être associé à « Premier Cru » et « Grand Cru » … pour les vins issus de raisins récoltés sur le territoire des communes suivantes**」**<br>🔴 **したがって Dizy 本拠の Chiquet が Aÿ 産の酒に `Grand Cru` を付すのは合法である。OBP 3 行の rank の割れは矛盾ではない** |
| 🔴 🏛 **小字（lieu-dit）表示の法的条件** | 🏛 🔴 **CDC 逐語：「**L'étiquetage … peut préciser le nom d'une unité géographique plus petite … qu'il s'agisse du nom d'un **lieu-dit cadastré** ou … une commune. … L'indication d'un lieu-dit n'est autorisée que si **Tous les raisins mis en œuvre pour l'élaboration des vins de base sont des raisins provenant de la commune ou du lieu-dit considéré**.**」**<br>🔴 **すなわち `Vauzelle` をラベルに載せるには、ベースワインのブドウが**全量その小字（またはその村）由来**でなければならない。`Vauzelle Terme` は地籍に登録された lieu-dit なので、この規定の適用対象である**<br>🔴 **かつ Aÿ 100% であることが `Grand Cru` の条件でもある。2 つの条件は同じ方向を向く** |
| 🔴 **土壌・標高・向き** | ❓ 🔴 **一切不明。**生産者資料が読めないため、区画の地質・標高・斜面方位を記述する材料が 0 である |

❓ **公式に無い / 取得できていない**: 村ごとの ha 内訳、区画名と面積、樹齢、台木、植栽密度、土壌、標高、方位、
`Vauzelle` 名のワインが 3 つの Vauzelle 系小字のどれ（あるいは複数）を指すか。

---

## Farming

### 🔴 有機認証は「無い」。これは推測ではなく、4 経路の実測と 3 つの positive control で証明した。

🏛 **① Agence Bio opendata —— 事業者名検索**

| クエリ | 結果 |
|---|---|
| `opendata.agencebio.org/api/gouv/operateurs/?q=chiquet&nb=50` | 🔴 **`nbTotal = 2`。返ってきたのは `JEAN HERVE CHIQUET`（OEUILLY / numeroBio 63766 / SIRET 82853275400029）と `LAURENT CHIQUET`（CHAMPILLON / numeroBio 63787 / SIRET 82840624900023）の 2 件だけ。**🔴 **`CHAMPAGNE GASTON CHIQUET` は含まれない** |
| `?siret=30487931500014`（蔵の SIRET を直接指定） | 🔴 **`nbTotal = 0`, `items = []`** |

⚠️ 🔴 **positive control ①（クエリ経路が生きていることの証明）**
🔴 **`q=chiquet` は**同姓の別事業者を 2 件返している**。クエリは機能している。**
🔴 **しかもこの 2 件は Batch 16 の Geoffroy と同型のパターンを示す：**
**`JEAN HERVE CHIQUET` = `datePremierEngagement 2024-07-01` / `etatCertification ARRETEE` / `dateArret 2025-09-08`**
**`LAURENT CHIQUET` = `datePremierEngagement 2024-07-02` / `etatCertification ARRETEE` / `dateArret 2025-09-08`**
⚠️ **いずれも 2024 年 7 月に関与を開始し、2025 年 9 月 8 日に**同日で終了**している。両者とも別生産者であり、本件とは無関係だが、
`ARRETEE` が例外でないことを示す実例として記録する。**

⚠️ 🔴 **positive control ②（地理経路が生きていることの証明）**
🔴 **`?q=dizy&nb=50` → `nbTotal = 8`。うち Dizy 所在の実例として `CHAMPAGNE JACQUESSON ET FILS`（DIZY / `datePremierEngagement 2010-09-01`）と
`CHAMPAGNE LANSON`（Dizy + REIMS / `2011-04-11`）、`COUTELAS ET FILS`（DIZY / `2022-09-07`）が返る。**
🔴 **すなわち「Dizy のシャンパーニュ生産者」は Agence Bio に確かに登録されうる。Gaston Chiquet だけが居ない。**

⚠️ **positive control ③（規模）**
**`?q=champagne&departements=51&nb=5` → `nbTotal = 208`。マルヌ県の「champagne」該当事業者が 208 件存在する母集団の中で、当該 SIRET は 0 件である。**

🏛 **② INSEE-SIRENE の独立ルート**
🔴 **`CHAMPAGNE GASTON CHIQUET` の事業所レコードの `liste_id_bio` は `null`。**
🔴 **これは Agence Bio とは別系統の相互参照フィールドであり（Rodez では `liste_id_bio [113621]` が入っていた）、独立した第 4 の否定である。**

### 🔴 したがって OBP 3 本への当てはめ

| ボトル | 有機の位置づけ |
|---|---|
| 🔴 **2015（行 2）** | 🔴 **有機認証の対象外。**Agence Bio に事業者登録が存在しない以上、転換中ですらない |
| 🔴 **2016（行 1）** | 🔴 **同上** |
| 🔴 **2017（行 3・Vauzelle）** | 🔴 **同上** |

🔴 **3 本すべてについて言えること：「この蔵は有機認証を受けていません」。**
🔴 **これは 2015 / 2016 / 2017 を個別に検討した結果ではなく、**そもそも登録が存在しない**という、より強い形の否定である。**
⚠️ 🔴 **ただし「有機認証が無い」は「有機的に栽培していない」ではない。実践については何も言えない。**

### ⚠️ HVE と VDC —— ファイル名だけが観測でき、中身は読めない

⚠️ 🔴 **Internet Archive の CDX 索引（メタデータのみ）に、生産者ドメイン上の次の 2 本の PDF が記録されている：**
- **`https://www.gastonchiquet.com/Media/Contenu/Certificat/Certificat%20HVE%20Niveau%203%202015%20Champagne%20Gaston%20Chiquet.pdf`**（`application/pdf`, 200, 索引 2021-04-17）
- **`https://www.gastonchiquet.com/Media/Contenu/Certificat/Certificat%20VDC%202015%20Champagne%20Gaston%20Chiquet%20.pdf`**（`application/pdf`, 200, 索引 2021-04-17）

🔴 **`VDC` は Viticulture Durable en Champagne、`HVE Niveau 3` は Haute Valeur Environnementale の第 3 段階を指す語である。**
🔴 ⚠️ **しかし本書はこれを認証の証拠として扱わない。理由は 2 つ：**
🔴 **① 本体を読んでいない（`Disallow: /`）。ファイル名は証書ではない。有効期間も証書番号も、そもそも当該事業者のものかも確認していない。**
🔴 **② HVE と VDC の公的受認事業者登録簿に本調査は到達していない。第三者検証の経路が無い。**
→ 🔴 **「2015 年時点で HVE Niveau 3 と VDC の証書 PDF を自社サイトに掲載していた形跡がある」までしか言わない。** → Open Questions 3

❓ **公式に無い / 取得できていない**: 栽培方法、除草剤・農薬の方針、耕起、被覆作物、収量、剪定、
Demeter・Ecocert・Terra Vitis の有無、HVE / VDC の有効期間と証書番号。

---

## Winemaking

🔴 **本節は、本ドシエで最も深刻に空白である。**
🔴 **生産者は per-cuvée のフィッシュ・テクニック（技術資料）を PDF で**確かに公表している**。実測で 35 本の PDF が
生産者ドメイン上に存在したことが CDX 索引で分かっている。そのすべてが `Disallow: /` の内側にある。**

⚠️ 🔴 **観測できた技術資料 PDF のファイル名（メタデータのみ。中身は 1 本も読んでいない）**

| ファイル名 | 読み取れること |
|---|---|
| 🔴 **`FR SC13.pdf` ／ `FR_7_SC14.pdf` ／ `GB FT SC11.pdf` ／ `IT FT SC09.pdf`** | 🔴 **`SC` = Spécial Club。**仏・英・伊の 3 言語版が存在し、**09 / 11 / 13 / 14** の 4 ヴィンテージ分が索引されている<br>🔴 ⚠️ **`SC15` / `SC16` / `SC17` は索引に存在しない。**⚠️ **ただし CDX の収録は網羅的でなく、これは不在の証明ではない** |
| **`FR OR09.pdf` ／ `FR OR10.pdf` ／ `FR_6_OR16.pdf` ／ `GB FT OR08.pdf`** | **`OR` = Cuvée Or（Or Premier Cru）。08 / 09 / 10 / 16 の 4 年分** |
| **`FR BB base 2014.pdf` ／ `FR_4_BB_base_2017.pdf` ／ `GB BB base 2014.pdf` ／ `FT BBAY_en_base2011.pdf`** | **`BB` / `BBAY` = Blanc de Blancs（d'Aÿ）。`base YYYY` 表記 ＝ **NV のベース年**を明示する流儀** |
| **`FR INSOLENT base 2016.pdf` ／ `GB IN base 2015.pdf` ／ `GB 2 IN.pdf`** | **`IN` = Insolent** |
| **`FR TR Base 2014.pdf` ／ `EN_2_TR_Base_2020.pdf` ／ `IT TR base 2014.pdf`** | **`TR` = Tradition** |
| **`FT RESERVE.pdf` ／ `GB FT REM08.pdf` ／ `IT RE08 RE08.pdf`** | **`RE` / `REM` = Réserve 系** |
| **`FR RO Base 2016 160619.pdf` ／ `GB RO base 2016 160619.pdf`** | **`RO` = Rosé** |
| **`FR FT CR.pdf` ／ `GB FT CR.pdf` ／ `IT FT CR.pdf`** | **`CR` = Cuvée de Réserve** |
| 🔴 **`Vauzelle` を含む PDF** | 🔴 **0 件**（下記の全 URL 走査による） |

🔴 **したがって本書はドザージュ・デゴルジュマン・アッサンブラージュ・熟成期間・圧搾・発酵容器・マロラクティックの
いずれについても、いかなるヴィンテージについても、1 語も書けない。**
🔴 **「取得できなかった」のではなく「取得することが禁じられている」。区別は重要である。** → Open Questions 2

⚠️ 🔴 **唯一、Club Trésors の会員頁の商品リストから読める断片（`⚠️`・生産者著作ではない）：**

| Club Trésors 会員頁の商品表記 | 読み取れること |
|---|---|
| 🔴 **`Special Club Extra-Brut Champagne d'Assemblage 2015`** | 🔴 **① スタイルが **`Extra-Brut`**（canonical は `Brut — 6 g/L`）② 種別が **`Champagne d'Assemblage`**（＝複数品種のアッサンブラージュ。Blanc de Blancs でも Blanc de Noirs でもない）③ ヴィンテージ **2015**** |
| **`Or Premier Cru Brut Champagne d'Assemblage 2018`** | 🔴 **`Or Premier Cru` という**別のミレジメ**が存在し、その名称に `Premier Cru` が含まれる** |
| **`Blanc de Blancs d'Aÿ Extra-Brut Champagne Blanc de Blancs`** | 🔴 **Aÿ（Grand Cru 村）に植わる Chardonnay の Blanc de Blancs が実在する。ブリーフの示唆どおり** |
| **`Réserve Blanc de Blancs d'Aÿ Magnum Brut Champagne Blanc de Blancs 2014`** | **マグナム限定のミレジメ Blanc de Blancs d'Aÿ** |
| **`Tradition Extra-Brut` / `Cuvée de Réserve Brut` / `Insolent Brut` / `Rosé Brut`** | **NV 系 4 種** |

🔴 ⚠️ **この一覧は Club のブティック（＝小売）の商品表記である。生産者著作ではなく、事実の出典として使ってはならない。
本書はこれを「canonical の値と食い違う第三者記述が存在する」という**矛盾の記録**としてのみ用いる。** → §Canonical Conflict ④

🏛 **参考（規制側から言えること）**
🏛 **AOC Champagne の CDC 逐語：「**Les vins susceptibles d'être présentés avec l'indication du millésime (millésimés)
ne sont mis en marché … qu'à l'issue d'une période d'élevage de **trente-six mois minimum** à compter de la date du tirage en bouteille.**」**
🔴 **すなわちミレジメは瓶内二次発酵開始から最低 36 か月の熟成が法定である。**
⚠️ 🔴 **canonical の `5+ years sur lie` は法定最低（3 年）を上回る主張だが、生産者由来の裏づけは無い。** → §Canonical Conflict ④

---

## Style

⚠️ 🔴 **本節は書けない。**
🔴 **生産者のテイスティングノートは、存在するとしても `Disallow: /` の内側にある。**
🔴 **第三者（評論家・輸入元・小売）の評で埋めることは `official sources only` に反する。本書は埋めない。**

⚠️ **蔵の様式について言えるのは、Club Trésors 会員頁が掲げる 1 行だけである（`⚠️`）：**
⚠️ **`Style de la Maison : La mise en valeur du terroir`（テロワールを引き立たせること）。**
🔴 **これは標語であって味の記述ではない。卓上でこれを「味の説明」として使ってはならない。**

⚠️ 🔴 **蔵の様式を推し量る唯一の構造的手がかりは encépagement である（`⚠️` Club Trésors）：**
🔴 **`50% Chardonnay / 20% Pinot Noir / 30% Meunier`。**
🔴 **シャンパーニュ全体の平均が Meunier 約 3 割・Chardonnay 約 3 割であることを踏まえると、この蔵は**Chardonnay に大きく傾いている**。**
🔴 **ただしこれは畑の作付比率であって、`Spécial Club` 1 本のセパージュではない。**
🔴 **canonical は `Spécial Club 2015` を `Chardonnay 50% / Pinot Noir 50%` と書くが、Meunier 3 割を持つ蔵で
Meunier ゼロのアッサンブラージュを組んだという主張には、生産者由来の裏づけが 1 つも無い。** → §Canonical Conflict ④

⚠️ **2015 / 2016 / 2017 の作柄** —— ❓ **生産者由来の言明を 1 件も取得していない。本書は書かない。**

---

## Important Cuvées

### 🔴 まず `Spécial Club` とは何かを、その語の**所有者**の資料で決着させる

⚠️ 🔴 **`Spécial Club` は生産者のキュヴェ名ではない。Club Trésors de Champagne（1971 年創設）が所有し、
25 名の会員だけが使える集団的ラベルである。以下はすべて Club 公式サイトの逐語（`⚠️`：Club は生産者ではないため）。**

| 論点 | Club Trésors 自身の記述 |
|---|---|
| **語の位置づけ** | **「**Le CLUB est reconnu pour la signature d'une cuvée de prestige unique millésimée : la Spécial Club.**」**<br>🔴 **Club はこれを「**ce « label »**」と鉤括弧つきで呼ぶ。キュヴェ名ではなく**ラベル（認定）**である** |
| 🔴 **排他性** | 🔴 **「**Exclusivement réservée à ses membres**」—— 会員以外は名乗れない** |
| 🔴 **常にミレジメ** | 🔴 **「**une cuvée de prestige unique **millésimée**」 —— NV の Spécial Club は制度上存在しない** |
| 🔴 **認定手続き** | 🔴 **「**chaque vigneron doit soumettre son millésime à partir d'un cahier des charges très strict … La demande fait l'objet de **deux dégustations à l'aveugle par un jury de 5 œnologues**. La qualité de la cuvée dégustée doit être **validée unanimement** pour se qualifier à devenir Special Club.**」**<br>🔴 **5 名の醸造士による**盲目試飲 2 回**・**全員一致**が要件** |
| 🔴 **物理的な識別子** | 🔴 **「**Unique et reconnaissable grâce à la **forme unique de sa bouteille épaulée** du blason/label du Club**」**<br>🔴 **専用の「いかり肩」ボトル形状 ＋ Club の紋章。すなわち**ボトルを見れば分かる**** |
| **会員数** | **25 名（`Clubmen and women`）** |
| **最古のミレジム** | **1971 年（協会の œnothèque が保管する最古）** |
| 🏛 **事務局** | 🏛 **`contactclub@sgv-champagne.fr` —— **SGV（Syndicat Général des Vignerons de la Champagne）**が事務局を務める**<br>🔴 ⚠️ **canonical は `obp_note` / `obp_note_en` で「**SGC**の厳しい品質審査」「**the SGC's** rigorous quality review」と書くが、`SGC` という略号は Club の資料にも SGV のアドレスにも一切現れない** → §Canonical Conflict ④ |

⚠️ 🔴 **Chiquet は現会員である。**
🔴 **Club 公式の会員名簿（25 件全列挙）に `Champagne Gaston CHIQUET  Dizy` が実在する。**
🔴 **同名簿の他の会員（本 canonical と重なるもの）：`Paul BARA` Bouzy ／ `Pierre GIMONNET et Fils` Cuis ／
`Henri GOUTORBE` Aÿ ／ `Marc HEBRART` Mareuil-sur-Aÿ ／ `A. MARGAINE` Villers-Marmery ／ `José MICHEL` Moussy ／
`Roland CHAMPION` Chouilly ／ `VAZART-COQUART et Fils` Chouilly。**
🔴 **一方、canonical が `Special Club` を名前に持つと記録している `Mouzon-Leroux` / `Voirin-Jumel` / `Adrien Renoir` /
`Mousse Fils` は、現在の 25 名の名簿に**居ない**。** → §Canonical Conflict ③

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state` / `cuvee_state` / `vintage_state` が `unresolved`・`confidence 0.0`。`producer_state` のみ `exact`**）

**3 行に共通する事実**
🔍 🔴 **セクション `FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`（3 行とも同一）／`source_producer_raw` `Gaston Chiquet`／
`proposed_canonical_producer_id` `producer:gaston-chiquet`／`_collision_risk` `LOW`／`source_quality_flags` 空／
`proposed_canonical_cuvee` は 3 行とも `null`。**
🔍 **evidence は 3 行とも 2 行構成：`正規化トークン集合一致: 'Gaston Chiquet' ≡ 'Gaston Chiquet'` ＋
`'Gaston Chiquet' の canonical キュヴェ 1 件に一致無し: '<printed_rest>'`。**

🔴 **3 行に共通して言えること（生産者資料からは 0。公的資料からのみ）：**
🏛 **本拠は Dizy（Premier Cru）。蔵は Aÿ（Grand Cru）・Hautvillers・Mareuil-sur-Aÿ（ともに Premier Cru）にも畑を持つ（⚠️）。**
🏛 **cru の表示は収穫地に紐づくため、同じ蔵の酒で rank が割れるのは正常である。**
🔴 **有機認証は 3 本とも無い（Agence Bio に事業者登録なし）。**

---

#### 🔴 行 1 —— `obp-beverage-2026-08:cd2d9c3a8a`（`Premier Cru Brut` / VT **2016** / **$280**）

| | 結果 |
|---|---|
| 🔍 **`_parts`** | 🔴 **`label = null`**／`rank = "Premier Cru"`／`style = "brut"`／`printed_rest = "Premier Cru Brut"`／`appellation_display = "Brut"` |
| 🔴 **候補集合** | 🔴 **1 件に絞れない。**<br>🔴 **セクション見出しは `SPÉCIAL CLUB` だが、`Or Premier Cru` という別のミレジメが実在し、**その名称自体に `Premier Cru` が含まれる**。メニューの印字 `Premier Cru Brut` は、`Spécial Club` よりむしろ `Or Premier Cru` に近い**<br>⚠️ 🔴 **かつ CDX 索引には `vintages_or-premier-cru-2016_19.aspx`（2022-07-05 索引）が**存在する**一方、`special-club-2016` に相当する URL は**存在しない**。索引の網羅性は保証されないが、非対称は事実である**<br>🔴 **したがって候補集合 = { `Spécial Club 2016`（存在未確認）, `Or Premier Cru 2016`（URL 索引あり） } ≧ 2** |
| 🔴 **判定** | 🔴 **本書はワイン名を指定しない。**ブリーフの規定どおり、候補集合が 1 でないため名指しを拒否する |
| 🔍 **canonical** | 🔴 **対応レコード無し。**canonical の唯一の Chiquet レコードは 2015 年である |
| 🔴 **有機** | 🔴 **認証なし**（Agence Bio 登録が存在しない） |

#### 🔴 行 2 —— `obp-beverage-2026-08:4d3799ab66`（`Premier Cru Brut` / VT **2015** / **$265**）

| | 結果 |
|---|---|
| 🔍 **`_parts`** | 🔴 **`label = null`**／`rank = "Premier Cru"`／`style = "brut"`／`printed_rest = "Premier Cru Brut"` |
| 🔴 **候補集合** | 🔴 **1 件に絞れる**可能性**がある。**<br>⚠️ **CDX 索引に `fr/nos-millesimes_special-club-2015_10.aspx`（2023-05-21 索引）が存在する**<br>⚠️ **Club Trésors の会員頁が現行商品として `Special Club Extra-Brut Champagne d'Assemblage **2015**` を掲げている**<br>🔴 **一方 `Or Premier Cru` の索引は 2014 → 2016 と飛んでおり、**2015 年の Or は索引に無い**。`Réserve Blanc de Blancs d'Aÿ` も 2013 → 2014 で 2015 が無く、かつこちらは Aÿ = Grand Cru でマグナム限定である**<br>🔴 ⚠️ **しかし「索引に無い」は「存在しない」ではない。生産者の millésimé 全ラインナップを網羅的に列挙する手段が本調査には無い（`Disallow: /`）** |
| 🔴 **判定** | 🔴 **本書はワイン名を**指定しない**。**<br>🔴 **理由：候補集合の**閉じ方**を検証できていないからである。「2015 年の Premier Cru ミレジメは Spécial Club だけである」と言うには、生産者のラインナップを網羅する必要があり、それは禁じられている**<br>🔴 **ただし「canonical に同一生産者・同一ヴィンテージのレコードが存在する」ことは §Canonical Conflict ① で明示する** |
| 🔍 🔴 **canonical** | 🔴 **`chiquet-special-club-2015` が**同一生産者・同一ヴィンテージ**で存在する。にもかかわらず本行は `unresolved` / `0.0` である** → §Canonical Conflict ① |
| 🔴 **有機** | 🔴 **認証なし** |

#### 🔴 行 3 —— `obp-beverage-2026-08:fd39daad9b`（`'Vauzelle,' Grand Cru Brut` / VT **2017** / **$400**）

| | 結果 |
|---|---|
| 🔍 **`_parts`** | **`label = "Vauzelle"`**／🔴 **`rank = "Grand Cru"`**／`style = "brut"`／`printed_rest = "Grand Cru Brut"` |
| 🏛 🔴 **`Vauzelle` は地名として実在するか** | 🔴 **する。**🏛 **`VAUZELLE  TERME` は Aÿ-Champagne（`51030`）の登録済み地籍小字であり、parcelle `510300000B1780`（7,550 ㎡）が実在する。同ファイルには `VAUZELLE` 単独と `VAUZELLE   CROHAU` も登録されている** |
| 🏛 🔴 **`Grand Cru` は法的に成立するか** | 🔴 **する。**🏛 **`Ay` は INAO cahier des charges 第 I 章 II-b の 17 村（grand cru 可）に明記される。かつ CDC は cru 表示を**収穫地**に紐づける。Dizy 本拠の蔵が Aÿ 産の酒に `Grand Cru` を付すのは合法である** |
| 🏛 🔴 **`Vauzelle` を Chiquet に結びつける公的証拠** | 🏛 🔴 **ある。`GFA DE VAUZELLE`（SIREN `428095996`、1999-11-15 設立、`890 AVENUE DU GENERAL LECLERC 51530 DIZY`、法形態 GFA）の gérant は `CHIQUET NICOLAS`（1965-12）であり、`CHAMPAGNE GASTON CHIQUET` の président と生年まで一致する同一人物である。associés は Chiquet 姓 11 名**<br>🔴 **すなわち「Vauzelle」は Chiquet 一族の農地保有法人の名として公的に登記されている** |
| 🔴 ❓ **公式キュヴェ名は何か** | ❓ 🔴 **確定できない。**<br>🔴 **`Vauzelle` を含む生産者ページ・PDF は、CDX 索引の全 401 URL（2002〜2025）に対する機械検索で **0 件**。**<br>🔴 **Club Trésors の Chiquet 会員頁の商品 8 件にも `Vauzelle` は **0 件**。**<br>🔴 **canonical の 928 レコードの `Vauzelle` 部分一致は 1 件だが、それは `Dom Pérignon Rosé 2008` の `terroir_en` 本文（`Vauzelles (Aÿ)`）であって Chiquet ではない**<br>🔴 **メニューが `'Vauzelle,'` と引用符で括っていることから truncation の可能性があるが（正式名が `Vauzelle Terme` である可能性）、生産者資料を読めない以上、本書は**どちらとも決めない**** |
| ⚠️ 🔴 **Aÿ の Chardonnay 問題** | 🔴 **ブリーフの示唆は事実の側で裏づく：⚠️ Club Trésors の商品一覧に `Blanc de Blancs d'Aÿ`（Extra-Brut）と `Réserve Blanc de Blancs d'Aÿ Magnum`（2014）が実在する。すなわち蔵は Aÿ に Chardonnay を持つ**<br>❓ 🔴 **しかしそれが `Vauzelle` と同じワインかは**まったく不明**である。セパージュも不明。生産者資料が読めないため、本書は結びつけない** |
| 🔍 **canonical** | 🔴 **対応レコード無し** |
| 🔴 **有機** | 🔴 **認証なし** |

---

### ⚠️ 生産者のラインナップ（**すべて `⚠️`。生産者著作の資料は 1 件も使えていない**）

⚠️ 🔴 **以下は ① Club Trésors 会員頁の商品一覧（8 件）と ② Internet Archive CDX の**URL 文字列メタデータのみ**（本文は 1 頁も取得していない）
から機械的に構成したものである。生産者の現行ラインナップの網羅を主張しない。**

| 区分 | ⚠️ 観測されたキュヴェ | ⚠️ 観測されたヴィンテージ（CDX の URL 索引より） |
|---|---|---|
| 🔴 **Millésimé** | 🔴 **`Spécial Club`** | 🔴 **2007 / 2011 / 2013 / 2014 / **2015****（技術資料 PDF は `SC09` / `SC11` / `SC13` / `SC14`） |
| 🔴 **Millésimé** | 🔴 **`Or Premier Cru`**（旧称 `Or`） | 🔴 **2004 / 2005 / 2007 / 2008 / 2009 / 2010 / 2014 / **2016** / 2018** |
| **Millésimé** | **`Réserve Blanc de Blancs d'Aÿ`（マグナムのみ）** | **2005 / 2007 / 2008 / 2009 / 2012 / 2013 / 2014** |
| **NV** | **`Blanc de Blancs d'Aÿ` / `Cuvée de Réserve` / `Insolent` / `Rosé` / `Sélection` / `Tradition`** | **NV（技術資料は `base YYYY` 表記でベース年を明示する流儀）** |
| 🔴 **未観測** | 🔴 **`Vauzelle`** | 🔴 **CDX 全 401 URL・Club 商品 8 件のいずれにも 0 件** |

🔴 **この表から読める最重要の 1 点：蔵は millésimé を**少なくとも 3 系統**持つ。したがって `label = null` の行を
「Spécial Club に違いない」と読むことは、セクション見出しがそう言っていても、証拠として不足する。**

---

## Staff Notes

⚠️ ① 🔴 **この蔵については、造りの話を一切しない。**
🔴 **ドザージュ・デゴルジュマン・セパージュ・熟成期間を、どのヴィンテージについても言わない。**
**生産者は技術資料を公表しているが、我々はそれを読むことを許されていない。「造り手の資料をまだ取り寄せ中です」が正確である。**

⚠️ ② 🔴 **`Spécial Club` を「ガストン・シケのキュヴェ名」として説明しない。**
⚠️ **Club Trésors de Champagne（1971 年創設）の**25 会員だけが使える集団ラベル**である。**
🔴 **言ってよい：「シャンパーニュの 25 の造り手だけが名乗れる認定です。5 名の醸造士が 2 回の盲目試飲をして、全員一致で通らないと名乗れません。必ずミレジメで、専用のいかり肩のボトルに Club の紋章が入ります。」**
🔴 **これは Club 自身の記述であり、卓上でそのまま使える。**

⚠️ ③ 🔴🔴 **`Premier Cru Brut` の 2 本（2015 / 2016）が何なのか、我々はまだ確定していない。**
🔴 **メニューはセクション見出し `SPÉCIAL CLUB` に置いているが、この蔵には `Or Premier Cru` という**名前に Premier Cru を含む別のミレジメ**がある。**
🔴 **特に 2016 は `Or Premier Cru 2016` の存在が確認でき、`Spécial Club 2016` は確認できていない。**
🔴 **客に「スペシャル・クラブです」と断定しない。「プルミエ・クリュのミレジメです」までにとどめ、確認が要る旨をソムリエに回す。**

⚠️ ④ 🔴 **`Vauzelle` の Grand Cru は正しい。理由も説明できる。**
🏛 **「Vauzelle Terme は隣村アイの畑です。蔵はディジー（プルミエ・クリュ）にありますが、シャンパーニュの格付はブドウを穫った村で決まるので、アイ産ならグラン・クリュを名乗れます。」**
🔴 **これは INAO の cahier des charges 逐語と公式地籍で裏づけた言明である。卓上で嘘にならない。**
⚠️ **ただし「Vauzelle という名のキュヴェが蔵の何なのか」（単一区画か、セパージュは何か）は**言わない**。未確定である。**

⚠️ ⑤ 🔴 **「オーガニック」と言わない。**
🔴 **Agence Bio に事業者登録が**存在しない**（SIRET 直接照会 0 件、同姓の別事業者は 2 件返る）。SIRENE の `liste_id_bio` も `null`。**
🔴 **転換中ですらない。3 本とも有機認証ではない。**
⚠️ **ただし「有機的な栽培をしていない」とも言わない。実践については何も分かっていない。**

⚠️ ⑥ ⚠️ **HVE / VDC を言わない。**
**2015 年付の HVE Niveau 3 と VDC の証書 PDF がサイトにあった形跡はあるが、本体を読んでおらず、公的登録簿にも到達していない。**

⚠️ ⑦ 🔴 **セパージュを「シャルドネ 50 / ピノ・ノワール 50」と言わない。**
🔴 **canonical にそう書いてあるが、生産者由来の裏づけが無い。**
⚠️ **蔵の畑の作付は `50% Chardonnay / 20% Pinot Noir / 30% Meunier`（Club Trésors）で、**ムニエが 3 割**を占める。ムニエ抜きのアッサンブラージュだという主張は、この蔵ではむしろ検証を要する。**

⚠️ ⑧ 🔴 **「ディジーのワインです」と言い切らない。**
⚠️ **蔵は 6 コミューヌ（Hautvillers / Dizy / Aÿ / Mareuil-sur-Aÿ / Crugny / Nanteuil-la-Forêt）に 23 ha を持ち、
Spécial Club は `Champagne d'Assemblage` と表記される。ディジーは**蔵の住所**であって、酒の出所とは限らない。**

⚠️ ⑨ ⚠️ **蔵の運営者について。**
🏛 **登記上の代表は `Nicolas Chiquet`（1965 年生、SAS président）1 名。**
⚠️ **Club Trésors は `Antoine et Nicolas Chiquet` と 2 名を挙げるが、Antoine は SAS の役員としては登記されていない（別法人 `GFA DE VAUZELLE` の associé にはいる）。断定しない。**

⚠️ ⑩ **蔵の沿革（1746 / 1919 / 1935）は第三者ドメインの記述である。**
**「1935 年から Gaston Chiquet の名で」と言うのは構わないが、「蔵の公式によれば」とは言わない。**

---

## Akio's Insight

---

## Canonical Conflict

### 🔴 ① `label = null` 行における**過少提案**の 2 例目 —— しかも答えはセクション見出しに書いてある

🔍 🔴 **OBP 行 2（`obp-beverage-2026-08:4d3799ab66`）は次の状態にある：**

| 項目 | 値 |
|---|---|
| `source_section` | 🔴 **`FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`** |
| `source_wine_raw` | **`Premier Cru Brut`** |
| `source_vintage_raw` | 🔴 **`2015`** |
| `_parts.label` | 🔴 **`null`** |
| `_parts.rank` | **`Premier Cru`** |
| `_parts.style` | **`brut`** |
| `producer_state` | **`exact`**（`producer:gaston-chiquet` に解決済） |
| `cuvee_state` / `vintage_state` / `match_state` | 🔴 **すべて `unresolved`** |
| `confidence` | 🔴 **`0.0`** |
| `evidence[1]` | **`'Gaston Chiquet' の canonical キュヴェ 1 件に一致無し: 'Premier Cru Brut'`** |

🔍 🔴 **一方 canonical には `chiquet-special-club-2015` が存在する。`producer` は同一（`Gaston Chiquet`）、`vintage` も同一（`2015`）。**
🔍 🔴 **さらに canonical 側の `classification` は `Premier Cru Brut Special Club` であり、行の `printed_rest`（`Premier Cru Brut`）を
**部分文字列として完全に含む**。`tags` にも `Premier Cru` と `Brut` と `Special Club` が並ぶ。**

🔴 **すなわち、行 2 が持っている 4 つの信号 —— ①解決済みの producer ②一致する vintage ③`rank`＋`style`
④セクション見出しの `SPÉCIAL CLUB` —— のうち、matcher は ① しか使っていない。**
🔴 **`cuvee_state` の判定は `printed_rest` の文字列 1 本に対してのみ行われ、`source_section` も `_parts.rank` も
`_parts.style` も `normalized_vintage` も参照されていない。**

🔴 **これは既知の欠陥系列の 4 例目である：**
🔴 **Batch 10（Roederer）＝ matcher が `source_section` を読まない、を最初に確立。**
🔴 **Batch 14（Promontory）＝ `label=null` 行で正解 1 件しか候補が無いのに `unresolved`（過少提案）。**
🔴 **Batch 16（René Geoffroy）＝ `_parts.style`・`source_section`・一致する vintage が揃って全部未使用。**
🔴 **本件＝ 上記に加え、**canonical 側に同一生産者・同一ヴィンテージのレコードが実在する**という最も強い形。**

⚠️ 🔴 **ただし本書は「行 2 は `chiquet-special-club-2015` に束ねるべきである」とは**主張しない**。**
🔴 **理由 1：欠陥は**両方向**に出る。Batch 12 は `label=null` の 152 行で matcher が**過剰提案**し、147 行を `exact` と誤って
断定した（常にフラッグシップに寄せる）という逆向きの実測がある。セクション見出しを読ませれば直る、という単純な話ではない。**
🔴 **理由 2：本ドシエは生産者ラインナップを網羅できていない（`Disallow: /`）。「2015 年の Premier Cru ミレジメは Spécial Club しか無い」
ことを証明していない。同じ蔵に `Or Premier Cru` という別系統のミレジメが実在する以上、候補集合は閉じていない。**
🔒 **束ねるか否かは adjudication の判断である。本書は証拠を並べ、判断しない。**

### 🔴 ② 行 1（2016）と行 3（Vauzelle 2017）—— gap か、到達不能レコードか

🔍 🔴 **canonical の 928 レコードに対し `chiquet` を全文部分一致で機械走査した結果は **1 件**（`chiquet-special-club-2015`）である。**
🔍 🔴 **`producer` フィールドが `chiquet` を含むレコードの `producer` 値の集合も `{'Gaston Chiquet'}` の 1 通りのみ。**
🔍 **`vauzelle` の全文部分一致は 1 件だが、`dom-perignon-rose-2008` の `terroir_en` 本文（`Vauzelles (Aÿ)`）である。別生産者。**

🔴 **したがって 2016 年の行と 2017 年 Vauzelle の行は、canonical のどこにも綴り違いで潜んでいない。**
🔴 **これは Batch 10 の Laurent-Perrier 型（3 通りの綴りで存在する「到達不能レコード」）**ではなく**、真の gap である。**
🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical にも `REGISTER.md` にも intake にも一切触れていない。**

### 🔴 ③ `CDX-21`（`Special Club`）—— 反例が取れ、かつ命題は強化された

🔍 🔴 **canonical の 928 レコードに対する実測：**

| 走査 | 件数 |
|---|---|
| **全文部分一致 `special club`** | **17 件** |
| **うち `name` フィールドに `Special Club` を含む** | 🔴 **12 件**（Mouzon-Leroux / Gaston Chiquet / A. Margaine / Marc Hébrart ×2 / H. Goutorbe / Mousse Fils / Pierre Gimonnet & Fils / Paul Bara / José Michel & Fils / Voirin-Jumel / Adrien Renoir） |
| **本文にのみ現れる（`name` に無い）** | **5 件**（Bérêche et Fils / Chartogne-Taillet / Egly-Ouriet / Mouzon-Leroux `L'Assemblage` / Dhondt-Grellet） |
| **全文部分一致 `spécial club`（アクセント付）** | 🔴 **0 件** |
| **全文部分一致 `club trésors` / `club tresors`** | 🔴 **0 件** |

🔴 **`CDX-21` は次のように強化される：**
🔴 **(a) `Special Club` は **12 の異なる生産者の `name` フィールドに埋め込まれている**。これは単独の生産者のキュヴェ名ではありえない。**
🔴 **(b) Club 自身が「`ce « label »`」「`Exclusivement réservée à ses membres`」と定義しており、**集団的認定ラベル**であることが語の所有者の資料で確定した。**
🔴 **(c) Batch 10 の反例（Famille Moussé は Club 名簿に居ないのに canonical が `Special Club` を名前に埋めていた）に対し、
本件は**正例**である —— Chiquet は 25 名の現名簿に実在する。**
🔴 **(d) しかし正例が出ても命題は崩れない。むしろ「canonical は会員か否かに関係なく `Special Club` を name に埋めている」ことが
両側の実例で裏づけられた。**
🔴 **(e) 追加実測：現名簿 25 名に `Mouzon-Leroux` / `Voirin-Jumel` / `Adrien Renoir` / `Mousse Fils` は**含まれない**。
canonical はこの 4 者にも `Special Club` を name に埋めている。**
⚠️ 🔴 **ただし名簿は**現在**の会員であり、過去の会員が抜けている可能性がある。「非会員が名乗っている」とは言えない。**
🔴 **(f) OBP 側のセクション見出しは **`SPÉCIAL CLUB`（アクセント付・仏語形）**、canonical 側は **`Special Club`（アクセント無・英語形）**。
canonical に `spécial club` は 0 件である。正規化の非対称が実在する。**
🔒 **スキーマ／matcher の設計判断であり、本書では決めない。**

### 🔴 ④ canonical の格納値の検証 —— 一致 3・矛盾 4・裏づけ無し 8

🔍 🔴 **`chiquet-special-club-2015` の格納値を、取得できた 🏛 公的資料と ⚠️ Club Trésors 記述に照合した。**
🔴 **✅ 生産者資料での照合は**不可能**である（`Disallow: /`）。したがって本表は「反証できたもの」と「裏づけが取れなかったもの」の記録であって、
「誤りの確定」ではない。**

| # | canonical フィールド | 格納値 | 照合結果 |
|---|---|---|---|
| 1 | `producer` | `Gaston Chiquet` | ✔ **整合。**🏛 登記名は `CHAMPAGNE GASTON CHIQUET`、⚠️ Club 名簿の表記は `Champagne Gaston CHIQUET`。ブランド名としての `Gaston Chiquet` と矛盾しない |
| 2 | `vintage` | `2015` | ✔ **支持。**⚠️ Club 会員頁が現行商品として `Special Club … 2015` を掲げる。⚠️ CDX に `nos-millesimes_special-club-2015` の URL 索引（2023-05-21） |
| 3 | `region` | `Champagne` | ✔ **整合** |
| 4 | 🔴 `classification` | `Premier Cru Brut Special Club` | 🔴 **`Brut` が矛盾する。**⚠️ Club 会員頁の同一商品の表記は **`Special Club Extra-Brut`** |
| 5 | 🔴 `name` | `Special Club Brut Premier Cru` | 🔴 **同上（`Brut`）＋ `CDX-21`。**`Special Club` は生産者のキュヴェ名ではなく Club の集団ラベルである。生産者側の呼称は URL 索引でも `special-club-2015` であって、`Brut Premier Cru` の語順は canonical の合成である |
| 6 | 🔴 `dosage` | `Brut — 6 g/L` | 🔴 **スタイル語が矛盾する。**⚠️ Club は `Extra-Brut` と表記する。❓ **`6 g/L` という数値には出典が 1 つも無い**（生産者の技術資料は読めない） |
| 7 | 🔴 `subregion` | `Dizy Premier Cru — Vallée de la Marne` | 🔴 **誤導的である。**🏛 Dizy が Premier Cru であること自体は INAO 条文で正しい。しかし⚠️ 蔵は 6 コミューヌに 23 ha を持ち、当該商品は⚠️ Club 表記で **`Champagne d'Assemblage`** である。`Dizy` は**蔵の住所**であって酒の出所ではない。❓ 実際の出所は不明 |
| 8 | 🔴 `grapes` | `["Chardonnay 50%", "Pinot Noir 50%"]` | ❓ 🔴 **裏づけが無く、かつ疑わしい。**⚠️ 蔵の作付は `50% Chardonnay / 20% Pinot Noir / **30% Meunier**`。ムニエを 3 割持つ蔵のアッサンブラージュから Meunier がゼロだという主張には出典が要る |
| 9 | `aging` | `5+ years sur lie` | ❓ **裏づけ無し。**🏛 CDC の法定最低は millésimé で「tirage から 36 か月」。5 年はそれを上回る主張だが、生産者由来の根拠が無い |
| 10 | 🔴 `obp_note` / `obp_note_en` | 「**SGC**の厳しい品質審査」／「the **SGC**'s rigorous quality review」 | 🔴 **略号が誤りである。**認定を行う団体は **Club Trésors de Champagne**、その事務局は 🏛 **SGV**（`contactclub@sgv-champagne.fr`）。`SGC` は Club の公式資料にも SGV のアドレスにも現れない。⚠️ **かつ審査の実体は「5 名の醸造士による盲目試飲 2 回・全員一致」であり、canonical はその内容を書いていない** |
| 11 | `winemaking` / `winemaking_en` | `手作業デゴルジュマン、ドザージュ6 g/L` / `Hand-disgorged, dosage 6 g/L` | ❓ 🔴 **裏づけ無し。**デゴルジュマンの方式にも数値にも出典が無い |
| 12 | `tasting` / `tasting_en` | `白桃、チェリー、ブリオッシュ、チョーク系ミネラル…` | ❓ **裏づけ無し。**生産者の公式ノートは読めていない |
| 13 | `points` | `93` | ❓ 🔴 **出典が示されていない。**誰が付けた 93 点なのかが canonical に記載されていない |
| 14 | `drinking_window` / `food_pairings` / `glassware` / `serving_temp` | `Now–2030` ほか | ❓ **裏づけ無し**（THÉSEUS 側の付加情報と見られる） |
| 15 | `terroir_en` | `Dizy premier cru, north of Épernay, **adjacent to Aÿ**` | ✔ 🔴 **地理的に正しい。**🏛 Dizy（`49.0688, 3.9654`）は Aÿ-Champagne に接し、`VAUZELLE TERME`（`3.9769, 49.0639`）はまさにその境界近くの Aÿ 側にある |

🔴 **要約：一致／支持 = 4（#1・#2・#3・#15）、矛盾 = 4（#4・#5・#6・#10）、裏づけ無し = 7（#8・#9・#11・#12・#13・#14 ＋ #7 の出所）。**
🔴 **Batches 8〜16 で「canonical が生産者資料と食い違わない生産者は 1 人も居なかった」という所見は、本件でも破れない。
ただし本件の特殊性は、**矛盾の相手方が生産者資料ではなく第三者記述（Club Trésors）だ**という点にある。
生産者資料を読めない以上、本表の矛盾は「反証」ではなく「要検証」の強度にとどまる。**
🔒 **canonical・`REGISTER.md`・intake・matcher のいずれも一切編集していない。**

### ⚠️ ⑤ 生産者名の部分一致検査 —— **偽陽性ゼロ**（Batch 10 Leflaive / Batch 16 Geoffroy と対照的）

🔍 **canonical 928 レコードの全文に対する `chiquet` の部分一致は **1 件**。その 1 件の `producer` は `Gaston Chiquet`。**
🔍 **すなわち本文由来の偽陽性も、別の Chiquet 生産者も、canonical には存在しない。**
🔴 **Batch 10 の `Leflaive`（16 件中 7 件のみ正解）、Batch 16 の `Geoffroy`（10 件中 5 件が本文由来の偽陽性）とは対照的な、
きれいな正例である。記録に値する。**
⚠️ 🔴 **ただし現実には Chiquet 姓の別生産者が複数存在する。🏛 SIRENE で `q=chiquet&code_postal=51160` は
`LAURENT CHIQUET`（Champillon、gérant `CHIQUET ARTHUR` 1991 年生）を返し、🏛 Agence Bio は
`JEAN HERVE CHIQUET`（Oeuilly）と `LAURENT CHIQUET`（Champillon）を返す。**
🔴 **canonical が現在きれいなのは偶然であって、将来の取り込みで衝突しうる。** → Open Questions 6

### ⚠️ ⑥ 🔴 **`robots.txt` が調査を止めた最初の生産者である（パイプライン上の新種）**

🔴 **`https://www.gastonchiquet.com/robots.txt` は `User-agent: *` / `Disallow: /`。全クローラ・全パス拒否。**
🔴 **Turley（Batch 14）の `robots.txt` は AI エージェント宛の**購入指示**を仕込んでいたが、パスは開いていた。
本件は**全面拒否**であり、性質が違う。**
🔴 **結果として、生産者著作の資料が**存在することは分かっているのに 1 件も使えない**という状態が生じた。
（技術資料 PDF 35 本、仏英伊 3 言語のキュヴェ頁、HVE・VDC 証書 PDF。すべて拒否領域の内側。）**
⚠️ 🔴 **付随して記録すべき異常：同じ `robots.txt` が `Sitemap: https://www.gastonchiquet.com/sitemap.xml` を宣言している。
「全部読むな」と「サイトマップはここだ」が同居しており、内部矛盾している。
ファイルの `Last-Modified` は `2022-10-26`、サーバは `Microsoft-IIS/10.0` の静的ファイル配信である。**
🔴 **これは意図的な AI 拒否というより、2022 年のサイト移行時に置かれたままの設定である可能性がある。**
🔒 **本書は判断しない。しかし運用上の含意は明白である —— 正しい解決は「回避すること」ではなく「蔵に直接照会すること」である。** → Open Questions 2
🔒 **本項は description のみ。実装調査には入らない。**

### ⚠️ ⑦ 🔴 **`clubtresors.com` は駐車ドメインである（取り込みハザード）**

🔴 **`Club Trésors` の名で最初に当たるドメイン `clubtresors.com` / `www.clubtresors.com` は、`robots.txt` に
`Allow: /` ＋ `LLM-Policy: /llms.txt` を掲げ、`llms.txt` も 200 を返す（内容は `Allow: / ` ＋ `Disallow-Training: /`）。**
🔴 **しかし `sitemap.xml` の URL は **1 本だけ**で、その中身は `https://www.clubtresors.com/lander`。**
🔴 **`/lander` を取得すると `window.LANDER_SYSTEM="PW"` ／ `window._trfd.push({ap:"parking"})` ／
`img1.wsimg.com/parking-lander/...` —— **GoDaddy のドメイン・パーキング頁**である。実体のあるコンテンツは 0。**
🔴 **本物は `www.clubtresorsdechampagne.com`（WordPress + Yoast、`robots.txt` は WooCommerce のログ／カート以外を許可、
25 会員の名簿・会員個別頁・`Spécial Club` の定義を配信、事務局アドレスは 🏛 `contactclub@sgv-champagne.fr`）。**
🔴 **`robots.txt` に `Allow: /` と `LLM-Policy` を掲げた駐車ドメインは、自動収集にとって**最も質の悪い罠**である ——
アクセス可能で、礼儀正しく、中身が無い。**
🔒 **記録のみ。実装調査には入らない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

🔴 **本件の真正性検証は、通常の手順（mentions légales の実読）を**実行できない**。生産者ドメインが `Disallow: /` だからである。**
🔴 **したがってドメイン外の 3 経路で代替した。**

| 検証項目 | 結果 |
|---|---|
| **(a) 法定表示（mentions légales）の実読** | 🔴 **実行不能。**`robots.txt` が全パスを拒否している。⚠️ CDX 索引に `/en/legal-notice_72.aspx` が存在することは分かるが、本文は取得していない |
| 🏛 **(b) 公的資料と一致する所在** | ✅ 🏛 🔴 **合格。**🏛 **INSEE-SIRENE：`CHAMPAGNE GASTON CHIQUET` / SIREN `304879315` / SIRET `30487931500014` / `912 AVENUE DU GENERAL LECLERC 51530 DIZY` / NAF `01.21Z` / SAS / 状態 `A`**<br>⚠️ **Club Trésors 会員頁：`Champagne Gaston CHIQUET, 912 Avenue du Général Leclerc, 51530 Dizy France`**<br>🔴 **番地・郵便番号・コミューヌが完全一致する** |
| ✅ 🔴 **(c) 業界団体からの相互リンク** | ✅ 🔴 **合格。本件で最も強い真正性の根拠である。**<br>🔴 **Club Trésors de Champagne（1971 年創設、事務局 = 🏛 SGV Champagne）の公式会員頁 `/membres/champagne-gaston-chiquet/` が、当該事業者のサイトとして **`https://www.gastonchiquet.com/`** と **`https://www.gastonchiquet.com/fr/contact.aspx`** を名指しでリンクしている**<br>🔴 **同頁は住所・電話（`+33 (0)3 26 55 22 02`）・メール（`info@gastonchiquet.com`）も掲げ、SIRENE と一致する**<br>🔴 **すなわち「シャンパーニュの生産者団体が、この事業者のサイトとしてこのドメインを公示している」。第三者のなりすましではありえない** |
| 🏛 **(d) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`GASTONCHIQUET.COM` / 登録 `2001-10-19` / 満了 `2026-10-19` / 最終更新 `2025-10-14` / レジストラ `NordNet SA`（仏）/ NS `SERV1.CELUGA.FR`・`SERV5.CELUGA.FR`・`WEB2.CELUGA.FR`（仏）<br>**25 年の継続登録** |
| 🔴 **(e) `robots.txt` の遵守** | 🔴 **`User-agent: * / Disallow: /`。本調査は生産者ドメイン上のページ・画像・PDF を**1 件も取得していない**。**<br>🔴 **取得したのは `robots.txt` それ自体（およびその HTTP ヘッダ）のみである** |
| 🔴 **(f) 誤認しうる類似サイト** | 🔴 **1 件検出。`clubtresors.com` は GoDaddy の駐車ドメインであり（sitemap が `/lander` 1 本、`_trfd.push({ap:"parking"})`）、
`robots.txt` に `Allow: /` と `LLM-Policy` を掲げている。本物は `clubtresorsdechampagne.com`** → §Canonical Conflict ⑦ |
| **年齢ゲート／bot 検出** | ⚠️ **`clubtresorsdechampagne.com` には年齢確認モーダル（`Avez-vous l'âge requis ? Oui / Non`）が HTML に含まれるが、
サーバ側のゲートではなく本文は素直に返る。CAPTCHA・bot チャレンジには一度も遭遇していない。回避行為は行っていない** |

🔴 **本調査で退けた資料 —— 輸入元・小売・評論家・オークション・Wikipedia は 1 件も開いていない。**
🔴 **`IMPORTER_*` / `REJECTED_*` として保存したファイルは **0 件**である（そもそも開いていないため）。**
⚠️ 🔴 **1 件だけ「開いたが事実の出典として使わなかった」ものがある：Club Trésors のブティック商品リスト。
これは Club の会員頁に埋め込まれた小売リストであり、`Extra-Brut` などの表記を §Canonical Conflict ④ で
**矛盾の記録**としてのみ引用し、事実の主張には用いていない。**

### 🔴 生産者一次資料（✅）

🔴 **0 件。**
🔴 **`https://www.gastonchiquet.com/robots.txt` が `User-agent: * / Disallow: /` を返すため、
生産者ドメイン上の資料は 1 件も取得していない。**
🔴 **本書に `✅` の記号は 1 つも現れない。これは事故ではなく、Phase 16 裁定の遵守の結果である。**

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **INSEE-SIRENE**<br>`recherche-entreprises.api.gouv.fr/search?q=gaston%20chiquet`<br>`…?q=304879315` | 🔴 **`CHAMPAGNE GASTON CHIQUET` / SIREN `304879315` / SIRET `30487931500014` / 法形態 `5710`（SAS）/ `912 AVENUE DU GENERAL LECLERC 51530 DIZY` / 設立 `1975-01-01` / 活動開始 `2008-01-01` / NAF `01.21Z` / 状態 `A` / 事業所 1 / 従業員区分 `11`（2023）/ IDCC `7024` / 座標 `49.068761, 3.965362` / `liste_id_bio` **`null`** / 代表 `CHIQUET NICOLAS GASTON MICHEL MARIE`（1965-12、`Président de SAS`）**<br>🔴 **`GFA DE VAUZELLE` / SIREN `428095996` / SIRET `42809599600016` / 法形態 `6534`（GFA）/ `890 AVENUE DU GENERAL LECLERC 51530 DIZY` / 設立 `1999-11-15` / NAF `68.20B` / gérant `CHIQUET NICOLAS`（1965-12）＋ Chiquet 姓の associé 11 名**<br>**参考：`LAURENT CHIQUET`（Champillon、SIREN `828406249`、gérant `CHIQUET ARTHUR` 1991 年生）— 別生産者** |
| 🔴 🏛 **Agence Bio opendata**<br>`opendata.agencebio.org/api/gouv/operateurs/` | 🔴 **`?siret=30487931500014` → `nbTotal 0`（登録なし）**<br>🔴 **`?q=chiquet&nb=50` → `nbTotal 2`：`JEAN HERVE CHIQUET`（OEUILLY / numeroBio 63766 / `datePremierEngagement 2024-07-01` / `ARRETEE` / `dateArret 2025-09-08`）と `LAURENT CHIQUET`（CHAMPILLON / 63787 / `2024-07-02` / `ARRETEE` / `2025-09-08`）。**🔴 **Gaston Chiquet は含まれない**<br>🔴 **positive control：`?q=dizy&nb=50` → `nbTotal 8`（`CHAMPAGNE JACQUESSON ET FILS` DIZY `2010-09-01`、`CHAMPAGNE LANSON` `2011-04-11`、`COUTELAS ET FILS` DIZY `2022-09-07` ほか）／`?q=champagne&departements=51&nb=5` → `nbTotal 208`** |
| 🔴 🏛 **INAO cahier des charges AOC Champagne**<br>`extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（568,833 B）<br>`extranet.inao.gouv.fr/fichier/pnocdcchampagne.pdf`（244,863 B） | 🔴 **両方とも `Content-Type: application/pdf`・先頭 `%PDF-` を確認済（filename trap 回避）。`pdftotext -layout` で全文抽出し、2 本で同一の条文を独立に確認した**<br>🔴 **第 I 章 II-b（grand cru ＋ premier cru 可、17 村）：`Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy`**<br>🔴 **第 I 章 II-c（premier cru のみ、42 村）：`… Cumières, **Dizy**, Ecueil, Etrechy, Grauves, **Hautvillers**, Jouy-lès-Reims, Ludes, **Mareuil-sur-Ay** …`**<br>🔴 **`Crugny` / `Nanteuil` はどちらのリストにも 0 件**<br>🔴 **第 XII 章 b（小字表示）：`lieu-dit cadastré` または `commune` のみ表示可。`L'indication d'un lieu-dit n'est autorisée que si Tous les raisins … proviennent de la commune ou du lieu-dit considéré`**<br>🔴 **第 IX 章 a（熟成）：millésimé は tirage から `trente-six mois minimum`**<br>⚠️ **両文書とも「procédure nationale d'opposition」版である。2022-11-30 homologué の最新版と条文が同一かは確認していない** |
| 🔴 🏛 **DGFiP-Etalab 地籍 lieux-dits**<br>`cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/51/…` | 🔴 **`51030`（Aÿ-Champagne）373 件を全列挙 → `VAUZELLE` / `VAUZELLE  TERME` / `VAUZELLE   CROHAU` の 3 件**<br>🔴 **`51210`（Dizy）43 件 → `VAUZEL` 0 件**<br>🔴 **`51353`（Mareuil-sur-Aÿ）22 件 → 0 件**<br>🔴 **`51065`（Bisseuil）56 件 → 0 件** |
| 🔴 🏛 **IGN apicarto 地籍 parcelle API**<br>`apicarto.ign.fr/api/cadastre/parcelle?geom=…` | 🔴 **`VAUZELLE  TERME` 重心（`3.97688, 49.063897`）→ `{"nom_com":"Aÿ-Champagne","code_insee":"51030","section":"0B","numero":"1780","feuille":4,"idu":"510300000B1780","contenance":7550}`**<br>⚠️ **参考：`3.9756, 49.0630`（境界のわずか外）→ `Dizy`（`51210`, section `AH`）。境界がきわめて近いことの傍証** |
| 🏛 **geo.api.gouv.fr** | **`/communes/51030` → `{"nom":"Aÿ-Champagne","codesPostaux":["51150","51160"],"population":5103}`** |
| 🏛 **Verisign RDAP**<br>`rdap.verisign.com/com/v1/domain/GASTONCHIQUET.COM` | **登録 `2001-10-19` / 満了 `2026-10-19` / 最終更新 `2025-10-14` / registrar `NordNet SA` / NS `SERV1.CELUGA.FR`・`SERV5.CELUGA.FR`・`WEB2.CELUGA.FR` / status `client transfer prohibited`** |

### ⚠️ 第三者資料（**事実の出典としてではなく、記録として使用**）

| 資料 | 取得した情報 | 扱い |
|---|---|---|
| ⚠️ 🔴 **Club Trésors de Champagne 公式**<br>`www.clubtresorsdechampagne.com`<br>（`robots.txt`：WooCommerce のログ／カート以外は許可。Yoast ブロックが `Disallow:`（空）を宣言） | 🔴 **`/le-club-tresors-de-champagne/les-vignerons-du-club/` —— 25 会員を全列挙。`Champagne Gaston CHIQUET  Dizy` を含む**<br>🔴 **`/le-club-tresors-de-champagne/qui-sommes-nous/` —— `Spécial Club` の定義・認定手続き（5 名の醸造士 × 盲目試飲 2 回・全員一致）・専用ボトル形状・1971 年創設・œnothèque 最古 1971**<br>🔴 **`/membres/champagne-gaston-chiquet/` —— 6 テロワール・23 ha・`50% Ch / 20% PN / 30% Meunier`・沿革（1746/1919/1935）・住所／電話／メール・`gastonchiquet.com` への相互リンク・商品 8 件（`Special Club Extra-Brut … 2015` ほか）** | ⚠️ **生産者著作ではない。会員プロフィールは生産者提供と思われるが立証できないため `📄` に格上げしない。**<br>🔴 **`Spécial Club` の定義と会員名簿については、Club が当該ラベルの**所有者**であるため、designation に関する限りは強い出典である**<br>🔴 **商品リスト（小売）は事実の出典として使用せず、矛盾の記録にのみ用いた** |
| ⚠️ 🔴 **Internet Archive CDX 索引**<br>`web.archive.org/cdx/search/cdx?url=gastonchiquet.com*&fl=original,mimetype,timestamp,statuscode&collapse=urlkey` | 🔴 **401 件の URL メタデータ（2002〜2025）。`text/html` 240・`application/pdf` **35**・画像 71 ほか**<br>🔴 **millésimé の URL 系列 3 本（`special-club-YYYY` / `or-premier-cru-YYYY` / `reserve-blanc-de-blancs-d-ay-YYYY-magnums-only`）と NV 6 種を確定**<br>🔴 **`vauzelle` の部分一致 **0 件**** | 🔴 **メタデータ（URL 文字列・MIME・タイムスタンプ・ステータス）のみを使用。**<br>🔴 **アーカイブされたページ本体・PDF 本体は**1 件も取得していない**。`Disallow: /` を迂回しないという判断による**<br>🔴 **`429 Too Many Requests` には遭遇していない（1 回のクエリで完了）** |

### 取得できなかったもの / 読めなかったもの

- 🔴 **生産者ドメイン上のすべて。**キュヴェ頁（仏英伊）、技術資料 PDF 35 本（`SC09/SC11/SC13/SC14`、`OR08/09/10/16`、
  `BB base 2014/2017`、`INSOLENT base 2016`、`TR base 2014/2020`、`RO base 2016`、`FT CR`、`FT RESERVE` ほか）、
  HVE Niveau 3 / VDC の証書 PDF（2015 年付）、ボトルショット、mentions légales、sitemap.xml。
  🔴 **理由は 1 つ：`robots.txt` の `User-agent: * / Disallow: /`。到達できないのではなく、到達してはならない。**
- 🔴 **ラベルの実読が原理的に不可能だった。**Batch 15（Rodez）と Batch 16（Geoffroy）で決定打となった手法が本件では使えない。
  したがって「ラベルに `Gaston Chiquet` と書いてあるか」「`Special Club` の語がラベルにあるか」「`Vauzelle` の正式綴りは何か」の
  3 点はすべて未確定である。
- 🔴 **2015 / 2016 / 2017 の per-vintage データ（ドザージュ・デゴルジュマン・アッサンブラージュ・熟成・生産本数）が皆無。**
- 🔴 **`Vauzelle` を名乗るキュヴェの生産者側の存在確認ができていない。**地名としての実在は 🏛 で確定したが、
  ワインの名としての確認は生産者資料にしか無く、それが読めない。
- ⚠️ **HVE / VDC の公的受認事業者登録簿に到達していない。**ファイル名の観測のみ。
- ⚠️ 🏛 **INAO の 2022-11-30 homologué 版 CDC を特定していない。**取得した 2 本はいずれも PNO 版である。
  ⚠️ **cru 村リストが 2019 → 2022 で変わっていないことは確認していない。**（⚠️ 到達できなかったことは変更の不在の証拠ではない。）
- ⚠️ **Club Trésors の会員在籍年・Chiquet の入会年・過去の会員名簿が公表されていない。**
- ⚠️ **Chiquet の初 Spécial Club ヴィンテージが不明。**

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。**
🔍 **全文部分一致 `chiquet` = **1 件**（`chiquet-special-club-2015`）。`producer` に `chiquet` を含むレコードの値集合 = `{'Gaston Chiquet'}`。**
🔍 **`special club` 全文 17 件（`name` 内 12 / 本文のみ 5）／`spécial club` **0** ／`club trésors`・`club tresors` **0**。**
🔍 **`vauzelle` 全文 1 件（`dom-perignon-rose-2008` の `terroir_en`）／`dizy` 5 件／`hautvillers` 5 件／`mareuil` 30 件。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 3 行。**
🔍 **`obp-beverage-2026-08:cd2d9c3a8a`（2016 / $280）／`:4d3799ab66`（2015 / $265）／`:fd39daad9b`（Vauzelle 2017 / $400）。**
🔍 **3 行とも `source_section = FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`・`producer_state = exact`・
`cuvee_state` / `vintage_state` / `match_state` = `unresolved`・`confidence 0.0`・`source_quality_flags = []`・`_collision_risk = LOW`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: NO (~55%)
confidence: Low-Medium
```

🔴 **本ドシエは bar 未達である。そしてそれが正しい結果である。**
🔴 **未達の原因は 1 つに特定できる —— 生産者の `robots.txt` が `User-agent: * / Disallow: /` であり、
Akio の Phase 16 裁定によりそれが binding だからである。**
🔴 **資料が存在しないのではない。存在することを実測で確認したうえで、読まなかった。**
🔴 **したがって本書は「調査の失敗」ではなく「方針の適用結果」である。padding は 0 である。**

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **Medium-High** | 🏛 **法人名・SIREN/SIRET・法形態（SAS）・設立年・NAF・代表者（Nicolas Chiquet 1965 年生）・住所が INSEE-SIRENE で確定。⚠️ Club Trésors の会員頁と番地まで一致。🏛 RDAP で 25 年のドメイン継続登録。**🔴 **さらに `GFA DE VAUZELLE` という関連法人を発見し、`Vauzelle` と一族の結びつきを公的登記で確定した**<br>🔴 ⚠️ **しかしラベル上の名乗りが**完全に未確認**である。OBP の `Gaston Chiquet` がラベルどおりかを検証していない。Batch 15・16 で最も効いた手法が使えていない** |
| ⚠️ **Overview** | ⚠️ **Low-Medium** | 🔴 **生産者の自己規定が 1 行も無い。**⚠️ **置けたのは Club Trésors の 4 項目（6 テロワール・23 ha・50/20/30・標語）だけで、すべて第三者記述である**<br>🏛 **ただし 6 コミューヌの法的地位を INAO 条文で個別に検証できた点は実質的な収穫である** |
| ⚠️ **History** | ⚠️ **Low** | 🏛 **年つきで確定したのは登記日（1975 / 1999）・ドメイン登録（2001）・活動開始（2008）の 4 点のみ**<br>⚠️ **1746 / 1919 / 1935 はすべて第三者ドメインの記述であり、生産者著作を立証できない。世代・当主交代・畑の取得史はいずれも不明** |
| 🔴 **Location** | 🔴 **Medium-High** | 🔴 **本書で最も強い節。**🏛 **`VAUZELLE TERME` を公式地籍で同定し、parcelle ID（`510300000B1780`, 7,550 ㎡）まで取り、隣接 3 コミューヌの全 lieux-dits を走査して Aÿ 本体であることを排他的に確定した**<br>🏛 **INAO 条文で Aÿ = Grand Cru / Dizy・Hautvillers・Mareuil = Premier Cru / Crugny・Nanteuil = 無格付を逐語確認し、cru が収穫地に紐づくという法的構造まで押さえた**<br>⚠️ 🔴 **一方、蔵の面積は第三者由来の `23 ha` のみ。区画・樹齢・土壌・標高・方位はすべて不明** |
| 🔴 **Farming** | 🔴 **Medium** | 🔴 **有機の不在を 4 経路（Agence Bio の SIRET 直接照会 0 / 名称検索に不出現 / 地理検索の positive control 8 件 / SIRENE の `liste_id_bio` null）で証明し、3 つの positive control を添えた。これは強い否定である**<br>⚠️ 🔴 **しかし「認証が無い」以外に栽培について言えることが**皆無**である。HVE / VDC はファイル名の観測のみで、証書本体も公的登録簿も未到達** |
| 🔴 **Winemaking** | 🔴 **Low** | 🔴 **ドザージュ・デゴルジュマン・セパージュ・熟成・圧搾・発酵のいずれも、どのヴィンテージについても 0 である**<br>🔴 **技術資料 PDF が 35 本存在することを突き止めながら 1 本も読めなかった。本節の空白は本ドシエの中心的な損失である**<br>🏛 **法定最低熟成（millésimé = tirage から 36 か月）だけが唯一の定量的事実である** |
| ⚠️ **Style** | ⚠️ **Low** | 🔴 **公式テイスティングノートに到達できず、第三者で埋めない判断をした結果、本節は事実上空である**<br>🔴 **⚠️ encépagement（Meunier 30%）が canonical の `Ch 50 / PN 50` に疑問を投げる材料になった点だけが収穫である** |
| 🔴 **Important Cuvées** | 🔴 **Medium** | 🔴 **`Spécial Club` が何であるかを、語の**所有者**（Club Trésors）の資料で完全に定義できた ——集団ラベル・25 会員限定・常にミレジメ・5 名の醸造士による盲目試飲 2 回の全員一致・専用ボトル形状。Chiquet が現会員であることも名簿で確定した**<br>🔴 **`Vauzelle` の `Grand Cru` が法的に成立することを 🏛 で確定した**<br>🔴 ⚠️ **しかし 3 行のうち **2 行はワイン名を確定できず**、1 行はキュヴェとしての存在を生産者側で確認できていない。「3 本中 0 本が同定済み」というのが正直な状態である**<br>🔴 **行 1（2016）の候補集合が 2 以上であること（`Or Premier Cru 2016` の実在）を突き止めたのは、名指しを防いだという意味で実質的な成果である** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **本書で最も密度の高い節。**🔴 **① `label=null` 過少提案の 4 例目（同一生産者・同一ヴィンテージのレコードが canonical に実在するという最強形）② gap の確定 ③ `CDX-21` の正例と数値（`name` 内 12 件・`spécial club` 0 件・現名簿に居ない 4 者）④ 格納値の 15 項目照合（一致 4・矛盾 4・裏づけ無し 7、`SGC` の誤りを含む）⑤ 部分一致の偽陽性ゼロという正例 ⑥ `robots.txt` 全面拒否という新種 ⑦ 駐車ドメインの罠**<br>🔴 **すべて実測値つきである** |
| 🔴 **Staff Notes** | 🔴 **Medium-High** | ⚠️ **10 項目。🔴「スペシャル・クラブと断定する」「造りを語る」「オーガニックと言う」「Ch50/PN50 と言う」「ディジーのワインと言い切る」「HVE と言う」の 6 つの誤りを塞いだ**<br>🔴 **かつ `Vauzelle` の Grand Cru については、法的根拠つきで**言ってよいこと**を 1 つ提供できた** |
| **総合** | 🔴 ⚠️ **Low-Medium — bar 未達（~55%）。ただし欠落はすべて 1 つの原因に帰着し、証明済みである。** | 🔴 **言えること：この蔵が法的に何者か（SAS・Dizy・Nicolas Chiquet）、6 つの村の cru 格付がどうなっているか、`Vauzelle Terme` がどこの何であるか、`Spécial Club` という語が誰のもので何を意味するか、有機認証が無いこと、canonical の 15 の格納値のどれが疑わしいか。**<br>🔴 **言えないこと：3 本それぞれが何のワインなのか、どう造られたか、どんな味か、ラベルに何と書いてあるか。**<br>🔴 **すなわち「卓上でこの 3 本を説明する」ことは、現時点ではできない。$280 / $265 / $400 の 3 本について、造りも味も言えない。**<br>🔴 **一方で「言わない」ことで嘘をつく経路はすべて塞いだ。特に行 1 と行 2 を `Spécial Club` と断定させないことは、$280 の誤説明を防ぐ実務的な価値がある。**<br>🔴 **Location と Canonical Conflict が異常に強く、Winemaking と Style が完全に空という、極端に非対称なドシエである。**<br>🔴 **そして本書の最大の含意は Chiquet 個別ではない —— **`robots.txt` を binding とする方針は、実在する生産者資料へのアクセスを実際に遮断する**。本件がその第 1 例である。** |

---

## Open Questions

1. 🔴 **ラベルの実読（実ボトル案件、または蔵への直接照会）。**
   🔴 **`robots.txt` により公式ボトルショットに到達できない。確認すべき点：**
   **① フロントラベルの生産者名は `Gaston Chiquet` か `Champagne Gaston Chiquet` か
   ② `Spécial Club` の語がラベルに印字されるのか、それとも Club の紋章と専用ボトル形状だけなのか
   （Club は「**reconnaissable grâce à la forme unique de sa bouteille épaulée du blason/label du Club**」と書いており、
   語ではなく**形**で識別すると読める）
   ③ `Vauzelle` の正式な綴り —— `Vauzelle` か `Vauzelle Terme` か。メニューの `'Vauzelle,'` は truncation か
   ④ ドザージュ表示（`Extra Brut` か `Brut` か —— canonical と Club Trésors で食い違っている）
   ⑤ `Grand Cru` / `Premier Cru` がラベルに印字されているか。**

2. 🔴🔴 **`robots.txt` の `Disallow: /` をどう扱うか —— これは Akio の判断案件である。**
   🔴 **事実関係：`https://www.gastonchiquet.com/robots.txt` は全 78 バイト、`Last-Modified: 2022-10-26`、`Microsoft-IIS/10.0` の静的ファイル。
   `User-agent: * / Disallow: /` と `Sitemap: …/sitemap.xml` が同居しており、内部矛盾している。**
   🔴 **含意：これは「AI を拒否する意思表示」というより、2022 年のサイト移行時の設定残りである可能性がある。**
   🔴 **本調査は Phase 16 裁定どおり全面的に遵守し、1 ページも取得しなかった。**
   🔴 **選択肢は 3 つ：(a) 遵守を貫き、このドシエを ~55% のまま確定する
   (b) 蔵に直接照会し、資料の提供（またはクロール許可）を得る —— **本書はこれを推奨する**
   (c) 方針を見直す —— 🔒 **本書は提案しない。Akio の裁定事項である。**
   🔴 **同種のケースは今後も出る。本件は「robots.txt 遵守が実際にコストを発生させた第 1 例」として、方針の実効性の測定値になる。**

3. ⚠️ 🔴 **HVE Niveau 3 と VDC の実在確認。**
   ⚠️ **2015 年付の証書 PDF がサイトに掲載されていた形跡（ファイル名）はあるが、本体を読んでいない。**
   **HVE の公的受認事業者登録簿、および Viticulture Durable en Champagne（CIVC 運営）の認証事業者名簿に到達したい。**
   🔴 **これが取れれば、有機認証が無いこの蔵について「環境認証について言えること」が初めて 1 つ生まれる。**

4. 🔴 **行 1（2016）と行 2（2015）の同定 —— メニュー編集者またはソムリエへの照会案件。**
   🔴 **`label = null` であり、蔵は millésimé を 3 系統（`Spécial Club` / `Or Premier Cru` / `Réserve Blanc de Blancs d'Aÿ`）持つ。**
   🔴 **特に 2016 は `Or Premier Cru 2016` の実在が確認でき、`Spécial Club 2016` は確認できていない。**
   🔴 **セクション見出しが `SPÉCIAL CLUB` であることは強い状況証拠だが、決定的ではない。**
   → **実ボトルのラベル確認が最短の解決である。**

5. 🔴 **`Vauzelle` の正体。**
   🏛 **地名としては確定した（Aÿ の地籍小字、parcelle `510300000B1780`）。🏛 一族の農地保有法人 `GFA DE VAUZELLE` も確定した。**
   ❓ **しかしワインとしては未確認である。単一区画（lieu-dit）ワインなのか、セパージュは何か（Chardonnay か Pinot Noir か）、
   `Spécial Club` の一種なのか別系統なのか、初ヴィンテージはいつか。**
   ⚠️ **`vauzelle` は CDX の全 401 URL（2002〜2025）に 0 件、Club Trésors の商品 8 件にも 0 件である。
   比較的新しいキュヴェである可能性が高いが、断定しない。**

6. ⚠️ 🔴 **`Chiquet` の producer scope。**
   🔍 **canonical は現在きれいである（部分一致 1 件、偽陽性 0）。**
   ⚠️ 🔴 **しかし 🏛 SIRENE と Agence Bio には `LAURENT CHIQUET`（Champillon）・`JEAN HERVE CHIQUET`（Oeuilly）が実在する。
   将来これらが取り込まれると `chiquet` の部分一致は破綻する。**
   🔒 **matcher / スキーマの設計判断であり、本書では決めない。**

7. ⚠️ 🏛 **INAO の最新 homologué 版 CDC の特定。**
   **取得した 2 本はいずれも PNO（procédure nationale d'opposition）版である。
   2022-11-30 homologué 版で cru 村リストが変わっていないことを確認していない。**
   ⚠️ **到達していないことは変更の不在の証拠ではない。**

8. ⚠️ 🔴 **canonical の `SGC` はどこから来たのか。**
   🔴 **認定団体は `Club Trésors de Champagne`、事務局は 🏛 `SGV`（`contactclub@sgv-champagne.fr`）。`SGC` は Club の資料にも
   SGV の表記にも一切現れない。**
   🔴 **`obp_note` と `obp_note_en` の両方に入っており、日英で同じ誤りが繰り返されている。**
   ⚠️ **これは canonical の生成過程を示す痕跡である可能性がある（`SGV` の誤記か、別語の混入か）。**
   🔒 **本書は記録のみ。実装調査には入らない。**
