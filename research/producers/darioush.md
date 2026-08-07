# Darioush

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**
> **928 レコードの export 全体を機械走査し、`producer` 完全一致（`Darioush`）0 件、
> レコード全文（JSON 全体）への部分一致でも文字列 `darioush` は 0 件であることを実測した。OBP は 3 行。
> すなわち 3 行すべてが canonical の「欠落（gap）」である。**
> 🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.darioush.com` 本体・同ドメイン配信の公式ボトル画像）
> `🏛` **公的登録簿／規制一次資料** —— **TTB Public COLA Registry（`ttbonline.gov`）／eCFR 27 CFR §4.23・§4.25（`ecfr.gov`）／
>    Fish Friendly Farming 公認農場名簿／Napa Green 会員名簿／Verisign RDAP**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料** —— 🔴 **本書では 3 件。per-vintage テクニカルシート PDF
>    （`assets-darioush.s3.us-west-2.amazonaws.com`）。生産者の製品頁から直リンクされ、Darioush のワードマーク・
>    法定所在地・`darioush.com` をフッターに持つ生産者著作文書だが、配信ホストが AWS S3 バケットであるため厳密に `📄` とした**
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-06 ／ 一次資料: **`https://www.darioush.com/`**
> 走査元: **`robots.txt` → `sitemap.xml`（209 URL を全列挙）**、
> **うち製品頁 3 件・蔵の解説頁 13 件・公式ボトル画像 3 点・per-vintage テクニカルシート PDF 3 件を取得した。**
> 🔴 **`robots.txt` は `User-agent: *` / `Disallow:`（＝空＝全許可）の 3 行のみ。
> ClaudeBot / GPTBot を名指しする記述も、AI エージェント宛の指示文も 0 件である。**
> **（Batch 15 Ultramarine の ClaudeBot 名指し拒否、Batch 14 Turley の `robots.txt` 内購入指示のいずれも、ここでは再発していない。）**
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— `Signature` はフロントラベルに印字されていない。3 本とも実読して確定した。**
> ✅ 🔴 **蔵が自社ドメインで配信する公式ボトルショット 3 点（`xxl_22CSXXX75.jpg` / `xxl_23CHXXX75.jpg` / `xxl_23MEXXX75.jpg`、
> いずれも 570×1400）を拡大して実読した。フロントラベルの印字は次のとおりである。**
>
> | ボトル | ラベル実読（上から） |
> |---|---|
> | 🔴 **2022 Cabernet Sauvignon** | **金のペルセポリス様式レリーフ・メダイヨン ／ `2022`（赤） ／ `Napa Valley Cabernet Sauvignon`（金・スモールキャップ） ／ `DARIŌUSH`（大・金、Ō の上に王冠）** |
> | 🔴 **2023 Chardonnay** | **メダイヨン ／ `2023`（赤） ／ `Napa Valley Chardonnay` ／ `DARIŌUSH`** |
> | 🔴 **2023 Merlot** | **`DARIŌUSH`（最上段） ／ メダイヨン ／ `Napa Valley Merlot` ／ `2023`（赤） ／ `Darioush` の署名（スクリプト体・空押し）** |
>
> 🔴 **3 本のいずれにも `SIGNATURE` の語は無い。**
> 🔴 **一方 `Napa Valley Cabernet Sauvignon` / `Napa Valley Chardonnay` / `Napa Valley Merlot` は、
> ラベル上に「1 行の文字列として」実在する。OBP がこれを `appellation_display` / `printed_rest` に入れているのは、
> ラベルの逐語である。**
> → 🔴 **すなわち OBP の `_parts` は、ラベルに無い語（`Signature`）を `label` に置き、
> ラベルにある語（`Napa Valley <品種>`）を `appellation` ＋ `varietal` に分解している。物理ラベルに対して役割が反転している。**
> → §Important Cuvées・§Canonical Conflict ②
>
> 🏛 🔴 **傍証：TTB Public COLA Registry で brand `DARIOUSH`（permit `BW-CA-6165`）の COLA 37 件を全列挙したが、
> `fanciful name` が `SIGNATURE` のものは 0 件である。**
> **出現した fanciful name は `PREMIERE NAPA VALLEY` / `ESTATE` / `LEGACY` / `SAGE VINEYARD` / `SHAHPAR` /
> `SHAHPAR, LATE HARVEST` / `HILLSIDE` のみ。**
> ⚠️ **ただし TTB は「Allowable Revisions」によりヴィンテージ変更等を再承認なしで認めるため、
> 37 件は蔵の全ラベルを網羅しない。COLA の不在は単独では証拠にならない。ラベル実読と併せて初めて成立する。**
>
> 🔴 **本ドシエ最大の収穫 ② —— per-vintage テクニカルシートが OBP 3 行ちょうどに存在した。3 本すべての組成・樽・醸造が確定した。**
> 📄 🔴 **`2022_Darioush_Signature_Cabernet_Sauvignon_Fact_Sheet_-_Digital.pdf` ／
> `2023_Signature_Chardonnay_Fact_Sheet_-_Digital.pdf` ／ `2023_Darioush_Signature_Merlot_Fact_Sheet_-_Digital.pdf`。**
> 🔴 **OBP の 3 ヴィンテージ（2022 CS / 2023 Ch / 2023 Me）と 1 対 1 で一致する。これは本バッチで例外的に恵まれた状況である。**
>
> 🔴 **本ドシエ最大の収穫 ③ —— Merlot は 100% Merlot ではない。84% Merlot ＋ 16% Malbec である。**
> 📄 🏛 🔴 **27 CFR §4.23(b)（eCFR 実取得）は品種表示に「not less than 75 percent」を課す。84% は適法だが、余裕は 9 ポイントしかない。**
> 🔴 **卓上で「メルロー 100% です」と言うと事実に反する。** → §Staff Notes ⚠️ ③
>
> 🔴 **本ドシエ最大の矛盾 —— 2023 Chardonnay について、蔵の自社製品頁と蔵の自社ファクトシートが食い違う。**
>
> | 項目 | ✅ 蔵の製品頁（`/shop/product/2023-signature-chardonnay/`） | 📄 蔵のファクトシート PDF |
> |---|---|---|
> | 🔴 **appellation** | **`Darioush Estate Vineyards in Napa Valley and Los Carneros`** | **`Darioush Estate Vineyards in Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros`** |
> | 🔴 **availability** | 🔴 **`2950 cases`** | 🔴 **`3,680 cases`** |
>
> 🔴 **生産本数が 730 ケース（約 25%）食い違う。産地列挙からは Mt. Veeder と Oak Knoll が落ちている。**
> 🔴 **Cabernet Sauvignon（9,822 ケース）と Merlot（1,200 ケース）は頁と PDF が完全一致するので、Chardonnay だけの現象である。**
> 🔴 **本書はどちらも採らず、両方を併記する。** → §Important Cuvées 行 1
>
> ⚠️ 🔴 **調査上の警告 —— ファクトシート PDF は「別のワインのデータ」を不可視レイヤーとして抱えている。**
> 🔴 **CS の PDF のテキストストリームには、可視面の `100% Cabernet Sauvignon` とは別に
> `COMPOSITION 76% Cabernet Sauvignon, 20% Merlot, 2% Malbec, 2% Petit Verdot` ／
> `APPELLATION Darioush Estate Vineyard Napa Valley` ／ `WINEMAKERS Hope Goldie, Steve Devitt` ／
> `AVAILABILITY Limited Library Release` が入っている。**
> 🔴 **Merlot の PDF にも同様に `COMPOSITION 100% Merlot` ／ `Napa Valley Oak Knoll AVA, Sage Vineyard – Mount Veeder` ／
> `Limited Library Release` の層がある。**
> 🔴 **PDF を機械抽出すると、Merlot について「100% Merlot」という誤った組成を拾う。実際は 84%/16% である。**
> → 🔴 **本書は 1 頁を目視レンダリングして可視面を確定したうえで数値を採った。** → §Canonical Conflict ⑤

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Darioush`** |
| **Canonical Name** | ✅ **`Darioush`** |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`DARIŌUSH`** —— **Ō の上に小さな王冠を戴くセリフ体のワードマーク。3 本すべてのフロントラベルで実読した**<br>🏛 **TTB COLA の `Brand Name` も全 37 件が `DARIOUSH`。ラベル・登録簿・OBP の 3 経路が一致する** |
| 🔴 **法人名** | 🏛 🔴 **`DARIOUSH KHALEDI WINERY, LLC`**<br>🏛 **TTB Basic Permit `BW-CA-6165`／Vendor Code `16327`／`4240 SILVERADO TRL, NAPA, CA 94558`（COLA `22122001000631`、承認 2022-05-05、status `APPROVED`）**<br>🏛 **同 permit 番号が 37 件の COLA すべてに共通する。この蔵の連邦上の同一性は登録簿で確定している** |
| **Aliases** | 🔍 **`Darioush`**（OBP 印字）／✅ **`DARIŌUSH`**（ラベル）／✅ **`Darioush Winery`**（🏛 Fish Friendly Farming 名簿の `Winery` 欄）／🏛 **`DARIOUSH KHALEDI WINERY, LLC`**（TTB） |
| 🔴 **所在** | ✅ 🏛 🔴 **`4240 Silverado Trail, Napa, CA 94558, United States` ／ `707 257 2345` ／ fax `707-257-3132`**<br>🔴 **蔵の全ページのフッター、ファクトシート PDF のフッター、TTB COLA の `Principal Place of Business` の 3 経路が完全一致する**<br>✅ **営業：`Open daily 10:00 a.m. - 5:00 p.m, excluding major holidays`** |
| 🔴 **創業** | ✅ 🔴 **`1998` 年。**「**Together with his wife, Shahpar, he founded Darioush in 1998**」（`/our-family/darioush-khaledi/`）<br>✅ 🔴 **初ヴィンテージは `1999` 年。**「**Since our very first vintage in 1999**」（`/darius-current/`）<br>⚠️ **両者は矛盾しない（創業翌年に初ヴィンテージ）が、蔵は「創業年」と「初ヴィンテージ」を別々の頁でしか書いていない** |
| 🔴 **創業者** | ✅ 🔴 **`Darioush Khaledi`（Proprietor）と `Shahpar Khaledi`（Proprietor）。**イラン生まれ・土木技師として教育を受け、渡米後カリフォルニアで「一時は州最大の家族経営食料品事業」を築いた実業家。父の醸造とシラーズの文化に幼少期から親しんだと蔵が書く |
| ✅ **現・体制** | ✅ **`Sally Khaledi`（Proprietor。「gradually assumes leadership at the winery」と蔵が明記）／`Matthew Sharp`（President）／`Michael Tracy`（Vice President, Winemaking）／`Allen Papp`（VP, Global Sales）／`Trycel Alvarez-Pihl`（CFO）**<br>⚠️ 🔴 **`Hope Goldie` —— 3 本すべてのファクトシートと製品頁が `winemaker` として名指しする人物だが、蔵の `/our-family/` の 7 名には含まれていない。肩書きは公表されていない**<br>✅ **`Steve Devitt` —— 「founding winemaker」。Devitt Vineyard は彼に因む。ライブラリーリリースの共同醸造者として PDF の不可視層に名が残る** |
| 🔴 **canonical id** | 🔍 🔴 **無し（0 件）。**`producer` 完全一致 0・レコード全文の部分一致（`darioush`）も 0 |
| 🏛 **ドメイン** | 🏛 **`DARIOUSH.COM` —— Verisign RDAP：登録 `1999-10-05`／満了 `2027-10-05`／最終更新 `2024-09-04`。NS は `NS0.CAMALEO.NET` / `NS1.CAMALEO.NET`**<br>🔴 **27 年の継続登録であり、初ヴィンテージ（1999）と同年に取得されている。なりすまし用の新規ドメインではない**<br>🏛 **`darioushwinery.com` / `darioush-winery.com` / `darioushwines.com` は RDAP `404`（.com に未登録）。`themascotwine.com` 型の 1 文字トラップは存在しない** |

---

## Overview

✅ **アメリカ、カリフォルニア州ナパ・ヴァレー。シルヴァラード・トレイル南端、4240 Silverado Trail。
1998 年に Darioush Khaledi と Shahpar Khaledi が創業し、初ヴィンテージは 1999 年。
自社畑 5 か所を所有し、ナパ・ヴァレーの「涼しい南側」に一貫して土地を求めるのが蔵の方針である。**

✅ 🔴 **蔵の自己規定は `/winemaking/` の 2 文に集約される。**
✅ **「**Land stewardship plays a central role in the Darioush winemaking philosophy, brand values, and family legacy.
**We are committed to owning our own vineyards and farming them ourselves.** We place emphasis on finding land in
unexpected corners of Napa Valley where the climate is cool, and we choose to grow classic French varieties born in
the famed regions of Bordeaux, Burgundy, and Rhône Valley.**」**
✅ **創業の動機：「**The founding of our winery was inspired by Darioush Khaledi's lifelong love for the wines of Bordeaux.
Tempted to settle in the famed Right Bank, Darioush opted instead to put down roots in California.**」**

### 🔴 製品体系（✅ `/shop/wine/` のナビゲーションと sitemap 209 URL の機械列挙から確定）

| 階層 | 中身 | 位置づけ |
|---|---|---|
| ✅ **Darius II** | **Darius II Cabernet Sauvignon（マグナムあり）** | ✅ **蔵が `crown jewel` と呼ぶ最上位。`/darius-current/` に専用頁。ラベルにはペルシア美術の作品が毎年選ばれる** |
| 🔴 ✅ **Darioush Signature** | 🔴 **Cabernet Sauvignon / Shiraz / Cabernet Franc / Pinot Noir (Russian River Valley) / Merlot / Viognier / Chardonnay / Sauvignon Blanc の 8 品種** | 🔴 **OBP 3 行はすべてここ。蔵の中核レンジであり、品種ごとに 1 本ずつ立つ構造** |
| ✅ **Winery Exclusives** | **Sage Red Wine / Sage Sauvignon Blanc / Duel (Cabernet Sauvignon–Shiraz) / Pedar Shiraz / Caravan** | ✅ **蔵元限定** |
| ✅ **その他** | **Legacy Cabernet Sauvignon（ライブラリー）／Shahpar Late Harvest／From the Library／Member Exclusives** | ✅ |

🔴 **`Signature` は「レンジ（階層）の名前」である。ワインの名前ではない。**
🔴 **決定的な証拠は `2023 Signature Pinot Noir, Russian River Valley` の存在である ——
`Signature` レンジはナパ・ヴァレーの外（ソノマ郡ロシアン・リヴァー・ヴァレー）にも及ぶ。
したがって `Signature` は産地にも品種にも縛られない、蔵の「階層名」でしかありえない。**
🔴 **さらに `2025 Signature Viognier` を蔵は「**cool-climate origins in Oak Knoll (Napa Valley) and Los Carneros (Sonoma)**」
と説明する。同じ `Signature` の中に Napa Valley 以外の産地が明示的に含まれる。**
→ 🔴 **本書の判定：**
**蔵の製品名は `2022 Darioush Signature Cabernet Sauvignon`（＝ブランド ＋ レンジ ＋ 品種）。
ラベルの印字は `DARIŌUSH` ＋ `Napa Valley Cabernet Sauvignon` ＋ ヴィンテージ。
`Signature` はレンジ名であり、ラベルには出ない。** → §Canonical Conflict ②

🔍 **THÉSEUS における状態は「3 行に対して 0 レコード」。canonical はこの蔵をまったく知らない。**

---

## History

⚠️ 🔴 **前置き。この蔵も「年表」を持たない。**
**創業年・初ヴィンテージ・畑の取得年（一部を除く）・建築の完成年のいずれについても、蔵は年表形式では公表していない。
本節は、取得した生産者頁のなかで年が明示されている記述だけで構成する。空白を第三者の記述で埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1998** | 🔴 **創業。**「**Together with his wife, Shahpar, he founded Darioush in 1998, and set out to produce wines that celebrate individualism and craftsmanship.**」 | ✅ **`/our-family/darioush-khaledi/`** |
| **1999** | **Devitt Vineyard の一部改植。「**Partially replanted in 1999 to enhance farming practices and vine health**」**<br>⚠️ **当時はまだ Darioush の所有ではない（後述）** | ✅ **`/winemaking/`** |
| 🔴 **1999** | 🔴 **初ヴィンテージ。**「**Since our very first vintage in 1999 a unique work has been selected to adorn Darius II**」 | ✅ **`/darius-current/`** |
| 🔴 **1999-10-05** | 🏛 **`DARIOUSH.COM` のドメイン登録** | 🏛 **Verisign RDAP** |
| 🔴 **2006** | 🔴 **Devitt Vineyard が有機認証を取得。「**the site has been certified organic since 2006**」**<br>⚠️ **認証機関名は公表されていない。⚠️ 当時の所有者は Darioush ではない** | ✅ **`/winemaking/`** |
| 🔴 **2021** | 🔴 **Rahmat Vineyard からの調達開始。「**a site we have sourced from since 2021 for its ability to lend depth and distinction to both our Signature Cabernet Sauvignon and Darius II**」** | ✅ **`/winemaking/`** |
| ⚠️ **時期不明（近年）** | ⚠️ **Devitt Vineyard の取得。「**this vineyard represents one of our most recent acquisitions**」。年は書かれていない**<br>🏛 🔴 **Fish Friendly Farming の公認農場名簿はこの畑を `Darioush Devitt Vineyard FKA Grigsby Vineyard` として掲載し、掲載本文には**前所有者の記述がそのまま残っている**——「**Grigsby Vineyard, a 21-acre Yountville vineyard owned and operated by Rocca Family Vineyards**」**<br>🔴 **公的名簿の側が「FKA（旧称）」で改称を記録しており、取得の事実そのものは登録簿でも裏づけられる** | ✅ **`/winemaking/`**<br>🏛 **`fishfriendlyfarming.org/watersheds-farms/north-coast/napa-river/lower-napa-river`** |
| **2023** | **創業 25 周年。`/news/celebrating-25-years-of-darioush/` が sitemap に存在する** | ✅ **sitemap 列挙（本文未取得）** |

⚠️ 🔴 **蔵の建築（ペルセポリスを引くペルシア様式の石造建築）は、この蔵を語るときに最も広く言及される要素だが、
生産者資料のうち本調査が取得した 13 頁に、建築の設計者名・着工年・竣工年・石材の産地を書いた記述は 1 件も無い。**
🔴 **ラベルの金のメダイヨンがペルセポリス様式のレリーフ（王冠を戴いた人物が容器を掲げる図）であることは実読で確認できるが、
その図像の出典を蔵は説明していない。**
→ 🔴 **そしてこれは「ワインの事実」ではない。本書は建築を Overview にも Style にも持ち込まない。** → Open Questions 6

---

## Location

| | |
|---|---|
| **Country** | **United States**（California） |
| **Region** | **Napa Valley**（🔍 canonical の USA 79 件はすべて `region = 'California'`。昇格時はこの慣行に従うことになる） |
| 🔴 **蔵の所在** | ✅ 🏛 **`4240 Silverado Trail, Napa, CA 94558`。**✅ **蔵の表現は「**right at the southern tip of the Silverado trail, where a cooler climate prevails**」** |
| 🔴 **ラベル上の産地表示** | 🔴 **`Napa Valley`（3 本とも）。**✅ **公式ボトルショット 3 点で実読済**<br>📄 **ファクトシート PDF もワイン名の直下に `NAPA VALLEY` と組む** |
| 🔴 **蔵が主張する下位 AVA** | ⚠️ 🔴 **ラベルには一切出ない。**🔴 **ただし蔵は「どの畑から来たか」を AVA 名で列挙する。下表参照** |

### 🔴 自社畑 5 か所（✅ `/winemaking/` が畑ごとに数値つきで公表している。**本ドシエで最も密度の高い一次データ**）

| 畑 | 蔵が付す AVA | 面積 | 品種 | 土壌 | 標高 | 樹齢 | 蔵が主張する認証・農法 |
|---|---|---|---|---|---|---|---|
| 🔴 **Darioush Estate**（ワイナリー併設） | ✅ **`Napa Valley AVA`** | ✅ **25 acres** | ✅ **Cabernet Franc, Cabernet Sauvignon, Shiraz** | ✅ **Forward loam 主体、一部 Hambright** | ⚠️ **未公表** | ✅ **3–23 年** | ✅ 🔴 **`Certified Bee Friendly`, `Fish Friendly Farming`, `organically farmed`, `regenerative certified`** |
| 🔴 **Sage Vineyard** | ✅ **`Mount Veeder AVA`** | ✅ **22 acres** | ✅ **Cabernet Franc, Cabernet Sauvignon, Malbec, Merlot, Sauvignon Blanc** | ✅ **Boomer loam ＋ 一部 gravelly Forward loam（火山性・有機物に乏しい）** | ✅ 🔴 **1,850–2,080 ft** | ✅ **16 年** | ✅ **`organically farmed`, 灌漑最小限, `Certified Bee Friendly`** |
| **Rahmat Vineyard** | ⚠️ 🔴 **AVA 名を付していない。**✅ 「**beyond the rolling hills of Napa's Old Soda Springs neighborhood near Atlas Peak**」 | ✅ **敷地 20 acres／うち Cabernet Sauvignon 7 acres** | ✅ **Cabernet Sauvignon** | ✅ **Kidd loam ＋ 露岩** | ⚠️ **未公表** | ✅ **11 年** | ✅ **`Farmed with a commitment to organic practices`**（＝認証の主張ではない） |
| **Salumeh Vineyard** | ✅ **`Coombsville AVA`** | ✅ **12 acres** | ✅ **Cabernet Sauvignon, Cabernet Franc** | ✅ **Sobrante & Hambright** | ⚠️ **未公表** | ✅ **9 年** | ✅ **`commitment to organic practices`, `Certified Bee Friendly`, メンフクロウによる自然な害虫管理** |
| 🔴 **Devitt Vineyard** | ⚠️ 🔴 **AVA 名を付していない。**✅ 「**the eastern benchlands of the Vaca Range, just east of the Napa River and bordered by Yountville Cross Road to the south and Silverado Trail to the east**」 | ⚠️ **蔵は未公表。**🏛 ⚠️ **Fish Friendly Farming の名簿本文は（前所有者の記述として）`21-acre`** | ✅ **Cabernet Sauvignon, Cabernet Franc, Merlot, Shiraz** | ✅ **Bale and Bale Clay Loam** | ⚠️ **未公表** | ✅ **25+ 年** | ✅ 🔴 **`certified organic since 2006`, 手作業, `dry-farming practices and no irrigation`** |

✅ **蔵が公表する面積の合計は `25 + 22 + 20 + 12 = 79 acres`（Devitt を除く）。**
⚠️ 🔴 **蔵は「総作付面積」を 1 度も書いていない。本書は Devitt の面積を第三者名簿から補って合計しない。**

### 🔴 ここが本節の核心 —— Chardonnay の畑が、蔵の畑一覧のどこにも無い

🔴 **上表の 5 畑に植わっている品種を全部並べると
`Cabernet Sauvignon` / `Cabernet Franc` / `Merlot` / `Malbec` / `Shiraz` / `Sauvignon Blanc` の 6 種である。**
🔴 **`Chardonnay` は 1 か所にも植わっていない。`Viognier` も `Pinot Noir` も無い。**
🔴 **にもかかわらず 2023 Chardonnay のファクトシートは産地を
`Darioush Estate Vineyards in Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros` と書く。**
⚠️ 🔴 **蔵の同じ製品の頁は `Darioush Estate Vineyards in Napa Valley and Los Carneros` と書き、
さらに解説文では「**Grown from the winery estate and renowned Chardonnay vineyards of Los Carneros**」——
`the winery estate`（自社）と `renowned Chardonnay vineyards of Los Carneros`（他者の畑と読める）を並置している。**
→ 🔴 **本書の立場：Signature Chardonnay の果実が全量エステートであるとは、生産者資料から言えない。**
→ 🔴 **同時に「買いブドウである」とも言えない。蔵は `Supply:` に相当する estate/purchased の明示欄を持たない
（Batch 5 の Joseph Drouhin が持っていたような欄は無い）。**
→ **両方向のまま保存する。** → Open Questions 1

⚠️ 🔴 **同種の疑問は `Oak Knoll` と `Spring Mountain` にもある。**
**2022 CS の産地欄は「**Darioush Estate Vineyards in Napa Valley, Mount Veeder, Coombsville, and Yountville
**with contributions from Spring Mountain**」。**
🔴 **`with contributions from Spring Mountain` という言い方は、Spring Mountain だけを estate の外に置いている。
これは蔵が estate と非 estate を区別している唯一の表現である。**
🔴 **そして蔵の畑一覧に Spring Mountain の畑は無い。整合する。**
🔴 **一方 Merlot の産地欄だけは `Darioush **Vineyards** in Oak Knoll, Mount Veeder, and Yountville` ——
CS と Chardonnay が使う `Darioush **Estate** Vineyards` の `Estate` が落ちている。**
⚠️ **これが意図的な区別なのか、単なる表記ゆれなのかは判別できない。**

❓ **公式に無い**: 総作付面積、Devitt の面積、植栽密度、台木、剪定方式、収量（tons/acre）、
Rahmat と Devitt の AVA 名、Oak Knoll・Los Carneros・Spring Mountain の畑の同定と所有関係、
Chardonnay の栽培地の同定、灌漑（Devitt と Sage 以外）。

---

## Farming

### ✅ 蔵の総論（`/winemaking/`）

✅ 🔴 **「**Our vineyards are farmed regenerative organically to promote soil health, biodiversity of ecosystems, and
true expression of the earth through each wine. **Each vineyard is farmed organically, and some are certified Regenerative.
All sites are deemed Bee Friendly and Fish Friendly Farming** to support flora and fauna, and maintain clean water.**」**

🔴 **この 1 文は「全畑」に対する包括的な主張である。しかし同じ頁の畑別記述と食い違う。**

| 主張の場所 | Estate | Sage | Rahmat | Salumeh | Devitt |
|---|---|---|---|---|---|
| ✅ **総論（「All sites are deemed…」）** | **Bee Friendly ＋ Fish Friendly** | **同左** | **同左** | **同左** | **同左** |
| ✅ **畑別記述** | 🔴 **Bee Friendly ＋ Fish Friendly ＋ organically farmed ＋ regenerative certified** | **organically farmed ＋ Bee Friendly**（Fish Friendly の記載なし） | **commitment to organic practices のみ** | **commitment to organic practices ＋ Bee Friendly**（Fish Friendly の記載なし） | 🔴 **certified organic since 2006 ＋ 乾地農法**（Bee / Fish の記載なし） |

⚠️ 🔴 **蔵の総論と蔵の畑別記述が、同一頁の中で一致していない。**

### 🏛 🔴 公的登録簿による照合（**本節でもっとも価値のある部分**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Fish Friendly Farming 公認農場名簿**<br>`fishfriendlyfarming.org/.../napa-river/lower-napa-river` | 🔴 **Lower Napa River の公認農場 248 件を機械列挙した。うち Darioush は 3 件：**<br>🔴 **① `Darioush Estate Vineyard`（Winery: `Darioush Winery`）**<br>🔴 **② `Darioush Sage Vineyard`（Winery: `Darioush Winery`）**<br>🔴 **③ `Darioush Devitt Vineyard FKA Grigsby Vineyard`**<br>🔴 **`Rahmat Vineyard` と `Salumeh Vineyard` は 0 件。**<br>🔴 **陽性対照：同名簿は 248 件、隣接の Middle Napa River は 253 件を完全に返す（`darioush` の出現 0 件）。頁は最後まで解決しており、不在は「取得失敗」ではない**<br>🔴 **したがって蔵の総論「All sites are deemed … Fish Friendly Farming」は、公的名簿では裏づけられない。**<br>🔴 **逆に Sage と Devitt は名簿にあるのに、蔵の畑別記述は FFF に触れていない。食い違いは**両方向**である**<br>⚠️ **Coombsville（Salumeh）も Old Soda Springs（Rahmat）も Lower Napa River 流域に属すると同頁が明記しているため、別流域頁に載っている可能性は低い** |
| 🏛 🔴 **Napa Green 会員名簿**<br>`napagreen.org/wp-sitemap-posts-members-1.xml` | 🔴 **会員頁 164 件を機械列挙。`darioush` は 0 件。**<br>🔴 **陽性対照：`accendo-cellars` `adamvs` `alpha-omega-winery` `amici-cellars` `antinori-napa-valley` `artesa` … と ABC 順に完全に解決する**<br>→ 🔴 **Darioush は Napa Green の会員ではない。蔵も Napa Green を一度も名乗っていない。両者は整合する** |
| 🏛 ⚠️ **USDA Organic INTEGRITY Database** | ⚠️ 🔴 **到達不能。**`organic.ams.usda.gov/integrity/api/operations?opName=darioush` は HTTP 200 を返すが、中身は **Blazor の JS シェル**であって JSON ではない。**Batch 9 の Bergström で観測されたのと同じ挙動が再現した**<br>🔴 **したがって「Devitt は 2006 年から有機認証」を USDA 側で確認できていない。認証機関名も未取得** |
| 🏛 ⚠️ **CCOF 会員検索** | ⚠️ **`ccof.org/members/?keyword=darioush` は HTTP `404`。到達できていない** |
| 🏛 ⚠️ **Regenerative Organic Certified（Regenerative Organic Alliance）** | ⚠️ 🔴 **到達不能。**`regenorganic.org/robots.txt` は全許可だが、`sitemap_index.xml` は 3 回とも HTTP `429 Too Many Requests`（Cloudflare）を返した。**レート制限であってボット・チャレンジの回避は試みていない**<br>🔴 **したがって蔵の「regenerative certified」（Estate）は独立に確認できていない** |
| 🏛 ⚠️ **Bee Friendly Farming（Pollinator Partnership）** | ⚠️ **公開の農場ディレクトリが存在しない。**`beefriendlyfarming.org/sitemap.xml` の下位サイトマップは `home` / `modals` / `pages` / `resourceLocations` / `resources` / `staff` の 6 本のみで、`pages` は 8 URL（`about` `pollinators` `consumers` `farmers` `auditors` `resources` `brands-retailers` `contact-us`）。**認証農場を列挙できる公開経路が無い**<br>→ **「Certified Bee Friendly」は蔵の自己申告のままである** |
| 🏛 ⚠️ **Demeter USA** | ⚠️ **照合していない。**🔴 **蔵は取得した全資料（38,997 字）で `Demeter` `biodynamic` を **0 件**しか含まない。ビオディナミを一切名乗っていないため、照合の必要が生じなかった** |
| 🏛 ⚠️ **California Secretary of State** | ⚠️ 🔴 **到達不能。**`bizfileonline.sos.ca.gov` の検索 API は Incapsula のボット検出により HTTP `403` を返した。**🔒 チャレンジの回避は行っていない**<br>🔴 **ただし法人格は TTB COLA が `DARIOUSH KHALEDI WINERY, LLC` として直接返しており、州登記が取れなくても法人同定は成立している** |

### 🔴 したがって本書の立場（OBP 3 本への当てはめ）

| ボトル | 有機の位置づけ | 言える／言えない |
|---|---|---|
| 🔴 **2022 Signature Cabernet Sauvignon** | 🔴 **産地は Estate ＋ Mount Veeder(Sage) ＋ Coombsville(Salumeh) ＋ Yountville(Devitt) ＋ Spring Mountain（非 estate）。**<br>🔴 **このうち Devitt のみが「2006 年から有機認証」、Estate が「organically farmed ＋ regenerative certified」、Sage が「organically farmed」、Salumeh が「commitment to organic practices」** | ⚠️ 🔴 **「オーガニックのワインです」とは言えない。**構成畑の一部しか認証を主張しておらず、しかもその認証を公的登録簿で確認できていない。**認証は「ワイン」ではなく「畑」に付いた主張である** |
| 🔴 **2023 Signature Chardonnay** | ⚠️ 🔴 **構成畑が同定できない**（蔵の 5 畑に Chardonnay が無い）。**したがって農法・認証を当てはめる対象そのものが不明** | ⚠️ 🔴 **農法について何も言わない** |
| 🔴 **2023 Signature Merlot** | 🔴 **産地は Oak Knoll ＋ Mount Veeder(Sage) ＋ Yountville(Devitt)。**⚠️ **Oak Knoll の畑は蔵の一覧に無い** | ⚠️ 🔴 **同上。「Devitt の有機認証畑が入っています」までなら言えるが、比率は不明** |

🔴 **3 本すべてについて共通して言えること（そして、それ以上は言えないこと）：**
🔴 **「Darioush は自社畑を所有し自ら耕すことを方針として掲げ、5 か所の畑をすべて有機的に farming していると書いています。
Devitt という畑は 2006 年から有機認証を持ち、乾地農法で灌漑をしません。
ただしワイン自体に有機やビオディナミの認証表示はありません。」**
🔴 **これは蔵の記述の範囲内に完全に収まり、卓上で嘘にならない。** → §Staff Notes ⚠️ ⑤

❓ **公式に無い**: 有機認証機関名、Estate の regenerative 認証の機関・番号・取得年、
Sage / Rahmat / Salumeh の認証の有無と年、被覆作物、堆肥、家畜の使用、耕起の有無、
「organically farmed」と「certified organic」の使い分けの基準。

---

## Winemaking

### 🔴 📄 OBP 3 本の per-vintage データ（**蔵のファクトシート PDF を可視面レンダリングで実読**）

| 項目 | 🔴 2022 Signature Cabernet Sauvignon | 🔴 2023 Signature Chardonnay | 🔴 2023 Signature Merlot |
|---|---|---|---|
| 🔴 **組成** | 📄 ✅ **100% Cabernet Sauvignon** | 📄 ✅ **100% Chardonnay** | 📄 ✅ 🔴 **84% Merlot, 16% Malbec** |
| 🔴 **産地（蔵の記述）** | 📄 **`Darioush Estate Vineyards in Napa Valley, Mount Veeder, Coombsville, and Yountville with contributions from Spring Mountain`** | 📄 **`Darioush Estate Vineyards in Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros`**<br>⚠️ ✅ **製品頁は `Darioush Estate Vineyards in Napa Valley and Los Carneros`（Mt. Veeder と Oak Knoll が無い）** | 📄 **`Darioush Vineyards in Oak Knoll, Mount Veeder, and Yountville`**（🔴 `Estate` の語が無い） |
| 🔴 **ラベル産地表示** | ✅ **`Napa Valley`** | ✅ **`Napa Valley`** | ✅ **`Napa Valley`** |
| 🔴 **収穫** | 📄 **手摘み・除梗** | 📄 🔴 **夜間手摘み（`Hand-harvested at night`）** | 📄 **手摘み・除梗** |
| 🔴 **発酵** | 📄 **ステンレスタンク** | 📄 🔴 **ステンレスで低温発酵、1〜2 週間** | 📄 **ステンレスタンク** |
| 🔴 **マロラクティック** | ⚠️ **記載なし** | 📄 🔴 **100% 実施（`undergoes 100% Malolactic fermentation`）** | ⚠️ **記載なし** |
| 🔴 **樽** | 📄 🔴 **21 か月、新フレンチオーク 75%** | 📄 🔴 **11 か月、新フレンチオーク 50% ＋ ニュートラル 50%** | 📄 🔴 **22 か月、新フレンチオーク 75%** |
| 🔴 **澱引き** | 📄 **年 2 回（`racked twice per year for clarity`）** | 📄 **瓶詰前に 1 回** | 📄 **瓶詰前に最低 1 回** |
| 🔴 **生産量** | 📄 ✅ **9,822 ケース**（PDF・製品頁とも一致） | ⚠️ 🔴 **PDF `3,680 ケース` ／ 製品頁 `2950 ケース` —— 食い違う** | 📄 ✅ **1,200 ケース**（PDF・製品頁とも一致） |
| 🔴 **醸造責任者** | 📄 ✅ **Hope Goldie** | 📄 ✅ **Hope Goldie** | 📄 ✅ **Hope Goldie** |
| 🔴 **蔵元価格** | 📄 **$140 / 750ml（$1,680 / 12 本）** | 📄 **$60 / 750ml（$720 / 12 本）** | 📄 **$80 / 750ml（$960 / 12 本）** |
| 🔍 **OBP 価格** | 🔍 **$420** | 🔍 **$230** | 🔍 **$280** |
| 🔍 **倍率** | 🔍 **約 3.0 倍** | 🔍 **約 3.8 倍** | 🔍 **約 3.5 倍** |
| ⚠️ **アルコール度数** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **pH / TA / Brix** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **収穫日・瓶詰日** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **樽の産地・製樽業者・容量** | ⚠️ **`French oak` までで、それ以上の記載なし** | ⚠️ **同左** | ⚠️ **同左** |

🔴 **分析値の不在は機械検索で証明した。**
🔴 **取得した生産者資料の全文（サイト 13 頁 ＋ 製品頁 3 件 ＋ ファクトシート 3 件、計 38,997 字）に対し、
`alcohol` / `alc.` / `% abv` / `\bpH\b` / `titratable` / `TA ` / `brix` / `harvest date` / `tons per acre` / `ton/acre` /
`bottled on` / `residual sugar` を機械検索して、**すべて 0 件**である。**
🔴 **参考：`yield` は 4 件あるが、いずれも「**naturally limit yields**」型の散文であって数値ではない。**
→ **すなわちこの蔵は、per-vintage の「造り」は詳細に公表するが、「分析値」は 1 つも公表しない。**

### 🏛 🔴 27 CFR との照合（**eCFR から条文を実取得して確認した**）

| 条文 | 逐語（eCFR `2026-08-01` 版） | 3 本への当てはめ |
|---|---|---|
| 🏛 **§4.23(a)** | 「**The names of one or more grape varieties may be used as the type designation of a grape wine only if the wine is also labeled with an appellation of origin as defined in § 4.25.**」 | 🔴 **3 本とも品種名を型式表示に使うため、産地表示が義務。ラベルの `Napa Valley` はこの義務に対応する。**「メニューが産地を足した」のではなく、**法が要求してラベルに載っている**ものである |
| 🏛 🔴 **§4.23(b)** | 「**the name of a single grape variety may be used as the type designation if not less than 75 percent of the wine is derived from grapes of that variety, the entire 75 percent of which was grown in the labeled appellation of origin area.**」 | 🔴 **CS 100% ✅ ／ Chardonnay 100% ✅ ／ Merlot 84% ✅（下限に対し余裕 9 ポイント）**<br>🔴 **Merlot は 3 本のうち唯一、単一品種ではない。** |
| 🏛 🔴 **§4.25(e)(3)(ii)** | 「**Not less than 85 percent of the wine is derived from grapes grown within the boundaries of the viticultural area.**」 | 🔴 **`Napa Valley` は AVA なので 85% 基準。**<br>🔴 **CS の構成 AVA（Napa Valley / Mount Veeder / Coombsville / Yountville / Spring Mountain District）はすべて Napa Valley AVA の内側にある。整合する**<br>⚠️ 🔴 **Chardonnay は `Los Carneros` を含む。Los Carneros AVA はナパ郡とソノマ郡にまたがり、ソノマ側は Napa Valley AVA の外である。**🔴 **しかも蔵自身が別の製品（2025 Signature Viognier）で「**Los Carneros (Sonoma)**」と明記している。**<br>→ ⚠️ 🔴 **Chardonnay のロス・カーネロス果実がナパ側かソノマ側かを、蔵は書いていない。85% 基準を満たしているかは生産者資料からは検証できない** → Open Questions 2 |
| 🏛 **§4.25(e)(3)(iv)** | 「**it has been fully finished within the State … within which the labeled viticultural area is located**」 | ✅ **蔵はナパ郡内で醸造している。整合する** |

⚠️ 🔴 **重要な但し書き：本書は「ラベルが違法である」とは一切主張しない。**
🔴 **TTB は 3 本のブランドに COLA を発行しており（`APPROVED`）、蔵は §4.25 の適用を当然に受けている。**
🔴 **本書が言うのは「蔵の公表する産地列挙だけからは、85% 基準の充足を独立に検証できない」という一点のみである。**

### ✅ 蔵全体の醸造思想

✅ **「**Meticulous attention to detail in the vineyard and minimal cellar handling.**」（CS・Merlot のファクトシートに共通する定型句）**
✅ **「**Echoing this bold spirit, our winemaking approach is a celebration of new-world freedom, old-world finesse, and timeless flare.**」**
✅ **「**Masters of their craft, the Winemaking Team maintains a student's mindset — a winemaking philosophy that centers on
continuous improvement and a joy of experimentation.**」**
🔴 **構造的に見れば、3 本は「畑で作り込み、蔵では触らない」という同一の設計思想の 3 変奏である。
赤 2 本は完全に同じ手順（手摘み → 除梗 → ステンレス発酵 → 新樽 75% で 21〜22 か月）で、違いは月数 1 か月と品種だけである。**

---

## Style

🔴 **この蔵は 3 本すべてに公式テイスティングノートを付けている。Eric Rodez と正反対である。**
📄 ✅ **以下はすべて蔵自身の逐語。第三者の評は 1 件も使っていない。**

### 🔴 2022 Signature Cabernet Sauvignon

📄 ✅ **「**A study in elegance and poise, our flagship Signature Cabernet Sauvignon seamlessly balances structure and depth
with vibrant fruit tone and earth-driven complexity. The 2022 vintage—a pure varietal expression—opens with bold aromas of
ripe blackcurrant and crushed blueberries, unfolding into layers of sun-dried fig, black raspberry, and juicy Damson plum.
Notes of dark cocoa, spiced sandalwood, and smoked thyme weave through the expansive palate, enhancing its rich, velvety texture.
Firm yet polished tannins extend through a satisfying finish, accented by hints of graphite, dried lavender, and a lift of
candied orange peel. This sophisticated wine promises to evolve beautifully with cellar age.**」**

✅ **蔵の位置づけ（DARIOUSH DISTINCTION）：「**The hallmark of Darioush Signature Cabernet Sauvignon is its **seamlessness**,
the result of decades of meticulous vineyard management of our **cooler climate, Southern Napa Valley sites**.**」**
🔴 **蔵はこれを `our flagship wine` と呼ぶ。**⚠️ **ただし製品体系上の最上位は Darius II である（`crown jewel`）。
`flagship` と `crown jewel` を蔵は使い分けている。**

### 🔴 2023 Signature Chardonnay

📄 ✅ **「**Bursting to life with vibrant notes of juicy green apple and tangy key lime, 2023 Signature Chardonnay makes an
exceptionally bright and refreshing introduction. On the palate, a silky, plush profile reveals notes of crisp Bosc pear and
freshly baked tart tatin gently accented by hints of clove and nutmeg. The wine strikes an ideal balance of high fruit tone,
minerality, and baking spice hints that add warmth and elegance to the long, enjoyable finish.**」**

✅ **蔵の位置づけ：「**The hallmark of Darioush Signature Chardonnay is its **progressive style of integrating precision,
richness, and complexity**.**」**
🔴 **造りとの対応：**マロラクティック **100%** ＋ 新樽 **50%**（残り 50% はニュートラル）＋ **11 か月**。
**「richness」の側はマロ 100% と新樽 50% から、「precision」の側は夜間手摘みと低温ステンレス発酵から来ている。
これは造りからの帰結であって、蔵が味を描写したものではない。卓上ではその区別を守る。**

### 🔴 2023 Signature Merlot

📄 ✅ **「**The 2023 vintage opens with expressive aromatics of lavender, fresh sage, and mineral tones reminiscent of wet stone
and graphite. Dark cherry and plum skin are layered with subtle blueberry and cocoa powder, recalling the depth and freshness
of a cool, unhurried harvest. On the palate, the wine is fruit-forward and generous, yet light on its feet, with a plush
mid-palate shaped by seamlessly integrated oak and hints of cedar. Fine, powdery tannins lend a poised, tactile structure,
carrying the wine through a long, graceful finish. Balanced and refined, the 2023 Merlot offers both immediate appeal and
the quiet promise of evolution in bottle.**」**

✅ **蔵の位置づけ：「**Aromatic complexity and varietal typicity define Darioush Signature Merlot. Meticulous vineyard practices,
paired with the distinctive microclimates and soils of Southern Napa Valley—**from Mount Veeder to the valley floor**—naturally
limit yields and guide even ripening, shaping a wine that is **plush in texture yet precise and focused in form**.**」**
🔴 **蔵は「a cool, unhurried harvest」と 2023 年の性格に触れる。3 本のうちヴィンテージの性格に言及するのはこれだけである。**

### ⚠️ 2022 / 2023 の作柄について

⚠️ 🔴 **蔵はヴィンテージ・レポートを 1 件も公表していない。sitemap 209 URL の機械列挙に `vintage report` に相当する頁は存在しない。**
✅ **年について蔵が書くのは、2022 CS の「**Our estate vineyards in the Mount Veeder and Napa Valley AVAs have hit their stride**」と、
2023 Merlot の「**a cool, unhurried harvest**」の 2 文だけである。**
→ 🔴 **これ以上を語らない。**

⚠️ 🔴 **蔵の製品頁は第三者の評点（Decanter 92 / Wine Spectator 92 / James Suckling / Owen Bargreen / The Wine Independent 等）を
掲載しているが、本書はこれを事実源として一切使っていない。**
🔴 **理由は内容ではなく**著作者**である。評は蔵の著作物ではない。生産者ドメイン上にあることは、生産者の記述であることを意味しない。**

---

## Important Cuvées

### 🔴 まず論点を決着させる —— `Signature` とは何か

| 検証 | 結果 |
|---|---|
| ✅ **蔵自身が使う名称か** | 🔴 **使う。**`/shop/wine/darioush-signature` という専用カテゴリを持ち、製品名は `2022 Darioush Signature Cabernet Sauvignon` である（ファクトシートの見出しがこれ） |
| 🔴 **フロントラベルに印字されているか** | 🔴 **されていない。**✅ **公式ボトルショット 3 点を拡大実読した。CS は `メダイヨン / 2022 / Napa Valley Cabernet Sauvignon / DARIŌUSH` の 4 要素、Chardonnay は同構成、Merlot は `DARIŌUSH / メダイヨン / Napa Valley Merlot / 2023 / Darioush の署名` の 5 要素。**🔴 **`SIGNATURE` はどこにも無い**<br>🏛 **傍証：TTB COLA 37 件に fanciful name `SIGNATURE` は 0 件** |
| 🔴 **キュヴェ名か、レンジ名か** | 🔴 **レンジ名である。**🔴 **決定打は `2023 Signature Pinot Noir, **Russian River Valley**` と `2025 Signature Viognier`（`Oak Knoll (Napa Valley) and Los Carneros (Sonoma)`）——`Signature` は産地を跨ぐ。産地に紐づかない以上、これは階層名でしかありえない**<br>🔴 **`Signature` レンジは 8 品種：Cabernet Sauvignon / Shiraz / Cabernet Franc / Pinot Noir / Merlot / Viognier / Chardonnay / Sauvignon Blanc** |
| 🔴 **では「ワインの名前」は何か** | 🔴 **ラベル上は `Napa Valley Cabernet Sauvignon` / `Napa Valley Chardonnay` / `Napa Valley Merlot`。**<br>🔴 **蔵の製品名としては `Signature Cabernet Sauvignon` 等。**<br>🔴 **すなわち「`Signature` はレンジ、品種がワイン」である。OBP の `'Signature,' Napa Valley Cabernet Sauvignon` は、レンジ名 ＋ ラベル逐語という正しい合成である** |
| 🔴 **`Napa Valley Cabernet Sauvignon` は「カテゴリ語をキュヴェ名として印字した」例か** | 🔴 **違う。ラベルにその通り印字されている。**<br>🔴 **Grgich `'Estate,'`／Mayacamas `Red Wine`／Harlan `Oakville Proprietary Blend`／Abreu の品種欠落という 4 例のパターンは、**本件には当てはまらない**。**<br>🔴 **Batch 10 の Chateau Montelena と同型の「クリーンな反証例」である。パターンの存在は、当該行がそのパターンの実例であることの証拠にならない** |
| **判定** | 🔴 **① `Signature` は蔵のレンジ名であり、フロントラベルには印字されていない。**<br>🔴 **② `Napa Valley <品種>` はフロントラベルの逐語である。**<br>🔴 **③ したがって OBP の印字は正しい。誤りがあるのは OBP ではなく、`_parts` のフィールド割り当てである** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `unresolved`・`confidence 0.0`**）

**3 行に共通する事実**
🔍 **`source_producer_raw` `Darioush`／`normalized_producer` `darioush`／`normalized_cuvee` `Signature`（3 行とも同一）／
`_collision_risk` `LOW`／`source_quality_flags` 空／`proposed_canonical_*` はすべて `null`。**
🔍 **matcher の evidence は 3 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Darioush'`」。**
→ 🔴 **これは正しい挙動である**（→ §Canonical Conflict ①）。

#### 🔴 行 1 —— `obp-beverage-2026-08:20667de883`（**2023 Signature Chardonnay** / $230 / `UNITED STATES | WHITE > NAPA`）

| | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **蔵の製品頁 `/shop/product/2023-signature-chardonnay/` が現存し、📄 専用ファクトシート PDF もある** |
| 🔴 **ラベル実読** | ✅ 🔴 **`メダイヨン` / `2023`（赤） / `Napa Valley Chardonnay` / `DARIŌUSH`** |
| 🔴 **組成** | 📄 🔴 **100% Chardonnay。**🏛 **§4.23(b) の 75% 基準を大きく上回る** |
| 🔴 **造り** | 📄 🔴 **夜間手摘み ／ ステンレスで低温発酵 1〜2 週 ／ 新フレンチオーク 50% ＋ ニュートラル 50% で 11 か月 ／ マロラクティック 100% ／ 瓶詰前 1 回澱引き** |
| ⚠️ 🔴 **生産量** | ⚠️ 🔴 **蔵の 2 資料が食い違う。PDF `3,680 ケース` / 製品頁 `2950 ケース`。本書は決めない** |
| ⚠️ 🔴 **産地** | ⚠️ 🔴 **蔵の 2 資料が食い違う。PDF `Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros` / 製品頁 `Napa Valley and Los Carneros`**<br>⚠️ 🔴 **さらに蔵の 5 畑のどこにも Chardonnay が植わっていない。エステート果実であることは確認できない** |
| ⚠️ 🔴 **Los Carneros 問題** | ⚠️ 🔴 **蔵は別製品で `Los Carneros (Sonoma)` と書く。ソノマ側であれば Napa Valley AVA の 85% 基準に算入できない。判定不能** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

#### 🔴 行 2 —— `obp-beverage-2026-08:93c107364e`（**2022 Signature Cabernet Sauvignon** / $420 / `UNITED STATES | RED > NAPA`）

| | 結果 |
|---|---|
| 🔴 **ラベル実読** | ✅ 🔴 **`メダイヨン` / `2022`（赤） / `Napa Valley Cabernet Sauvignon` / `DARIŌUSH`** |
| 🔴 **組成** | 📄 🔴 **100% Cabernet Sauvignon。**📄 **蔵は本文でも「**a pure varietal expression**」と念を押している** |
| 🔴 **造り** | 📄 🔴 **手摘み・除梗 ／ ステンレスタンク発酵 ／ 新フレンチオーク 75% で 21 か月 ／ 年 2 回澱引き** |
| ✅ **生産量** | 📄 ✅ **9,822 ケース（PDF・製品頁一致）** |
| 🔴 **産地** | 📄 🔴 **`Darioush Estate Vineyards in Napa Valley, Mount Veeder, Coombsville, and Yountville **with contributions from Spring Mountain**`**<br>🔴 **蔵の畑一覧と突き合わせると Estate(Napa Valley) / Sage(Mount Veeder) / Salumeh(Coombsville) / Devitt(Yountville) に対応し、Spring Mountain だけが非 estate と読める。整合する**<br>✅ **Rahmat Vineyard も蔵が「**for both our Signature Cabernet Sauvignon and Darius II**」と名指しする（2021 年から）。⚠️ ただしファクトシートの産地欄に Rahmat が現れる AVA 名は無い** |
| 🏛 **法適合** | 🏛 ✅ **構成 AVA がすべて Napa Valley AVA 内。85% 基準と整合する（唯一クリーンな 1 本）** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

#### 🔴 行 3 —— `obp-beverage-2026-08:eea40631fb`（**2023 Signature Merlot** / $280 / `UNITED STATES | RED > NAPA`）

| | 結果 |
|---|---|
| 🔴 **ラベル実読** | ✅ 🔴 **`DARIŌUSH` / `メダイヨン` / `Napa Valley Merlot` / `2023`（赤） / `Darioush` の署名（スクリプト体）**<br>🔴 **CS・Chardonnay とレイアウトが異なる。ブランド名が最上段に来て、署名が入る** |
| 🔴 🔴 **組成** | 📄 🔴 **84% Merlot, 16% Malbec。**🔴 **単一品種ではない**<br>🏛 **§4.23(b) の 75% 基準は満たす（余裕 9 ポイント）**<br>🔴 **Malbec は Sage Vineyard（Mount Veeder）に植わっている。産地欄の `Mount Veeder` と整合する** |
| 🔴 **造り** | 📄 🔴 **手摘み・除梗 ／ ステンレスタンク発酵 ／ 新フレンチオーク 75% で 22 か月 ／ 瓶詰前に最低 1 回澱引き** |
| ✅ **生産量** | 📄 ✅ **1,200 ケース（PDF・製品頁一致）。3 本で最も少ない** |
| 🔴 **産地** | 📄 🔴 **`Darioush **Vineyards** in Oak Knoll, Mount Veeder, and Yountville`**<br>🔴 **他 2 本が使う `Estate` の語がここだけ無い。**⚠️ **意図的か表記ゆれかは判別できない**<br>⚠️ **Oak Knoll に対応する畑が蔵の一覧に無い** |
| ⚠️ 🔴 **PDF の不可視層** | ⚠️ 🔴 **同じ PDF に `100% Merlot` ／ `Napa Valley Oak Knoll AVA, Sage Vineyard – Mount Veeder` ／ `Limited Library Release` という別ワインのデータ層がある。機械抽出すると 100% を拾う。可視面は 84%/16% である** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

---

## Staff Notes

⚠️ ① 🔴 **`Signature` はラベルに書いていない。メニューの表記はレンジ名である。**
**ラベルに印字されているのは `DARIŌUSH` と `Napa Valley Cabernet Sauvignon`（等）とヴィンテージだけ。**
**客がボトルを見て「シグネチャーってどこに書いてあるの?」と聞いたら、
「シグネチャーはダリオッシュの中核シリーズの名前で、ラベルには品種と産地だけが入ります」と正確に返す。**

⚠️ ② 🔴 **メルローは 100% メルローではない。84% メルロー ＋ 16% マルベックである。**
🔴 **「メルロー 100% です」と言わない。**「マルベックが 16% 入ります。マルベックはマウント・ヴィーダーのセージ・ヴィンヤードのものです」まで言える。
🔴 **米国法（27 CFR §4.23(b)）は品種表示に 75% 以上を課す。84% は適法である。**

⚠️ ③ 🔴 **3 本とも `Napa Valley` はラベルの印字であって、メニューの補足ではない。**
**しかも米国法は品種名を名乗るワインに産地表示を義務づけている（§4.23(a)）。
「ナパ・ヴァレーと書いてあるのは法律上そう書かねばならないからで、実際はもっと細かい畑から来ています」が正確な説明である。**

⚠️ ④ 🔴 **「エステートです」と断言しない。**
🔴 **カベルネだけは蔵が `with contributions from Spring Mountain` と書いて自社外の果実を明示しており、
逆にそれ以外は自社畑と読める。**
🔴 **一方シャルドネは、蔵が公表する 5 つの自社畑のどこにもシャルドネが植わっていない。
「エステート・ヴィンヤード」と書かれてはいるが、畑を特定できない。**
🔴 **メルローの産地欄だけ `Estate` の語が落ちている。**
→ **言ってよい：「自社畑を所有して自分たちで耕すことを方針に掲げている蔵です」。**
→ **言わない：「このシャルドネは自社畑 100% です」。**

⚠️ ⑤ 🔴 **「オーガニックのワインです」と言わない。**
🔴 **蔵が言うのは畑の農法であって、ワインの認証ではない。ラベルに有機表示は無い。**
🔴 **言ってよい：「5 つの自社畑をすべて有機的に耕していると蔵が書いています。デヴィット・ヴィンヤードという畑は 2006 年から有機認証で、
灌漑をしない乾地農法です」。**
🔴 **言わない：「オーガニック認証のワイン」「ビオディナミ」。**（蔵は `Demeter` も `biodynamic` も 1 度も書いていない。実測 0 件。）
⚠️ **蔵は「全ての畑が Fish Friendly Farming」と総論で書くが、公的名簿に載っているのは 3 畑（Estate / Sage / Devitt）だけである。
「全部が」とは言わない。**

⚠️ ⑥ 🔴 **アルコール度数を聞かれたら「公表されていません」と答える。**
**蔵は 3 本のいずれについても、アルコール・pH・TA・Brix・収穫日・瓶詰日を 1 つも公表していない。
取得した全資料 38,997 字の機械検索で 0 件である。ボトルの裏ラベルを見るのが唯一の経路。**

⚠️ ⑦ 🔴 **シャルドネの生産本数を数字で言わない。**
**蔵の製品頁は `2950 cases`、蔵のファクトシートは `3,680 cases` と書いている。同じ蔵の 2 資料が食い違う。
（カベルネ 9,822 ケースとメルロー 1,200 ケースは 2 資料が一致するので、こちらは言ってよい。）**

⚠️ ⑧ 🔴 **`Darius II` と `Signature Cabernet Sauvignon` を取り違えない。**
**`Darius II` は蔵が `crown jewel` と呼ぶ最上位で、産地欄は `Darioush Winery Estate, Sage Vineyard (Mount Veeder),
Rahmat Vineyard, and Spring Mountain`、`Exclusively for First Offering Members`。**
**`Signature Cabernet Sauvignon` は蔵が `our flagship wine` と呼ぶが、階層としては Darius II の下である。
`flagship` と `crown jewel` を蔵は使い分けている。**

⚠️ ⑨ **醸造責任者は `Hope Goldie` である。**
**3 本すべてのファクトシートと製品頁が `winemaker` として名指しする。**
⚠️ **ただし蔵のチーム紹介頁（7 名）に彼女は載っておらず、そこに載る `Michael Tracy` の肩書きは `Vice President, Winemaking` である。
2 人の関係を蔵は説明していない。聞かれたら「ワインメーカーはホープ・ゴールディーと記載されています」までにとどめる。**

⚠️ ⑩ **建築の話は「ワインの話」ではない。**
**この蔵はペルシア様式の石造建築で広く知られるが、蔵の公式資料には設計者も竣工年も石材の産地も書かれていない。
ラベルの金のメダイヨンがペルセポリス様式のレリーフであることは実物で確認できるが、その図像の出典も蔵は書いていない。
建築を語るときは、実測できることだけにする。**

⚠️ ⑪ **創業年は 1998 年、初ヴィンテージは 1999 年。**
**創業者は `Darioush Khaledi` と妻 `Shahpar Khaledi`。イラン生まれ、土木技師、渡米後カリフォルニアで
「一時は州最大の家族経営食料品事業」を築いた実業家である。現在は娘の `Sally Khaledi` が段階的に経営を引き継いでいる。**
**シラーズ（イランの都市）の名を「Shiraz」という品種名と混同させない —— 蔵が Shiraz を造るのは意図的な掛詞だが、
文化的なシラーズと品種のシラーは別物である。蔵はこの点を明示的には説明していない。**

⚠️ ⑫ 🔴 **蔵元価格と卓上価格の差を知っておく。**
**蔵元価格は CS $140 / Chardonnay $60 / Merlot $80。OBP は $420 / $230 / $280 で、それぞれ約 3.0 / 3.8 / 3.5 倍。**
**特にシャルドネの倍率が 3 本で最も高い。**

---

## Akio's Insight

---

## Canonical Conflict

### 🔴 ① 本件は gap である。conflict ではない。そして matcher の挙動は正しい。

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Darioush`（case-insensitive, strip）** | 🔴 **0 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `darioush`（case-insensitive）** | 🔴 **0 件**（Batch 10 Leflaive・Batch 16 Geoffroy 型の偽陽性を排除するため、`producer` フィールドではなくレコード全文で検査した。**偽陽性も真陽性も 0 である**） |
| **参考：`napa` の部分一致** | **47 件** |
| **参考：`silverado` の部分一致** | 🔴 **0 件** |
| **参考：`chappellet` の部分一致** | 🔴 **0 件**（→ ② を参照） |

🔴 **`Darioush` は canonical にまったく存在しない。3 行すべてが gap である。**
🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical にも `REGISTER.md` にも intake にも触れていない。**

🔴 **かつ、matcher はこれを正しく処理している。**
🔍 **evidence は 3 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Darioush'`」であり、
`proposed_canonical_producer = null`・`confidence 0.0`・`unresolved`。**
🔴 **Batch 15 が確立したとおり、`unresolved` ＋ `0.0` には少なくとも 4 つの異なる原因があり、
`evidence` 文字列を読まなければ判別できない。本件の原因は明確に
「**canonical に候補が 1 件も存在しないため、提案すべきものが無かった**」である。**
🔴 **Batch 12 型の過剰提案でも、Batch 14 Promontory 型の過少提案でもない。本 3 行は matcher の正常系（positive control）である。**

### 🔴 ② `Signature` の生産者スコープ —— **ブリーフの前提を、実測が部分的に否定した**

🔍 🔴 **本ブリーフは「`Signature` は複数の無関係な生産者が使う階層名であり、producer scope なしの matcher が交差結合しうる」と想定していた。
canonical を実測した結果は次のとおりである。**

| 走査 | 件数 |
|---|---|
| **レコード全文への `signature` 部分一致** | **88 件** |
| 🔴 **`name` フィールドに `signature` を含むレコード** | 🔴 **0 件** |
| 🔴 **`winemaking` フィールド等、名称以外の本文にのみ含むレコード** | 🔴 **88 件（＝全件）** |

🔴 **すなわち canonical の 88 件はすべて散文中の「signature（特徴的な）」という英単語であって、
キュヴェ名としての `Signature` は canonical に 1 件も存在しない。**
🔴 **Batch 10 の Leflaive（16 ヒット中 7 件のみが正解）、Batch 16 の Geoffroy（10 ヒット中 5 件が本文由来の偽陽性）と同型の罠であり、
本件では **偽陽性率 100%** である。**

🔴 **さらに Chappellet 自身も canonical に 0 件である。**
→ 🔴 **したがって「Chappellet と Darioush の `Signature` が canonical 上で衝突する」という事態は、現時点では**存在しない**。**
→ 🔴 **衝突は canonical 側ではなく **メニュー（OBP）側**にある。両者が同じ `'Signature,'` という印字でメニューに並ぶという事実は残る。**
→ 🔒 **`CDX-24` が定めるとおり producer identity を緩めてはならない、という原則は本件でも当然に妥当する。
ただしその根拠は「canonical に既に衝突がある」ことではなく、「将来 2 生産者を昇格させたときに衝突する」ことである。**
→ 🔒 **matcher の設計判断であり本書では決めない。**

### 🔴 ③ `CDX-20` / `CDX-29` —— **`_parts` の役割が物理ラベルに対して反転している**

🔍 🔴 **3 行の `_parts` は次のとおり（3 行とも同型）：**

```
{"label": "Signature", "appellation": "napa valley",
 "appellation_display": "Napa Valley Cabernet Sauvignon",
 "printed_rest": "Napa Valley Cabernet Sauvignon",
 "varietal": "cabernet sauvignon", "style": null, "rank": null, "parens": [], "flags": []}
```

🔴 **ラベル実読の結果と突き合わせると、こうなる：**

| `_parts` フィールド | 値 | 🔴 物理ラベル上の実際 |
|---|---|---|
| 🔴 **`label`** | **`Signature`** | 🔴 **ラベルに存在しない。**蔵のレンジ名である |
| 🔴 **`appellation_display` / `printed_rest`** | **`Napa Valley Cabernet Sauvignon`** | 🔴 **ラベルにこの通り 1 行で印字されている** |
| **`appellation`** | **`napa valley`** | ✅ **ラベルの産地表示として正しい。かつ 27 CFR §4.25(e) の AVA 表示である** |
| **`varietal`** | **`cabernet sauvignon`** | ✅ **ラベルの品種表示として正しい。かつ §4.23 の型式表示である** |

🔴 **つまり `CDX-20`（「産地を正当に含む製品名の過剰分割」）の適用は、本件では単純ではない。**
🔴 **分割そのもの（`appellation` ＋ `varietal`）は**意味論的に正しい** —— ラベルの `Napa Valley Cabernet Sauvignon` は
実際に「AVA 表示 ＋ 品種表示」という 2 つの法定要素の連結であって、キュヴェ名ではないからである。**
🔴 **問題はそこではなく、`label` に「ラベルに無い語」が入っていることである。**
🔴 **`CDX-29`（`_parts.varietal` と `appellation_display` にキュヴェ名でない語が入る）は本件でも観測されるが、
本件ではそれが**正しい**。ラベルにキュヴェ名が存在しないのだから、キュヴェ名でない語しか入りようがない。**
→ 🔒 **記述にとどめる。**

### 🔴 ④ `normalized_cuvee` が 3 行とも `Signature` —— **生産者内での衝突**

🔍 🔴 **3 行の `normalized_cuvee` はすべて `Signature` である。**
🔴 **すなわち Chardonnay / Cabernet Sauvignon / Merlot という 3 つの異なるワインが、
同一生産者の下で**同一のキュヴェキー**に潰れている。**
🔴 **これは生産者間の衝突（② が扱った問題）ではなく、**生産者内**の衝突である。**
🔴 **このまま canonical へ昇格させると、Darioush の下に `Signature` というキュヴェが 3 つ（あるいは 1 つに統合されて）並ぶ。**
🔴 **しかも `Signature` レンジは実際には 8 品種あり、うち 1 本（Pinot Noir）は Napa Valley ですらない。**
→ 🔒 **スキーマ／昇格ルールの判断であり本書では決めない。** → Open Questions 4

### ⚠️ ⑤ 🔴 **生産者のファクトシート PDF が「別のワインのデータ」を不可視層として抱えている（取り込みハザード）**

🔴 **3 件の PDF のテキストストリームを機械抽出したところ、可視面とは異なる組成・産地・醸造者・供給状況のブロックが同居していた。**

| PDF | 可視面 | 🔴 不可視／重複層に含まれる別データ |
|---|---|---|
| **2022 Signature Cabernet Sauvignon** | **`100% Cabernet Sauvignon` / `9,822 cases` / `Hope Goldie`** | 🔴 **`76% Cabernet Sauvignon, 20% Merlot, 2% Malbec, 2% Petit Verdot` / `Darioush Estate Vineyard Napa Valley` / `WINEMAKERS Hope Goldie, Steve Devitt` / `Limited Library Release`** |
| **2023 Signature Chardonnay** | **`100% Chardonnay` / `3,680 cases`** | 🔴 **`Napa Valley, Mt. Veeder, Oak Knoll and Los Carneros`（カンマ位置が異なる別版） / `Limited Library Release`** |
| **2023 Signature Merlot** | **`84% Merlot, 16% Malbec` / `1,200 cases`** | 🔴 **`100% Merlot` / `Darioush Estate Vineyards Napa Valley Oak Knoll AVA, Sage Vineyard – Mount Veeder` / `WINEMAKER Hope Goldie, Steve Devitt` / `Limited Library Release`** |

🔴 **PDF を単純にテキスト抽出するパイプラインは、Merlot について「100% Merlot」という**法的に意味の異なる誤った組成**を取り込む。**
🔴 **本書は 1 頁を目視レンダリングして可視面を確定してから数値を採った。**
🔴 **これは Batch 15 の CDX-27（canonical 本文がインポーター広告の逐語コピー）と同型の「出所は正しいが内容が別物」の事例であり、
生産者ドメインの一次資料であっても機械抽出をそのまま信じてはならないことを示す。**
→ 🔒 **本書はこれを 1 度記録するにとどめ、実装調査には入らない。**

### ⚠️ ⑥ **matcher の生産者母数と canonical export の実測値が 1 件ずれる**

🔍 **matcher の evidence は「`canonical 384 生産者`」と書く。**
🔍 🔴 **`db_wine_canonical.json`（928 レコード）の `producer` フィールドを実測すると、
空白を除いた distinct は **383** である（空の `producer` を持つレコードは 0 件）。**
→ ⚠️ **matcher が参照する生産者宇宙と、本書が読んだ export の間に 1 件の差がある。**
→ 🔒 **記述にとどめる。**

### ⚠️ ⑦ **canonical の USA モデリングと本件の齟齬**

🔍 **canonical の USA レコードは 79 件、**すべて `region = 'California'`**（Batch 9 の所見が再現した）。**
🔍 **`subregion` は `Napa Valley — Oakville`（10）／`— Rutherford`（4）／`— St. Helena`（4）／`— Stags Leap District`（3）…
という「Napa Valley — 下位 AVA」形式が主流で、**素の `Napa Valley` は 2 件しかない**。**
🔴 **Darioush の 3 本はラベル上 `Napa Valley` であり、下位 AVA を名乗らない。しかも果実は 3〜5 の下位 AVA にまたがる。**
🔴 **Batch 9 の Ark は canonical が `Howell Mountain` を主張しラベルが `Napa Valley` だった（canonical が細かすぎた）。
Batch 10 の Montelena は `Napa Valley — Calistoga` が §9.209 で裏づけられた（canonical が正しかった）。**
🔴 **本件は第三の型である —— **ラベルが意図的に上位 AVA を名乗り、それが法（§4.25(e)(3)）の要求である**ケース。
下位 AVA を `subregion` に書き込むことは、この 3 本については**ラベルに反する**。**
→ 🔒 **昇格時のルール判断であり本書では決めない。** → Open Questions 4

### ⚠️ ⑧ **canonical のスキーマが、この蔵の一次資料を受け止められない**

🔍 **canonical のフィールドは
`aging / appellation_id / color / confidence_note / country / description / description_en / dosage / drinking_window /
food_pairings / founded_year / glassware / grapes / house_style / id / indicator / name / obp_format / obp_note /
obp_note_en / producer / region / serving_temp / subregion / tags / tasting / tasting_en / terroir / type / vintage / winemaking`。**
🔴 **本ドシエが確定した一次データのうち、**格納先の無いもの**：**
**① ブレンド比率（84% Merlot / 16% Malbec）② 新樽比率（75%）と樽熟月数（21 / 22 / 11）③ 生産ケース数
④ 蔵元価格 ⑤ 醸造責任者名 ⑥ 畑ごとの面積・土壌・樹齢・標高 ⑦ estate / purchased の別 ⑧ 出所 URL と取得日。**
🔴 **⑧ の不在は Batch 15 の `CDX-26` / `CDX-27` が示した「canonical に来歴フィールドが無い」問題そのものである。**
→ 🔒 **スキーマの判断であり本書では決めない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| 🔴 **(a) 公的登録簿に実在の運営者名** | 🏛 🔴 **完全合格。本ドシエで最も強い真正性の根拠である。**<br>🏛 **TTB Public COLA Registry（COLA `22122001000631`、status `APPROVED`）の `Plant Registry/Basic Permit` 欄が
`BW-CA-6165` ／ **`DARIOUSH KHALEDI WINERY, LLC`** ／ `4240 SILVERADO TRL, NAPA, CA 94558` を返す**<br>🔴 **同じ住所が ①サイト全ページのフッター ②ファクトシート PDF のフッター（`4240 Silverado Trail · Napa, California 94558 · 707-257-2345 · f 707-257-3132 · darioush.com`）に一致する**<br>🔴 **ファクトシート PDF 自身が `darioush.com` を自社ドメインとして印字しており、ドメインと法人の結合が生産者著作文書の側から裏づけられる** |
| **(b) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は無い。全ページ末尾は `© 2026 Darioush. All Rights Reserved.`<br>⚠️ **`A FINE site.` は制作会社のクレジットである。アフィリエイト表示・比較サイトへの誘導は 0 件** |
| 🔴 **(c) 第三の公的名簿との一致** | 🏛 🔴 **合格。**Fish Friendly Farming の公認農場名簿が `Darioush Estate Vineyard` と `Darioush Sage Vineyard` を掲載し、**`Winery` 欄に `Darioush Winery` と書く**。さらに `Darioush Devitt Vineyard FKA Grigsby Vineyard` を掲載する<br>🔴 **TTB（連邦）と FFF（民間認証）の 2 つの独立した第三者名簿が、同じ事業体を指している** |
| **(d) 商業・法務フッターの整合** | ✅ **合格。**`/privacy-policy/` `/policies/` `/accessibility/` `/contact-us/` `/distributors/` `/careers/` `/press-media/` が実在。自社 EC（`/checkout/`）とクラブ会員制度（`/membership/`）が稼働している<br>✅ **⚠️ Eric Rodez で見つかったようなテーマのデモコンテンツ残存は 0 件。sitemap 209 URL のすべてが実在の蔵の内容である** |
| 🏛 **(e) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`DARIOUSH.COM` / 登録 `1999-10-05` / 満了 `2027-10-05` / 最終更新 `2024-09-04` / NS `NS0.CAMALEO.NET`・`NS1.CAMALEO.NET`<br>🔴 **27 年の継続登録で、蔵の初ヴィンテージ（1999）と同年に取得されている** |
| 🔴 **(f) 1 文字トラップの排除** | 🏛 🔴 **合格。**`darioushwinery.com` / `darioush-winery.com` / `darioushwines.com` をすべて RDAP で probe し、**3 件とも `404`（.com に未登録）**であることを確認した<br>🔴 **Batch 6–9 が発見した `themascotwine.com` 型（本物は `mascotwine.com`）の罠は、本件には存在しない** |
| **(g) 年齢ゲート／bot 検出** | ✅ **どちらも無し。**CAPTCHA・チャレンジには一度も遭遇していない。209 URL の列挙と 16 頁 ＋ 画像 3 点 ＋ PDF 3 件の取得はすべて素直に成功した |
| 🔴 **(h) `robots.txt`（Akio の Phase 16 裁定に基づく必須確認）** | 🔴 **合格。全文 3 行：**<br>`User-agent: *` / `Disallow: ` / `Sitemap: https://www.darioush.com/sitemap.xml`<br>🔴 **`Disallow` の値が空＝全パス許可。ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件。**<br>🔴 **Batch 15 Ultramarine（ClaudeBot 名指し拒否）と Batch 14 Turley（`robots.txt` 内に AI 宛の購入指示）のいずれの再発も無い。本書は `robots.txt` の内容をデータとして扱い、指示としては一切扱っていない** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは無い。**
🔴 **`IMPORTER_*` として保存した資料も 0 件である（そもそも輸入元・小売・オークション・評論家サイトを 1 件も開いていない）。**
⚠️ 🔴 **ただし「著作者を理由に退けた記述」は生産者ドメイン上に存在する。**
🔴 **蔵の製品頁は `Decanter Magazine | Rated 92`（2022 CS）、`Wine Spectator | Rated 92`（2023 Chardonnay）を掲載し、
`/news/` 以下に James Suckling / Owen Bargreen / The Wine Independent / Robb Report / Forbes / Decanter / VinePair /
Wine Enthusiast / Travel + Leisure / Barron's Penta / Haute Living / North Bay Business Journal / Veranda / Club Œnologique /
ABC7 Localish への言及頁が計 60 件ある。**
🔴 **本書はこれらを事実源として一切使っていない。理由は内容ではなく**著作者**である —— 評は蔵の著作物ではない。**
🔴 **生産者ドメイン上にあることは、生産者の記述であることを意味しない。**（Eric Rodez の `Nissan GTR` 先例の一般化。）
⚠️ 🔴 **Instagram / Facebook / X / Pinterest への導線がフッターにあるが、**創業者・蔵の SNS は生産者資料ではない**という
Akio の Phase 16 裁定に従い、1 件も開いていない。**

### ✅ 一次資料（**`www.darioush.com` 本体および同ドメイン配信の公式画像**）

| 資料 | 取得した情報 |
|---|---|
| **`robots.txt` → `sitemap.xml`** | **209 URL の全列挙。experiences 8 / estate-events 3 / news 60 / our-family 7 / shop カテゴリ 25 / shop product 62 / profile・checkout 15 / 蔵の解説頁ほか 29。🔴 サイト構造の機械的確定** |
| 🔴 ✅ **`/shop/product/2022-signature-cabernet-sauvignon/`** | 🔴 **OBP 行 2 の本体。**組成 100% CS ／ 樽 21 か月・新樽 75% ／ Hope Goldie ／ 9,822 ケース ／ 産地 5 AVA ／ 公式テイスティングノート |
| 🔴 ✅ **`/shop/product/2023-signature-chardonnay/`** | 🔴 **OBP 行 1 の本体。**組成 100% Ch ／ 樽 11 か月・新樽 50%＋ニュートラル 50% ／ **2950 ケース**（PDF と食い違う） ／ 産地 `Napa Valley and Los Carneros`（PDF と食い違う） ／ 公式ノート |
| 🔴 ✅ **`/shop/product/2023-signature-merlot/`** | 🔴 **OBP 行 3 の本体。**組成 **84% Merlot / 16% Malbec** ／ 樽 22 か月・新樽 75% ／ 1,200 ケース ／ 産地 `Darioush Vineyards in Oak Knoll, Mount Veeder, and Yountville` ／ 公式ノート |
| 🔴 ✅ **公式ボトル画像 3 点**<br>`xxl_22CSXXX75.jpg` / `xxl_23CHXXX75.jpg` / `xxl_23MEXXX75.jpg`（各 570×1400、`www.darioush.com` 配信） | 🔴 **フロントラベル実読。**`DARIŌUSH` ワードマーク（Ō の上に王冠）、金のペルセポリス様式メダイヨン、赤字のヴィンテージ、`Napa Valley <品種>` の 1 行。**`SIGNATURE` は 3 本とも 0 件。**Merlot のみ `Darioush` の署名（スクリプト体）を持ち、レイアウトが異なる |
| 🔴 ✅ **`/winemaking/`** | 🔴 **本ドシエで最も密度の高い頁。**自社畑 5 か所を面積・品種・土壌・標高・樹齢・認証つきで列挙。蔵の農法総論（「All sites are deemed Bee Friendly and Fish Friendly Farming」）。**Rahmat 2021 年から、Devitt 2006 年から有機認証、Devitt は乾地農法** |
| ✅ **`/origins/`** | **創業の物語。ザグロス山脈・シラーズ・Darioush と Shahpar の渡米。「**three distinct AVAs—high atop Mount Veeder, nestled in a pocket of Oak Knoll, and down in the maritime-influenced floor of the valley**」** |
| ✅ **`/our-family/`** | **経営陣 7 名の氏名と肩書き。⚠️ `Hope Goldie` は含まれない** |
| ✅ **`/our-family/darioush-khaledi/`** | 🔴 **創業年 `1998` の唯一の典拠。**創業者の経歴、Sally への継承 |
| ✅ **`/darius-current/`** | 🔴 **初ヴィンテージ `1999` の典拠。**Darius II の組成 100% CS ／ 樽 21 か月・新樽 75% ／ 産地 `Darioush Winery Estate, Sage Vineyard (Mount Veeder), Rahmat Vineyard, and Spring Mountain` ／ `Exclusively for First Offering Members` |
| 🔴 ✅ **`/shop/wine/darioush-signature/`** | 🔴 **`Signature` レンジの全 8 品種を確定。**🔴 **`Signature Pinot Noir, Russian River Valley` と `Signature Viognier`（`Oak Knoll (Napa Valley) and Los Carneros (Sonoma)`）が、`Signature` がレンジ名であることの決定的証拠** |
| ✅ **`/wine-archive/` `/press-media/` `/hospitality/` `/distributors/` `/contact-us/` `/policies/` `/privacy-policy/` `/darius-history/`** | **構造確認・真正性確認に使用** |

### 📄 生産者著作・生産者ドメイン外配信（**per-vintage テクニカルシート PDF 3 件**）

🔴 **配信ホストは `assets-darioush.s3.us-west-2.amazonaws.com`。生産者の製品頁から直リンクされ、
Darioush のワードマーク・法定所在地・電話・FAX・`darioush.com` をフッターに持つ生産者著作文書だが、
配信ドメインが生産者ドメインではないため厳密に `📄` とした。**

| PDF | 取得した情報 |
|---|---|
| 🔴 **`2022_Darioush_Signature_Cabernet_Sauvignon_Fact_Sheet_-_Digital.pdf`**（1.9 MB, 1 頁） | 🔴 **`100% Cabernet Sauvignon` / `Darioush Estate Vineyards in Napa Valley, Mount Veeder, Coombsville, and Yountville with contributions from Spring Mountain` / `Hope Goldie` / `9,822 cases` / `$140 per bottle, $1,680 per 12-bottle case` / `Aged 21 months in 75% new French oak barrels` / `Hand-harvested, de-stemmed and then fermented in stainless steel tank` / `racked twice per year` / 見出し直下に `NAPA VALLEY`**<br>⚠️ **不可視層に別ワインのデータ（`76% CS, 20% Merlot, 2% Malbec, 2% Petit Verdot` / `Limited Library Release`）** |
| 🔴 **`2023_Signature_Chardonnay_Fact_Sheet_-_Digital.pdf`**（8.3 MB, 1 頁） | 🔴 **`100% Chardonnay` / `Darioush Estate Vineyards in Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros` / `Hope Goldie` / `3,680 cases` / `$60 per bottle, $720 per 12-bottle case` / `Hand-harvested at night and cold fermented in stainless steel for 1 to 2 weeks` / `Aged for 11 months in 50% new French oak and 50% neutral barrels` / `undergoes 100% Malolactic fermentation` / `NAPA VALLEY`** |
| 🔴 **`2023_Darioush_Signature_Merlot_Fact_Sheet_-_Digital.pdf`**（0.5 MB, 1 頁） | 🔴 **`84% Merlot, 16% Malbec` / `Darioush Vineyards in Oak Knoll, Mount Veeder, and Yountville` / `Hope Goldie` / `1,200 cases` / `$80 per bottle, $960 per 12-bottle case` / `Aged 22 months in 75% new French oak barrels` / `NAPA VALLEY`**<br>⚠️ **不可視層に `100% Merlot` / `Sage Vineyard – Mount Veeder` / `Limited Library Release`** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **TTB Public COLA Registry**<br>`ttbonline.gov/colasonline/` | 🔴 **CAPTCHA・チャレンジは無し。全面的にオープンだった**（Bergström / Hundred Acre / Billecart と同様。Harlan / Abreu / Montelena で遭遇した CAPTCHA は本件では発生していない）<br>🔴 **brand `DARIOUSH` の COLA **37 件**（2012-06-22 〜 2026-07-07）を全列挙した。**<br>🔴 **fanciful name の全出現：`PREMIERE NAPA VALLEY`(3) / `ESTATE` / `LEGACY` / `SAGE VINEYARD` / `SHAHPAR` / `SHAHPAR, LATE HARVEST` / `HILLSIDE`。**🔴 **`SIGNATURE` は 0 件**<br>🔴 **COLA `22122001000631` 詳細：status `APPROVED` / permit `BW-CA-6165` / vendor code `16327` / `DARIOUSH KHALEDI WINERY, LLC` / `4240 SILVERADO TRL, NAPA, CA 94558` / Grape Varietal(s) `Malbec` / 承認 2022-05-05**<br>⚠️ 🔴 **同レジストリは全 37 件の `Class/Type Code` を `DESSERT /PORT/SHERRY/(COOKING) WINE` と表示する。上記の Malbec は明らかに食後酒ではなく、これはレジストリ側の表示上の癖である。本書はこの欄を一切採用していない**<br>⚠️ **TTB の「Allowable Revisions」により、ヴィンテージ変更等は再承認を要しない。37 件は蔵の全ラベルを網羅しない。**⚠️ **ラベル画像そのものは取得していない** |
| 🔴 🏛 **eCFR 27 CFR §4.23**<br>`ecfr.gov/api/versioner/v1/full/2026-08-01/title-27.xml?part=4&section=4.23` | 🔴 **`(a)` 品種表示には産地表示が必須。`(b)` 単一品種表示は「not less than 75 percent」かつ「the entire 75 percent of which was grown in the labeled appellation of origin area」。`(d)` 2 品種以上を併記する場合の要件（比率表示義務）** |
| 🔴 🏛 **eCFR 27 CFR §4.25** | 🔴 **`(e)(1)` AVA の定義（part 9 による）。`(e)(3)(ii)` **「Not less than 85 percent of the wine is derived from grapes grown within the boundaries of the viticultural area」**。`(e)(3)(iv)` 州内での fully finished 要件。`(b)(1)(i)` AVA 以外の産地は 75%** |
| 🔴 🏛 **Fish Friendly Farming 公認農場名簿**<br>`fishfriendlyfarming.org/watersheds-farms/north-coast/napa-river/lower-napa-river` | 🔴 **`robots.txt` は全許可（`Crawl-delay: 10` のみ。本調査は遵守した）**<br>🔴 **Lower Napa River の公認農場 **248 件**を機械列挙。Darioush は 3 件（`Darioush Estate Vineyard` / `Darioush Sage Vineyard` / `Darioush Devitt Vineyard FKA Grigsby Vineyard`）。`Rahmat` `Salumeh` は 0 件**<br>🔴 **陽性対照：隣接の Middle Napa River も **253 件**を完全に返し、`darioush` は 0 件。不在は取得失敗ではない**<br>⚠️ 🔴 **Devitt の掲載本文は前所有者の記述のまま（`21-acre Yountville vineyard owned and operated by Rocca Family Vineyards`）。名簿側が更新されていない** |
| 🔴 🏛 **Napa Green 会員名簿**<br>`napagreen.org/wp-sitemap-posts-members-1.xml` | 🔴 **会員頁 **164 件**を機械列挙。`darioush` は 0 件。陽性対照として `accendo-cellars` `adamvs` `alpha-omega-winery` `amici-cellars` `antinori-napa-valley` `artesa` … が ABC 順に完全解決する**<br>🔴 **Darioush は Napa Green の会員ではない。蔵も名乗っていない。整合する** |
| 🏛 **Verisign RDAP**<br>`rdap.verisign.com/com/v1/domain/DARIOUSH.COM` | **登録 1999-10-05 / 満了 2027-10-05 / 最終更新 2024-09-04 / NS `NS0.CAMALEO.NET`・`NS1.CAMALEO.NET`**<br>🔴 **`DARIOUSHWINERY.COM` `DARIOUSH-WINERY.COM` `DARIOUSHWINES.COM` は 3 件とも RDAP `404`** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- 🏛 ⚠️ 🔴 **USDA Organic INTEGRITY Database。**`organic.ams.usda.gov/integrity/api/operations?opName=darioush` は HTTP 200 を返すが、
  中身は **Blazor の JS シェル**であり JSON ではない。**Batch 9 Bergström と同じ挙動が再現した。**
  → 🔴 **Devitt Vineyard の「certified organic since 2006」を連邦の登録簿で確認できていない。認証機関名も不明。**
- 🏛 ⚠️ **CCOF 会員検索。**`ccof.org/members/?keyword=darioush` は HTTP `404`。
- 🏛 ⚠️ 🔴 **Regenerative Organic Certified（Regenerative Organic Alliance）。**`regenorganic.org/robots.txt` は全許可だが、
  `sitemap_index.xml` が 3 回とも HTTP `429 Too Many Requests`（Cloudflare）。**レート制限であり、回避は試みていない。**
  → 🔴 **Estate の「regenerative certified」は独立に確認できていない。**
- 🏛 ⚠️ **Bee Friendly Farming。**`beefriendlyfarming.org` の sitemap を全列挙したが、**認証農場を列挙できる公開頁が存在しない**
  （`pages` サイトマップは 8 URL のみ）。→ **「Certified Bee Friendly」は蔵の自己申告のままである。**
- 🏛 ⚠️ 🔴 **California Secretary of State。**`bizfileonline.sos.ca.gov` の検索 API が Incapsula のボット検出で HTTP `403`。
  🔒 **チャレンジの回避は行っていない。**→ **州登記上の設立年・状態は未取得。**（ただし法人格は TTB が直接返している。）
- 🏛 ⚠️ **TTB COLA のラベル画像本体。**37 件の一覧と 2 件の詳細は取得したが、承認ラベル画像そのものは取得していない。
  → **ラベルの実読は蔵の公式ボトルショットのみに依っている。**
- ⚠️ 🔴 **3 本の裏ラベル。**アルコール度数・亜硫酸表示・ロット番号・ボトリング表示のいずれも未確認。
- ⚠️ 🔴 **分析値（アルコール・pH・TA・Brix・収穫日・瓶詰日・収量）。**
  **取得した生産者資料の全文 38,997 字を機械検索して 0 件であることを確認した。蔵は 1 件も公表していない。**
- ⚠️ 🔴 **Signature Chardonnay の栽培地。**蔵が公表する 5 つの自社畑のどこにも Chardonnay が無い。
- ⚠️ 🔴 **Los Carneros 果実のナパ／ソノマの別。**§4.25(e)(3)(ii) の 85% 基準の充足を検証できない直接の原因。
- ⚠️ **Devitt Vineyard の面積・取得年、Rahmat と Devitt の AVA 名。**
- ⚠️ **Hope Goldie の肩書き・経歴、Michael Tracy との関係。**
- ⚠️ **建築（設計者・竣工年・石材）、ラベルのメダイヨンの図像の出典。**

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Darioush'`（正規化後）は **0 件**。**レコード全文（JSON 全体）への部分一致でも `darioush` は 0 件**。**
🔍 **参考：`signature` 部分一致 88 件（🔴 うち `name` フィールドに含むものは **0 件**。全 88 件が本文由来の偽陽性）／
`napa` 47 件／`silverado` 0 件／`chappellet` 0 件。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。matcher の evidence が言う「384 生産者」と 1 件ずれる。**
🔍 **USA レコードは 79 件、すべて `region = 'California'`（Batch 9 所見の再現）。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 3 行。
`source_row_id` = `obp-beverage-2026-08:20667de883`（2023 Chardonnay / $230）／`:93c107364e`（2022 Cabernet Sauvignon / $420）／
`:eea40631fb`（2023 Merlot / $280）。
3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` が `unresolved`・`confidence 0.0`・
`source_quality_flags = []`・`_collision_risk = LOW`・`proposed_canonical_*` はすべて `null`・
`normalized_cuvee = "Signature"`（3 行とも同一）・
`evidence = ["canonical 384 生産者に一致・別名・近似いずれも無し: 'Darioush'"]`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~85%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 **法人名 `DARIOUSH KHALEDI WINERY, LLC`・連邦許可番号 `BW-CA-6165`・所在地が TTB COLA で確定し、蔵のフッターとファクトシート PDF の 3 経路が一致。**🔴 **ラベルのブランド名 `DARIŌUSH` を公式画像 3 点で実読。**🏛 **RDAP で 27 年の継続登録と 1 文字トラップ 3 件の不在を確認**<br>⚠️ **`Hope Goldie` の肩書きが不明** |
| **Overview** | **High** | 🔴 **製品体系（Darius II / Signature / Winery Exclusives）を sitemap 209 URL の機械列挙とナビゲーションから確定。**🔴 **`Signature` がレンジ名であることを、Russian River Valley と Los Carneros (Sonoma) の存在という構造的証拠で決着させた** |
| ⚠️ **History** | ⚠️ **Medium** | ✅ **創業 1998・初ヴィンテージ 1999・Rahmat 2021・Devitt 有機認証 2006 が年つきで取れた。**🏛 **Devitt の取得は FFF 名簿の `FKA Grigsby Vineyard` が独立に裏づける**<br>🔴 ⚠️ **しかし蔵は年表を持たず、他の畑の取得年・建築の竣工年・Darius II 以外の初リリース年をいずれも公表していない。本節は構造的に薄い** |
| 🔴 **Location** | 🔴 **High** | ✅ 🔴 **自社畑 5 か所を、面積・品種・土壌・標高・樹齢まで蔵自身が数値で公表しており、これを全列挙した。ナパの生産者としては例外的に密度が高い**<br>🔴 ⚠️ **ただし総作付面積が不明、Devitt の面積が不明、Rahmat と Devitt の AVA 名が不明。**🔴 **そして Chardonnay の畑が 5 畑のどこにも無いという構造的欠落を検出した（これは減点ではなく、本節が生んだ最重要の発見である）** |
| ⚠️ **Farming** | ⚠️ **Medium-High** | 🔴 **蔵の主張が畑ごとに詳細で、しかも 🏛 Fish Friendly Farming の公認名簿（248 件・陽性対照つき）と Napa Green の会員名簿（164 件・陽性対照つき）で**両方向の照合**ができた。「全畑が FFF」という総論が名簿で否定され、逆に Sage と Devitt は名簿にあるのに蔵が書いていない、という食い違いを実測で確定した**<br>⚠️ 🔴 **一方、USDA INTEGRITY は JS シェル、ROC は 429、CCOF は 404、CA SOS は Incapsula 403、Bee Friendly は公開名簿そのものが不在。「certified organic since 2006」「regenerative certified」「Certified Bee Friendly」はいずれも蔵の自己申告のままである。**⚠️ **Batch 10 Montelena が「何も公表せず Low」だったのと対照的に、ここは「豊富に公表するが検証経路が塞がっている」型である** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴 **本ドシエで最も強い節。**📄 **OBP 3 行ちょうどに per-vintage ファクトシートが存在し、組成・樽の新樽比率と月数・発酵容器・澱引き回数・生産ケース数・蔵元価格・醸造責任者を 3 本すべてについて確定した。**🏛 🔴 **さらに 27 CFR §4.23(b) と §4.25(e)(3)(ii) を eCFR から実取得して当てはめ、Merlot 84% の適法性と、Chardonnay の Los Carneros 問題を条文で特定した**<br>⚠️ **分析値（アルコール・pH・TA・収穫日）が 3 本とも 0 件。これは機械検索で証明済み** |
| 🔴 **Style** | 🔴 **High** | 🔴 **3 本すべてに蔵の公式テイスティングノートが存在し、逐語で取れた。Eric Rodez（ノート不在）と正反対である。**🔴 **蔵の位置づけ（seamlessness / progressive style / varietal typicity）も 3 本それぞれについて取れた**<br>⚠️ **ヴィンテージ・レポートは不在。年の性格に触れるのは Merlot の `a cool, unhurried harvest` の 1 文のみ。**🔴 **第三者の評（Decanter 92・WS 92 ほか）は著作者を理由に一切使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **3 本すべてのフロントラベルを公式ボトルショットで実読し、`SIGNATURE` の不在と `Napa Valley <品種>` の存在を確定した。**🏛 **TTB COLA 37 件に fanciful name `SIGNATURE` が 0 件であることが傍証となる。**🔴 **Batch 10 Montelena 型の「クリーンな反証例」であることを明示できた**<br>⚠️ **裏ラベル未確認。TTB のラベル画像そのものは未取得** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **gap を 928 レコードの機械走査で確定（完全一致 0・**レコード全文の部分一致も 0**）。**🔴 **matcher が正常系であることを evidence 文字列で確認。**🔴 **さらにブリーフの前提（`Signature` の canonical 上の衝突）を実測で否定し、88 ヒット全件が本文由来の偽陽性であることを示した。**🔴 **`_parts` の役割反転、生産者内キュヴェ衝突、PDF の不可視層、384 対 383 のずれ、USA モデリングの齟齬を実測で記録** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **12 項目。🔴「シグネチャーがラベルに書いてある」「メルロー 100%」「ナパ・ヴァレーはメニューの補足」「エステート 100%」「オーガニックのワイン」「アルコールは○%」「シャルドネは○ケース」「Darius II と同じもの」の 8 つの誤りを塞いだ** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（1998 年創業・4240 Silverado Trail・`DARIOUSH KHALEDI WINERY, LLC`・自社畑 5 か所を面積つきで）、`Signature` が何であって何でないか、3 本それぞれの組成・樽・醸造・生産量・蔵元価格、3 本のラベルに何と印字されているか、そして米国法が `Napa Valley` の印字を要求している理由。**<br>🔴 **言えないこと：アルコールも pH も収穫日も（1 件も公表なし）、Chardonnay の畑（蔵の畑一覧に無い）、有機・再生農法の認証の実在（登録簿への経路が 4 つとも塞がっている）、Chardonnay の生産本数（蔵の 2 資料が食い違う）。**<br>🔴 **本ドシエの性格は Eric Rodez のちょうど裏返しである —— あちらは Farming が異常に強く Style が空白だった。こちらは Winemaking と Style と Important Cuvées が強く、Farming だけが「主張は豊富だが検証できない」という形で弱い。**<br>🔴 **そして本ドシエ最大の価値は、ラベル実読によって「メニューの印字は正しく、`_parts` のフィールド割り当てだけが物理ラベルに対して反転している」と特定できたことにある。これは canonical 昇格の設計に直接効く。** |

---

## Open Questions

1. 🔴 **Signature Chardonnay の栽培地。**
   🔴 **蔵が `/winemaking/` で公表する自社畑 5 か所（Estate / Sage / Rahmat / Salumeh / Devitt）に Chardonnay は 1 本も植わっていない。
   にもかかわらずファクトシートは `Darioush Estate Vineyards in Napa Valley, Mt. Veeder, Oak Knoll, and Los Carneros` と書く。**
   **確認すべき点：① Oak Knoll と Los Carneros に自社畑があるのか（あるなら `/winemaking/` に載らない理由）
   ② `renowned Chardonnay vineyards of Los Carneros` は買いブドウか
   ③ `Darioush Estate Vineyards` という語をどの範囲に使っているのか。**
   → **造り手への直接照会案件。**

2. 🔴 🏛 **Los Carneros 果実のナパ／ソノマの別と、§4.25(e)(3)(ii) の 85% 基準。**
   🔴 **Los Carneros AVA はナパ郡とソノマ郡にまたがる。ソノマ側の果実は Napa Valley AVA の 85% に算入できない。**
   🔴 **蔵自身が 2025 Signature Viognier について `Los Carneros (Sonoma)` と明記しているため、
   同じ蔵が Chardonnay で使う Los Carneros がどちら側かは、蔵にしか答えられない。**
   ⚠️ **本書は「違法である」とは一切主張しない。TTB は COLA を発行している。言えるのは「生産者資料からは検証できない」までである。**

3. 🔴 **2023 Signature Chardonnay の生産本数。**
   🔴 **蔵の製品頁が `2950 cases`、蔵のファクトシートが `3,680 cases`。同じ蔵の 2 資料が 730 ケース（約 25%）食い違う。**
   **Cabernet Sauvignon と Merlot は 2 資料が完全一致するので、Chardonnay 固有の現象である。**
   → **どちらが現行版かの照会案件。**

4. ⚠️ 🔴 **canonical 昇格時の `name` と `subregion` の設計。**
   **① `name` を `Signature Chardonnay` とするのか、ラベルどおり `Napa Valley Chardonnay` とするのか。
   前者は `Signature` レンジの 8 品種すべてに同じ問題が波及し、後者は「産地＋品種」が名前になる。**
   **② `normalized_cuvee` が 3 行とも `Signature` である以上、そのまま昇格すると 1 生産者の下で 3 ワインが同一キーに潰れる。**
   **③ `subregion` —— canonical の USA 79 件は `Napa Valley — <下位 AVA>` 形式が主流だが、
   この 3 本はラベルが意図的に上位 AVA を名乗り、それが法の要求である。下位 AVA を書き込むとラベルに反する。**
   → 🔒 **スキーマ／方針の判断であり本書では決めない。**

5. ⚠️ 🏛 **有機・再生農法・Bee Friendly の一次証書。**
   **`Devitt: certified organic since 2006`（認証機関不明）、`Estate: regenerative certified`（機関・年不明）、
   `Certified Bee Friendly`（Estate / Sage / Salumeh）のいずれも、公的経路が 4 つとも塞がって独立に確認できていない
   （USDA INTEGRITY = JS シェル、ROC = 429、CCOF = 404、Bee Friendly = 公開名簿が存在しない）。**
   ⚠️ **到達できなかったことは認証の不在の証拠ではない。日を改めた再試行に価値がある。**
   🔴 **一方 Fish Friendly Farming については、公認名簿が 3 畑を掲載し、Rahmat と Salumeh の不在も陽性対照つきで証明した。
   蔵の総論「All sites are deemed … Fish Friendly Farming」が名簿と食い違うことの確認を蔵に求めたい。**

6. ⚠️ **建築とラベルの図像。**
   **この蔵はペルシア様式の石造建築で広く知られるが、取得した生産者資料 13 頁に設計者・着工年・竣工年・石材の産地は 1 語も無い。
   ラベルの金のメダイヨン（ペルセポリス様式のレリーフ、王冠を戴いた人物が容器を掲げる図）の出典も蔵は書いていない。**
   **`/darius-history/` は「Explore Label History」への導線を持つが、本調査では実体を取得できていない（JS レンダリング）。**
   → **蔵の公式プレスキットの提供依頼案件。第三者媒体では埋めない。**

7. ⚠️ 🔴 **`Hope Goldie` と `Michael Tracy` の関係。**
   **3 本すべてのファクトシートと製品頁が `winemaker` として `Hope Goldie` を名指しするが、
   蔵のチーム紹介頁の 7 名に彼女は含まれず、そこに載る `Michael Tracy` の肩書きは `Vice President, Winemaking` である。
   蔵はこの 2 人の関係を説明していない。**

8. ⚠️ 🔴 **裏ラベルとアルコール度数。**
   **蔵は 3 本のいずれについてもアルコール・pH・TA・Brix・収穫日・瓶詰日を公表していない（機械検索で 0 件）。
   TTB のラベル画像か現物の裏ラベルを見るのが唯一の経路である。**
   → **実ボトル案件。**
