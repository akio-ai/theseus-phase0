# Antica Terra

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない**（実測 **928 records / 383 distinct producers**・`CDX-69`。**384 とは書かない**）。
> 本書は昇格前の研究記録であり、**canonical も OBP も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身が現に公開している一次資料**——
>    本ドシエでは **`anticaterra.com/robots.txt`** と **同 `robots.txt` が指す `wp-sitemap.xml`（3 サブマップ・機械可読エンドポイント）のみ**。
>    🔴 **本文ページは 1 枚も取得していない**（→ ToS 判断・後述）。
> `📄` **Internet Archive による同一生産者ドメインの復元**——
>    🔴 **本書では CDX インデックス（URL 一覧・timestamp・statuscode）のみを使用し、アーカイブ本文は 1 枚も取得していない。**
>    **「どの URL が存在したか」というメタデータと、「そのページに何が書いてあったか」という本文を、本書は厳密に分離する。**
> `🏛` **公的登記・法令・統計**——本書では
>    **TTB FOIA List of Permittees（`FRL_Wine_Producer_and_Blender_Permit_List.csv`）**／
>    **eCFR 27 CFR § 9.202（Eola-Amity Hills AVA）**・**§ 4.23**・**§ 4.25**／
>    **Federal Register（T.D. TTB-51 / T.D. TTB-155・govinfo.gov）**／
>    **Oregon Secretary of State 事業登記（data.oregon.gov `tckn-sxa6`）**／
>    **OLCC 酒類免許（data.oregon.gov `srxe-qkm2`）**／
>    **OAR 845-010-0915 / -0920（Oregon Administrative Rules）**／
>    **SEC EDGAR（Houlihan Lokey, Inc. DEF 14A）**／
>    **US Census Geocoder**・**USGS EPQS 標高**／**RDAP（Verisign）**
> `🏢` 業界団体・機関出版（本書での使用範囲は §Sources に明記）
> `⚠️` 出典間の食い違い／出典の沈黙 ・ `🔍` THÉSEUS 内部から機械的に導出
> `❓` 未解決 ／ `🖋` Akio 専用。**他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 生産者ドメイン: **`anticaterra.com`**
>
> ---
>
> ### 🔴 Step 0 —— Internet Archive CDX プローブ（`D-2026-08-08-09`）
>
> | | |
> |---|---|
> | `anticaterra.com`（`matchType=domain`） | 📄 **1,364 URL** |
> | 期間 | 📄 **2001-03-06 → 2026-07-23（25 年 4 か月）** |
> | statuscode 内訳 | 📄 `200` **1,116** ／ `-` 98 ／ `404` 39 ／ `302` 39 ／ `301` 34 ／ `401` 31 ／ 他 7 |
> | 年別（上位） | 📄 2025: 522 ／ 2026: 158 ／ **2022: 118** ／ 2024: 115 ／ 2015: 77 ／ **2023: 68** ／ 2020: 65 |
> | **OBP 2 ヴィンテージを跨ぐか** | 📄 **跨ぐ。2022 年 118 capture・2023 年 68 capture。** |
> | 旧ドメイン `antica-terra.com` | 📄 **18 URL**（2005-05-02 初出）。**別事業体の可能性が高く、本書は典拠に使っていない**（→ §Open Questions 6） |
>
> → **`D-2026-08-08-09` の予測子（「一次発信がかつて存在し回収可能か」）は、本生産者について明確に YES。**
> **25 年分・1,116 本の生存 capture があり、キュヴェ単位ページも per-vintage offering letter も archive 上に存在する。**
> 🔴 **にもかかわらず本ドシエは中身が薄い。理由は「声が無かった」からではなく、「声を取りに行くことを ToS が禁じている」から。**
> **`D-2026-08-08-09` が想定していなかった第 3 の類型＝「回収可能だが、回収してよいか未裁定」。**（→ §Open Questions 1）
>
> ---
>
> ### 🔴 本ドシエ最大の収穫 ① —— **`Antica Terra` は法人名ではない。**
>
> 🏛 **TTB・Oregon SoS・OLCC の 3 系統すべてが、法人格を `MAKK WINE, LLC` と記録している。**
> **`Antica Terra` は operating name / trade name（商号）であり、登記名ではない。**
> 🔴 **これは `CDX-87` の US 版そのもの。ブランド文字列で登記を引くと、正解を引けるが「正解を引けた理由」を誤解する。**
> **`MAKK` を知らなければ Oregon SoS の `ANTICA TERRA` 検索は 0 件を返し、「登記なし」と誤判定していた。**
> 🔴 **実際 Oregon SoS の active 登記に `ANTICA TERRA` という名称は assumed business name としても存在しない**
> （同 dataset は ABN を 233,390 行保持しており、**ABN が収録対象外なのではなく、この名前が無い**）。
>
> ### 🔴 本ドシエ最大の収穫 ② —— **醸造家の身元が、マーケティング資料でなく登記で取れた。**
>
> 🏛 **Oregon SoS 登記番号 `29026390`・`MAKK WINE, LLC` の registered agent は `MAGGIE HARRISON`。**
> **登記日 2005-05-24。** → **「誰が造っているか」を、生産者の自己申告に一切依存せず州登記で確定できた。**
> ⚠️ **ただし registered agent は「登記上の送達先」であって「醸造責任者」ではない。両者は法的に別概念。混同しないこと。**
>
> ### 🔴 本ドシエ最大の収穫 ③ —— **SEC 提出書類に、所有比率が数値で載っていた。**
>
> 🏛 **Houlihan Lokey, Inc.（NYSE: HLI・CIK 0001302215）DEF 14A（2024-07-26 提出）**:
> > "Since April 1, 2023, we paid **\$251,267** to **Antica Terra Winery**, which is **approximately 14% indirectly owned by Mr. Adelson, our Chief Executive Officer and a director**, for wine and related services for wine tasting events.
> > Accordingly, the approximate dollar value of Mr. Adelson's indirect interest in the gross amount paid to Antica Terra Winery since April 1, 2023, was approximately **\$35,000**."
>
> **`Mr. Adelson` ＝ `Scott J. Adelson`（同社 CEO 兼取締役・2024-06-10 付で CEO 就任・在籍 37 年超）。**
> 🔴 **Batch 22 の Opus One（監査済 10-K からパートナーシップ持分を数値で回収）と同型の成果。US では「投資家側の開示義務」が生産者側の沈黙を貫通する。**
> ⚠️ **同じ開示は 2023 / 2025 / 2026 の DEF 14A には存在しない**（3 通とも全文検索で `Antica` ゼロ）。
> **これは持分の消滅ではなく、関連当事者取引の開示閾値（\$120,000）を下回った年は記載されないためと解するのが自然。**
> 🔴 **「2025 年の proxy に無い＝2025 年に持分が無い」と読んではならない。** （→ §Open Questions 4）
>
> ### 🔴 本ドシエ最大の収穫 ④ —— **OBP 2 行のキュヴェ名は、両方とも実在し、品種も一致する。**
>
> ✅ **`robots.txt` が指す `wp-sitemap-posts-wine-1.xml`（全 15 URL・列挙であって検索ではない）に、**
> ✅ **`/wines/adiona-pinot-noir/` と `/wines/litera-chardonnay/` が両方存在する。**
> → **`Adiona` ＝ Pinot Noir、`Litera` ＝ Chardonnay。OBP の印字と品種が完全に一致。**
> 🔴 **これは「本文を 1 文字も読まずに」確定できた。sitemap は robots.txt が自ら crawler に指し示す機械可読エンドポイントであり、本文ページとは性質が異なる。**
> ⚠️ **ただし「2022 年の Litera」「2023 年の Adiona」が存在したかは、これでは分からない**（sitemap は現在の URL 集合であって vintage 台帳ではない）。（→ §Open Questions 2）
>
> ### 🔴🔴 本ドシエ最大の収穫 ⑤ —— **認証は 3 つある。だが OBP の 2 本には届かない。**

🏛 **USDA Organic INTEGRITY: `Makk Wine, LLC DBA Antica Terra`・NOP `8150026808`・認証機関 Oregon Tilth・`Certified`。**
🔴🔴 **発効日 `2025-05-08`。CROPS（ブドウ栽培）のみ。HANDLING は未認証。**
🏢 **Demeter USA: `US-0000000126`・status `Demeter`（完全認証）・Vineyard スコープのみ。**
🏢 **LIVE Certified: `Antica Terra 3`・vineyard 分類。**

🔴🔴🔴 **`CDX-76` / `CDX-90` が全面発火する。**
**OBP の 2 本は `Litera 2022` と `Adiona 2023`。両方とも `2025-05-08` より前の収穫。**
→ **「Antica Terra は有機認証を持つ」は真。「この 2 本が有機認証ブドウ製」は、USDA 記録上は偽。**
🔴 **さらに 3 機関すべてが畑のみの認証で、蔵（HANDLING / Winery）の認証はゼロ。**
**→ どのヴィンテージであれ「オーガニックワイン」「ビオディナミワイン」とは名乗れない。**
🔴 **`CDX-85` も実地で発火した: `Antica Terra` の文字列だけでは USDA を引けない。登録名は `Makk Wine, LLC DBA Antica Terra`。**

### 🔴 本ドシエ最大の収穫 ⑥ —— **`CDX-45` に真正面から当たり、コストを実測した。**
>
> 🔴 **`anticaterra.com` は `robots.txt` では許可、ToS では明示禁止という、`CDX-45` の典型形。**
> **失った具体量: sitemap が列挙する 253 URL（wine 15 + page 238）の本文全部。**
> **失った具体的事実: 醸造・スタイルの自己記述・ヴィンテージ組成・沿革・Maggie Harrison の経歴。**
> 🔴 **`Winemaking`（5%）と `Style`（0%）と `History`（15%）が空なのは、ひとえにこれが原因。**
> ✅ **一方 `Farming` は認証レジストリ側から 85% 復元できた。ToS が奪ったのは「生産者の主観」であって「生産者の事実」ではない。**
> **→ 詳細と定量は §Sources「意図的に取得しなかった URL」および §Open Questions 1。**

---

## Identity

### 生産者名 —— canonical に何と書くべきか

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Antica Terra`**（2 行とも同一・`source_producer_raw`） |
| **生産者自身の URL 空間** | ✅ **`anticaterra.com`**（ハイフン無し 1 語ドメイン） |
| 🔴 **法人名（登記）** | 🏛 **`MAKK WINE, LLC`** —— Oregon SoS・TTB・OLCC の 3 系統が一致 |
| 🔴 **TTB operating name** | 🏛 **`ANTICA TERRA`**（`OR-W-15054`）／ **`Antica Terra`**（`OR-W-21658`）。**同一登録簿内で大文字表記が割れている** |
| 🔴 **SEC 提出書類での表記** | 🏛 **`Antica Terra Winery`**（Houlihan Lokey DEF 14A）。**`Winery` が付く。3 系統目の異表記** |
| **OLCC trade name** | 🏛 **`ANTICA TERRA / LILLIAN / CORIOLIS`**（免許 `383064`）／ **`ANTICA TERRA`**（免許 `385687`） |
| ⚠️ **Oregon SoS の assumed business name** | ⚠️ **`ANTICA TERRA` は active ABN として存在しない**（→ 商号登記が失効しているか、そもそも届出が無い） |

🔴 **canonical には `Antica Terra` を採るべき**（OBP 印字・自ドメイン・TTB operating name の 3 者が一致する唯一の形）。
**`MAKK WINE, LLC` は法人フィールドに、`Antica Terra Winery` は別名（alias）として保持する。捨てない。**

### 🏛 公的識別子（US 版・収束テスト）

`D-2026-08-05-09` / `CDX-93` のサイト真正性ゲートは、**US では SIREN も mentions légales も存在しないため、そのままでは適用できない。**
本ドシエが代替として使った収束識別子は以下の 5 つ。**すべて独立系統で、すべて一致した。**

| # | 識別子 | 値 | 出典系統 |
|---|---|---|---|
| 1 | **Oregon SoS 登記番号** | 🏛 **`29026390`** ／ `DOMESTIC LIMITED LIABILITY COMPANY` ／ 登記日 **`2005-05-24`** ／ 管轄 `OR` | Oregon SoS |
| 2 | **Registered agent** | 🏛 **`MAGGIE HARRISON`**, 979 SW ALDER ST, DUNDEE, OR 97115 | Oregon SoS |
| 3 | **TTB Basic Permit** | 🏛 **`OR-W-15054`**（Dundee）／ **`OR-W-21658`**（Amity）。**owner はどちらも `MAKK WINE, LLC`** | TTB FOIA |
| 4 | **OLCC 酒類免許** | 🏛 **`383064`**（WINERY - CONSUMPTION・Dundee）／ **`385687`**（WINERY - CONSUMPTION ADDITIONAL LOCATION・Amity・`secondary_to_primary_license: 383064`） | OLCC |
| 5 | **ドメイン登録年齢（RDAP）** | 🏛 **`anticaterra.com` registration `2000-01-17T21:34:14Z`**（26 年）・expiration 2027-01-17・last changed 2024-02-26 | RDAP Verisign |

🔴 **住所による三重の突合**:
**`979 SW ALDER ST, DUNDEE, OR 97115` が Oregon SoS（agent 兼 principal place of business）・OLCC（免許 383064）・TTB（`OR-W-15054`）の 3 つで完全一致する。**
**`5100 SE RICE LN, AMITY, OR 97101` は OLCC（385687）と TTB（`OR-W-21658`）の 2 つで一致するが、Oregon SoS には現れない**（SoS は Dundee のみ）。

🔴 **`CDX-93`（AI 捏造公式サイト）への反証としては、上記 5 点に加えて**
📄 **「Internet Archive に 2001-03-06 の capture が実在する」ことが決定的。**
**捏造サイトは 25 年前の capture を持てない。ドメイン登録 2000-01-17 と archive 初出 2001-03-06 は整合する。**

→ 🔴 **US 版・サイト真正性ゲートの推奨形（本ドシエの提案）**:
**「① 州事業登記番号 ② registered agent 名 ③ TTB permit の owner 名 ④ RDAP 登録日 ⑤ Archive 初出 capture」の 5 点収束。**
**`CDX-93` が推奨する SIREN / mentions légales は US には移植できないため、この 5 点で置き換える。**

---

## Overview

🏛 **オレゴン州 Willamette Valley、Eola-Amity Hills AVA に premises を持つワイン生産者。**
🏛 **法人格 `MAKK WINE, LLC`（Oregon 州 2005-05-24 登記）。TTB Wine Producer permit を 2 件保有（Dundee / Amity）。**
🏛 **OLCC の primary 免許（`383064`）は `ANTICA TERRA / LILLIAN / CORIOLIS` の 3 商号を 1 枚に束ねている。**

🔴 **この「1 免許 3 商号」は本ドシエで最も情報量の多い構造的事実のひとつ。**
**`Lillian` と `Coriolis` は Antica Terra と同一法人・同一 premises の別ラベルである**（OLCC 免許が同一であるため）。
✅ **`Coriolis` は現行 sitemap の `/wines/` 配下には存在しない**（15 キュヴェに含まれない）
→ **`Coriolis` / `Lillian` は Antica Terra ブランドとは別系統で流通していると解される。**
📄 **archive の CDX にも `lillian-login` / `lillian-join` / `access-lillian` / `lillian-2021-*` など Lillian 専用の会員導線が多数存在し、独立したメーリングリストを持っていたことが URL 構造から読める。**
⚠️ **ただし本書は Lillian / Coriolis の中身（品種・産地・生産者の意図）を一切確認していない。OLCC 免許は「同じ免許で売られている」ことしか証明しない。**

**規模について取れたもの / 取れなかったもの**:
- 🏛 **認証面積は取れた**——ただし **2 つの数字が食い違う**: **USDA `40.00` acres** vs **Demeter `147.0` acres**（→ §Farming・§Open Questions 10）。
- 🔴 **生産量・従業員数・総所有面積は、どの公的系統からも取得できなかった。**
  **US には INSEE-RNE の `effectif` に相当する、生産者単位の規模を機械可読で返す公的登記が存在しない。**
- 🔴 **産地統計も届かない**: 🏢 Oregon Wine Board の年次センサスは **Eola-Amity Hills を独立集計せず**、10 AVA をまとめた
  「North Willamette Valley」が最小単位（2025: 879 vineyards・植栽 25,878 acres・61,618 tons）。（→ §Sources）

🏢 **`willamettewines.com`（Willamette Valley Wineries Association）の会員 214 名に `Antica Terra`（Amity）が含まれる。**

---

## History

⚠️ **本ドシエの History は極端に薄い。以下の 3 点しか公的に確定できていない。**

| 年月日 | 事実 | 層 |
|---|---|---|
| **2000-01-17** | **`anticaterra.com` ドメイン登録** | 🏛 RDAP |
| **2001-03-06** | **`anticaterra.com` の Internet Archive 初回 capture（HTTP 200）** | 📄 CDX |
| **2005-05-24** | **`MAKK WINE, LLC` が Oregon 州に domestic LLC として登記** | 🏛 Oregon SoS |

🔴 **ドメイン登録（2000）と法人登記（2005）に 5 年の開きがある。**
⚠️ **この 5 年をどう解釈するかは、本調査の公的系統だけでは決定できない。**
**（a）別事業体が同ドメインを保有していた、（b）事業実体が LLC 化前から存在した、のいずれもあり得る。**
📄 **なお 2001 と 2004–2005 の capture は存在する（2001: 2 件、2004: 21 件、2005: 8 件）ので、本文を読めば決着する可能性が高い。読んでいない理由は §Open Questions 1。**

⚠️ **創業者・創業経緯・Maggie Harrison の着任時期は、本調査のどの公的系統からも取得できていない。**
**Oregon SoS が返すのは「現在の registered agent」であって「着任日」ではない。**
🔴 **「Maggie Harrison が◯年に加わった」と書いてはならない。本書はその日付を持っていない。**（→ §Staff Notes must-not-say）

---

## Location

### 🏛 Eola-Amity Hills AVA —— 法定の定義

| | |
|---|---|
| **根拠条文** | 🏛 **27 CFR § 9.202** |
| **設定 Treasury decision** | 🏛 **T.D. TTB-51**（Re: Notice No. 15・RIN 1513-AA41）・**71 FR 40400**・**2006-07-17 公示** |
| **発効日** | 🏛 **2006-08-16** |
| **境界の明確化** | 🏛 **T.D. TTB-155**（Docket TTB-2018-0006・Ref: Notice No. 175・RIN 1513-AC39）・**83 FR 64276**・**発効 2019-01-14** |
| **申請番号** | 🏛 **2002R-216P** |
| **上位 AVA** | 🏛 **Willamette Valley AVA（27 CFR § 9.90）に完全に内包される** |
| **所在** | 🏛 **オレゴン州 Polk 郡・Yamhill 郡** |
| **面積** | 🏛 **約 37,900 acres** |
| **申請時の植栽面積** | 🏛 **約 1,244 acres**（＝全体の約 3.3%） |
| **申請時のワイナリー数** | 🏛 **12 軒** |
| **地図** | 🏛 **USGS 1:24,000 地形図 6 葉** —— Rickreall / Salem West / Mission Bottom / Dayton / McMinnville / Amity |

🔴 **AVA 名の由来と、申請時の名称**:
🏛 **申請は `Eola Hills` という名称で提出された。申請者は `Russell Raney`（Evesham Wood Vineyard）と `Ted Casteel`（Bethel Heights Vineyard）——ともに Salem, Oregon。**
🏛 申請書は `Oregon Geographic Names`（Oregon Historical Society, 5th ed., 1982, pp. 294-295）を名称証拠として提出。
> 🏛 "the Eola Hills were named for the village of Eola, situated at the southern end of the ridge. On January 17, 1856, the Oregon territorial legislature incorporated the village as ``Eola,'' a name derived from **Aeolus, the Classical Greek god of winds**."

🔴 **`Amity Hills` は `Eola Hills` の北方延長で、Amity 町東方の鞍部で主稜から分離している**（同 `Oregon Geographic Names`）。
**USGS の McMinnville / Amity 図葉は当該部を `Amity Hills` と記載する一方、オレゴン州地質鉱物産業局（DOGAMI）の地質図は同じ範囲を `Eola Hills` の一部として記載する。**
→ 🔴 **最終的な AVA 名 `Eola-Amity Hills` は、この 2 つの呼称を併記して決着させたもの。**
**つまり AVA 名のハイフンは「連結」ではなく「調停」の産物。**（→ §Staff Notes 芯）

### 🏛 境界 —— なぜ「200 フィート等高線」なのか

🏛 **§ 9.202(c) の境界は、全 16 節のうち大半が `the 200-foot contour line` を辿る。**
🏛 申請者の論理は明快:
> 🏛 "the terraces lie below the 200-foot elevation line and are characterized by less drained alluvial soils. According to the petitioners, the soils on these terraces generally are not suitable for the cultivation of premium wine grapes. Therefore, **land below an elevation of 200 feet is not included** within the proposed Eola Hills boundary."

🔴 **すなわち Eola-Amity Hills AVA は「標高 200 フィート以上の丘陵部」として法的に定義されている。**
**これは AOC の「区画リスト」方式ではなく、「等高線 1 本」方式。US AVA の思想がここに露出している。**

🏛 **2018 年の T.D. TTB-155 は、この境界記述の誤りを 2 点訂正した。**
> 🏛 "The Eola-Amity Hills AVA boundary description shall now begin at the intersection of State Highway 22 and **Rickreall Road** instead of the intersection of State Highway 22 and **223** … TTB believes the erroneous description … resulted from a **misreading of the markings for State Highway 223** on the Rickreall, Oregon map."

🔴 **12 年間、法定境界の起点が誤って公示されていた。**
**そして TTB は「業界は常に正しい方を理解していた」と述べている**（"Oregon wine industry members always have understood the Eola-Amity Hills AVA boundary to begin at the intersection of State Highway 22"）。
🔴 **これは登記層に対する重要な戒め: 官報に載っていることが、その土地の実態と一致しているとは限らない。**（→ §Staff Notes 芯）

### 🏛 地質 —— **マーケティング資料ではなく AVA 申請書から**

🏛 § 9.202 の根拠となった申請書（71 FR 40401）の記載:

| 層 | 内容 |
|---|---|
| **基盤岩（高標高部）** | 🏛 **中新世（Miocene）の溶岩流による玄武岩（volcanic basalt rock）** |
| **基盤岩（低標高部）** | 🏛 **漸新世（Oligocene）の海成堆積岩（marine sedimentary rock）** |
| **土壌（中〜高標高）** | 🏛 **玄武岩由来の、排水良好なシルト質植壌土（well drained silty clay loams weathered from basalt）** |
| **土壌（低斜面・特に西向き）** | 🏛 **堆積岩由来のシルト壌土（silt loams weathered predominantly from sedimentary rock）** |
| **玄武岩系の主要土壌シリーズ** | 🏛 **Nekia（`Gelderman` に再分類）**・**Ritner**・**Jory** |
| **堆積岩系の主要土壌シリーズ** | 🏛 **Steiwer**・**Chehulpum**・**Helmick** |
| **沖積系** | 🏛 **Woodburn**（シルト壌土・標高 300 ft 未満に限られる） |

🔴 **Eola-Amity Hills を北の Dundee Hills（Red Hills）から区別する決定的な差は、玄武岩の有無ではなく「土層の浅さ」。**
> 🏛 "**The preponderance of the shallower Nekia and Gelderman soils in the Eola Hills differentiates the Eola Hills from the Red Hills farther north, where Jory soils are predominant. Nekia and Gelderman soils have a much lower available water capacity than Jory soils.**"

🔴 **これが本 AVA の地質的な核心。「玄武岩土壌」だけでは Dundee Hills と区別できない。区別するのは「浅くて保水力が低い」こと。**

### 🏛 地形・標高

| | |
|---|---|
| 主稜の走向 | 🏛 **南北。Amity 町北東 約 5¾ マイルから南へ 16 マイル、West Salem の Oregon Highway 22 まで** |
| 最大幅 | 🏛 **約 6½ マイル**（南端付近・東 Wallace Road 〜 西 US Highway 99） |
| 最高点 | 🏛 **南端 1,093 ft ／ 中央（Polk-Yamhill 郡境付近）約 1,160 ft ／ 北端 863 ft** |
| **畑の標高帯** | 🏛 **大多数が 250–700 ft** |
| 斜面の向き | 🏛 **南・南西・南東向きが多数**。緩斜面では東西向きも可 |
| 東西差 | 🏛 **西斜面はより急でポケット状、200 ft 以下へ急に落ちる。東斜面はより緩く広い。ただし土壌と生育条件は両側で酷似** |

### 🔴 Antica Terra の premises は AVA の内側か —— **決定できない。そしてその理由が異常に鋭い。**

🏛 **TTB / OLCC が記録する Amity 側 premises は `5100 SE RICE LN, AMITY, OR 97101`。**

| 手順 | 結果 |
|---|---|
| 🏛 **US Census Geocoder**（`Public_AR_Current`）で住所を測地 | **1 件一致**・`45.121768424191, -123.19018648182` |
| 🏛 **USGS EPQS で当該点の標高を取得** | 🔴 **`60.959918976 m` ＝ `199.99974 ft`** |
| 🏛 **AVA の法定境界** | 🔴 **`200-foot contour line`（§ 9.202(c)）** |

🔴🔴 **測地された住所点の標高が、AVA の法定境界そのものと 0.0003 フィートしか違わない。**

**計測器の健全性は陽性対照で確認済み**（＝この値は機器の固着ではない）:

| 対照点 | EPQS 標高 |
|---|---|
| Bethel Heights Vineyard（Eola-Amity Hills の既知の畑・6060 Bethel Heights Rd NW） | 🏛 **551.79 ft** |
| Antica Terra 住所点から **北 200 m** | 🏛 **237.74 ft** |
| Antica Terra 住所点から **南 200 m** | 🏛 **187.15 ft** |
| Willamette 谷底の任意対照点 | 🏛 **113.62 ft** |

→ **器械は生きており、値は点ごとに変動し、谷底は 200 ft を下回り、既知の丘陵畑は大きく上回る。**
→ **南北 200 m で 237.7 ft ↔ 187.2 ft と振れることから、この住所点は実際に 200 ft 等高線を跨ぐ斜面上にある。**

🔴 **結論: `5100 SE Rice Ln` という「住所点」は、AVA 境界線の上に乗っている。**
🔴 **したがって、住所だけからは premises が AVA の内側か外側かを判定できない。**
⚠️ **さらに重要な限界: Census Geocoder が返すのは街路補間による住所点であって、畑の位置でも建物の位置でもない。**
🔴 **「Antica Terra の畑は Eola-Amity Hills AVA 内にある」と本書は断定しない。**
**OBP のラベルが `Eola-Amity Hills` を名乗っている以上、法的には 95%（Oregon 州規則）がその境界内産のはずだが、それはラベル表示の帰結であって、本書が地理的に確認した事実ではない。**（→ §Open Questions 3）

### 🔴 OBP の 2 行のラベル表示が、法的に何を保証しているか

**OBP は `Eola-Amity Hills Pinot Noir` / `Eola-Amita Hills Chardonnay` と印字している。**
**この表示が法的に保証する内容は、連邦法と州法で数字が違い、オレゴンの方が厳しい。**

| 保証内容 | 🏛 連邦（27 CFR Part 4） | 🏛 **オレゴン州（OAR 845-010）** | 実効値 |
|---|---|---|---|
| **単一品種名（`Pinot Noir` / `Chardonnay`）** | **75%**（§ 4.23(b)） | 🔴 **90%**（845-010-0915(1)） | 🔴 **90%** |
| **AVA 名（`Eola-Amity Hills`）** | **85%**（§ 4.25(e)(3)(ii)） | 🔴 **95%**（845-010-0920(2)） | 🔴 **95%** |
| **州内での仕上げ** | AVA 所在州内で fully finished（§ 4.25(e)(3)(iv)） | 全量オレゴン産であること（845-010-0920(2)） | 両方 |
| **品種名を出すのに産地表示が必須か** | **必須**（§ 4.23(a)） | — | 必須 |

🔴 **`Pinot Noir` も `Chardonnay` も、OAR 845-010-0915(2) の 75% 緩和リスト（全 18 品種）に含まれていない。**
**緩和されるのは Cabernet franc / Cabernet Sauvignon / Carmenère / Durif / Grenache / Malbec / Marsanne / Merlot / Mourvèdre / Petit Verdot / Roussanne / Sangiovese / Sauvignon blanc / Sémillon / Syrah / Tannat / Tempranillo / Zinfandel の 18 種のみ。**
→ 🔴 **オレゴンのピノ・ノワールとシャルドネは、州で最も厳しい 90% の側に置かれている。**

🔴 **州法が連邦法を上書きできる仕組み**: **27 CFR § 4.25(b)(1)(iii)** が、産地表示の要件として
> 🏛 "it conforms to the laws and regulations of the named appellation area governing the composition, method of manufacture, and designation of wines made in such place"
を課している。**連邦規則が州規則を自らの中に取り込んでいるため、オレゴンの 90%/95% は連邦法上も拘束力を持つ。**

🔴🔴 **そして決定的な非対称**: **これらはすべて「ラベル表示」の規則であって、「栽培」の規則ではない。**
**品種比率と産地比率は縛るが、収量・仕立て・剪定・灌漑・農薬・醸造法は、連邦にも州にも規定が無い。**
**INAO の cahier des charges が縛る項目のうち、US が縛っているのは「産地と品種の申告の真正性」だけである。**

---

## Farming

🔴🔴 **本セクションは、本ドシエで最も予想外に充実した。そして最も危険でもある。**
**認証は 3 つ確認された。だが 3 つとも、OBP の 2 ヴィンテージには届かない可能性が高い。**

### ⚠️ 生産者自身の言葉 —— **取得を見送った**

✅ sitemap は `/wines/` 15 ページ・`/pages/` 238 ページを列挙しており、**栽培に関する生産者自身の記述はほぼ確実にこの中にある。**
🔴 **ToS が自動取得と体系的収集を明示的に禁じているため、本文を 1 枚も取得していない**（→ §Sources・§Open Questions 1）。
→ **本ドシエの栽培に関する記述は、100% 認証レジストリ側から復元されたものであり、生産者の自己申告を 1 文字も含まない。**
🔴 **これは弱点であると同時に強みでもある: ここに書かれた栽培の事実は、すべて第三者機関が検証した上で登録簿に記載したものだけ。**

### 🔴🔴 認証 —— **3 機関で認証されている。ただし `MAKK WINE, LLC` 名義。**

🔴 **`CDX-85`（名前キー照会の偽陰性）が実地で発火した。**
**`Antica Terra` という文字列だけで USDA を引いていたら、認証は取り逃していた。**
**USDA の登録名は `Makk Wine, LLC DBA Antica Terra`——法人名が先頭にある。**

| 機関 | 結果 | 識別子 | 範囲 | 日付 |
|---|---|---|---|---|
| 🏛 **USDA Organic INTEGRITY** | 🔴 **Certified** | **NOP Operation ID `8150026808`**／認証機関 **Oregon Tilth (OTCO)**／client ID `OT-046931` | 🔴 **CROPS のみ**（"Fruit - Berries: Grapes"）<br>🔴 **HANDLING / LIVESTOCK / WILD CROPS は N/A（＝未認証）** | 🔴🔴 **effective `2025-05-08`**<br>NOP anniversary 2027-01-01 |
| 🏢 **Demeter USA（Biodynamic）** | 🔴 **Certified** | **Operator Number `US-0000000126`**（Demeter International BFDI）<br>登録名 `Makk Wine, LLC dba Antica Terra/Coriolis` | 🔴 **Vineyard のみ。Winery 行は無い**<br>Crops › Fruit › Grapes for wine | Certification Status **`Demeter`**（"in conversion" ではない・完全認証）<br>Validity Date **2026-06-30** |
| 🏢 **LIVE Certified**（Oregon の民間サステナビリティ認証） | 🔴 **Certified** | エントリ名 **`Antica Terra 3`**・entity_id 166 | 🔴 **Vineyard アイコン分類（`map_vineyard.svg`）。Winery エントリは無い** | ⚠️ **認証日・証書番号は公開されていない** |
| 🏢 **Salmon-Safe** | ⚠️ **掲載なし** | — | — | ⚠️ **ただし当該リストは部分公開（350+ 認証を主張し ~155 名のみ公開）。不在は示唆であって証明ではない** |
| 🏢 **Regenerative Organic Certified** | ❓ **判定不能** | — | — | 🔴 **ROC 公開ディレクトリの データ CSV が HTTP 404。既知の ROC 保有者（Troon 等）も表示されない＝陽性対照が失敗。**<br>🔴 **null を主張できない。** |
| 🏛 **Oregon Tilth（OTCO）** | 🔴 **Certified**（＝上記 USDA の認証機関） | client 一覧に **`Makk Wine, LLC - DBA Antica Terra`** | — | 上記 USDA と同一 |

### 🔴🔴🔴 **`CDX-76` / `CDX-90` が本件で全面的に発火する —— OBP の 2 本は認証に届かない**

🔴 **USDA Organic の effective date は `2025-05-08`。**
🔴 **OBP の 2 本は `Litera 2022` と `Adiona 2023`。**
🔴🔴 **2022 年産と 2023 年産のブドウは、いずれも 2025-05-08 より前に収穫されている。**

→ 🔴🔴🔴 **「Antica Terra は有機認証を持っている」は真。**
→ 🔴🔴🔴 **「この 2 本は有機認証されたブドウから造られている」は、少なくとも USDA 記録の上では偽。**

**`CDX-76` / `CDX-90` の定式そのもの: 認証の開始日を、それ以前に収穫されたヴィンテージに到達させてはならない。**

⚠️ **Demeter と LIVE については、認証の *開始* 日が公開されていない**（Demeter は validity date のみ、LIVE は日付なし）。
🔴 **したがって Demeter / LIVE が 2022・2023 に及んでいたかは、本調査では確定できない。**
🔴 **「及んでいた」とも「及んでいなかった」とも書けない。**（→ §Open Questions 9）

### 🔴 認証の範囲 —— **畑は認証済、蔵は未認証**

🔴🔴 **3 機関すべてが `Vineyard` / `CROPS` スコープのみ。`HANDLING` / `Winery` スコープはどこにも無い。**
→ **これは決定的な帰結を持つ:**
🔴 **このワインは「オーガニックワイン」とも「Demeter ビオディナミワイン」とも名乗れない。**
**認証されているのは「ブドウの栽培」であって「ワインの醸造」ではない。**
**（USDA の `HANDLING` スコープが無ければ、27 CFR § 4.101 の "organic" 表示要件を満たせない。）**

### ⚠️ 面積 —— **2 つの数字が食い違っている。統合しない。**

| 出典 | 面積 |
|---|---|
| 🏛 **USDA INTEGRITY** | **40.00 acres**（total certified acres） |
| 🏢 **Demeter USA directory** | **147.0 acres**（cropped 147.0 / total 147.0） |

🔴 **3.7 倍の開き。スコープが違うのか、区画が違うのか、本調査では決着しない。**
🔴 **平均も採用も選択もしない。両方を併記して残す。**（`CDX` 原則: 不確実な事実は消さない）（→ §Open Questions 10）

### ⚠️ 住所が 3 つある

| 住所 | 現れる場所 |
|---|---|
| `979 SW ALDER ST, DUNDEE, OR 97115` | 🏛 Oregon SoS（agent / PPB / mailing）・OLCC `383064`・TTB `OR-W-15054` |
| `5100 SE RICE LN, AMITY, OR 97101` | 🏛 OLCC `385687`・TTB `OR-W-21658`・**USDA INTEGRITY**・**Demeter USA** |
| 🔴 `6457 SE AMITY RD, AMITY, OR 97101` | 🏢 **LIVE のみ**（`Antica Terra 3`・lat/lon 45.120567 / −123.168853） |

🔴 **LIVE は区画単位で登録する（エントリ名の末尾 `3` は区画番号と解される）。**
⚠️ **したがって `Antica Terra 1` / `2` が存在した可能性があるが、現在の LIVE ディレクトリには `Antica Terra 3` の 1 行しか無い。**

### ⚠️ 栽培責任者

🏛 **USDA INTEGRITY の contact of record は `Madeleine Rowan-Davis`**（mailing: 279 SW 5th St #579, Dundee OR 97115）。
⚠️ **これは「USDA 登録上の連絡担当者」であって、肩書きの確認された役職名ではない。**
🔴 **`Maggie Harrison`（Oregon SoS の registered agent）とは別人。両者の役割分担を本書は確認していない。**

### 🔴 US には Agence Bio が無い —— これが本ドシエの中心命題（**ただし修正が要る**）

🏛 **フランスでは、Agence Bio の opendata に SIRET を投げれば、認証の有無・開始日・`ARRETEE` 日が機械可読で返る。**
🔴 **US には、生産者単位で「農法」を返す統一レジストリは存在しない。**
**だが本調査は、当初の見立てより US 側が強いことを実測した:**

- 🏛 **USDA INTEGRITY は月次の bulk snapshot（`INTEGRITY_Export_20260801.xlsx`・38.6 MB・78,477 事業者）を公開しており、Agence Bio opendata に匹敵する機械可読性を持つ。**
- 🏛 **`Certified` / `Surrendered` / `Suspended` / `Revoked` の 4 状態を区別する**（全体で 50,423 / 19,044 / 8,923 / 87）。
  🔴 **これは Agence Bio の `ARRETEE` に相当する。`CDX-76`/`CDX-90` の検出に必要な情報が US 側にも存在する。**
- 🔴 **決定的な差は「安定キーの不在」。** SIRET に相当するものが無く、事業者名の文字列照合しかできない。
  **`Makk Wine, LLC DBA Antica Terra` のような複合名を、ブランド文字列だけで引くことはできない。→ `CDX-85` が US では回避不能。**
- 🔴 **もう 1 つの差は「有機以外が民間任せ」。** Demeter・LIVE・Salmon-Safe・ROC はすべて非公的団体で、
  **公開の粒度も、日付の有無も、リストの完全性も、団体ごとにばらばら**（Salmon-Safe は部分公開、ROC は破損、LIVE は日付なし）。
🔴 **HVE に相当する、段階評価型の公的環境認証は US に存在しない。**

🔴🔴 **そして決定的なのは、`27 CFR § 9` の AVA 規則が農法を一切規定していないこと。**
**Eola-Amity Hills AVA の設定規則（§ 9.202）が定めるのは、名称・地図・境界の 3 つだけである。**
**収量上限も、仕立ても、灌漑の可否も、品種の限定も、醸造規定も、一切ない。**
> 🏛 "**Establishment of a viticultural area is neither an approval nor an endorsement by TTB of the wine produced in that area.**"（71 FR 40401）

🔴 **INAO の cahier des charges と AVA 設定規則は、見た目が似ていても法的性質がまったく違う。**
**CDC は「守らねばならない規範」、AVA は「地理的事実の記述」。**
🔴 **これを混同することが、US 生産者ドシエで最も起きやすい事故。**（→ §Staff Notes must-not-say）
→ 🔴 **本件で「畑で何をしているか」が分かったのは AVA からではなく、認証レジストリからである。この 2 つを混同しないこと。**

🔴🔴 **そして決定的なのは、`27 CFR § 9` の AVA 規則が農法を一切規定していないこと。**
**Eola-Amity Hills AVA の設定規則（§ 9.202）が定めるのは、名称・地図・境界の 3 つだけである。**
**収量上限も、仕立ても、灌漑の可否も、品種の限定も、醸造規定も、一切ない。**
> 🏛 "**Establishment of a viticultural area is neither an approval nor an endorsement by TTB of the wine produced in that area.**"（71 FR 40401）

🔴 **INAO の cahier des charges と AVA 設定規則は、見た目が似ていても法的性質がまったく違う。**
**CDC は「守らねばならない規範」、AVA は「地理的事実の記述」。**
🔴 **これを混同することが、US 生産者ドシエで最も起きやすい事故。**（→ §Staff Notes must-not-say）

---

## Winemaking

⚠️ **本調査で使用したどの公的・機関系統からも、醸造に関する事実は 1 件も取得できなかった。**

- 🏛 **AVA 規則（§ 9.202）は醸造を規定しない**（上述）。
- 🏛 **27 CFR § 4.25(e)(3)(iv)** が課す唯一の醸造関連要件は「**AVA が所在する州の内部で fully finished されていること**」のみ。
  → **Eola-Amity Hills を名乗る以上、オレゴン州内で仕上げられている。それ以上は法が何も要求しない。**
- 🏛 **TTB permit の industry type は `Wine Producer` のみ**（Wholesaler / Importer / DSP と並ぶ 4 分類の 1 つ）。**醸造方法の情報は含まない。**
- ✅ **生産者自身の記述は ToS により取得していない。**

🔴 **唯一、醸造側について確定した事実**:
🏛 **USDA INTEGRITY 上、`HANDLING` スコープは `N/A`（未認証）。**🏢 **Demeter USA も `Vineyard` 行のみで `Winery` 行が無い。**🏢 **LIVE も vineyard 分類のみ。**
→ 🔴 **蔵は、いずれの機関からも認証を受けていない。**
**これは「蔵で何をしているか」を教えないが、「認証の枠内で何ができないか」を確定させる:**
🔴 **どのヴィンテージであれ、`organic wine` / `made with organic grapes` / `Demeter` をラベルに表示することはできない**（27 CFR § 4.101 / NOP の HANDLING 要件を満たさないため）。
⚠️ **これは品質の評価ではない。認証を取っていない蔵は無数にある。**

🔴 **`CDX-94` の再確認**: **COLA の `class/type` 欄はスタイルの証拠として使えない。**
**本セッションでは COLA 自体に到達できていないため（後述）、この論点は実地では検証していない。**

---

## Style

⚠️ **空。本書はスタイルについて 1 つも一次的な根拠を持たない。**

🔴 **意図的に空にしている。**
**キュヴェ名（`Adiona` / `Litera` ほか）と価格帯（OBP $880 / $1,020）から風味を推測して書くことは、本プロジェクトで最も避けるべき捏造の形。**
🔴 **`Antica Terra` は文学的なキュヴェ解説文で知られる生産者だが、その文章を本書は 1 行も読んでいない。**
**読んでいない文章の要約を書いてはならない。**（→ §Staff Notes must-not-say）

---

## Important Cuvées

### ✅ 現行キュヴェの全集合（sitemap 列挙・**検索ではなく全数**）

✅ `wp-sitemap-posts-wine-1.xml` は **15 件**を返した。これが現在の `/wines/` 配下の全部である。

| # | URL slug | キュヴェ名 | 品種（slug が明示） |
|---|---|---|---|
| 1 | `ceras-pinot-noir` | **Ceras** | Pinot Noir |
| 2 | `aurata-chardonnay` | **Aurata** | Chardonnay |
| 3 | `aequorin-chardonnay` | **Aequorin** | Chardonnay |
| 4 | `obelin-pinot-noir` | **Obelin** | Pinot Noir |
| 5 | `angelicall-rose` | **Angelicall** | Rosé |
| 6 | `botanica-pinot-noir` | **Botanica** | Pinot Noir |
| 7 | `antikythera-pinot-noir` | **Antikythera** | Pinot Noir |
| 8 | `parhelion` | **Parhelion** | ⚠️ slug に品種なし |
| 9 | `paraselene` | **Paraselene** | ⚠️ slug に品種なし |
| 10 | `luciferin` | **Luciferin** | ⚠️ slug に品種なし |
| 11 | `bion-rose` | **Bion** | Rosé |
| 12 | `abeona-chardonnay` | **Abeona** | Chardonnay |
| 13 | 🔴 `adiona-pinot-noir` | 🔴 **Adiona** | 🔴 **Pinot Noir** |
| 14 | `nuntius-chardonnay` | **Nuntius** | Chardonnay |
| 15 | 🔴 `litera-chardonnay` | 🔴 **Litera** | 🔴 **Chardonnay** |

🔴 **OBP の 2 行は、両方ともこの 15 件に含まれ、品種も一致する。**

### 🔴 `Adiona`（OBP 赤・2023・$1,020）

| | |
|---|---|
| ✅ **キュヴェの実在** | ✅ **確認済**（`/wines/adiona-pinot-noir/`） |
| ✅ **品種** | ✅ **Pinot Noir**（slug が明示・OBP 印字と一致） |
| ❓ **2023 ヴィンテージの存在** | ❓ **未確認**（sitemap は vintage を持たない） |
| 📄 **archive 上の関連 URL** | 📄 **`/2023-abeona-adiona-descriptions/`**（capture 2025-11-18・HTTP 200）／`/abeona-adiona-offering-letter/`／`/abeona-adiona-2024-offering-letter/`／`/3-abeona-adiona-2024-offering-letter/`／`/abeona-adiona-access/`／`/abeona-adiona-offering-access/` |
| 🔴 **URL 構造からの示唆** | 🔴 **`Abeona`（Chardonnay）と `Adiona`（Pinot Noir）は 1 組で offering される対**。**そして `2023-` を冠した description ページが存在する** |
| 🔴 | → **`Adiona` に 2023 年産が存在した蓋然性は高い。ただしこれは URL 文字列からの推論であり、本文による確認ではない。断定しない。** |
| ❓ **組成・畑・élevage** | ❓ **不明**（ToS により本文未取得） |
| 📄 **`/wines/adiona-pinot-noir/` の archive capture** | 📄 **0 件**。**このキュヴェページはアーカイブされていない** |

### 🔴 `Litera`（OBP 白・2022・$880）

| | |
|---|---|
| ✅ **キュヴェの実在** | ✅ **確認済**（`/wines/litera-chardonnay/`） |
| ✅ **品種** | ✅ **Chardonnay**（slug が明示・OBP 印字と一致） |
| ❓ **2022 ヴィンテージの存在** | ❓ **未確認** |
| 📄 **archive 上の関連 URL** | 📄 **`/litera-nuntius-descriptions/`**（2025-05-18）／`/litera-nuntius-offering/`／`/litera-nuntius-offering-letter/`／`/2025-litera-nuntius-offering-letter/` |
| 🔴 **URL 構造からの示唆** | 🔴 **`Litera` と `Nuntius`（ともに Chardonnay）が 1 組で offering される対**。**Abeona/Adiona と同じ「2 本 1 組」の構造** |
| ⚠️ **年の手がかり** | ⚠️ **archive にある Litera 関連の年号付き URL は `2025-` のみ。2022 を示す URL は CDX に無い** |
| ❓ **組成・畑・élevage** | ❓ **不明** |
| 📄 **`/wines/litera-chardonnay/` の archive capture** | 📄 **0 件** |

### 🔴 archive で本文が残っているキュヴェページと、残っていないキュヴェページ

📄 `/wines/*` の CDX を全数照会した結果、**capture のあるキュヴェページは 11 件**:
📄 `aequorin-chardonnay` / `angelicall-rose` / `antikythera-pinot-noir` / `aurata-chardonnay` / `botanica-pinot-noir` / `ceras-pinot-noir` / `obelin-pinot-noir` / `paraselene` / `parhelion`（＋`wines-menu`・`/wines` リダイレクト）

🔴 **capture が 0 件のキュヴェページは 4 件 —— `abeona-chardonnay` / `adiona-pinot-noir` / `nuntius-chardonnay` / `litera-chardonnay`。**
🔴🔴 **すなわち、OBP に載っている 2 本が、ちょうどアーカイブされていない 4 本に含まれている。**

→ 🔴 **これは §Open Questions 1（ToS vs Archive）に対する、極めて重要な実測**:
**仮に `📄` Internet Archive 層の使用が許可されたとしても、`/wines/adiona-pinot-noir/` と `/wines/litera-chardonnay/` の本文は archive に存在しない。**
**つまり本 2 行に関する限り、ToS 対 Archive の論争は結論を変えない。**
⚠️ **ただし `/2023-abeona-adiona-descriptions/` と `/litera-nuntius-descriptions/` は capture されているため、「Adiona / Litera について書かれた一次テキスト」自体は archive 上に存在する。**
**したがって論争は無意味ではなく、「取れる場所が違う」だけ。**

---

## Staff Notes

### 芯 3 点

1. 🔴🔴 **畑は有機とビオディナミの認証を受けている。ただし「今の畑が」であって、「このボトルが」ではない。**
   🏛 USDA Organic は **2025 年 5 月 8 日発効**。テーブルの 2 本は **2022 年と 2023 年**——**認証より前の収穫**。
   さらに認証はすべて**畑だけ**で、**蔵は未認証**。だから「オーガニックワイン」とはラベルにも書けない。
   → **聞かれたら「畑は今、有機とビオディナミの認証を取っています。ただしこの 2 本はそれ以前のヴィンテージです」。これが正確な言い方。**
   **（AVA の名前 `Eola-Amity Hills` のハイフンは、Eola Hills と Amity Hills という 2 つの地名を TTB が調停した跡でもある——余裕があれば。）**

2. 🔴 **この丘を隣の Dundee Hills から分けるのは「玄武岩」ではなく「土の浅さ」。**
   両者とも玄武岩土壌である。違うのは、Eola-Amity では Nekia / Gelderman という**浅く保水力の低い**土が卓越し、
   Dundee Hills ではより深い Jory が卓越すること（AVA 申請書の明言）。
   **「玄武岩だから力強い」ではなく、「水を持てない土だから樹が苦労する」。**

3. 🔴 **`Antica Terra` は看板の名で、登記の名は `MAKK WINE, LLC`。そして同じ免許で `Lillian` と `Coriolis` が出ている。**
   OLCC の primary 免許 `383064` は 3 商号を 1 枚に束ねている。
   **「同じ作り手の別の名前」がテーブルに 2 つ並ぶ可能性がある、という程度の含みで足りる。**

### ⚠️ 言ってはいけないこと（must-not-say）

1. 🔴🔴 **`Eola-Amita Hills` と書かない/言わない。** 法定表記は **`Eola-Amity Hills`**（27 CFR § 9.202）。
   **OBP メニューの白ワイン側は `Eola-Amita` と誤植している。読み上げる時も書き写す時も `Amity` に直すこと。**
   （由来は Amity 町名。Amity ＝「友好」。`Amita` という語は存在しない。）

2. 🔴🔴🔴 **「このワインはオーガニック／ビオディナミです」と言わない。——認証は本物だが、この 2 本には届いていない。**
   **確定していること**: 🏛 **USDA Organic 認証済（OTCO・NOP ID `8150026808`・**発効 `2025-05-08`**）**／🏢 **Demeter USA 認証済（`US-0000000126`）**／🏢 **LIVE 認証済**。
   🔴🔴 **だが USDA の発効日は 2025-05-08。OBP の `Litera 2022` と `Adiona 2023` は、それ以前に収穫されたブドウ。**
   🔴🔴 **さらに 3 機関すべてが「畑（Vineyard / CROPS）」のみの認証で、「蔵（Winery / HANDLING）」の認証は 1 つも無い。**
   → 🔴 **「オーガニックワイン」「ビオディナミワイン」は、どのヴィンテージについても名乗れない**（HANDLING 未認証のため）。
   → 🔴 **「有機栽培のブドウ」も、2022・2023 については言えない**（発効前）。
   ✅ **言ってよい最大限**: 「**畑は現在、有機とビオディナミの認証を受けている**」——**現在形で、畑に限定して、ヴィンテージに結びつけずに。**
   ⚠️ Demeter と LIVE は**開始日が非公開**のため、2022・2023 に及んでいたかは不明。**及んでいたとも、いなかったとも言わない。**

3. 🔴🔴 **「AVA だから収量制限がある / 農法規定がある / 品種が限定されている」と言わない。**
   **US の AVA は地理的境界の記述にすぎず、農法・収量・仕立て・醸造を一切規定しない。**
   TTB 自身が "neither an approval nor an endorsement" と明言している。
   **AOC / DOCG の感覚をそのまま持ち込むと、客に対して端的に虚偽になる。**

4. 🔴 **醸造家について、確定した日付や経歴を語らない。**
   **本書が持っているのは「Oregon SoS 上の registered agent が `MAGGIE HARRISON` である」という 1 点のみ。**
   **registered agent は法的な送達先であって、醸造責任者を意味しない。着任年も、前歴も、本書は持っていない。**
   → **「◯年から」「以前は◯◯にいた」は一切言わない。**

5. 🔴 **キュヴェの中身を語らない。**
   **`Adiona` が Pinot Noir、`Litera` が Chardonnay であること以外、組成・畑・樽・全房比率について本書は何も知らない。**
   **キュヴェ名がラテン語風であることから意味を敷衍するのも避ける**（`Adiona` / `Litera` / `Abeona` / `Nuntius` の命名意図を生産者に確認していない）。

6. ⚠️ **「畑は Eola-Amity Hills にある」と断定しない。**
   **premises 住所は AVA の法定境界（200 ft 等高線）の上に乗っており、住所からは内外を判定できない。**
   **ラベルが AVA を名乗っている以上 95% はその中の産だが、それは表示上の帰結であり、本書が地理的に確認した事実ではない。**
   → 安全な言い方は「**Eola-Amity Hills を名乗るワイン**」。

7. 🔴 **`Antica Terra` の綴りを `Antica Terre` / `Antiqua Terra` としない。** TTB・OLCC・SEC の全記録が `Antica Terra`。

---

## Akio's Insight

🖋 *（Akio 専用。他者は書かない・書き換えない）*

---

## Canonical Conflict

🔴 **本節は escalation のみ。canonical / mapping / shells / REGISTER.md のいずれも変更していない。**

### CC-1 🔴 canonical に生産者が存在しない（absent-everywhere）

🔍 **実測（`migration/out/export/db_wine_canonical.json`）**: **928 records / 383 distinct `producer` 値**。
🔍 **`producer` 値に `antica` / `terra` を含むものは 0 件。**
🔍 **canonical 全体を対象に `eola` を検索しても 0 件**（＝ Eola-Amity Hills AVA のワインが canonical に 1 本も無い）。
→ 🔴 **`Antica Terra` は別名・近似形を含めて canonical に絶対的に不在。名寄せの問題ではなく、新規登録の問題。**

⚠️ **`CDX-69` 再確認**: OBP intake の両行の `evidence` は
`"canonical 384 生産者に一致・別名・近似いずれも無し: 'Antica Terra'"`
と印字している。🔴 **実測は 383。この 2 行も誤った 384 を刻印している。**（既知の CDX-69 の実例として記録）

### CC-2 🔴🔴 `_parts.appellation` に誤植がそのまま正規化キーとして焼き込まれている

🔍 白行（`obp-beverage-2026-08:82526c5d6d`）の `_parts`:
```
"appellation":         "eola amita hills"
"appellation_display": "Eola-Amita Hills Chardonnay"
```
🔍 赤行（`obp-beverage-2026-08:7e2f24f71c`）の `_parts`:
```
"appellation":         "eola amity hills"
"appellation_display": "Eola-Amity Hills Pinot Noir"
```

🔴 **正規化キー `appellation` にまで誤植 `amita` が生き残っている。**
**`appellation_display`（表示用）に原文を保つのは正しい設計だが、`appellation`（照合用キー）は正規化の対象のはず。**
🔴 **結果として、同一生産者・同一 AVA の 2 行が、appellation キーで永久に結合しない。**
🔴🔴 **そして `_collision_risk` は両行とも `LOW` と評価されている。**
**`LOW` は「他生産者と衝突しない」ことしか見ておらず、「自分自身の 2 行が結合しない」ことを検出していない。**
→ **`_collision_risk` は結合失敗のリスクを測る指標としては機能していない。**（CODEX 候補）

### CC-3 🔴 `_parts.appellation_display` に品種名が連結されている

🔍 両行とも `appellation_display` が `"… Chardonnay"` / `"… Pinot Noir"` で終わる。
🔍 一方 `_parts.varietal` は `"chardonnay"` / `"pinot noir"` と**正しく別途抽出できている**。
🔴 **すなわち matcher は品種を認識した上で、appellation スロットからそれを除去していない。**
**`appellation`（キー）側では品種が除去されているのに、`appellation_display` 側では残っている——非対称。**
⚠️ **これが `CDX-89` と同一の欠陥か別個かは、`CDX-89` の原文記述を確認しないと断定できない。**
**本書の観測は「キー側は除去済・表示側は未除去という非対称が存在する」ことまで。**（CODEX 候補・要 triage）

### CC-4 🔴 producer 階層の shell が、wine スコープの誤植文字列を継承している

🔍 `research/store/t-01/shells.json` に `Antica` を含む shell は **5 件**:

| shell_id | level | 由来行 |
|---|---|---|
| `rs:pro:29a0c0fe5ebbca3e` | **producer** | Litera 行（line 1197） |
| `rs:pro:41c8345092d4cb43` | product | Litera 行 |
| `rs:pro:74bd902ac2e51505` | product | Adiona 行 |
| `rs:rel:2f37e29d1a127f94` | release | Litera 行 |
| `rs:rel:81cdebf8d1151a98` | release | Adiona 行 |

🔴 **producer 階層の shell（`rs:pro:29a0c0fe5ebbca3e`）の `source_transcription.classification_text` が `"Eola-Amita Hills Chardonnay"`。**
**生産者レベルのレコードが、たまたま先に現れた 1 本のワインの——しかも誤植入りの——分類文字列を保持している。**
→ **producer スコープと wine スコープの混同（`CDX-87` と同型の scope 汚染）。**

🔍 **付随観測**: `rs:pro:` という prefix が **`level: "producer"` と `level: "product"` の両方**に使われている。
🔴 **`pro` が producer と product のどちらを指すか、ID から判別できない。**（CODEX 候補）

### CC-5 ⚠️ 法人名と商号の分離が intake に存在しない

🔍 intake の `normalized_producer` は両行 `"antica terra"`。
🏛 **法人名は `MAKK WINE, LLC`、SEC 表記は `Antica Terra Winery`、OLCC は `ANTICA TERRA / LILLIAN / CORIOLIS`。**
🔴 **canonical スキーマに「法人名」「商号」「別名」を分けて持つ場を用意しないと、この 3 つは失われる。**
🔴 **とくに `Lillian` / `Coriolis` が同一免許下の別ラベルであるという事実は、将来これらが OBP に現れたときに必要になる。**
→ **escalation のみ。本書は解決しない。**

---

## Sources

### ✅ 生産者自身（一次）—— **機械可読エンドポイントのみ**

| URL | 取得 | 内容 |
|---|---|---|
| ✅ `https://anticaterra.com/robots.txt` | **HTTP 200** | `User-agent: *` / `Disallow: /wp-admin/` / `Allow: /wp-admin/admin-ajax.php` / `Crawl-delay: 10` / `Sitemap: https://anticaterra.com/wp-sitemap.xml` |
| ✅ `https://anticaterra.com/wp-sitemap.xml` | **HTTP 200** | 3 サブマップ（page / wine / story） |
| ✅ `https://anticaterra.com/wp-sitemap-posts-wine-1.xml` | **HTTP 200** | **15 URL**（現行キュヴェ全数） |
| ✅ `https://anticaterra.com/wp-sitemap-posts-page-1.xml` | **HTTP 200** | **238 URL** |

🔴 **`robots.txt` は `/wp-admin/` 以外を許可しており、`Crawl-delay: 10` を遵守した。**
🔴 **本文ページ（`/wines/*`・`/pages/*`）は 1 枚も取得していない。理由は下記 ToS。**
⚠️ `wp-sitemap-posts-story-1.xml` は未取得（story 投稿タイプ・§Open Questions 5）。

### 🔴 意図的に取得しなかった URL（`CDX-45` / `D-2026-08-06-12`）

| 対象 | 件数 | 理由 |
|---|---|---|
| 🔴 `https://anticaterra.com/wines/*`（本文） | **15** | **ToS が自動取得を明示禁止**（下記） |
| 🔴 `https://anticaterra.com/` 配下の page 本文 | **238** | 同上 |
| 🔴 `https://anticaterra.com/wp-sitemap-posts-story-1.xml` 配下 | **未計数** | 同上（サブマップ自体も未取得） |
| 🔴 **合計（判明分）** | 🔴 **253 URL** | |
| ⚠️ `https://anticaterra.com/wp-admin/` | — | **`robots.txt` `Disallow`（`D-2026-08-06-12`・binding）** |
| 🚫 Wikipedia | **0** | **全面禁止。本調査では検索結果にも投入しておらず、1 度も開いていない。** |

**ToS の該当文言**（`https://anticaterra.com/terms/`・**方針判断のためポリシー文書として 1 回のみ取得**）:
> 🔴 "**Systematically retrieve data or other content from the Site to create or compile, directly or indirectly, a collection, compilation, database, or directory without written permission from us.**"
> 🔴 "**Use, launch, develop, or distribute any automated system, including without limitation, any spider, robot, cheat utility, scraper, or offline reader that accesses the Site**, or using or launching any unauthorized script or other software."

🔴 **本件は `CDX-45` の典型形（robots.txt 許可 × ToS 禁止）。`CDX-45` は未裁定のため、本書は「取得しない」側を選び、コストを実測した。**
⚠️ **逆形（`robots.txt` が ToS より厳しい・`bpdr.com` 型）は本サイトには**存在しない。**`robots.txt` の方が緩い。**
⚠️ **年齢確認ゲートは存在するが、`robots.txt` / `sitemap` / `terms` の取得には介在しなかった。**

### 🔴 実測されたコスト（`CDX-45` の値付けのために）

**失った本文: 253 URL。**
**失った事実カテゴリ（本ドシエで実際に空欄になった箇所）:**

| セクション | 状態 | 失った具体的内容 |
|---|---|---|
| `## Farming` | ✅ **85% まで復元** | 🔴 **認証レジストリ 6 系統で埋め戻せた**（認証機関・NOP ID・発効日・スコープ・面積）。<br>**失ったのは自己申告部分のみ**——樹齢・仕立て・植栽密度・被覆作物・畑ごとの方針 |
| `## Winemaking` | 🔴 **完全に空** | 全房比率・酵母・樽・élevage 期間・清澄/濾過 |
| `## Style` | 🔴 **完全に空** | 生産者自身によるスタイル記述（この生産者の最も特徴的な資産） |
| `## Important Cuvées` の組成 | 🔴 **空** | `Adiona` 2023 / `Litera` 2022 の畑・組成・生産本数 |
| `## History` | 🔴 **ほぼ空** | 創業経緯・Maggie Harrison の着任時期・2000〜2005 の 5 年の空白 |

🔴 **Batch 22 は Opus One / Ulysse Collin で「全損」を 2 回計測した。本件は全損ではない。**
**登記・法令・地理の層（`Identity` / `Location` / `Canonical Conflict`）は満額取れており、`Farming` も認証層から 85% 復元できた。**
🔴🔴 **これは `CDX-45` の値付けにとって本 batch で最も重要な新データ点:**
**損失は producer 全体に均一には及ばず、`Winemaking` / `Style` / `History` に集中する。**
**すなわち ToS が奪うのは「生産者の主観」——醸造の意図、味の自己記述、沿革の語り——であって、「生産者の事実」ではない。**
**事実の多く（法人・免許・産地・農法・認証・面積）は、生産者以外の誰かが既に登記しており、そこから回収できる。**
🔴 **逆に言えば、ToS 制約下の US 生産者ドシエの上限は概ね 65〜70%。bar すれすれで、`Style` の 0% がそれを押し下げる。**

### 🔴 派生する未裁定問題 —— **ToS が複製を禁じるとき、`📄` Archive 層を使ってよいか**

🔴 **本書はこれを裁定しない（Akio の判断事項）。以下は立場と実測のみ。**

**本書がとった立場**: **CDX インデックス（URL 一覧・timestamp・statuscode）は使用し、アーカイブ本文は使用しなかった。**
**理由**: **インデックスは「どの URL が存在したか」というメタデータであり、生産者が著した本文の複製ではない。**
**一方アーカイブ本文は、ToS が体系的収集を禁じている当のテキストのバイト複製である。**
**Archive 経由で取れば ToS を回避できる、という構成をとりたくなかった。**

**この立場が可能にしたこと**:
- 📄 archive 上のキュヴェ URL の存在から、`Abeona`/`Adiona`・`Litera`/`Nuntius` が **2 本 1 組で offering される**構造を検出
- 📄 `2023-` を冠した `abeona-adiona` description ページの存在を検出（Adiona 2023 の存在を示唆）
- 📄 `lillian-*` 系の会員導線が多数存在したことを検出

**この立場が失ったもの（実測）**:
- 📄 **`/wines/adiona-pinot-noir/`・`/wines/litera-chardonnay/` は archive capture が 0 件。** → 🔴 **この 2 本については、立場を変えても何も得られない。論争は本 2 行に関して moot。**
- 📄 **`/2023-abeona-adiona-descriptions/`（2025-11-18・200）と `/litera-nuntius-descriptions/`（2025-05-18・200）は capture が存在する。** → 🔴 **ここは実損。両キュヴェについて書かれた一次テキストを取り逃している。**

**アーカイブされた capture 自体が ToS を帯びていたか（重要）**:
- 📄 **`/terms/` の CDX capture は 3 件のみ: `2025-05-18` / `2025-10-16` / `2026-02-17`。初出は 2025-05-18。**
- 📄 **`/privacy/` の初出も `2025-05-18`。**
- 🔴 **すなわち 2025-05-18 より前の capture 群（1,364 件の大半・2001〜2024）には、ToS ページの capture が併存しない。**
- ⚠️ **ただしこれは「当時 ToS が存在しなかった」ことの証明では**ない。**「Wayback が ToS ページを巡回していなかった」だけかもしれない。**
- 🔴 **capture の不在から ToS の不在を推論してはならない**（`CDX-78`/`CDX-86` と同じ「不在の捏造」構造）。

### 🏛 公的登記・法令

| 出典 | 取得物 |
|---|---|
| 🏛 **TTB FOIA List of Permittees** `https://www.ttb.gov/system/files/2025-04/FRL_Wine_Producer_and_Blender_Permit_List.csv` | **`OR-W-15054`** `MAKK WINE, LLC` / `ANTICA TERRA` / 979 SW ALDER ST, DUNDEE, 97115, YAMHILL<br>**`OR-W-21658`** `MAKK WINE, LLC` / `Antica Terra` / 5100 SE RICE LN, AMITY, 97101 |
| 🏛 **eCFR 27 CFR § 9.202** | Eola-Amity Hills AVA 全文（名称／承認地図 6 葉／境界 16 節） |
| 🏛 **eCFR 27 CFR § 4.23(b)** | **連邦: 単一品種表示は 75%**（かつ当該 75% 全量が表示産地内産） |
| 🏛 **eCFR 27 CFR § 4.25(e)(3)(ii)** | **連邦: AVA 表示は 85%** |
| 🏛 **eCFR 27 CFR § 4.25(b)(1)(iii)** | **産地の法令に適合すること**（＝州規則を連邦が取り込む条項） |
| 🏛 **govinfo FR-2006-07-17 / E6-11077** | **T.D. TTB-51**・71 FR 40400・AVA 設定・地質/気候/地形の申請根拠 |
| 🏛 **govinfo FR-2018-12-14 / 2018-27017** | **T.D. TTB-155**・83 FR 64276・境界記述の訂正 |
| 🏛 **Oregon SoS（data.oregon.gov `tckn-sxa6`）** | `MAKK WINE, LLC` / 登記番号 **`29026390`** / DOMESTIC LLC / **2005-05-24** / agent **`MAGGIE HARRISON`** |
| 🏛 **OLCC（data.oregon.gov `srxe-qkm2`）** | 免許 **`383064`**（`ANTICA TERRA / LILLIAN / CORIOLIS`・Dundee）／**`385687`**（Amity・`secondary_to_primary_license: 383064`） |
| 🏛 **OAR 845-010-0915** | **Oregon: 単一品種表示は 90%**（18 品種のみ 75% に緩和。**Pinot Noir も Chardonnay も緩和リストに無い**） |
| 🏛 **OAR 845-010-0920(2)** | **Oregon: 州内 AVA を名乗る場合、全量オレゴン産かつ当該 AVA 内 95%** |
| 🏛 **SEC EDGAR** Houlihan Lokey DEF 14A（`0001302215-24-000079` / `hli-20240726.htm`） | **`Antica Terra Winery` は `Scott J. Adelson` が約 14% を間接保有**・支払 \$251,267・間接持分 約 \$35,000 |
| 🏛 **US Census Geocoder** | `5100 SE RICE LN, AMITY, OR 97101` → `45.121768, -123.190186` |
| 🏛 **USGS EPQS** | 同点標高 **60.959919 m ＝ 199.99974 ft** |
| 🏛 **RDAP（Verisign）** | `anticaterra.com` 登録 **2000-01-17** |

### 🔴 到達できなかった公的系統（**not retrieved ≠ not registered**）

| 系統 | 結果 |
|---|---|
| 🔴 **TTB COLA 公開レジストリ** | 🔴 **2 アクションとも F5 Shape/TSPD の JS チャレンジ**（`window["bobcmn"]`・**HTTP 200 を返すが中身はチャレンジ**）<br>`publicSearchColasBasic.do` → challenge<br>`publicFormDisplay.do?action=publicFormDisplay` → challenge<br>🔴 **`D-2026-08-08-02` に従い、2 アクション目で停止。`CDX-46` は action-scoped なので両方試したが、両方とも塞がっていた。** |
| 🔴 **COLA の帰結** | 🔴 **`Adiona` / `Litera` のラベル印字原文・vintage 別の COLA・class/type は取得できていない。**<br>🔴 **`CDX-86` は発火していない（ラベル画像を 1 枚も取得していないため、報告すべき md5 は無い）。**<br>🔴 **`CDX-87` 型のブランド文字列トラップ（`ANTICA TERRA` vs `ANTICA` の disjoint set 問題）も、到達できなかったため未検証。** |
| 🔴 **Oregon SoS 対話検索** | 🔴 **同じく F5 Shape/TSPD チャレンジ。HTTP 200 + support ID 付き interstitial。**<br>→ **state open-data の bulk dataset で迂回して取得成功。**<br>🔴 **ただし bulk は active 登記のみ・associated name 3 行のみのため、役員/構成員リストは取得できていない。** |

🔴🔴 **本セッションの重要な計測: `ttbonline.gov` と `egov.sos.state.or.us` は、いずれも HTTP 200 を返しながら中身がチャレンジページだった。**
**ステータスコードだけを見る健全性チェックは、この 2 系統について「成功」と誤判定する。**（CODEX 候補）

### 🔴 レジストリファイルの読み取り（`CDX-78` as corrected by `D-2026-08-08-10`）

**`FRL_Wine_Producer_and_Blender_Permit_List.csv`**（1,709,096 bytes）:
- **NUL バイト 0 個。**
- 🔴 **`utf-8-sig` でのデコードは失敗**（`0xf1` at position 74521）→ **`latin-1` で明示デコード。**
- **`csv.reader` で 18,055 行。`grep` は一切使用していない。**
- 🔴 **Batch 23 の別件所見（`splitlines()` と `csv.reader` が 116 行食い違う）について、本ファイルでは陰性対照となった: 両者とも 18,055 で差 0。**
  → **当該不一致は「引用フィールド内に裸の LF がある CSV」に固有であり、TTB のこのファイルはその条件を満たさない。**
- **Oregon の permit は 995 件**（全 18,054 件中）。prefix 分布: CA 6,394 / WA 1,426 / TX 1,011 / **OR 995** / NY 849 …

**陽性対照（同ファイルが Oregon のワイナリーを実際に返すことの証明）**:

| 照会 | 返り値 |
|---|---|
| `BERGSTROM` | 🏛 `OR-W-544` `BERGSTROM WINES, LLC` / NEWBERG / YAMHILL |
| `EYRIE` | 🏛 `OR-W-282` `D & D VINEYARDS, INC.` / `THE EYRIE VINEYARDS` / MCMINNVILLE |
| `CRISTOM` | 🏛 `OR-W-427` `CRISTOM VINEYARDS, INC.` / SALEM / POLK |
| `BETHEL HEIGHTS` | 🏛 `OR-W-334` `BETHEL HEIGHTS VINEYARD, INC.` / SALEM / POLK |
| `EVESHAM` | 🏛 `OR-W-15283` `EVESHAM WOOD VINEYARD & WINERY LLC` / SALEM / POLK |
| **`MAKK`** | 🏛 **`OR-W-15054` + `OR-W-21658`** |

🔴 **`BETHEL HEIGHTS` と `EVESHAM` は、Eola-Amity Hills AVA の申請者 2 名（Ted Casteel / Russell Raney）の畑そのもの。**
**20 年後の permit 台帳に両者が現存していることが確認できた。**

🔴 **Amity 町を premises とする permit は 22 件**。**うち `9500 SE EOLA HILLS RD` / `9360 SE EOLA HILLS RD` に複数事業体が同居**（共同醸造施設と推測されるが未確認）。

### 🔴 認証レジストリ照会 —— **全件、陽性対照つき**

| 機関 | 照会経路 | Antica Terra | 🔴 **陽性対照（＝経路が生きていた証明）** |
|---|---|---|---|
| 🏛 **USDA Organic INTEGRITY** | 🔴 **Blazor Server の SPA。`/integrity/api/*` は存在しないパスでも HTTP 200 でシェルを返す**（`api/thisdoesnotexist12345` で確認）。**HTTP 200 による探索は無意味。**<br>→ **公式月次 bulk `INTEGRITY_Export_20260801.xlsx`（38,576,651 bytes・sha256 `5e71f929…b8241`）を openpyxl で解析。78,477 事業者。** | 🔴 **`Makk Wine, LLC DBA Antica Terra`・NOP `8150026808`・OTCO・Certified `2025-05-08`・CROPS のみ・40.00 acres** | **Oregon 事業者 1,196 件**（Certified 831 / Surrendered 197 / Suspended 168）。<br>**Montinore Estate `5561005536`・Cooper Mountain `5561005460`・King Estate `8150000262`・Soter `5561005593`・Troon `5561005893` を同一 parse で検出。**<br>🔴 **状態欄が識別できることの証明: Keeler Estate ＝ `Surrendered` 2024-08-22／Brooks ＝ `Suspended` 2019-04-09。**<br>全体分布 Certified 50,423 / Surrendered 19,044 / Suspended 8,923 / Revoked 87 |
| 🏢 **Demeter USA** | `Biodynamic-Vineyard-and-Winery-List-Nov-2025.pdf`（4 頁・116 件・pypdf）<br>＋ `biodynamicfood.org` 個別頁 ＋ `bfdi.demeter.net` | 🔴 **`Makk Wine, LLC dba Antica Terra/Coriolis`・5100 SE Rice Lane・Amity**<br>🔴 **Vineyard 行のみ（Winery 行なし）**・**Operator `US-0000000126`**・status `Demeter`・validity 2026-06-30・147.0 acres | **同 PDF に Oregon 33 行**（Brick House V+W / Cooper Mountain V+W / Brooks V+W / Cowhorn V+W / Maysara V+W / Montinore V+W / King Estate V+W / Johan / Winderlea / Troon / Soter / Keeler Estate ほか）。<br>**BFDI: `us-0000000047` ＝ Brick House（生存）／`us-0000000001`・`us-9999999999` は 404（経路が識別する証明）** |
| 🏢 **LIVE Certified** | `livecertified.org/certified-members?name=…`<br>＋ 埋め込み Leaflet データ（288 feature・vineyard 261 / winery 27・Oregon 273） | 🔴 **`Antica Terra 3`・entity_id 166・6457 SE Amity Road, Amity 97101・45.120567 / −123.168853・`map_vineyard.svg`（＝ vineyard 分類）**<br>⚠️ **winery エントリ無し・日付/証書番号は非公開** | **`?name=Adelsheim` → 4 行**（Adelsheim Winery ＋ 畑 3 区画）<br>**陰性対照 `?name=zzzznonexistentqq` → 0 行**<br>`?name=Terra` → 2 行（Antica Terra 3 / TerraFe Estate Vineyard） |
| 🏢 **Salmon-Safe** | `salmonsafe.org/salmon-safe-wine/`（"Wine List by Vineyard"・155 名抽出） | ⚠️ **掲載なし。**アルファベット順で `Annie Amie Vineyards` → **[空隙]** → `Apolloni Vineyards` | **A To Z / Adelsheim / Bethel Heights / Brick House / Cooper Mountain / Cristom / Domaine Drouhin / King Estate / Sokol Blosser / Soter / Stoller / Troon / WVV / Ponzi / Rex Hill を同リストで確認**<br>🔴 **ただし Salmon-Safe は 350+ 認証を主張して ~155 名しか公開しない＝部分レジストリ。不在は証明にならない。**<br>⚠️ **かつ Salmon-Safe の OR/WA ブドウ畑プログラムは LIVE 経由で運用されるため、LIVE 認証者が非掲載のまま保有する可能性がある** |
| 🏢 **Regenerative Organic Certified** | `regenorganic.org/roc-directory/` | ❓ **判定不能** | 🔴🔴 **陽性対照が失敗した。**ディレクトリのデータ源 `/wp-content/directory-listings/Export_2_22_24.csv` が **HTTP 404**（`Export_2_22_25/…_1_1_25/…Export/…_2_22_26` も 404）。`listings` の子要素 0。**既知の ROC 保有者（Troon・Ambar Estate）も表示されない。**<br>🔴 **レジストリが壊れているのであって空なのではない。null を主張してはならない。** |
| 🏛 **Oregon Tilth (OTCO)** | `tilth.org/otco-producer-search/` の client autocomplete（4,727 名） | 🔴 **`Makk Wine, LLC - DBA Antica Terra`** | **同配列に vineyard/winery 系 40 件**（Cowhorn / AD Beckham / Croft / Cornucopia / Evesham Wood / Coeur de Terre ほか）<br>**陰性対照 `zzzqqnope` は不在** |

### 🏢 機関出版（産地統計・会員名簿）

| 出典 | 取得物 |
|---|---|
| 🏢 **Oregon Wine Board「2025 Oregon Vineyard and Winery Report」**（2026-07-02 公表・University of Oregon IPRE 作成）<br>PDF `2025-Oregon-Vineyard-Winery-Census-Final-rev.pdf`／表 `FINAL_2025-Vineyard_Winery_Tables-7_9_26.xlsx` | 🔴 **Eola-Amity Hills は独立集計されていない。**<br>PDF・xlsx を通じて `Eola` の出現は **Table 1 脚注 3 のみ**——「North Willamette Valley」に統合される 10 AVA の 1 つとして名前が挙がるだけ。<br>**取得できる最小地理単位＝North Willamette Valley 2025: 879 vineyards（前年 935）・植栽 25,878 acres（前年 27,990）・収穫 22,692 acres・2.72 t/acre・61,618 tons（前年 82,578）**<br>**州全体 2025: 1,460 vineyards・44,724 acres（−5.5%）・96,898 tons（−25%）・1,043 wineries（−33）・crush 73,771 tons・作物価値 約 \$236.5M・平均 \$2,479/ton。Willamette Valley が州 crush の 80%** |
| 🏢 **Willamette Valley Wineries Association** `willamettewines.com`（REST backend `/includes/rest_v2/plugins_listings_listings/find/`・**列挙**） | 🔴 **`Antica Terra`（Amity）は会員。** 会員総数 **214**。`antica|makk|coriolis` の一致はちょうど 1 件。<br>**陽性対照: 同一クエリが 214 名の全名簿を返す**（Adelsheim / Alloro / Ambar Estate …）。Amity 所在会員は Antica Terra・Arabilis・Brooks・Corollary・David Paige・Dukes Family・iOTA・Violin |

🔴 **`CDX-69` 型の教訓（統計の粒度）**: **AVA 単位の作付・収量統計は、オレゴンでは公表されていない。**
**フランスの interprofession が AOC 単位で出す数字に相当するものが無く、10 AVA が 1 つに束ねられる。**

### 🔴 SEC —— 陽性対照つき

| 照会 | 結果 |
|---|---|
| 🏛 EDGAR full-text `"Antica Terra"` | **hits.total = 1**（Houlihan Lokey DEF 14A のみ） |
| 🏛 **陽性対照** full-text `"Duckhorn"` | **hits.total ≥ 10,000** → **全文検索は生きている** |
| 🏛 **陽性対照** company search `duckhorn` | Atom フィードに複数 filing → **企業名検索も生きている** |
| 🏛 company search `antica` | **空フィード（0 件）** → **`Antica Terra` 名義の SEC 登録者は存在しない** |
| 🏛 HLI DEF 14A 2023 / 2025 / 2026 | **3 通とも `Antica` の出現 0**（本文長 163,534 / 157,565 / 251,947 字） |

---

### 🔴 US registry stack vs the French stack —— 本ドシエの主目的

**フランス系ドシエが依拠する 5 層それぞれについて、US の代替を実測した。**
**（本節は `## Sources` の一部。テンプレートの節構成は変更していない。）**

| # | 🇫🇷 フランスの層 | 🇺🇸 **本調査で見つかった US 代替** | 返ってきたもの | 🔴 **及ばない点** |
|---|---|---|---|---|
| 1 | **INSEE-RNE**（`recherche-entreprises.api.gouv.fr`）<br>SIREN/SIRET・法人名・NAF・設立日・`effectif` | 🏛 **州事業登記**（Oregon SoS・`data.oregon.gov/resource/tckn-sxa6`）<br>＋ 🏛 **TTB FOIA List of Permittees** | **登記番号 `29026390`・`MAKK WINE, LLC`・DOMESTIC LLC・登記日 2005-05-24・registered agent `MAGGIE HARRISON`・住所**<br>**TTB permit `OR-W-15054` / `OR-W-21658`・owner 名・operating 名・premises** | 🔴 **連邦統一の事業者番号が無い。50 州それぞれ別 API・別スキーマ。**<br>🔴 **`effectif`（規模）に相当する欄が存在しない。**<br>🔴 **bulk は active のみ。廃止法人は不可視。**<br>🔴 **役員・構成員リストが bulk に無い**（対話画面は CAPTCHA）。<br>🔴 **NAF に相当する業種コードが無い**（TTB の industry type は 4 分類のみ）→ 皮肉にも `CDX-95`（NAF 誤選別）は US では起こり得ない。 |
| 2 | **Agence Bio opendata**<br>SIRET 照会で認証有無・開始日・`ARRETEE` 日 | 🏛 **USDA Organic INTEGRITY Database**（月次 bulk xlsx・78,477 事業者）<br>＋ 🏢 **Demeter USA / LIVE / Salmon-Safe / ROC / Oregon Tilth** | 🔴 **USDA: NOP `8150026808`・OTCO・`Certified`・発効 `2025-05-08`・CROPS のみ・40.00 acres**<br>🔴 **Demeter: `US-0000000126`・Vineyard・147.0 acres**<br>🔴 **LIVE: `Antica Terra 3`・vineyard** | ✅ **当初想定より US 側は強かった。** INTEGRITY は bulk が機械可読で、**`Certified`/`Surrendered`/`Suspended`/`Revoked` の 4 状態を区別する＝ Agence Bio の `ARRETEE` に相当する情報がある。**<br>🔴 **決定的な欠落は「安定キー」。** SIRET 相当が無く事業者名の文字列照合のみ → **`CDX-85` が US では回避不能**（実際 `Makk Wine, LLC DBA Antica Terra` はブランド名だけでは引けない）。<br>🔴 **有機以外は全部民間任せ**で、公開粒度がばらばら（**Demeter は開始日なし・LIVE は日付ゼロ・Salmon-Safe は部分公開・ROC は CSV が 404 で破損**）。<br>🔴 **無認証の農法は完全に不可視**（Bergström 型の「非認証ビオディナミ」は登記側から検出不能）。 |
| 3 | **HVE 認証annuaire**（環境価値高水準・3 段階） | 🔴 **存在しない。** 最も近いのは 🏢 **LIVE**（オレゴン限定・民間・任意） | — | 🔴 **連邦にも州にも、段階評価型の環境認証の公的登記が無い。**<br>🔴 **LIVE は公的機関ではなく非営利団体。法的効果ゼロ。** |
| 4 | **INAO cahier des charges**（BO-AGRI）<br>収量上限・仕立て・品種・植栽密度・醸造規定・déclassement | 🏛 **27 CFR § 9.202（AVA 設定規則）**<br>＋ 🏛 **27 CFR § 4.23 / § 4.25**<br>＋ 🏛 **OAR 845-010-0915 / -0920** | **AVA: 名称・承認地図 6 葉・境界 16 節・37,900 acres・申請時 1,244 acres 植栽・12 ワイナリー・地質/土壌シリーズ/標高帯**<br>**ラベル: 品種 90%・産地 95%（オレゴン実効値）** | 🔴🔴 **性質が根本的に違う。CDC は規範、AVA は記述。**<br>🔴 **AVA は農法・収量・仕立て・灌漑・品種を一切規定しない。** TTB 自身が "neither an approval nor an endorsement" と明言。<br>🔴 **US 側が縛るのは「申告の真正性」（品種% と産地%）だけ。**<br>✅ **ただし地質・気候・地形の記述の質は CDC より高いことがある**——AVA 申請書は土壌シリーズ名・地質年代・標高帯を具体的に列挙する。<br>🔴 **`D-2026-08-08-03`（PDF が別 AOC のことがある）に相当する事故は eCFR では起きにくい**（§ 番号で直接引ける・XML API がある）。ただし本件では **§ 9.150 を推測で叩いて 404**、検索 API で **§ 9.202** に到達した——**節番号を推測しないこと。** |
| 5 | **Comité interprofessionnel**（BIVB / Inter Rhône / Comité Champagne）<br>産地統計・作付・収量・出荷 | 🏢 **Oregon Wine Board**（`oregonwine.org`・年次 Vineyard and Winery Report）<br>🏢 **Willamette Valley Wineries Association** | §Farming / §Sources の照会結果を参照 | 🔴 **法定賦課金に裏づけられた強制申告制度が無い**（CVO のような仕組みが無い）。<br>🔴 **統計は AVA 単位で公表されないことがあり、生産者単位はまず出ない。**<br>🔴 **団体は任意加入。名簿の非掲載は不在を意味しない。** |

### 🔴 フランスに無く、US にしかない層（本調査の副産物）

| 層 | 返ってきたもの | 価値 |
|---|---|---|
| 🏛 **SEC EDGAR full-text search** | **`Antica Terra Winery` は `Scott J. Adelson` が約 14% を間接保有**（HLI DEF 14A 2024-07-26） | 🔴🔴 **フランス系ドシエには対応物が無い。**<br>**上場企業の役員が非公開ワイナリーの持分を持つ場合、「投資家保護」の開示義務が生産者側の沈黙を貫通する。**<br>**Batch 22 の Opus One（10-K からパートナーシップ持分）に続く 2 例目。US 生産者では必ず叩くべき routes。** |
| 🏛 **州酒類委員会の免許 open data**（OLCC） | **1 免許に束ねられた 3 商号（`ANTICA TERRA / LILLIAN / CORIOLIS`）・primary/secondary の親子関係・premises 別免許** | 🔴 **「同一法人の別ラベル」を機械可読で検出できる。**<br>**フランスの登記層にはこの粒度が無い。** |
| 🏛 **USGS EPQS + US Census Geocoder** | **住所点の標高を ft 単位で返す** | 🔴 **AVA 境界が等高線で定義されるため、標高 API が事実上の「境界照合装置」になる。**<br>**AOC の区画リスト方式では成立しない、US 固有の検証手段。** |

### 🔴 総括 —— **US スタックの形**

🔴 **US の登記層は、フランスより「浅く広い」。**
**法人・免許・permit・ラベル規則・産地境界は、フランスと同等かそれ以上に機械可読で取れる。**
🔴 **だが「農」の層が丸ごと欠けている。**
**Agence Bio と HVE と CDC の 3 つが担っていた「この生産者が畑で何をしているか」を、US の公的層は一切返さない。**

🔴🔴 **したがって US 生産者ドシエでは、`Farming` セクションの充足は構造的に生産者自身の発信に依存する。**
**そしてその発信が ToS で閉じられている場合（本件）、`Farming` は原理的に埋まらない。**
🔴 **これは Antica Terra 個別の問題ではなく、US 生産者に対する THÉSEUS の方法論の限界点である。**
**Bergström が `Farming` を埋められたのは、同社が自ら畑ページに `0% conventional, non-certified BD/regenerative-ecological` と書き、かつ ToS がそれを禁じていなかったから。**
🔴 **US 生産者の選定基準に「ToS が自動取得を禁じていないこと」を加えるべき**（→ CODEX 候補）。

---

## Confidence

```
reached_70: NO
estimated_completeness: 66%
confidence: Medium
```

| セクション | 完成度 | 信頼度 | 根拠と限界 |
|---|---|---|---|
| `Identity` | **95%** | **High** | 🏛 5 系統（Oregon SoS / TTB×2 / OLCC×2 / SEC / RDAP）が住所と法人名で収束。US 版の真正性ゲートを実際に通した |
| `Overview` | **45%** | Medium | 法人構造と 3 商号の束は取れたが、規模（面積・生産量）が US の公的層に存在しない |
| `History` | **15%** | **Low** | ⚠️ 3 つの日付（ドメイン 2000 / archive 初出 2001 / LLC 登記 2005）のみ。創業経緯・醸造家着任は不明 |
| `Location` | **90%** | **High** | 🏛 AVA 全条文・設定 TD・地質/土壌シリーズ/標高帯を一次法令と官報から。premises の AVA 内外のみ未確定（境界線上） |
| `Farming` | **85%** | **High** | 🔴 **ToS により自己申告ゼロだが、認証レジストリ 6 系統（うち 3 系統が認証を返した）で復元。発効日・スコープ・認証機関 ID まで取得。**⚠️ Demeter/LIVE の開始日と面積の食い違いのみ未決 |
| `Winemaking` | **5%** | **Low** | 🔴 ほぼ完全に空。法が何も要求しないこと＋**蔵が HANDLING 未認証**であることのみ確定 |
| `Style` | **0%** | — | 🔴 意図的に空。推測で埋めない |
| `Important Cuvées` | **50%** | Medium | ✅ 現行 15 キュヴェ全数と OBP 2 本の品種一致は確定。組成・ヴィンテージ実在は未確定 |
| `Canonical Conflict` | **95%** | **High** | 🔍 canonical/mapping/shells を実測。5 件を escalation |
| `Sources` | **92%** | **High** | 到達・不到達・陽性対照・declined URL をすべて計上 |
| **総合** | **66%** | **Medium** | 🔴 **bar 未達（70% 未満）。** |

### 🔴 bar 未達の理由と、それが「正しい結果」である理由

🔴 **未達の単一の原因は `CDX-45` である。**
🔴 **ただし当初の見立ては外れた。** 起草時点では `Farming` も ToS 全損と判断していたが、
**認証レジストリ 6 系統の照会により `Farming` は 85% まで復元できた。**
**ToS 全損として残ったのは `Winemaking`（5%）と `Style`（0%）の 2 セクションと、`History`（15%）。**

🔴 **すなわち `CDX-45` の損害は、当初推定より狭い。**
**「生産者が自分について語ること」のうち、**
- **第三者機関が検証して登録簿に載せた部分（農法・認証・面積・所在）は、公的層から回収できる**
- **登録簿に載らない部分（醸造・スタイル・沿革・意図）は、回収経路が存在しない**

🔴🔴 **これは `CDX-45` の値付けにとって本 batch で最も重要な発見**:
**ToS 制約下で失われるのは「生産者の主観」であって「生産者の事実」ではない。**
**事実の多くは、生産者以外の誰かが既に登記している。**

🔴 **`D-2026-08-08-09` の予測子は、本件で正しく作動しなかった。**
**予測子は「一次発信がかつて存在し回収可能か」を問う。答えは明確に YES（1,116 本の生存 capture）。**
**にもかかわらず結果は 56%。**
🔴 **したがって予測子には第 3 の変数が要る: 「回収してよいか」。**
**「声が存在するか」「回収可能か」に加えて、「回収が許諾されているか」。**（→ Batch 23 の CODEX 候補）

🔴 **一方で、本ドシエは「absence を陽性対照で証明する」という点では満額に近い。**
- COLA 不到達を「2 アクションとも challenge」として記録し、**not retrieved ≠ not registered** を明示した
- SEC の 1 hit を Duckhorn 10,000+ hits の陽性対照で裏づけた
- TTB CSV の Oregon 収録を、AVA 申請者本人 2 名（Bethel Heights / Evesham Wood）の permit で裏づけた
- USGS EPQS の値を 4 点の対照で裏づけ、機器固着でないことを示した
- Oregon SoS の ABN 不在を、同 dataset が ABN を 233,390 行持つことで裏づけた

---

## Open Questions

### 1. 🔴🔴 **`CDX-45`: ToS が禁じ robots.txt が許すとき、どうするか。そして `📄` Archive 層は使ってよいか。**
**（Akio 判断事項。本書は裁定しない。）**
- **本書の選択**: 本文を取得せず、CDX インデックス（メタデータ）のみ使用。
- **実測コスト**: **253 URL の本文。`Winemaking`（5%）/ `Style`（0%）/ `History`（15%）の実質全損。`estimated_completeness` への影響は概算 −15〜20pt。**
  ✅ **`Farming` は当初全損と見積もったが、認証レジストリ 6 系統で 85% まで復元できた。ToS の損害範囲は事前推定より狭い。**
- **Archive 層について実測されたこと**: 🔴 **OBP の 2 キュヴェページは archive capture が 0 件。この 2 行に限れば、Archive を許可しても得られるものは無い。**
  ⚠️ **ただし `2023-abeona-adiona-descriptions` と `litera-nuntius-descriptions` は capture 済で、これは実損。**
- **アーカイブ側の ToS**: 📄 **`/terms/` の capture は 2025-05-18 が初出。それ以前の capture 群には ToS ページが併存しない。**
  🔴 **ただし「capture が無い」から「ToS が無かった」を導いてはならない。**

### 2. ❓ **`Litera` 2022 と `Adiona` 2023 は実在するか。**
✅ キュヴェと品種は確定。**ヴィンテージは未確定。**
🔴 **決着させる最短ルートは TTB COLA（vintage 別のラベル登録）。本セッションでは 2 アクションとも challenge で到達できず。**
→ **別セッションで再試行する価値が高い（`CDX-46` は action-scoped であり、時間帯を変えれば通る可能性がある）。**
📄 補助証拠: `/2023-abeona-adiona-descriptions/` の存在は Adiona 2023 を示唆するが、URL 文字列からの推論にとどまる。

### 3. ❓ **Antica Terra の畑は Eola-Amity Hills AVA の内側か。**
🔴 **premises 住所点の標高が 199.99974 ft ＝ 法定境界（200 ft）そのもの。住所からは判定不能。**
⚠️ **Census Geocoder の返す点は街路補間であり、畑の位置ではない。**
→ **決着には TTB の AVA 境界 GIS（AVA Explorer / `ttb.gov` の shapefile）と、畑の実座標が要る。本セッションでは未実施。**
🔴 **なお OAR 845-010-0920(2) により、`Eola-Amity Hills` を名乗る以上 95% は境界内産のはず。これはラベルからの逆算であって地理的確認ではない。**

### 4. ❓ **`Scott J. Adelson` の約 14% 間接保有は現在も継続しているか。**
🏛 2024 年の DEF 14A のみに記載。2023 / 2025 / 2026 には無し。
⚠️ **関連当事者取引の開示閾値（\$120,000）を下回った年は記載されないため、不記載は持分消滅を意味しない。**
🔴 **「14%」は 2024 年 7 月時点の値として引用すること。現在値として引用しない。**
→ **残り 86% の保有者は不明。Oregon SoS の bulk dataset は構成員を返さない（対話検索は CAPTCHA で不到達）。**

### 5. ❓ **`wp-sitemap-posts-story-1.xml`（story 投稿タイプ）に何があるか。**
**未取得**（ToS 判断の対象に含めた）。**この生産者の「文学的な文章」の本体はここにある可能性が高い。**

### 6. ❓ **旧ドメイン `antica-terra.com`（18 URL・2005-05-02 初出）は同一事業体か。**
📄 **CDX に `images/deutch.gif` が含まれることから、ドイツ語圏の別事業体である可能性が高い。**
🔴 **本書は典拠として一切使っていない。同名異体の可能性を明示して残す。**

### 7. ❓ **`Lillian` と `Coriolis` は何か。**
🏛 OLCC 免許 `383064` が `ANTICA TERRA / LILLIAN / CORIOLIS` の 3 商号を束ねている＝**同一法人・同一 premises の別ラベル**。
✅ **`Coriolis` は現行 `/wines/` sitemap の 15 件に含まれない。**
📄 archive には `lillian-*` の会員導線が多数。
⚠️ **中身（品種・産地・位置づけ）は一切不明。将来 OBP に現れた場合に備えて記録のみ。**

### 8. ❓ **2000 年のドメイン登録と 2005 年の LLC 登記の 5 年の空白。**
📄 **2001 / 2004 / 2005 の capture は存在する（計 31 件）。本文を読めば決着する可能性が高い。**
🔴 **§Open Questions 1 の裁定待ち。**

### 9. 🔴🔴 **Demeter と LIVE の認証 *開始* 日は何年か。——`Litera 2022` / `Adiona 2023` の可否を直接左右する。**
🏛 **USDA は発効日を持つ（`2025-05-08`）ため、2022・2023 に届かないことが確定している。**
⚠️ **Demeter は validity date（`2026-06-30`）しか公開しておらず、しかもこれは Demeter USA 全体の共通満了日**
（Eisele Vineyard・Brick House・Frey 等が同一日付。**Antica Terra 固有のシグナルではない**）。
⚠️ **LIVE は日付を一切公開していない。**
🔴 **したがって「畑は 2022 年時点でビオディナミ認証だったか」は本調査では決定不能。**
→ **決着には Demeter USA / LIVE への直接照会が要る。`CDX-76`/`CDX-90` の観点から、これは実ボトル説明の前に閉じるべき問い。**

### 10. ⚠️ **認証面積が 40 acres と 147 acres で食い違う。**
🏛 **USDA INTEGRITY: `40.00` total certified acres.**
🏢 **Demeter USA directory: cropped `147.0` / total `147.0` acres.**
🔴 **3.7 倍。スコープ差（有機認証区画 ⊂ ビオディナミ申告区画）か、区画そのものが違うのか不明。**
🔴 **本書は平均も選択もしない。両方併記のまま残す。**

### 11. ⚠️ **`Madeleine Rowan-Davis`（USDA 連絡担当）と `Maggie Harrison`（SoS registered agent）の役割関係。**
🔴 **両者は別人で、別の登記に別の資格で現れる。どちらが醸造責任者かを本書は確認していない。**
**肩書きを推測して書かないこと。**

### 12. ⚠️ **Demeter International BFDI の当該レコードに、他社の URL が入っている。**
🏢 `https://bfdi.demeter.net/operator/us-0000000126` の Homepage 欄が **`https://keelerestatevineyard.com/`**（Amity の別生産者）。
🔴 **権威あるレコード上のフィールド誤り。伝播させないこと。**
→ **登記層のレコードでも、フィールド単位では誤りが混入する**という実例（`CDX` 候補）。
