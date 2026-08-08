# Colgin

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴🔴 **canonical にこの生産者のレコードは **0 件** である。928 レコードの export 全体を機械走査し、
> `producer` 欄の完全一致で `Colgin` を持つレコードは **0 件**、レコード全文（JSON 全体）への部分一致で
> 文字列 `colgin` を持つのは **2 件のみ**、しかもその 2 件は `Aubert Wines` の `description` に
> 「Mark Aubert（旧 Peter Michael / **Colgin**）」と書かれているだけである。**
> 🔴 **すなわち本件は「候補が複数あって決まらない」でも「canonical の値が誤っている」でもなく、
> **生産者そのものが canonical に存在しない**。Abreu / Soter と同じ形状であり、
> `REGISTER.md` のどの conflict class にも当てはまらない。**本書はこれを conflict ではなく gap として報告する。**
> 🔒 **canonical も `REGISTER.md` も intake も matcher も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— **`www.colgincellars.com` 現行サイト本体**（真正性は §Sources の gate で検証済み）
> `📄` **生産者著作だが現行サイトから消えている／現行サイトに到達できず Internet Archive 経由で取得した資料**
> `🏛` **公的登録簿／規制一次資料** —— **TTB Public COLA Registry（`ttbonline.gov/colasonline/`、ラベル画像を含む）／
>    米国連邦規則 27 CFR Part 9（AVA 定義・eCFR 現行版）／ Verisign RDAP**
> `🏢` **親会社（グループ）自身の公表資料** —— **`lvmh.com`。生産者資料ではないが、所有権については当事者の一次資料である**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://www.colgincellars.com/`**
> **走査元:** `robots.txt`（HTTP 200・153 B・curl で取得可）→ 🔴 **`sitemap.xml` `sitemap_index.xml` `sitemap-index.xml` は
> いずれも Cloudflare の managed challenge（HTTP 403 `Just a moment...`）で取得できなかった。**
> → 代替として **Internet Archive CDX で `colgincellars.com` ドメイン全履歴を機械列挙（重複除去後 **3,398 URL**）**し、
> さらに **実ブラウザ・セッションで現行サイトを取得**した（CAPTCHA は 1 件も解いていない）。
> **実読した頁：現行サイト 8 頁（`/wines/` `/wines/jubilation/` `/wines/cariad/` `/wines/tychson-hill/` `/wines/ix-estate/`
> `/history/` `/terms/` `/vineyards/…`）＋ 📄 Archive 経由 25 頁（2024 年版 WordPress サイト 11 頁・2025 年版新サイト 11 頁ほか）。**
> 🔴 **`robots.txt` は 3 行の実質のみ ——`User-agent: *` / `Disallow: /credits` と、
> `User-Agent: PerplexityBot` / `Disallow: /`。**`Crawl-delay` 無し。**ClaudeBot / GPTBot を名指しする記述は 0 件**。
> 🔒 **`/credits` は Disallow なので取得していない**（Archive 上に存在することは確認したが開いていない）。**
> 🔴 **`CDX-45` は **本件で成立する**。ただし成立するのは**現行**の `/terms/` ではなく、**2024 年版の `/terms-of-use/`** である。詳細は §Sources。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— OBP 2 行の「品種／カテゴリ語」は、**どちらもメニュー側の語**であって、
> ラベルの語ではない。ラベルは 2 本とも `NAPA VALLEY RED WINE` である。**
> 🏛 🔴 **TTB COLA を実取得し、承認ラベル画像を実読した ——**
> **`Cariad`（🏛 `17083001000341`・蔵の醸造所免許 `BW-CA-6666`）のフロントラベル逐語：
> `Colgin` / `CARIAD` / **`NAPA VALLEY RED WINE`** / `PRODUCED & BOTTLED BY COLGIN CELLARS` / `ST. HELENA, CALIFORNIA` /
> `CONTAINS SULFITES  ALC 15.1% BY VOL  750 ML`。**
> **`Jubilation`（🏛 `20113001000256`・同免許）のフロントラベル逐語：
> `jubilation`（小文字・赤）/ **`NAPA VALLEY RED WINE`** / `PRODUCED & BOTTLED BY COLGIN CELLARS` / `ST. HELENA, CALIFORNIA` /
> `CONTAINS SULFITES  ALC 15.2% BY VOL  750 ML`。**
> 🏛 🔴 **さらに COLA 申請書の **第 10 欄 `GRAPE VARIETAL(S) (Wine Only)` は、蔵が出した 6 件すべてで `N/A`** である。
> 第 11 欄 `WINE APPELLATION (If on label)` はすべて `NAPA VALLEY`。**
> → 🔴 **行 1 の `Cabernet Sauvignon` も、行 2 の `Proprietary Blend` も、**ラベル上に存在しない**。**
> 🔍 🔴 **しかも `Proprietary Blend` はこのメニュー全体で **12 行・8 生産者**（Colgin / Dominus / Harlan / Hudson /
> Joseph Phelps / Mayacamas / Opus One / Ridge）に使われている。**Grgich の `'Estate,'`・Mayacamas の
> `Mount Veeder Proprietary Blend` と同型で、**メニューのカテゴリ語である**ことが機械的に確定した。**
> 🔴 **`Cabernet Sauvignon` の側はもう少し微妙である ——蔵は Jubilation を「**our Cabernet Sauvignon-based wine**」と書き、
> 🏢 LVMH も 3 本を「**the three Cabernet Sauvignon-based bottlings**」と書く。だが「〜based」は**説明**であって
> 米国のラベル上の品種表示（varietal designation）ではない。TTB 第 10 欄が `N/A` であることがそれを裏づける。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— 蔵は Bernard Arnault の発言を **書き換えて** 掲載している。実測。**
> 🏢 🔴 **LVMH 自身のプレスリリース（`lvmh.com` `PUBLISHED ON 11.21.2017`）の逐語：
> 「I am therefore delighted to welcome Colgin's unique heritage into LVMH, reaffirming our strategy of
> **selective acquisition of the best existing terroirs**, and enriching our collection of iconic wines
> such as Château Cheval Blanc, Château d'Yquem or Domaine du Clos des Lambrays.」**
> ✅ 🔴 **蔵の `/history/` の逐語（現行サイトで 2026-08-08 に実読）：
> 「I am delighted to welcome Colgin's unique heritage into LVMH, reaffirming our strategy of
> **partnering with the best terroirs**, and enriching our collection of iconic wines.」**
> → 🔴🔴 **`selective acquisition`（選択的**買収**）が `partnering`（**提携**）に置き換わり、`therefore` と
> 3 メゾンの列挙が削られている。**同一人物の同一発言について、蔵の版と親会社の版が食い違う。**
> 🔴 **同じ方向の食い違いが所有関係の記述でも起きる ——蔵は `/history/` で
> 「**Colgin Cellars becomes a strategic partner with LVMH and Bernard Arnault**」「**embraced the opportunity to become a
> strategic partner of the LVMH group**」と書き、`majority` `stake` `acquire` `own` を **1 度も使わない**（実測 0 件）。**
> 🏢 🔴 **一方 LVMH の 2017 年プレスリリースは逐語で
> 「**Ann Colgin and Joe Wender will sell a 60% stake to the LVMH Group while continuing to hold 40% equity in the business**」
> と書く。**60/40 である。**
> ⚠️ 🔴 **ただし公平に記す ——**LVMH の**現行** House 頁（`lvmh.com/houses/wines-spirits/colgin-cellars/`）も
> 「`2017 COLGIN CELLARS BECOMES A STRATEGIC PARTNER WITH LVMH AND A MEMBER OF VINS D'EXCEPTION`」と書いており、
> `strategic partner` という言い方は**グループ側も現在は採っている**。食い違うのは**2017 年の一次発表との間**である。**
> → 🔴 **本件は Cheval Blanc 型（蔵が完全に沈黙）でも Joseph Phelps 型（蔵が自ら告知）でもない。
> **蔵は所有関係を自ら大きく語りながら、その性質を「提携」と言い換えている**——第 3 の型である。**
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 法人名が federal permit 上で **2 つ**ある。同じ免許番号・同じ住所。**
> 🏛 🔴 **醸造所免許 `BW-CA-6666`・住所 `220 LONG RANCH RD, SAINT HELENA CA 94574` は不変のまま、
> COLA の申請者名だけが変わる ——**
> **2017-03（`Tychson Hill` / `Cariad` / `IX Estate` ×2）：`COLGIN PARTNERS LLC`**
> **2020-04（`Jubilation`）／2026-05（`JHW`）：`Colgin Cellars LLC`**
> **いずれも `COLGIN CELLARS (Used on label)` を DBA として申告する。**
> 🔴 **`CDX-43` の米国版である。「Colgin」は法人キーではない。分離が成立するのは **basic permit 番号**（`BW-CA-6666`）である。**
> ⚠️ 🔴 **どちらが現在の登記法人かは **確定できていない** ——カリフォルニア州務長官（`bizfileonline.sos.ca.gov`）は
> Imperva/Incapsula の bot チャレンジで 403（incident ID `220000040139839434-32112121866879233`）。🔒 **回避していない。****
> 🔴 **さらに brand 文字列も揺れる ——同じ `COLGIN` ブランドで、第三者輸出業者が `COLGIN IX ESTATE` という
> brand name で COLA を出している（🏛 `22214001000961` / `WADE & CLARK WINE IMPORTS LLC`）。**
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— `Jubilation` には **ヴィンテージ別資料が 1 件も存在しない**。証明した。**
> ✅ 🔴 **蔵の `/wines/cariad/` `/wines/tychson-hill/` `/wines/ix-estate/` `/wines/ix-estate-syrah/` は、
> 1999〜2023 年の**全ヴィンテージ**について `Character` / `High-Level Notes` / `Tasting Notes` / `Climatic Conditions` を
> 公開している（Cariad は 24 ヴィンテージ）。**
> ✅ 🔴 **ところが `/wines/jubilation/` だけは**ヴィンテージ表を持たない**。頁末の「MORE WINES TO EXPLORE —— View tasting notes
> and climatic conditions per vintage」が指すのは他の 4 本だけであり、Jubilation 自身は含まれない。**
> 🔴 **Internet Archive CDX で `colgincellars.com/wines/jubilation/` を照会した結果 —— **スナップショット 0 件**
> （陽性対照：同 CDX は `/wines/herb-lamb/` を 13 スナップショット、ドメイン全体で 3,398 URL を正しく返す）。**
> 🔴 **`jubilation` の語はドメイン全 CDX 3,398 URL 中に **0 件**。技術資料 PDF も 0 件（蔵は fiche technique を配信していない）。**
> → 🔴 **2022 年 `Jubilation` について、蔵の言葉で言えることは「三つの丘の畑からの樽の選抜による
> カベルネ・ソーヴィニヨン主体のワイン」という**キュヴェ一般の説明**と、**2022 年の作柄**（下記）だけである。
> **不在は証明した。埋め合わせのために第三者資料を入れることはしていない。****
>
> ✅ 🔴 **その代わりに取れたもの —— 2022 年の `Climatic Conditions` は蔵の**全キュヴェ共通の文章**である（実測）。**
> 🔴 **`/wines/cariad/` の 2022 年欄と `/wines/tychson-hill/` の 2022 年欄の `Climatic Conditions` は**逐語で完全一致**する。
> すなわちこれは蔵全体の年次レポートであり、**同じ 2022 年の Jubilation にも当然かかる**。**
>
> 🏛 🔴 **`Pritchard Hill` は AVA ではない。条文で確認した。**
> 🏛 **eCFR 検索 API（Title 27）で `"Pritchard Hill"` は **0 件**。陽性対照 `"Howell Mountain"` は **4 件**（`§ 9.94` ほか）を返し、
> `"Napa Valley"` は 23 件、`"St. Helena"` は 176 件を返す。**
> → 🔴 **蔵が `IX Estate` を「the Pritchard Hill area」と呼ぶのは**地域通称**であって法定産地名ではない。
> ラベルの表示産地が 3 本とも `NAPA VALLEY` であることと整合する。**
> 🔍 **なお canonical はこの語を `Continuum Estate` の `subregion: "Napa Valley — Pritchard Hill"` で 1 件だけ使っている。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Colgin`**（表記ゆれなし・`source_quality_flags` は 2 行とも空） |
| **Canonical Name** | 🔴🔴 **存在しない。**🔍 **928 レコード・**383 生産者**（実測）に `Colgin` は無い。別名も近似も無い** |
| 🔴 **蔵の正式表記** | ✅ **`Colgin Cellars`。**全頁のフッター `Colgin Cellars`／`<title>` が `History of Colgin Cellars` `Terms & Conditions - Colgin Cellars`／2024 年版サイトの著作権表示 `© 2024 Colgin Cellars`<br>🏛 **TTB COLA の DBA 申告も `COLGIN CELLARS (Used on label)`**<br>🔴 **ラベル上の表記は 2 系統ある（下記）** |
| 🔴🔴 **ラベル上のブランド名（🏛 600 dpi 相当で実読）** | 🏛 ✅ **`Cariad`：メインラベル上段に `NAPA VALLEY RED WINE`、中央に小文字ロゴタイプ **`colgin`**（`o` が青い輪の意匠）、その下に **`2015`**、さらに下に `C A R I A D`。ストリップラベルは `Colgin` ＋ `CARIAD`**<br>🏛 ✅ 🔴 **`Jubilation`：メインラベルは `NAPA VALLEY` ＋ 文字を階段状に組んだ **`jubilation`**（小文字・赤）＋ **`2016`**。**🔴 **`colgin` のロゴタイプが**入っていない**。ストリップラベルにも `jubilation` としか出ず、`COLGIN` は `PRODUCED & BOTTLED BY COLGIN CELLARS` の中にしか現れない**<br>→ 🔴 **ブランド軸が 2 本で違う。`Cariad` は「colgin の Cariad」、`Jubilation` は「jubilation」単独である**<br>🏛 **参考（2024 年産・最新）`JHW`：`Colgin` ＋ `JHW`、`NAPA VALLEY RED WINE`、**`ESTATE GROWN & BOTTLED BY`**、`ALC 14.9% BY VOL`** |
| 🔴 **法人名（permit 粒度）** | 🏛 🔴 **免許は 1 つ、法人名は 2 つ。**<br>🏛 **`BW-CA-6666` ／ `220 LONG RANCH RD, SAINT HELENA CA 94574` ／ `(707) 963-0999`**<br>🏛 **`COLGIN PARTNERS LLC`（2017-03 の COLA 4 件）**<br>🏛 **`Colgin Cellars LLC`（2020-04 `JUBILATION`・2026-05 `JHW`）**<br>⚠️ 🔴 **州登記番号は**未取得**（CA SOS が bot チャレンジ）。よって `D-2026-08-05-08` の粒度分離は**この生産者については未完**である**<br>🔴 **`CDX-40` チェック：OBP の producer 文字列 `Colgin` は、①ラベルのロゴタイプ `colgin` ②🏛 COLA の `6. BRAND NAME` = `COLGIN` ③蔵のドメイン `colgincellars.com` に実在の証拠経路を持つ。**証拠経路は通っている**（欠けているのは canonical 側である）** |
| ⚠️ 🔴 **同ブランドの別法人（`CDX-43`）** | 🏛 🔴 **brand `COLGIN` の COLA 38 件のうち、蔵の免許（`BW-CA-6666`）で出ているのは **6 件だけ**。残り 32 件は輸出入・卸業者の申請である ——`WINEFLITE, SOUVENIRWINE.COM` / `WOLF VALLEY IMPORTS LTD.` / `The Finer Things Company` / `ADVENTURES IN WINE, BARSAC, INC.` / `Laguna Cellar, LLC` / `WADE & CLARK WINE IMPORTS LLC` ほか**<br>⚠️ 🔴 **そのうち `23139001000333`（`WOLF VALLEY IMPORTS LTD.`）は第 10 欄に `Cabernet Sauvignon` と書いている。**🔴 **これは**蔵の申告ではない**。蔵自身の 6 件はすべて `N/A` である。第三者申請の欄を蔵の事実として使ってはならない**<br>🏛 🔴 **brand 文字列そのものも揺れる：`COLGIN` / **`COLGIN IX ESTATE`**（`22214001000961`）** |
| 🔴 **所在** | ✅ **蔵の全頁フッター：`Colgin Cellars, Post Office Box 254, Saint Helena, California 94574 / 707-963-0999`**<br>🏢 **LVMH の House 頁：`Headquarters PO Box 254, Saint Helena, CA 94574`（一致）**<br>🏛 🔴 **TTB の所在は **私書箱ではなく** `220 LONG RANCH RD, SAINT HELENA CA 94574`。電話は蔵の公表と同一（`(707) 963-0999`）**<br>⚠️ 🔴 **蔵は物理住所を公表していない。🏢 2017 年の LVMH プレスは「**The winery is located at the northern end of IX Estate in the Pritchard Hill area of Napa Valley … and offers inspiring views of Lake Hennessey**」と書く** |
| 🔴 **人** | ✅ **`Ann Colgin` — Founder & Chairwoman ／ `Joe Wender` — CEO ／ `Neil Bernardi MW` — **President** ／ `Allison Tauziet` — Director of Winemaking**（`/history/#people`・2026-08-08 実読）<br>⚠️ 🔴 **役職が動いている：📄 2025-08-05 の Archive 版は `Neil Bernardi MW` を **COO** と書く。🏢 LVMH の House 頁も現在 `CEO Joe Wender & COO Neil Bernardi` のままである。**🔴 **3 経路のうち蔵の現行頁だけが `President`**<br>🏢 🔴 **2017 年の LVMH プレスは当時の陣容を `COO, Paul Roberts and Winemaker, Allison Tauziet` と書く**<br>🏛 🔴 **COLA の申請署名者は 2017・2020・2026 のいずれも `Allison Tauziet`。**すなわち OBP 2 本の醸造責任者は彼女である** |
| 🔴 **所有** | 🏢 🔴 **LVMH。**🏢 **2017-11-21 プレス逐語：`Ann Colgin and Joe Wender will sell a **60% stake** to the LVMH Group while continuing to hold **40% equity** in the business and maintaining their leadership functions`**<br>✅ 🔴 **蔵の言い方は一貫して `strategic partner` であり、`majority` `stake` `acquire` は **0 件**（`/history/` 実測）**<br>🏢 **LVMH `Vins d'Exception` の一員。蔵は「the only American wine label included in their prestigious Vins d'Exception portfolio」と書き、`Château Cheval Blanc` `Château d'Yquem` `Domaine du Clos des Lambrays` と並ぶとする**<br>🔴 **相互リンクが両方向に存在する：蔵 `/history/` → `https://vinsdexception.lvmh.com/`、LVMH House 頁 → `https://www.colgincellars.com/`** |
| 🔍 **canonical id** | 🔴🔴 **0 件。**🔍 **`colgin` `jubilation` `cariad` `ix estate` `tychson` `herb lamb` の 6 語をレコード全文部分一致で走査した結果：`colgin` = 2 件（いずれも `Aubert Wines` の説明文中の言及）、他 5 語 = **0 件**。`pritchard` のみ 1 件（`Continuum Estate`）** |
| 🏛 **ドメイン** | 🏛 **`COLGINCELLARS.COM` — Verisign RDAP：登録 **`1998-10-22`**／満了 `2033-10-21`／最終更新 `2023-10-21`／`client transfer prohibited`／NS は `BARBARA.NS.CLOUDFLARE.COM` `WILSON.NS.CLOUDFLARE.COM`**<br>⚠️ **`colgin.com` は `/robots.txt` が HTTP 404。**本調査では正体を確認していない（アクセスを深追いしていない）** |

### 🔴 サイト真正性 gate（ブリーフの必須手続き）—— **通過**

| 条件 | 判定 |
|---|---|
| **公的登録の住所・連絡先との一致** | 🏛 ✅ 🔴 **通過。**TTB COLA（連邦登録簿）の `(707) 963-0999` が蔵の全頁フッターの電話番号と一致し、`SAINT HELENA CA 94574` が蔵の公表郵便番号と一致する |
| **所有者・上位団体からの相互リンク** | 🏢 ✅ 🔴 **通過。**`lvmh.com/houses/wines-spirits/colgin-cellars/` が `https://www.colgincellars.com/` を「Voir le site」として直接リンクする。逆に蔵の `/history/` が `vinsdexception.lvmh.com` をリンクする |
| **登記番号の一致** | ⚠️ **未実施。**CA SOS が bot チャレンジで到達不能。連邦免許番号 `BW-CA-6666` は取れている |

---

## Overview

✅ **アメリカ、カリフォルニア州ナパ・ヴァレー。本拠は St. Helena。1992 年創業。**
✅ 🔴 **蔵の自己規定（`/history/`）：「**Colgin Cellars produces exquisitely crafted red wines that magnify the inherent beauty
and complexity of our distinct hillsides focusing on selectivity, with the utmost care put into precision farming,
attentive sorting, and meticulous blending.**」**
✅ **「**An Uncommon Journey Since 1992**」を全頁のヘッダに掲げる。**

### 🔴 製品体系（✅ 現行サイト `/wines/` の機械列挙から確定）

| 頁 | 蔵の表記 | 位置づけ |
|---|---|---|
| ✅ **`/wines/tychson-hill/`** | ✅ **`"Tychson Hill"`** | ✅ **単一畑。「Jewel box vineyard north of the town of St. Helena」** |
| ✅ 🔴 **`/wines/cariad/`** | ✅ 🔴 **`"Cariad"`** | 🔴 **単一畑。**🔴 **OBP 行 2 はここ**。「Rocky hillsides overlooking the heart of Napa Valley」 |
| ✅ **`/wines/ix-estate/`** | ✅ **`"IX Estate"`** | ✅ **単一畑。「Carved into a steep East facing slope in the Pritchard Hill area」** |
| ✅ **`/wines/ix-estate-syrah/`** | ✅ **`"IX Estate" Syrah`** | ✅ **同じ畑のシラー。「Top-tier California Syrah with roots in the Rhone」** |
| ✅ **`/wines/herb-lamb/`** | ✅ **`"Herb Lamb"`** | ✅ 🔴 **1992〜2007 の 16 ヴィンテージで終了。**Howell Mountain 下部斜面の買いブドウ（Herb Lamb vineyard）。**現在は造られていない** |
| ✅ 🔴 **`/wines/jubilation/`** | ✅ 🔴 **`Jubilation`**（頁見出しは `"JUBILATION"`） | 🔴 **OBP 行 1 はここ。**🔴 **単一畑ではなく、**3 つの丘の畑の樽の選抜によるブレンド**。初ヴィンテージ 2016、2020 年末リリース** |
| 🏛 🔴 **（サイトに無い）** | 🏛 🔴 **`JHW`** | 🔴 **🏛 COLA `26132001000276`（2026-05-14 承認・2024 年産・`ESTATE GROWN & BOTTLED BY`）にのみ存在する。**⚠️ **蔵のサイトにも LVMH にも記述が無い。**→ Open Questions 5 |

🔴 **`Jubilation` の位置づけについて蔵の逐語（`/wines/` および `/wines/jubilation/`）：**
✅ **「**Jubilation is our newest wine in the Colgin Cellars collection. Jubilation is our Cabernet Sauvignon-based wine
created with a selection of barrels that display earlier drinking characteristics from our three hillside vineyards.**」**
✅ **「**As our vine age has matured and small additions have been made to our original holdings, we had the privilege of
increasing our selectivity. Following the blending of our single-vineyard wines, we were fortunate to have a collection of
barrels that conveyed the same elegance and complexity for which we are known, yet on a more supple, approachable frame.
Jubilation is a wine ready to enjoy now, with the pedigree to age gracefully in the cellar, maintaining the Colgin Cellars'
hallmarks of perfume, freshness, and minerality. The inaugural bottling of Jubilation from the 2016 vintage was released in
late 2020.**」**
📄 ⚠️ 🔴 **2024〜2025 年版のサイトにはこの後にもう 1 文があった ——「**Future vintages are destined for select members of the
fine wine trade.**」**🔴 **現行サイトではこの 1 文が**削除されている**（Batch 18 の「publishing regression」の小型版）。**

🔴 **したがって `Jubilation` は「セカンドワイン」ではなく、蔵の言葉では
**単一畑ワインをブレンドし終えた後に残った樽の選抜**である。位置づけとして最も近いのは Harlan の `The Mascot` だが、
**蔵は `second` `younger vines` の語を使っていない**（実測 0 件）。**

🏢 ⚠️ 🔴 **重要な非対称：LVMH の House 頁は現在も
「**their four, exceptional wines: the three Cabernet Sauvignon-based bottlings, "Tychson Hill," "Cariad," and "IX Estate,"
in addition to their "IX Estate" Syrah**」と書く。**🔴 **すなわち **グループは `Jubilation` も `JHW` も数に入れていない**。
ブランド軸が蔵側とグループ側でずれている。**

🔍 **THÉSEUS における状態は「OBP 2 行に対して canonical レコード **0 件**」。**

---

## History

⚠️ **前置き。蔵は `/history/#timeline` に自前の年表を持つ。本節はその逐語と 🏛 登録簿・🏢 グループ資料のみで構成する。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| **1988** | **`Ann Colgin` が Napa Valley Wine Auction に参加し、ナパに惚れ込む** | ✅ **`/history/`** |
| 🔴 **1992** | 🔴 **`Herb Lamb` vineyard の果実で最初のワインを仕込む。**蔵はこの年を創業年とする（`An Uncommon Journey Since 1992`） | ✅ **`/history/`**<br>🏢 **LVMH も `Creation date 1992`** |
| **1995** | **最初のヴィンテージ `1992 "Herb Lamb"` がリリースされる** | ✅ **`/history/`** |
| **1996** | **1861 年に植えられ 1881 年に植え替えられ 1900 年代初頭に引き抜かれた歴史的な畑を購入** | ✅ **`/history/`** |
| **1997** | **その 3.5 エーカーを植え直し、1880 年代の所有者 `Josephine Tychson` にちなんで `Tychson Hill` と命名** | ✅ **`/history/`** |
| 🔴 **1998** | 🔴 **Lake Hennessey を見下ろす **125 エーカー**の区画を購入し、**20 エーカー**の畑の植栽と醸造施設の建設を開始（＝ `IX Estate`） | ✅ **`/history/`** |
| 🔴 **1999** | 🔴 **`"Cariad"` の最初のヴィンテージ。**🔴 **蔵のヴィンテージ表も 1999 から始まる（実測）** | ✅ **`/history/` `/wines/cariad/`** |
| **2000** | **`Ann Colgin` が `Joe Wender` と 09/09 に結婚。その場が `IX Estate` と名付けられる／`"Tychson Hill"` 初ヴィンテージ／`IX Estate` に植栽（うち 4 エーカーがシラー）** | ✅ **`/history/`** |
| **2002** | **`"IX Estate"` と `"IX Estate" Syrah` の初ヴィンテージ** | ✅ **`/history/`** |
| **2005** | **Robert M. Parker, Jr. に「One of the Fifty Greatest Wine Estates in the World」と呼ばれる**（⚠️ **第三者評価。本書は事実として扱わない**） | ✅ **`/history/`** |
| **2007** | **Josephine Tychson の所有地の最上部区画を `Tychson Hill` に追加。**🔴 **同年が `"Herb Lamb"` の最終ヴィンテージ** | ✅ **`/history/` `/wines/`** |
| **2014** | **Tychson の original land grant の最後の一片を `Tychson Hill` の南端に追加** | ✅ **`/history/`** |
| **2016** | **創業 25 ヴィンテージ。**🔴 **同年が `Jubilation` の初ヴィンテージ（🏛 ラベル実読で `2016` を確認）** | ✅ **`/history/` `/wines/`**<br>🏛 **COLA `20113001000256`** |
| 🔴🔴 **2017-11-21** | 🔴 **LVMH 参加。**🏢 **`60% stake` 売却・`40% equity` 保持。**✅ **蔵の年表は「becomes a strategic partner with LVMH and Bernard Arnault, and a member of Vins d'Exception」と書く** | ✅ **`/history/`**<br>🏢 **`lvmh.com` プレス（2017-11-21）** |
| 🏛 **2020-04-22** | 🏛 🔴 **`JUBILATION` の COLA 承認（`BW-CA-6666` / serial `200001` / 申請者 `Colgin Cellars LLC` / 署名 `Allison Tauziet`）。**✅ **蔵の「released in late 2020」と整合する** | 🏛 **TTB COLA** |
| **2021** | **「thirty years crafting wines from Napa's distinct hillsides」** | ✅ **`/history/`** |
| 🔴 **2022** | 🔴 **`IX Estate` に新しい区画を植栽。**🔴 **OBP 2 行のヴィンテージ** | ✅ **`/history/`** |
| 🏛 **2026-05-14** | 🏛 🔴 **`JHW`（2024 年産）の COLA 承認。**⚠️ **蔵は公表していない** | 🏛 **TTB COLA `26132001000276`** |
| 🏛 **1998-10-22** | 🏛 **`COLGINCELLARS.COM` 登録** | 🏛 **Verisign RDAP** |

⚠️ 🔴 **蔵が年を書いていないこと：**`Cariad` 畑の取得年（畑の植栽は「early 1980s」と書くが取得年は書かない）、
`Jubilation` の各ヴィンテージのリリース年、`JHW` の存在そのもの、LVMH 持分比率、`Colgin Partners LLC` から
`Colgin Cellars LLC` への法人名変更の時期と理由。

---

## Location

| | |
|---|---|
| **Country** | **USA** |
| 🔍 **canonical の `region` 語彙** | 🔍 🔴 **canonical の USA レコードは **79 件・55 生産者**、その `region` は **全件 `California`**（実測。他の値は存在しない）。**<br>🔍 **ナパの粒度は `subregion` の自由文字列が担っており、79 件に対し **38 種**の綴りがある（`Napa Valley — Oakville` 10 件、`Napa Valley — Rutherford` 4 件 …）**<br>🔍 🔴 **`Napa Valley — Pritchard Hill` は **1 件だけ実在する**（`Continuum Estate`）。**→ 🔴 **結論：canonical の語彙は Colgin を**表現できる**。表現力の不足ではなく、単にレコードが無い** |
| 🔴 **ラベル上の表示産地** | 🏛 ✅ 🔴 **`Cariad` `Jubilation` `JHW` の 3 本とも **`NAPA VALLEY`**（ラベル実読 ＋ COLA 第 11 欄）。**🔴 **`St. Helena` も `Pritchard Hill` もラベルに無い** |
| 🏛 🔴 **`Pritchard Hill` の法的地位** | 🏛 🔴 **AVA ではない。**eCFR Title 27 全文検索で `"Pritchard Hill"` = **0 件**（陽性対照：`"Howell Mountain"` = 4 件 / `§ 9.94` ほか、`"Napa Valley"` = 23 件、`"St. Helena"` = 176 件）。**蔵の「the Pritchard Hill area」は地域通称である** |

### ✅ 🔴 三つの畑 —— 蔵が公表する諸元（`/vineyards/…` 実読）

| | **Tychson Hill** | **Cariad** | **IX Estate** |
|---|---|---|---|
| ✅ **Location** | **`North of the town of St. Helena`** | **`Western hills of St. Helena`** | 🔴 **`The Pritchard Hill area overlooking Lake Hennessey`** |
| ✅ **Elevation** | **`300-422 feet (91-129 meters)`** | **`400-500 feet (122-152 meters)`** | 🔴 **`1100-1400 feet (335-427 meters)`** |
| ✅ **Soil** | **`Weathered volcanic rocks with reddish brown stones and obsidian`** | **`Volcanic stony soils with gravelly alluvium`** | **`Well drained reddish clays with weathered igneous rocks`** |
| ✅ **Size** | **`6 acres (2.42 hectares)`** | 🔴 **`8 acres (3.2 hectares)`** | 🔴 **`20 acres (8.07 hectares)`** |
| ✅ **植栽** | **19 世紀に植栽 → 禁酒法期に引き抜き → 1990 年代半ばに Ann Colgin が **heritage clones of Cabernet Sauvignon** で植え直し** | 🔴 **`vines planted in the early 1980s`** | **2000 年に植栽（うち 4 エーカーがシラー）／2022 年に新区画** |
| ✅ **蔵の一言** | **`A Jewel Box Vineyard`。Josephine Tychson は「the first woman to build a winery in the Napa Valley」** | **`Perched on Rocky Hillsides`。「With bountiful sunshine and a cool climate」** | **`Carved from an Ancient Lava Flow`。「Purchased as the **ninth parcel** in the break-up of a family land grant」＝ `IX` の由来** |

🔴 **自社畑の合計は **34 エーカー（約 13.7 ha）**（実測合算）。蔵は合計値を自分では書いていない。**
🏢 **LVMH は `250 000 TONS OF ROCK EXCAVATED TO DEVELOP IX ESTATE` という数字を出す（蔵側には見当たらない）。**

⚠️ 🔴 **蔵自身の内部で 1 つ食い違う ——`/wines/cariad/` は Cariad の果実を
「**ancient riverbeds turned hillsides overlooking the heart of Napa Valley**」と書き、
`/vineyards/cariad/` は畑を「**Western hills of St. Helena**」と書く。前者は詩的表現、後者は諸元表である。
**本書は諸元表を優先する**（ブリーフ規則：技術的記述が web copy に優先する）。**

❓ **公式に無い**: 各畑の畝方向・仕立て・台木・クローン名・植栽密度・収量（t/acre）、`Cariad` 畑の取得年、
`Herb Lamb` vineyard の所有者との契約内容、醸造所の物理住所、樽の生産者・新樽比率、年間総生産量。

---

## Farming

### ✅ 蔵が自分で書いていること（**Philipponnat と比べると薄い**）

- ✅ **`/vineyards/`：「**With **sustainable farming** and an unwavering commitment to quality, we craft wines that reflect
  the essence of these exceptional sites**」**
- ✅ 🔴 **2021 年の `Climatic Conditions` 欄（＝年次レポート）に、農法についての唯一の具体的記述がある ——
  「**For many years, the use of **compost, organic inputs, and annual cover crops** that capture nitrogen from the atmosphere
  for tillage into the soil, have verified that our commitment to **organic farming** is not just beneficial for our
  environment, but in 2021, we see it also ensured the sustainability …**」**
- ✅ 🔴 **2022 年の年次レポート：「**Early strategic irrigation applications** …／**Providing deliberate supplemental organic
  nutrients to our vineyards** over the season also ensured the vines had a balanced canopy ／ **routine use of shade cloth
  across our estates** protected the fruit from direct sun exposure**」**
  → 🔴 **すなわち Colgin は **灌漑する**。乾燥農法ではない。日焼け対策にシェードクロスを常用する。**
- ✅ **`/history/`：`precision farming, attentive sorting, and meticulous blending`**

### 🔴🔴 認証について —— **蔵は 1 件も主張していない**

🔴 **取得した蔵の全頁を機械検索した結果：`certif`（certified / certification）＝ **0 件**、`Napa Green` ＝ **0 件**、
`biodynam` ＝ **0 件**、`Fish Friendly` ＝ **0 件**、`Land Trust` ＝ **0 件**。**
🔴 **`organic` は 11 件出るが、そのうち農法として使われているのは **`organic inputs` / `organic farming` /
`supplemental organic nutrients` の 3 用例**であり、いずれも**認証語ではない**。**
⚠️ 🔴 **公的な有機認証簿での裏取りは**できなかった** ——USDA Organic INTEGRITY Database は Blazor SPA であり、
本調査では公開 JSON エンドポイントを特定できなかった。CCOF のディレクトリ検索は結果が一意に解釈できなかった。
🔴 **したがって「認証されていない」とは**一切言わない**。「蔵が主張していない」だけである。**

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **言ってよい（＝蔵が自分で書いている、恒常的な実践）：**
**「堆肥と有機質資材、そして毎年の被覆作物で土壌の微生物相を保つ、と蔵は書いています。
2022 年は早期の戦略的灌漑と、房への直射を避けるシェードクロスを畑全体で常用しました。」**

🔴 **言わない：**
**「オーガニック（認証）です」——蔵は `certified` を 1 度も書かない。有機**認証**の記録も本書は取得できていない。**
**「ビオディナミです」——`biodynam` は 0 件。**
**「Napa Green です」——0 件。**
**「乾燥農法（dry farming）です」——蔵自身が灌漑したと書いている。**

❓ **公式に無い**: 認証の有無と番号、被覆作物の草種、堆肥の内容、防除プログラム、灌漑量、
`Herb Lamb` を含む買いブドウ供給者側の農法。

---

## Winemaking

### 🔴 ✅ OBP 2 本の per-vintage データ（**現行サイトを実ブラウザで実読**）

| 項目 | 🔴 **2022 `Cariad`**（行 2） | 🔴 **2022 `Jubilation`**（行 1） |
|---|---|---|
| 🔴 **取得元** | ✅ **`https://www.colgincellars.com/wines/cariad/` の 2022 年欄（2026-08-08 実読）** | 🔴🔴 **存在しない。**`/wines/jubilation/` にヴィンテージ表そのものが無い。Internet Archive にも該当頁のスナップショットが **0 件** |
| 🔴 **蔵が付けた 1 語** | ✅ 🔴 **`enigmatic`** | ⚠️ **無い** |
| 🔴 **High-Level Notes** | ✅ **`Black fruits, plum, citrus blossom, black tea, coriander seed`** | ⚠️ **無い** |
| 🔴 **組成（品種比率）** | ⚠️ 🔴 **公表なし。**蔵はキュヴェ一般として「**A blend of Cabernet Sauvignon, Cabernet Franc, Merlot, and Petit Verdot**」とだけ書く。**比率は 1 ヴィンテージも公表していない** | ⚠️ 🔴 **公表なし。**「**our Cabernet Sauvignon-based wine … from our three hillside vineyards**」のみ |
| 🏛 **ラベル上の品種表示** | 🏛 🔴 **無い。**COLA 第 10 欄 `N/A`、ラベルは `NAPA VALLEY RED WINE` | 🏛 🔴 **無い。**同上 |
| 🔴 **醸造** | ✅ ⚠️ **2022 年欄に 1 行だけある ——「**Given the intensity of the season, we favored **winemaking extraction techniques that were gentle**. As a result, the textures are silky, round, and full-bodied.**」**⚠️ **樽・発酵・熟成期間は一切公表なし** | ⚠️ 🔴 **「**a selection of barrels that display earlier drinking characteristics**」（＝単一畑ワインのブレンド後に残った樽の選抜）以外に何も無い** |
| 🔴 **アルコール** | ⚠️ 🔴 **2022 年は未公表。**🏛 **参考：2015 年産のラベルは `ALC 15.1% BY VOL`** | ⚠️ 🔴 **2022 年は未公表。**🏛 **参考：2016 年産のラベルは `ALC 15.2% BY VOL`** |
| ⚠️ **生産本数・デゴルジュ相当の情報** | ⚠️ **公表なし** | ⚠️ **公表なし** |
| 🔍 **OBP 価格** | 🔍 **$2,340** | 🔍 **$800** |

### ✅ 🔴 2022 年の作柄 —— **蔵の全キュヴェ共通の年次レポート（逐語要旨）**

🔴 **`/wines/cariad/` の 2022 年欄と `/wines/tychson-hill/` の 2022 年欄の `Climatic Conditions` が
**逐語で完全一致**することを実測した。よってこれは蔵全体の年次レポートであり、Jubilation 2022 にもかかる。**

✅ **「**Despite significant early precipitation, the 2022 season began under drought conditions.**」**
✅ **10 月と 12 月にまとまった雨。しかしその後 **2 か月半、一滴も降らなかった**（「one of the longest dry spells in recent history」）。**
✅ **4 月の早期の戦略的灌漑と少量の雨が土壌の養分供給を助けた。有機質の補助施肥で樹冠を整えた。**
✅ **春の生育は 2020・2021 年と同じ歩調だったが、**早期の土壌水分不足が開花・結実・成熟をすべて前倒しした**。**
✅ **7 月末と 8 月末に「**a classic foggy morning/hot afternoon Napa Valley classic weather pattern**」で減速。
蔵はこれが「色と風味を高く保ちつつ酸を残した鍵だった」と書く。**
✅ **晩夏の熱波に対しては、緻密な樹冠管理・戦略的灌漑・**シェードクロスの常用**で緩衝した。**
✅ **「**Mature vines, a strong focus on soil health, and an early start to the season all contributed to exceptionally refined
phenolics.**」／「**Although the 2022 harvest season had its challenges, the high potential set by early season conditions
ensured that fruit was strikingly deep, with intense, captivating aromas.**」**

⚠️ 🔴 **ヴィンテージ保有の非対称（実測）：`Cariad` は 1999〜2023 の 24 ヴィンテージを載せるが **2020 年が無い**。
`Tychson Hill` と `IX Estate` には 2020 年がある。**🔴 **蔵は理由を書いていない**（2020 年はナパの山火事年である）。→ Open Questions 4

---

## Style

🔴 **以下はすべて蔵自身の公式テイスティングノートの逐語。第三者の評は事実として 1 件も使っていない。**

### ✅ 🔴 2022 `Cariad`（行 2）—— **蔵の 2022 年ノート全文**

✅ **「**The 2022 vintage of "Cariad" reveals a compelling interplay of depth and clarity, opening with concentrated black
fruits and ripe plum, framed by the aromatic lift of citrus blossom. On the palate, the wine bears a striking duality of
breadth and energy. The structure is layered yet focused, with a core that sustains its momentum. Citron, black tea, and
coriander seed add nuanced contrasts, evoking both curiosity and a sense of familiarity. With a palate that is seamless and
enticing, this wine reveals itself gradually, each sip uncovering new layers of complexity, while capturing the vibrancy of
the vintage.**」**

✅ **キュヴェ一般の性格（`/wines/cariad/`）：「**Named for the Welsh word for love, "Cariad's" opulence and structure are
characterized by exotic notes of violet, dark fruit, and a gravelly minerality. **We say that "Cariad" is a sphere, which is
purple.**」**
→ 🔴 **`Cariad` は**ウェールズ語で「愛」**。蔵はこの 1 本を「紫色の球体」と自己表現する。卓上でそのまま使える。**

### ⚠️ 🔴 2022 `Jubilation`（行 1）—— **蔵のノートは存在しない**

⚠️ 🔴 **本書は代替を置かない。**言えるのはキュヴェ一般の性格だけである：
✅ **「**maintaining the Colgin Cellars' hallmarks of **perfume, freshness, and minerality****」／
「**yet on a more supple, approachable frame**」／「**a wine ready to enjoy now, with the pedigree to age gracefully in the
cellar**」。**

⚠️ 🔴 **canonical にレコードが無いため、本節には突き合わせる相手が存在しない。**

---

## Important Cuvées

### 🔍 OBP 該当行（2 行）

#### 行 1 — `obp-beverage-2026-08:9459ee893f`

| | |
|---|---|
| **節** | 🔍 **`UNITED STATES \| RED > NAPA`** |
| **印字** | 🔍 **`Colgin` / `"Jubilation," Napa Valley Cabernet Sauvignon` / `2022`** |
| **価格** | 🔍 **`$800`** |
| **状態** | 🔍 🔴 **`match_state: unresolved` / `producer_state: unresolved` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence 0.0` / `_collision_risk: LOW`** |
| **evidence（逐語）** | 🔍 **`canonical 384 生産者に一致・別名・近似いずれも無し: 'Colgin'`**<br>⚠️ 🔴 **`384` は誤り。**実測 **383**。本書は 384 を一度も引用していない |
| **`_parts`** | 🔍 **`label = "Jubilation"` / `appellation = "napa valley"` / `varietal = "cabernet sauvignon"` / `rank = null`** |

🔴🔴 **本書の判定：**
**① 実在するワインである。**✅ 🔴 **蔵は `/wines/jubilation/` を持ち、🏛 TTB は brand `COLGIN` / fanciful `JUBILATION` の
COLA（`20113001000256`）を持つ。「メニューの創作」ではない。**
**② 2022 年産が実在するかは **確認できていない**。**🔴 **蔵は Jubilation のヴィンテージを 1 つも列挙しない（初年 2016 のみ明記）。
🏛 COLA も 2020 年承認の 1 件だけであり、そのラベル画像に印字されているのは **`2016`** である。**
🔴 **ここで Roumier 型の罠が発動する ——**この 2016 年ラベルの値（`ALC 15.2%` など）を 2022 年の瓶に持ち込んではならない**。
🏛 **なお TTB 自身が「section V. *Allowable Revisions to Approved Labels* identifies various types of label information that
may be changed by the COLA holder without the need for re-approval」と注記しており、後続ヴィンテージが新規承認なしに
同じ COLA で出ることはありうる。本書はその**可能性**を記録するにとどめ、2022 年ラベルを検証済みとは**言わない**。**
**③ `Cabernet Sauvignon` は**メニューの語**である。**🏛 🔴 **ラベルは `NAPA VALLEY RED WINE`、COLA 第 10 欄は `N/A`。
蔵の言い方は「Cabernet Sauvignon-**based**」。**
**④ `Napa Valley` は**正しい**。**🏛 **COLA 第 11 欄・ラベルとも `NAPA VALLEY`。**
**⑤ canonical への解決：**🔴🔴 **不可能。生産者レコードが 0 件である。これは gap であり、conflict ではない。**

⚠️ 🔴 **`gap` か `unreachable` かの判定：**🔴 **`gap` である。**Colgin は canonical に 1 レコードも無く、
「キュヴェ文字列の内側でしか違わない 2 本」の問題ではない。重複を作る危険は無い。**

#### 行 2 — `obp-beverage-2026-08:44ac41f5dc`

| | |
|---|---|
| **節** | 🔍 **`UNITED STATES \| RED > NAPA`** |
| **印字** | 🔍 **`Colgin` / `"Cariad," Napa Valley Proprietary Blend` / `2022`** |
| **価格** | 🔍 **`$2,340`**（行 1 の 2.9 倍） |
| **状態** | 🔍 **行 1 と同一（すべて `unresolved` / `confidence 0.0`）** |
| **`_parts`** | 🔍 🔴 **`label = "Cariad"` / `appellation = "napa valley"` / `varietal = "proprietary blend"`** |

🔴🔴 **本書の判定：**
**① 実在し、2022 年産も実在する。**✅ 🔴 **蔵の `/wines/cariad/` に 2022 年欄があり、`enigmatic` の 1 語と
テイスティングノート・作柄が公開されている。行 2 は**本バッチで唯一、蔵の per-vintage 記述が取れた行**である。**
**② `Proprietary Blend` は**メニューのカテゴリ語**である。**🏛 🔴 **ラベルは `NAPA VALLEY RED WINE`。
🏢 LVMH の 2017 年プレスも `"Cariad" Napa Valley Red Wine` と書く。**🔍 🔴 **さらにこのメニュー自身が
`Proprietary Blend` を **12 行・8 生産者**に使っている。**蔵の語ではないことが二重に確定した。**
**③ `_parts.varietal = "proprietary blend"` は **品種ではない**。**パーサはメニューを正しく読んでいるが、
読んだ語を `varietal` スロットに入れてしまっている。→ §Canonical Conflict ③**
**④ canonical への解決：**🔴🔴 **不可能。gap。**

### 🔴 canonical 側の走査結果（機械実測・読み取りのみ）

| 走査語 | producer 完全一致 | レコード全文部分一致 | 内容 |
|---|---|---|---|
| **`colgin`** | 🔴 **0 件** | 🔴 **2 件** | 🔴 **`aubert-uv-vineyards-pn` と `-chard`。`description` に「Mark Aubert（旧 Peter Michael / **Colgin**）が 2003 年創業」とあるだけ。**Colgin のワインではない** |
| **`jubilation`** | **0 件** | **0 件** | — |
| **`cariad`** | **0 件** | **0 件** | — |
| **`ix estate`** | **0 件** | **0 件** | — |
| **`tychson`** | **0 件** | **0 件** | — |
| **`herb lamb`** | **0 件** | **0 件** | — |
| **`pritchard`** | **0 件** | **1 件** | 🔍 **`continuum`（`Continuum Estate`）の `subregion: "Napa Valley — Pritchard Hill"` と `tags`** |

🔒 **canonical は読み取りのみ。1 バイトも書き換えていない。**

---

## Staff Notes

### ✅ 言ってよいこと

1. ✅ **「コルギン・セラーズは 1992 年、アン・コルギンがナパで始めた蔵です。最初のワインは自分の畑ではなく、
   ハウエル・マウンテンの麓にあるハーブ・ラム氏の畑の果実からでした。」**
2. ✅ 🔴 **「畑は三つだけ、合わせて 34 エーカーです。セント・ヘレナの北にある 6 エーカーの『ティクソン・ヒル』、
   セント・ヘレナ西の丘の 8 エーカーの『カリアド』、そしてヘネシー湖を見下ろす標高 1,100〜1,400 フィートの
   20 エーカー『IX エステート』。すべて丘の斜面です。」**
3. ✅ 🔴 **「『カリアド』はウェールズ語で『愛』。蔵は自分でこう言っています ——『カリアドは球体で、色は紫だ』と。」**
4. ✅ 🔴 **「2022 年のカリアドに蔵が付けた一語は『enigmatic（謎めいた）』。黒い果実とプラム、シトラスの花、
   紅茶、コリアンダーシード。厚みと張りが同時に来る年です。」**
5. ✅ 🔴 **「2022 年のナパは、冬に 2 か月半まったく雨が降らない渇水で始まりました。早い時期の灌漑と、
   房を直射から守るシェードクロスで凌いでいます。前倒しで熟したぶんフェノールが非常に洗練された、と蔵は書いています。」**
6. ✅ 🔴 **「『ジュビレーション』は蔵のいちばん新しいワインです。単一畑のワインを組み終えたあとに残った樽のなかから、
   早くから開く性格の樽を選んで組んだもの。初ヴィンテージは 2016 年で、リリースは 2020 年の暮れでした。」**
7. ✅ **「『IX（ナイン）』は、ある一族の土地が分割されたときの **9 番目の区画**だったことに由来します。」**
8. ✅ **「『ティクソン・ヒル』は 19 世紀の畑です。ナパで最初にワイナリーを建てた女性、ジョセフィン・ティクソンの土地で、
   禁酒法で引き抜かれたまま荒れていたのを 1990 年代半ばに植え直しました。」**
9. ✅ **「醸造責任者はアリソン・トージエ。2017 年も 2020 年も 2026 年も、ラベル申請の署名は彼女です。」**
10. ✅ 🔴 **「堆肥と有機質の資材、毎年の被覆作物で土を作っている、と蔵は書いています。」**

### ⚠️ Must-Not-Say（言ってはならないこと）

1. 🔴🔴 **「カベルネ・ソーヴィニヨンです」（行 1 ジュビレーション）——** ラベルにその表示は**無い**。
   ラベルは **`NAPA VALLEY RED WINE`**、TTB の品種欄は **`N/A`**。蔵の言葉は「カベルネ・ソーヴィニヨン**主体（-based）**」。
   聞かれたら「カベルネ主体のブレンドですが、ラベルは品種を名乗らず『ナパ・ヴァレー・レッドワイン』です」と答える。
2. 🔴🔴 **「プロプライエタリー・ブレンドです」（行 2 カリアド）——** **メニューの語**であって蔵の語ではない。
   同じメニューが 8 生産者・12 行に同じ語を貼っている。蔵と LVMH の言い方は **`Napa Valley Red Wine`**。
3. 🔴🔴 **「LVMH と**提携**しているだけです」／「買収されてはいません」——** 🏢 LVMH の 2017 年公式発表は
   **`sell a 60% stake`** と書く。**蔵の側だけが `strategic partner` と言い、Arnault の発言からも
   `selective acquisition` の語を落として `partnering` に差し替えている。**卓上では蔵の言い方を紹介してよいが、
   「買収ではない」と**断定してはならない**。
4. 🔴 **「オーガニックです」／「認証を取っています」——** 蔵は `certified` を **1 度も**書いていない（実測 0 件）。
   書いてあるのは「有機質資材」「有機的な栽培への取り組み」まで。公的な有機認証簿での確認も**取れていない**。
5. 🔴 **「ビオディナミです」「Napa Green です」——** どちらも蔵の資料に **0 件**。
6. 🔴 **「乾燥農法（ドライファーミング）です」——** 蔵自身が 2022 年に**灌漑した**と書いている。
7. 🔴 **「プリチャード・ヒルというアペラシオンです」——** 🏛 **`Pritchard Hill` は AVA ではない**（27 CFR に 0 件）。
   ラベルの表示産地は `NAPA VALLEY` である。「プリチャード・ヒルと呼ばれる一帯」と言うのが正確。
8. 🔴 **「2022 年のジュビレーションはこういう味です」と蔵の言葉のように語ること ——** 蔵は
   **ジュビレーションのヴィンテージ別ノートを 1 つも出していない**（Archive にも 0 件）。
   語れるのは 2022 年の**作柄**（三つの畑に共通）と、キュヴェ一般の性格だけである。
9. 🔴 **「アルコールは 15.2% です」（行 1）／「15.1% です」（行 2）——** それは 🏛 **2016 年産／2015 年産**のラベルの数字である。
   2022 年の数字は**公表されていない**。
10. 🔴 **「セカンドワインです」（ジュビレーション）——** 蔵は `second` も `young vines` も使っていない。
    「単一畑ワインを組んだ**後**に残った樽の選抜」である。
11. 🔴 **「コルギンは 4 種類つくっています」——** 🏢 LVMH は今も「four exceptional wines」と書くが、
    蔵のサイトには **6 本**（Tychson Hill / Cariad / IX Estate / IX Estate Syrah / Herb Lamb〈終売〉/ Jubilation）が載り、
    🏛 TTB にはさらに **`JHW`**（2024 年産）がある。**数はグループ側の資料と一致しない。**
12. ⚠️ **「ロバート・パーカーが世界 50 大ワイナリーに選びました」「IX エステートは viticultural nirvana」——**
    第三者の評価であり、本書は検証していない。蔵が引用しているというだけである。
13. ⚠️ **「ハーブ・ラムも飲めます」——** 🔴 **1992〜2007 の 16 ヴィンテージで終了している。**現行品ではない。
14. ⚠️ **「THÉSEUS のデータベースに載っています」——** 🔴 **載っていない。canonical にレコードは 0 件である。**

---

## Akio's Insight

🖋 **Akio 専用。他者は書かない・書き換えない。**

---

## Canonical Conflict

### 🔴🔴 ① これは conflict ではなく **gap** である —— 生産者そのものが canonical に無い

🔍 🔴 **928 レコード / 383 生産者を機械走査し、`producer` 完全一致 0 件・全文部分一致 2 件（いずれも他生産者の説明文中の言及）
であることを実測した。`Jubilation` `Cariad` `IX Estate` `Tychson Hill` `Herb Lamb` はすべて 0 件である。**
🔴 **`REGISTER.md` の既存の conflict class（値の誤り・キュヴェ衝突・階級語の不一致など）は
どれも「レコードが存在する」ことを前提にしている。本件はその前提が成り立たない。**
🔴 **Abreu / Soter と同じ形状であり、**無理に conflict class に押し込めるのは誤りである**。**
🔍 🔴 **canonical はナパの cult 生産者を 55 件持ち、`Harlan Estate` `Hundred Acre` `Promontory` `Scarecrow` `Schrader`
`Dalla Valle` `Bond` `Continuum` を含む。**Colgin だけが欠けているのは、収録方針の帰結ではなく単純な欠落に見える。**
🔒 **`REGISTER.md` には書いていない。報告のみ。**

### 🔴 ② intake の evidence 文字列が **母数を誤って**述べている

🔍 **2 行とも evidence は逐語で `canonical 384 生産者に一致・別名・近似いずれも無し: 'Colgin'`。**
🔴 **実測は **383**。本書は 384 を一度も引用していない。**（Batch 17・18 に続き 3 度目の確認。）
→ 🔴 **`CDX-既知`：evidence 文字列生成時の母数計算に off-by-one がある。**

### 🔴 ③ `_parts.varietal` が **品種でない語**を受け取っている

🔍 🔴 **行 2 の `_parts.varietal = "proprietary blend"`。これは品種名ではなく、メニューのカテゴリ語である。**
🔍 🔴 **同じ現象がメニュー全体で **12 行・8 生産者**に起きている（`Colgin` `Dominus` `Harlan` `Hudson` `Joseph Phelps`
`Mayacamas` `Opus One` `Ridge`）。**
🏛 🔴 **そして 8 生産者のうち少なくとも Colgin については、**ラベルにその語が存在しないこと**を実読で確認した
（ラベルは `NAPA VALLEY RED WINE`）。**
→ 🔴 **`CDX-新規`（提案）：`_parts.varietal` に入りうる値を統制語彙（実在の品種名）で検証し、
`proprietary blend` `red wine` `white wine` `estate` のような**カテゴリ語**は別スロット（例 `category_word`）に落とす検査が要る。
現状は「メニューが刷ったカテゴリ語」が「ラベルの品種表示」と同じ欄に同居している。**
🔒 **matcher もパーサも開いていない。挙動の記述にとどめる。**

### 🔴 ④ `unresolved` が **2 つの異なる事態**を同じ状態で表している

🔍 🔴 **行 1・行 2 は `producer_state: unresolved` である。しかし本件の実態は「候補が無い」ではなく
**「canonical にその生産者が存在しない」**である。**
🔍 🔴 **同じ `unresolved` が、Philipponnat 行 1 のような「候補が 3 つあって決まらない」場合にも使われる。**
→ 🔴 **`CDX-新規`（提案）：`producer_absent`（canonical に生産者が無い＝**研究レイヤーの仕事**）と
`producer_ambiguous`（候補が絞れない＝**matcher の仕事**）を分けると、Closing Mode の残件計算がそのまま出せる。**
🔒 **提案のみ。実装はしていない。**

### ⚠️ ⑤ canonical の USA レコードは `region` 語彙を持っていない（本件では**障害にならない**）

🔍 🔴 **USA 79 レコードの `region` は **全件 `California`**。ナパの粒度は `subregion` の自由文字列（79 件に 38 種）にある。**
🔍 🔴 **ただし `Napa Valley — Pritchard Hill` は既に 1 件実在する（`Continuum Estate`）。
`Napa Valley — St. Helena` も 4 件ある。**→ 🔴 **Colgin の 3 畑（St. Helena 2 つ・Pritchard Hill 1 つ）は
**現行の語彙でそのまま表現できる**。表現力不足ではない。**
⚠️ 🔴 **一方で 79 件に 38 種の綴りがあることは、AVA の統制語彙が無いということでもある。
`Napa Valley — Mt. Veeder` と `Mount Veeder Winery` の `Napa Valley — Mt. Veeder` のような揺れは
🏛 27 CFR Part 9 の正式名称で正規化できる。**→ 🔴 **`CDX-新規`（提案）。**🔒 **本書では着手していない。**

---

## Confidence

```
reached_70: YES (~78%)
confidence: Medium-High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **Medium-High** | 🏛 🔴 **連邦免許粒度（`BW-CA-6666`）で法人を同定し、しかも**同じ免許に 2 つの法人名**（`COLGIN PARTNERS LLC` → `Colgin Cellars LLC`）があることを実測した**<br>🏛 🔴 **ラベル上のブランド表記を 3 本（Cariad 2015・Jubilation 2016・JHW 2024）実読し、`Cariad` にだけ `colgin` ロゴタイプが入り `Jubilation` には入らないという**ブランド軸の非対称**を確定した**<br>🔴 **サイト真正性 gate は 🏢 LVMH からの相互リンクと 🏛 TTB の電話番号一致の 2 経路で通過**<br>⚠️ 🔴 **減点：州登記番号が取れていない（CA SOS が Imperva で 403）。現在の登記法人がどちらかは未確定** |
| 🔴 **Overview** | 🔴 **High** | ✅ 🔴 **製品体系を現行サイトの `/wines/` 実読で 6 本確定し、さらに 🏛 COLA から**サイトに無い 7 本目 `JHW`** を発見した**<br>🔴 **`Jubilation` の位置づけ（単一畑を組んだ後の樽の選抜）を蔵の逐語で確定し、`second wine` と呼ばないことも実測した**<br>🔴 **🏢 グループが今も「four wines」と書き、蔵の実体（6〜7 本）とずれることを特定した** |
| ⚠️ **History** | ⚠️ **Medium-High** | ✅ 🔴 **蔵自身の年表を全項目取得（1988 / 1992 / 1995 / 1996 / 1997 / 1998 / 1999 / 2000 / 2002 / 2007 / 2014 / 2016 / 2017 / 2021 / 2022）**<br>🏢 🔴 **LVMH 参加を 2017-11-21 の一次プレスで日付・持分（60/40）まで確定**<br>🏛 **COLA 承認日とドメイン登録日で補強**<br>⚠️ **減点：`Cariad` 畑の取得年、法人名変更の時期、`JHW` の位置づけがいずれも不明** |
| 🔴 **Location** | 🔴 **High** | ✅ 🔴 **三つの畑の**所在・標高・土壌・面積・植栽年**を蔵の諸元表から全取得した（New World の強み）**<br>🏛 🔴 **`Pritchard Hill` が AVA でないことを eCFR で**陽性対照つき**に確定（`Howell Mountain` 4 件に対し 0 件）**<br>🔍 🔴 **canonical の `region` 語彙を実測し、「表現できないから入っていない」のではないことを示した**<br>⚠️ **醸造所の物理住所は 🏛 TTB からのみ（蔵は非公表）** |
| ⚠️ **Farming** | ⚠️ **Low-Medium** | ⚠️ 🔴 **本ドシエ最弱の節。**蔵に農法専用の頁が無く、記述は年次レポートの中に断片的にあるだけである**<br>✅ **取れたのは「堆肥・有機質資材・被覆作物」「戦略的灌漑」「シェードクロス常用」の 3 点のみ**<br>🔴 **認証語が全頁で 0 件であることは機械確認した（＝主張されていない）**<br>⚠️ 🔴 **減点：USDA Organic INTEGRITY DB も CCOF も**開通しなかった**。「認証が無い」ことの証明はできていない** |
| ⚠️ **Winemaking** | ⚠️ **Low-Medium** | 🔴 **行 2（Cariad 2022）は蔵の per-vintage ノートと作柄が完全に取れた**<br>🔴🔴 **行 1（Jubilation 2022）は**存在しないことを証明した**（サイトにヴィンテージ表無し・Archive にスナップショット 0 件・技術資料 PDF 0 件、いずれも陽性対照つき）**<br>⚠️ 🔴 **減点が大きい：蔵は **どのワインについても** 品種比率・樽・熟成期間・生産本数・アルコール（現行ヴィンテージ）を **一切公表していない**。Philipponnat 型の fiche technique 文化が無い**<br>🏛 **アルコールは COLA のラベル実読でのみ取れたが、それは 2015／2016 年産の値であり 2022 年には**使えない**（Roumier 型を回避した）** |
| ⚠️ **Style** | ⚠️ **Medium** | ✅ 🔴 **行 2 は蔵の 2022 年ノート全文と、キュヴェ一般の自己表現（「a sphere, which is purple」）まで取れた**<br>⚠️ 🔴 **行 1 は蔵のノートが存在しない。**padding せずに空白のまま残した** |
| 🔴 **Important Cuvées** | 🔴 **Medium-High** | 🔴🔴 **2 行とも「canonical に解決先が無い（gap）」ことを機械実測で確定し、conflict class に押し込めなかった**<br>🏛 🔴 **2 行の印字のうち **`Napa Valley` は正しく、品種／カテゴリ語は 2 行とも誤り**であることをラベル実読と COLA 第 10・11 欄で個別に判定した**<br>🔍 🔴 **`Proprietary Blend` がメニュー全体の語であることを 12 行・8 生産者の実測で裏づけた**<br>⚠️ **減点：2022 年ヴィンテージのラベルそのものは 2 本とも未検証（該当年の COLA が存在しない）** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **gap / conflict の区別、evidence 母数の off-by-one、`_parts.varietal` のカテゴリ語混入、`unresolved` の二義性、`region` 語彙の 5 件を、いずれも**実測値つき**で切り分けた**<br>🔒 **canonical・`REGISTER.md`・intake・matcher のいずれも開いていない** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **10 の言ってよいこと、**14 の Must-Not-Say**。とくに「カベルネです」「プロプライエタリー・ブレンドです」「提携しているだけです」「オーガニックです」「プリチャード・ヒルというアペラシオンです」「2022 年のジュビレーションの味」の 6 つは**一次資料で個別に塞いだ**** |
| **総合** | ⚠️ 🔴 **Medium-High — staff-usable、ただし行 1 は意図的に薄い。** | 🔴 **言えること：この蔵が何者か（1992 年創業・自社 3 畑 34 エーカー・Allison Tauziet が醸造・連邦免許 `BW-CA-6666`・LVMH が 60%）、OBP 2 行がどのワインか、**ラベルに何と刷ってあるか（🏛 実読）**、2022 年ナパがどんな年だったか（蔵の年次レポート全文）、行 2 の 2022 年テイスティングノート、そして **メニューの品種／カテゴリ語が 2 行とも label 由来でない**こと。**<br>🔴 **言えないこと：2022 年 2 本の品種比率・アルコール・樽・熟成・生産本数（**蔵がどのヴィンテージについても公表していない**）、行 1 のヴィンテージ別の性格（**存在しない**）、州登記法人（**CA SOS が塞がっている**）、有機認証の有無（**登録簿が開かなかった**）、`JHW` が何か。**<br>🔴 **本ドシエの性格：Philipponnat が「per-vintage 資料も登録簿も全部開通、塞がっているのは COLA だけ」型だったのに対し、本件は**その正反対**である ——**🏛 **COLA が完全に開通してラベルの実像を与え、蔵のサイトは詩的な散文と作柄レポートしか持たない**。**技術的事実の主な出所が連邦登録簿である**という点で Hundred Acre 型に近い。**<br>🔴 **本ドシエ最大の価値は 4 点 —— ①**canonical gap を「conflict ではない」と正しく分類したこと** ②**メニューの品種語・カテゴリ語をラベル実読と COLA 第 10 欄の二重で否定し、しかもメニュー全体の語彙統計（12 行・8 生産者）で裏づけたこと** ③**蔵が Arnault の発言を書き換えていることを、両者の逐語比較で発見したこと** ④**同一免許に 2 つの法人名があることを実測したこと。** |

---

## Open Questions

1. 🔴🔴 **2022 年の `Jubilation` と `Cariad` は、蔵の資料では何も言えない。蔵への直接照会案件。**
   🔴 **確認すべき点：①2022 年 `Jubilation` は実在するか（蔵はヴィンテージを一つも列挙しない）
   ②2 本の品種比率 ③アルコール度数 ④樽と熟成 ⑤生産本数 ⑥`Jubilation` の 2022 年テイスティングノートの有無。**
   🔴 **本書はこれらを**第三者資料で埋めていない**。輸入業者・小売のシートは見ていないし、見ても使わない。**

2. 🔴🔴 **カリフォルニア州務長官の法人照会（`CDX-40` / `CDX-43` の残件）。**
   🏛 🔴 **`bizfileonline.sos.ca.gov` は Imperva/Incapsula の 403（incident ID `220000040139839434-32112121866879233`）。
   API 直叩きも実ブラウザ経由も同じ。🔒 **回避していない**。**
   🔴 **確認すべき点：①`COLGIN PARTNERS LLC` と `Colgin Cellars LLC` はどちらも現存するか
   ②法人番号 ③どちらが畑を保有し、どちらが醸造所免許 `BW-CA-6666` の名義人か ④LVMH の持分がどの法人に付いているか。**

3. 🔴 **LVMH の持分は現在も 60% か。**
   🏢 **確定しているのは 2017-11-21 時点の `60% / 40%` だけである。**
   ⚠️ 🔴 **LVMH の Universal Registration Document（年次報告）に持分の記載がある可能性が高いが、本調査では確認していない。**
   🔴 **これが判れば、蔵の `strategic partner` という言い方をどこまで額面どおりに扱えるかが決まる。**

4. 🔴 **`Cariad` に 2020 年が無い理由。**
   ✅ 🔴 **蔵のヴィンテージ表は `Cariad` が 1999〜2023 のうち **2020 年だけを欠く**（`Tychson Hill` と `IX Estate` には 2020 年がある）。**
   ⚠️ **蔵は理由を書いていない。2020 年はナパの山火事の年である。**
   🔴 **卓上で 2020 年について聞かれたときの答えを持っておく価値がある。蔵への照会案件。**

5. 🔴 **`JHW` とは何か。**
   🏛 🔴 **COLA `26132001000276`（2026-05-14 承認）：brand `COLGIN` / fanciful **`JHW`** / 2024 年産 /
   `NAPA VALLEY RED WINE` / **`ESTATE GROWN & BOTTLED BY`**（他の 3 本は `PRODUCED & BOTTLED BY`）/ `ALC 14.9% BY VOL`。**
   ⚠️ 🔴 **蔵のサイトにも 🏢 LVMH にも記述が **0 件**。`Joe H. Wender` のイニシャルである可能性はあるが**推測である**。**
   🔴 **`ESTATE GROWN` に変わっている点は、原料の出所が変わったことを示唆しうる。次バッチで追う価値がある。**

6. 🔴 **`Jubilation` の 2022 年ラベルは、2020 年の COLA のままか。**
   🏛 🔴 **TTB は「Allowable Revisions to Approved Labels により、承認を取り直さずに変更できるラベル情報がある」と自ら注記する。
   ヴィンテージ表示がその一覧に含まれるかを、本書は**instructions 本体で確認していない**。**
   🔴 **確認すれば、2016 年ラベルの記載（`NAPA VALLEY RED WINE` / `ALC 15.2%`）のうち何が 2022 年にも及ぶかが決まる。**

7. ⚠️ 🔴 **`CDX-45` について Akio の裁定が未了。**
   📄 🔴 **2024 年版 `/terms-of-use/` の逐語：「**Use any **data mining, bots, spiders, automated tools or similar data
   gathering and extraction methods**, directly or indirectly, on a Site or to collect any information from a Site or any other
   user of a Site**」。同じ条項の直後に「**subject to compliance with any instructions posted in the robots.txt file … we grant
   to the operators of public search engines permission to use spiders to copy Content … but **not caches or archives** of such
   Content**」がある。**
   ✅ 🔴 **一方、現行サイトの `/terms/`（2026-08-08 実読・11,301 字）には
   `robot` `spider` `scrape` `crawl` `data mining` `extract` `artificial intelligence` `machine learning` が
   **すべて 0 件**である。**
   🔴 **すなわち `robots.txt` より厳しい条項は**現行の ToS には存在せず、2024 年版に存在した**。
   本書が Internet Archive 経由で取得した 2024 年版の頁は、その 2024 年版 ToS の下にあったものである。**
   🔒 **本書は条項を**データとして引用するだけ**であり、法的解釈は一切行わない。行動は何も変えていない。
   🔴 **Akio の裁定は依然として未了である（`CDX-45` の 4 度目の発動）。**

8. ⚠️ **有機認証の公的裏取り。**
   ⚠️ 🔴 **USDA Organic INTEGRITY Database は Blazor SPA で、公開 JSON エンドポイントを本調査では特定できなかった。
   CCOF のディレクトリ検索は faceted search で、結果を一意に解釈できなかった。**
   🔴 **蔵は認証を主張していないので実害は小さいが、「認証が無い」ことの証明は**できていない**。**

9. 🔴 **canonical への昇格判断（本書の範囲外）。**
   🔍 🔴 **Colgin は canonical に 0 件。ナパの cult 生産者 55 件が既に入っているなかで、
   Harlan / Hundred Acre / Promontory / Continuum と並ぶ位置にあるこの蔵だけが欠けている。**
   ⚠️ 🔴 **ただし昇格させるとしても、本書が確定できた per-wine の技術データは **ほぼ無い**
   （品種比率も熟成も生産量も蔵が公表していない）。**空欄だらけのレコードを作ることになる**。**
   🔒 **昇格するか否かは設計判断であり、本書では決めない。**

---

## Sources

### ✅ 生産者著作（現行サイト `www.colgincellars.com` / 実ブラウザで 2026-08-08 に取得）

- ✅ **`/robots.txt`**（curl で取得・HTTP 200・153 B）— `Disallow: /credits`、`PerplexityBot: Disallow: /`。
  `Crawl-delay` 無し。AI エージェント宛の指示文 0 件。🔒 **`/credits` は取得していない**
- ✅ 🔴 **`/wines/jubilation/`** — **行 1 の一次資料。ヴィンテージ表を持たないことを実読で確認した**
- ✅ 🔴 **`/wines/cariad/`** — **行 2 の一次資料。1999〜2023 の 24 ヴィンテージ（2020 年欠）。2022 年欄の全文を取得**
- ✅ **`/wines/tychson-hill/`**（2000〜2023）／**`/wines/ix-estate/`**（2002〜2023）— **2022 年の `Climatic Conditions` が
  `Cariad` と逐語一致することの照合に使用**
- ✅ **`/wines/`**（6 本の一覧・`Herb Lamb` と `Jubilation` の説明文）
- ✅ **`/history/`**（年表 15 項目・People 4 名・`Vins d'Exception / LVMH` 節・Arnault の引用）
- ✅ **`/terms/`**（11,301 字・`CDX-45` の走査対象）
- ✅ **`/vineyards/` `/vineyards/tychson-hill/` `/vineyards/cariad/` `/vineyards/ix-estate/`**（3 畑の諸元表）

### 📄 生産者著作・Internet Archive 経由（現行サイトが Cloudflare で到達できないため）

- 📄 **Internet Archive CDX API** — `colgincellars.com` ドメイン全履歴。重複除去後 **3,398 URL**。
  🔴 **`/wines/jubilation/` は **スナップショット 0 件**（陽性対照：`/wines/herb-lamb/` は 13 件）**
- 📄 **2025-08-05 の新サイト 11 頁** — `/history/` `/journey/` `/wines/` `/wines/cariad/` `/wines/ix-estate/`
  `/wines/tychson-hill/` `/wines/ix-estate-syrah/` `/vineyards/*` `/terms/` `/appointments/`
- 📄 **2024-02〜04 の旧 WordPress サイト 11 頁** — `/sitemap/` `/wines/` `/wines/cariad/`（当時は 1999〜2019）
  `/wines/ix-estate/` `/wines/tychson-hill/` `/wines/herb-lamb/` `/wines/ix-estate-syrah/` `/our-story/` `/vineyards/`
  `/terms-of-use/`（`CDX-45` の該当条項）
- 📄 🔴 **旧サイト（〜2019）の `/vintages?vintage=…&wine=…` 形式の URL 83 本を CDX で列挙。
  蔵の当時の正式ワイン名が `Cariad Red Wine` / `IX Estate Red Wine` / `IX Estate Syrah` /
  `Tychson Hill Cabernet Sauvignon` / `Herb Lamb Vineyard Cabernet Sauvignon` であったことを確認した**

### 🏛 公的登録簿・規制一次資料

- 🏛 🔴 **TTB Public COLA Registry** — brand/fanciful `COLGIN%`（Either）／`08/09/2011`〜`08/08/2026`（15 年以内）で **38 件**。
  🔴 **蔵の醸造所免許 `BW-CA-6666` で出ているのは 6 件のみ：`170001 TYCHSON HILL` `170002 CARIAD` `170003/170004 IX ESTATE`
  （すべて 2017-03-29・申請者 `COLGIN PARTNERS LLC`）／`200001 JUBILATION`（2020-04-22・申請者 `Colgin Cellars LLC`）／
  `260001 JHW`（2026-05-14・同）**
  🔴 **承認ラベル画像 6 点を取得し、うち 5 点を実読した。**⚠️ **ブリーフの Hazard 1 対策として、
  各証明書ごとに `action=publicFormDisplay` を先に読み込んで**セッションを分離**し、
  取得した全ファイルの **SHA-256 が互いに byte-distinct** であることを確認した（`NOTES_retrieval.md` に全ハッシュを記録）。
  Batch 18 で観測された取り違えは**再現していない**。**
  ⚠️ 🔴 **Hazard 2 も発動している：全 38 件の `CLASS/TYPE DESCRIPTION` が `DESSERT /PORT/SHERRY/(COOKING) WINE` になっている。
  これは 14% 超のアルコール度数による法定クラス分類であり、甘口の意味ではない（Hundred Acre と同型）。
  ラベル実測は `15.1%` `15.2%` `14.9%` である**
  🔴 **アクセス経路：`ttbonline.gov` は curl に対しては TSPD/F5 のチャレンジを返した（`support ID: 5964387807082326025`）。
  実ブラウザ・セッションでは通常のフォームとして応答した。**🔒 **CAPTCHA は 1 件も解いていない**
- 🏛 **eCFR Search API（Title 27）** — `"Pritchard Hill"` = 0 件／`"Howell Mountain"` = 4 件（`§ 9.94` ほか・**陽性対照**）／
  `"Napa Valley"` = 23 件／`"St. Helena"` = 176 件
- 🏛 **Verisign RDAP** — `COLGINCELLARS.COM`（登録 `1998-10-22` / 満了 `2033-10-21` / NS Cloudflare）

### 🏢 グループ（LVMH）自身の公表資料 —— **生産者資料ではない**

- 🏢 🔴 **`lvmh.com` プレスリリース `PUBLISHED ON 11.21.2017`「Colgin Cellars, and its unique limited-production of
  Napa Valley Red Wines, joins the LVMH Group」** — `60% stake` / `40% equity` / Arnault の原文（`selective acquisition`）/
  当時の陣容（`COO, Paul Roberts and Winemaker, Allison Tauziet`）/ 4 本の正式名（**`"Cariad" Napa Valley Red Wine`**）
- 🏢 **`lvmh.com/houses/wines-spirits/colgin-cellars/`** — `Creation date 1992` / `Headquarters PO Box 254, Saint Helena, CA 94574` /
  `CEO Joe Wender & COO Neil Bernardi` / `250 000 TONS OF ROCK EXCAVATED TO DEVELOP IX ESTATE` /
  「four, exceptional wines」/ 🔴 **`https://www.colgincellars.com/` への相互リンク（真正性 gate）**

### ⚠️ 取得できなかったもの / 読めなかったもの —— **到達不能は不在の証拠ではない**

| 対象 | 結果 |
|---|---|
| 🔴🔴 **`www.colgincellars.com` の `sitemap.xml` 系** | ⚠️ 🔴 **Cloudflare の managed challenge（HTTP 403・`Just a moment...`）で取得できなかった。`sitemap.xml` `sitemap_index.xml` `sitemap-index.xml` の 3 通りとも同じ。**🔒 **チャレンジは回避していない**<br>🔴 **代替として ①Internet Archive CDX（3,398 URL）②実ブラウザ・セッション ③現行頁内のリンク機械抽出、の 3 経路で URL を確定した。**⚠️ **したがって「サイトの全頁を列挙した」とは**言わない**** |
| 🔴🔴 **カリフォルニア州務長官 `bizfileonline.sos.ca.gov`** | ⚠️ 🔴 **取得できなかった。**`/api/Records/businesssearch` への POST は **Imperva/Incapsula の 403**（`Request unsuccessful. Incapsula incident ID: 220000040139839434-32112121866879233`）。実ブラウザ・セッションからの同一 POST も **HTTP 403・本文長 0**<br>🔒 **回避は一切行っていない。**🔴 **したがって州登記番号・現存法人・役員は**すべて未取得**である。`D-2026-08-05-08` の粒度分離は**未完**** |
| 🔴 **2022 年ヴィンテージの COLA** | ⚠️ 🔴 **存在しない（15 年窓内の 38 件に該当なし）。**蔵が最後に自分で出した COLA は 2020 年（`JUBILATION`）と 2026 年（`JHW`）である<br>🔴 **したがって **2022 年の実ラベルは本書では未検証**である。2015／2016 年産のラベルの値を 2022 年に持ち込んでいない（Roumier 型の回避）** |
| ⚠️ **`Jubilation` のヴィンテージ別資料** | 🔴 **不在を証明した（3 経路 ＋ 陽性対照）：①現行 `/wines/jubilation/` にヴィンテージ表が無い ②Internet Archive CDX で当該 URL のスナップショットが 0 件（陽性対照 `/wines/herb-lamb/` は 13 件）③ドメイン全 CDX 3,398 URL 中に `jubilation` が 0 件、技術資料 PDF も 0 件**<br>🔴 **本書は padding していない** |
| ⚠️ **USDA Organic INTEGRITY Database** | ⚠️ 🔴 **取得できなかった。**Blazor SPA であり、`/integrity/api/operations` 系のパスはいずれも SPA シェル（HTML）を返す。公開 JSON エンドポイントを本調査では特定できなかった<br>🔴 **CCOF のディレクトリ検索も結果を一意に解釈できなかった。**「認証が無い」とは**言わない**** |
| ⚠️ **`/credits`** | 🔒 🔴 **`robots.txt` の `Disallow: /credits` に従い、**取得していない**（Internet Archive 上に 2025-08-23 のスナップショットが存在することは CDX で見えるが、開いていない）** |
| ⚠️ **`colgin.com`** | ⚠️ **`/robots.txt` が HTTP 404。正体を確認していない（深追いしていない）** |
| ⚠️ **LVMH の持分の現況** | ⚠️ **年次報告（Universal Registration Document）を確認していない。確定しているのは 2017 年時点の 60/40 のみ** |
| ⚠️ **`JHW` の正体** | ⚠️ 🔴 **🏛 COLA にしか存在しない。蔵にも 🏢 にも記述 0 件** |

⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json`（704 行）と
`migration/out/export/db_wine_canonical.json`（928 レコード）から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
⚠️ 🔴 **intake の `evidence` 文字列にある `canonical 384 生産者` は誤り（実測 **383**）。本書は 384 を一度も引用していない。**
🚫 🔴 **輸入業者・小売・オークション・批評家・Wikipedia の資料は、事実の典拠として **1 件も**使用していない。
🏛 TTB の第三者申請 COLA（輸出入業者名義）についても、その品種欄・産地欄を蔵の事実として使っていない。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**
