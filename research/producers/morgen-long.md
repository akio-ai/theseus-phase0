# Morgen Long

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない**（自前実測 **928 records / 383 distinct producers**。**384 とは書かない**）。
> 🔴 **`producer` 完全一致 0 ／ 大小無視一致 0 ／ レコード全体を JSON 直列化した全文一致 `morgen` 0 ／ `omni` 0。**
> 🔴 **さらに canonical にはオレゴン州のレコードが 1 件も無い**（`Willamette` 0・`Eola` 0・`Amity` 0・`Chehalem` 0。
> `oregon` の全文一致 2 件は**フランス生産者の英語略歴中の人物経歴**であり、産地としてのオレゴンではない）。
> 本書は昇格前の研究記録であり、**canonical も OBP も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身が現に公開している一次資料** —— 🔴 **本ドシエでは 1 件も存在しない。**
>    許された 3 経路（① 機関ディレクトリの外部リンク ② 機関フィシュ本文の記載メールドメイン ③ RDAP registrant × 登記名義の突合）が
>    **全部閉じたため**（→ §手順 0-b）。**ドメイン推測は 1 つも行っていない**（通算 0/42）。
> `📄` **Internet Archive による同一生産者ドメインの復元** —— 🔴 **同上の理由で空。**
> `🏛` **公的登記・法令・統計** —— 本書では
>    **TTB FOIA List of Permittees（`FRL_Wine_Producer_and_Blender_Permit_List.csv`）**／
>    **TTB COLA 公開レジストリ（36 件・全数取得）**／
>    **eCFR 27 CFR § 4.23 / § 4.25 / § 4.26 / § 4.27 / § 4.39**／
>    **Oregon Secretary of State 事業登記（`data.oregon.gov` `tckn-sxa6`）**／
>    **OLCC 酒類免許（`data.oregon.gov` `srxe-qkm2`）**／
>    **OAR 845-010-0915 / -0920 / -0923（官定ホスト `secure.sos.state.or.us` から直接取得。→ §Sources の訂正）**
> `🏢` **業界団体・機関出版** —— Chehalem Mountains Winegrowers（会員 55 全数）・Eola-Amity Hills Winegrowers（掲載 44 全数）・
>    Willamette Valley Wineries Association（ワイナリー一覧 1 頁全文）
> `⚠️` 出典間の食い違い／出典の沈黙 ・ `🔍` THÉSEUS 内部から機械的に導出
> `❓` 未解決 ／ `🖋` Akio 専用。**他者は書かない・書き換えない**
>
> 更新: **2026-08-09** ／ OBP 保有行: **1 行** ／ 生産者ドメイン: 🔴 **未確定（導出 3 経路が全閉鎖）**
>
> ### OBP 該当行（1 行）
>
> | source_row_id | section | 印字 | vintage | price | match_state | producer_state | cuvee_state | confidence |
> |---|---|---|---|---|---|---|---|---|
> | `obp-beverage-2026-08:27e5bf4bba` | `UNITED STATES \| WHITE > WILLAMETTE` | **`'X Omni Vineyard,' Eola-Amity Hills Chardonnay`** | 2023 | $435 | `unresolved` | 🔴 `unresolved` | 🔴 `unresolved` | 0.0 |
>
> ⚠️ **intake の `proposed_canonical_producer` は `null`**（= パイプラインの「一致なし」の主張）。
> ⚠️ **`evidence` は「canonical 384 生産者に一致・別名・近似いずれも無し」と書くが、384 は誤り（実測 383）。本書はこの数字を採用しない。**
> ⚠️ **`confidence: 0.0` は `vintage_state != exact` による機械的な畳み込みであり、それ自体は何の証拠でもない。**
>
> ---
>
> ### 【手順 0】Internet Archive CDX プローブ（`matchType=domain`）
>
> 🔴 **叩くべき生産者ドメインが 1 つも導出できなかったため、本生産者に対する CDX 照会は 0 件である。**
> **プローブ装置そのものが生きていることだけを、陽性・陰性対照で確認した。**
>
> | 照会 | 返り値 |
> |---|---|
> | 📄 **陽性対照** `anticaterra.com`・`matchType=domain`・`collapse=urlkey`・`limit=200000` | **1,364 URL（129,279 bytes）** |
> | 📄 **陰性対照** `zzzqqnope-notarealdomain-xyz.com`・`matchType=domain` | **HTTP 200・0 bytes・0 行** |
>
> ⚠️ **`limit` は 200000 に置いた。返り値 1,364 は limit 値ではないので、`CDX-<limit 切り詰め>` 型の偽カウントではない。**
> ⚠️ **`matchType=prefix` は使っていない（0 行を返す既知の失敗形）。**
>
> ### 【手順 0-b】ドメイン真正性 —— 許された 3 経路の帰結
>
> | 経路 | 結果 |
> |---|---|
> | ① **機関ディレクトリの外部リンク** | 🔴 **閉鎖。**🏢 Chehalem Mountains Winegrowers 会員 **55 件全数**（`members_dir_ltg-sitemap.xml`）に `morgen` **0**。<br>🏢 Eola-Amity Hills Winegrowers 掲載 **44 件全数**（`portfolio-sitemap.xml`）に `morgen` **0**（※ `lingua-franca` は在る）。<br>🏢 Willamette Valley Wineries Association `/wineries-and-vineyards/`（HTTP 200・499,936 B）に `morgen long` **0**（`morgen` の 7 ヒットはすべて別人 `jessica-morgen-broadley`）。<br>🔴 🏢 Oregon Wine Board `oregonwine.org/sitemap_index.xml` は **HTTP 403（Cloudflare）**。 |
> | ② **機関フィシュ本文の記載メールドメイン** | 🔴 **閉鎖。**🏛 TTB COLA の申請書（TTB F 5100.31）**第 13 欄「EMAIL ADDRESS」は空欄**（`23348001000805` / `22311001000864` / `17088001000027` の 3 通すべて）。第 12 欄の電話番号のみ。<br>🏛 Oregon SoS / OLCC のいずれの行にもメール欄・URL 欄が無い。 |
> | ③ **RDAP registrant × 登記名義の突合** | 🔴 **閉鎖。**突合の対象となる候補ドメインが ①② から 1 つも出てこないため、RDAP を叩く先が無い。<br>🔴 **「文字列としてそれらしい」ドメインは叩いていない**（推測は通算 0/42・実在する無関係事業を 3 度返した実績がある）。 |
>
> → 🔴 **したがって `✅`（生産者自身の署名層）と `📄`（そのアーカイブ層）は本書では空である。**
> **これは「生産者に声が無い」ことの証明ではなく、「本書に許された経路では声に到達できなかった」という記録である。**
> 🔴🔴 **その代わり、本件では US の公的登記スタックがほぼ全面的に生きていた。**
> **Composition ドシエ（同バッチ・同州）が 1 行も取れなかったのと対照的に、本生産者は TTB permit・OLCC 免許・州登記・COLA 36 件のすべてに現れる。**

---

## Identity

### 生産者名 —— canonical に何と書くべきか

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Morgen Long`**（`source_producer_raw`） |
| **正規化キー** | 🔍 `morgen long` |
| 🏛 **法人名（Oregon 州登記）** | 🏛 **`MORGEN LONG WINE LLC`**（registry number **`108335290`**・DOMESTIC LIMITED LIABILITY COMPANY・**登記日 2015-02-03**） |
| 🏛 **TTB Basic Permit** | 🏛 **`OR-W-21265`**・Owner `MORGEN LONG WINE LLC`・Operating name `Morgen Long` |
| 🏛 **TTB Plant Registry（COLA 申請書 第 2 欄）** | 🏛 **`BWN-OR-21246`**（2018 年以降の全 COLA） |
| 🏛 **OLCC 酒類免許** | 🏛 **`379187`**・trade name `MORGEN LONG`・licensee `MORGEN LONG WINE LLC`・**`WINERY - CONSUMPTION`**・2026-04-01 → 2027-03-31・**未失効** |
| 🏛 **bonded premises / 本店所在** | 🏛 **14865 NE NORTH VALLEY RD, NEWBERG, OR 97132（Yamhill 郡）** —— **TTB・OLCC・州登記の 3 系統でバイト一致** |
| 🏛 **登記代理人（registered agent）** | 🏛 **`SETH MORGEN LONG`**（登記上の first / middle / last）・22 NE 2ND AVE APT 2209, PORTLAND, OR 97232 |
| 🏛 **COLA 申請署名者** | 🏛 **`Seth Long`**（TTB F 5100.31 第 18 欄・全件） |
| **自ドメイン** | 🔴 **未確定**（→ §手順 0-b） |
| **canonical の該当** | 🔴 **0 件**（`producer` 完全一致・大小無視・全文いずれも 0） |

### 🔴 ブランド名は人名である

🏛 **州登記の registered agent 欄が `first_name: SETH` / `middle_name: MORGEN` / `last_name: LONG` と分解されている。**
🔍 **したがって `Morgen Long` は屋号ではなく、`Seth Morgen Long` という個人のミドルネーム＋姓である。**
🔴 **「モルゲン・ロング」という 2 人の共同名義でも、地名でも、ドイツ語の造語でもない。**（→ §Staff Notes must-not-say）

### 🏛 名前一致の偽陽性チェック

| 照会 | 結果 |
|---|---|
| 🏛 Oregon SoS `business_name` が `MORGEN LONG` で始まる | **1 法人のみ**（`108335290`）。**同名の別法人は存在しない** |
| 🏛 Oregon SoS `first_name='SETH' AND last_name='LONG'` | **2 行** —— `108335290 MORGEN LONG WINE LLC`（registered agent）と `251493897 LONG INVESTMENT GROUP INC`（2026-01-12・Eugene・**無関係**） |
| 🏛 Oregon SoS `business_name` が `X OMNI` で始まる | 🔴 **0**（→ 畑は法人登記されていない・§Location） |
| 🏛 TTB permittee list 全 8 列に `MORGEN` | **1 件のみ**（`OR-W-21265`） |

→ ✅ **Composition ドシエが踏んだ「同名の無関係法人」型の罠は、本件には存在しない。**

---

## Overview

🏛 **Morgen Long は、オレゴン州 Newberg（Yamhill 郡）に自社の bonded premises を持つ、シャルドネ専業の小規模ワイナリーである。**
🏛 **法人 `MORGEN LONG WINE LLC` は 2015-02-03 に Oregon 州に登記され、名義人は `Seth Morgen Long`。**
🏛 **TTB の Wine Producer & Blender permit（`OR-W-21265`）と OLCC の Winery 免許（`379187`）を自ら保有する。**

🔴🔴 **本ドシエ最大の収穫 —— TTB COLA 36 件が、この生産者の全体像をほぼ完全に描いている。**

> 🏛 **ブランド `MORGEN LONG` で登録された COLA は 2017-03-30 〜 2026-01-15 の間に 36 件。**
> 🏛 **36 件すべての Class/Type Desc が `TABLE WHITE WINE`。赤・ロゼ・スパークリングの登録は 1 件も無い。**
> 🏛 **申請書 第 10 欄「GRAPE VARIETAL(S)」を確認した 3 通はすべて `Chardonnay`。**
> 🔍 **→ この生産者は白専業であり、実質シャルドネ専業である。**
> ⚠️ **`Class/Type Desc` は表示上の分類であってスタイルではない**（辛口の Hermitage が `DESSERT/PORT/SHERRY` に入る例がある）。
> **本書はこれを「白ワインである」以上の意味に読んでいない。**

🔴 **そして COLA の `Fanciful Name` 欄が、この生産者の商品構成そのものになっている。**
**この生産者は「畑名を fanciful name として登録する」運用を一貫して採っており、そのおかげで
`X Omni Vineyard` の行はメニュー情報だけで一意に切り分けられた**（→ §Important Cuvées・**物理ラベル確認タスクは不要**）。

⚠️ **規模（作付面積・生産量・従業員数）は US の公的層に存在しない。**本書は数字を 1 つも持たない。

---

## History

🏛 **公的層から日付として確定できたものだけを、時系列で置く。**

| 年月日 | 出来事 | 出典 |
|---|---|---|
| 🏛 **2015-02-03** | **`MORGEN LONG WINE LLC` が Oregon 州に登記**（registry `108335290`・DOMESTIC LLC・registered agent `SETH MORGEN LONG`） | 🏛 Oregon SoS |
| 🏛 **2017-03-30** | **ブランド `MORGEN LONG` の最初の COLA が承認**（TTB ID `17088001000027`・serial `17LF31`・fanciful 空・Chardonnay） | 🏛 TTB COLA |
| 🔴 **2017 年（3 件）** | 🔴🔴 **この年の COLA 5 件の申請人は `MORGEN LONG WINE LLC` ではない。**申請書 第 8 欄は **`LINGUA FRANCA, LLC`・9675 HOPEWELL RD NW, SALEM OR 97304**、第 2 欄は `BWN-OR-21127`、ラベル使用名は `MORGEN LONG WINE`。**serial 番号も `17LF31` / `17LF32` / `17LF33` と `LF` を含む。** | 🏛 TTB COLA（`17088001000027` を実読） |
| 🏛 **2018-10-26** | **自社 plant registry `BWN-OR-21246` での最初の COLA**（`18289001000943` / `…952`。この 2 件のみ Origin が `WASHINGTON`） | 🏛 TTB COLA |
| 🏛 **2019-12-09 以降** | **Origin は一貫して `OREGON`。畑名 fanciful の付与が本格化**（`SEVEN SPRINGS VINEYARD` / `THE EYRIE VINEYARDS` / `DURANT VINEYARD` / `MARINE` / `VOLCANIC` / `MEMORIE` / `PINK LABEL`） | 🏛 TTB COLA |
| 🏛 **2022-11-08** | 🔴 **`X OMNI VINEYARD` の初回 COLA**（`22311001000864`・serial `220001`・appellation `EOLA-AMITY HILLS`・Chardonnay） | 🏛 TTB COLA |
| 🏛 **2023-12-15** | 🔴 **`X OMNI VINEYARD` の 2 回目の COLA**（`23348001000805`・serial `230009`・appellation `EOLA-AMITY HILLS`・Chardonnay・申請 2023-12-14／発行 2023-12-15） | 🏛 TTB COLA |
| 🏛 **2026-01-12 / 01-15** | **直近の COLA 3 件**（fanciful `XO` / `GREGORY RANCH VINEYARD` / 空） | 🏛 TTB COLA |

### 🔴🔴 2017 年の COLA が示していること —— そして **示していないこと**

🏛 **2017 年の 5 件は、`LINGUA FRANCA, LLC` の bonded premises（Salem, Hopewell Rd）の下で、
ラベル使用名 `MORGEN LONG WINE` として承認されている。**
🔍 **US では bonded premises（permit 保有者）とブランド保有者が別人であることは完全に合法で、
`custom crush` / `alternating proprietorship` と呼ばれる。2017 年の Morgen Long は、この形で始まっている。**
🏛 **2018 年以降は自社 plant registry `BWN-OR-21246` に移り、以後今日まで自社名義である。**

🔴 **ただし本書は「Seth Long が Lingua Franca の従業員だった」とは書かない。**
**公的層が示すのは「他者の permit の下でラベルを取った」ことだけであり、雇用関係は 1 件も確認していない。**（→ §Staff Notes must-not-say）

⚠️ **創業の動機・初ヴィンテージの実年・栽培哲学は、公的層に 1 行も無い。**
🔴 **一般 web 検索は返すが、返す先は雑誌・輸入元・小売である。本書はそれらを事実として採用しない。**

---

## Location

### 🏛 ワイナリー（bonded premises）

| | |
|---|---|
| 住所 | 🏛 **14865 NE North Valley Rd, Newberg, OR 97132** |
| 郡 | 🏛 **Yamhill County** |
| 一致 | 🏛 **TTB permittee list・OLCC 免許 `379187`・Oregon SoS の PRINCIPAL PLACE OF BUSINESS / MAILING ADDRESS のすべてで同一文字列** |

⚠️ **この住所は Newberg（Chehalem Mountains AVA の側）にあり、OBP の行が名乗る Eola-Amity Hills AVA の *中* ではない。**
🏛 **これは適法である。**27 CFR § 4.25(e)(3)(iv) は「AVA を名乗る US ワインは、その AVA が所在する **州** の中で完全に仕上げられていること」を求めるだけで、
**AVA の中で醸造することは求めていない。**（AVA 内での醸造を求めるのは `Estate bottled` の方であり、§ 4.26(a)(1)。→ §Staff Notes）

### 🔴 `X Omni Vineyard`

| | |
|---|---|
| 🏛 **COLA 上の位置づけ** | **Fanciful Name（申請書 第 7 欄）**。`22311001000864` と `23348001000805` の 2 件のみに現れる |
| 🏛 **同 COLA の appellation（第 11 欄）** | **`EOLA-AMITY HILLS`**（2 件とも） |
| 🏛 **Oregon SoS 登記** | 🔴 **`X OMNI` で始まる法人は 0**。畑は法人として登記されていない（US では畑は不動産であって登記事業体ではないのが通常） |
| 🔍 **所在の導出** | 🔍 **27 CFR § 4.39(m) が「畑名を名乗るなら 95% がその畑産」を要求し、OAR 845-010-0920(2) が「オレゴンの AVA を名乗るなら 95% がその AVA 内産」を要求する。**<br>🔍 **両者を同時に満たすには、`X Omni Vineyard` は Eola-Amity Hills AVA の中（または実質的に全域が AVA 内）に無ければならない。** |
| ❓ **正確な位置・面積・所有者・植栽年** | 🔴 **公的層に無し。機関ディレクトリにも `X Omni` は 0 件**（WVWA の 1 頁全文に `omni` **0**） |

### 🏛 Eola-Amity Hills AVA と Willamette Valley AVA

🏛 **Eola-Amity Hills AVA は 27 CFR § 9.202 で設定され、Willamette Valley AVA（§ 9.90）に内包される nested AVA である。**
🔴 **この「入れ子」関係が、次節のオレゴン州法を発動させる。**

---

## Farming

🔴 **本セクションは空である。そして、それは「調べなかったから」ではない。**

| 照会した系統 | 結果 |
|---|---|
| 🔴 🏛 USDA National Organic Program **Organic INTEGRITY**<br>`organic.ams.usda.gov/integrity/api/operations?name=…` | 🔴 **陽性対照が死んでいる（自前実測）。**`Morgen Long` → HTTP 200・**9,526 B**・`text/html`、`Bergstrom` → HTTP 200・**9,561 B**・`text/html`。**どちらも Angular の SPA シェルで、バイト長がクエリで変動するだけ。JSON は返らない。**<br>🔴 **成否を判別できないため、有機認証について本書は「あり」とも「なし」とも書かない。** |
| ⚠️ 🏢 **LIVE Certified**（オレゴンのブドウ栽培・醸造認証。`livecertified.org/visit`・HTTP 200・638,872 B） | ⚠️ **`morgen` 0。**<br>✅ **陽性対照は生きている**: `bethel` 17 ／ `stoller` 8 ／ `cristom` 4 ／ `vineyard` 856 ／ `winery` 126。**陰性対照 `zzzqqnope` 0**<br>🔴 **これは「LIVE の公開ディレクトリに載っていない」であって「認証されていない」ではない。**（Demeter で測定済みの誤読形をここでも避ける。とくに LIVE は畑・ワイナリー単位で掲載されるため、自社畑を持たない生産者は原理的に載らない。） |
| 🏛 TTB COLA 36 件の `Fanciful Name` / `Class/Type` | 🔴 **`ORGANIC` / `BIODYNAMIC` / `ESTATE` を含む文字列 0** |
| 🏢 Chehalem Mountains / Eola-Amity Hills / WVWA の各ディレクトリ | 🔴 **掲載なし（→ §手順 0-b）。したがって団体側の栽培記述も存在しない** |
| ✅ 生産者自身の記述 | 🔴 **ドメイン未確定のため 0 件** |

🔴🔴 **US には、フランスの Agence Bio / Ecocert / Demeter-France のような「生産者を名寄せできる栽培登記」が存在しない。**
**USDA Organic INTEGRITY は *認証を受けた事業者* しか載せず、認証を受けていない生産者は「未認証」なのか「載っていないだけ」なのか区別できない。**
🔴 **したがって本書は栽培について 1 文字も書かない。**（→ §Staff Notes must-not-say・§Open Questions）

---

## Winemaking

🔴 **本セクションも空である。**

🏛 **公的層から言えるのは、次の 3 点だけ。**

- 🏛 **2018 年以降のすべてのラベルが、自社 plant registry `BWN-OR-21246`（14865 NE North Valley Rd, Newberg）の下で承認されている。**
  🔍 **→ 2018 年以降のワインは、自社の bonded premises で仕上げられている。**
- 🏛 **2017 年の 5 件のみ `LINGUA FRANCA, LLC` の premises（Salem）の下。**
- 🏛 **36 件すべてが `TABLE WHITE WINE`。**

⚠️ **樽比率・新樽率・MLF の有無・酵母・澱との接触期間・SO₂ —— 公的層に 1 件も無い。**
🔴 **価格（$435）や産地から逆算して書くことは、本プロジェクトで最も避けるべき捏造の形である。**

---

## Style

🔴 **本セクションは空である。**

⚠️ **`Class/Type Desc` を「スタイル」と読んではならない。**これは表示区分の人工物である。
🔴 **官能表現・熟成ポテンシャル・比較対象（「ムルソーのような」等）を、本書は 1 つも根拠を持っていない。**

---

## Important Cuvées

### 🔴 COLA の `Fanciful Name` から復元した商品構成（**推測ではなく登録の全数列挙**）

🏛 **ブランド `MORGEN LONG` の COLA 36 件（2017-03-30 〜 2026-01-15）を全数取得し、`Fanciful Name` で集計した。**

| Fanciful Name（＝実質的なキュヴェ名） | COLA 件数 | 承認年 |
|---|---|---|
| **（空欄 ＝ 畑名を持たない標準キュヴェ）** | **13** | 2017 / 2018 ×2 / 2019 / 2021 ×3 / 2022 / 2023 ×2 / 2026 ほか |
| 🔴 **`X OMNI VINEYARD`** | 🔴 **2** | 🔴 **2022-11-08・2023-12-15** |
| `SEVEN SPRINGS VINEYARD` | 2 | 2019・2021 |
| `DURANT VINEYARD` | 2 | 2019・2021 |
| `MEMORIE` | 3 | 2019・2021・2023 |
| `PINK LABEL` | 3 | 2019・2021・2023 |
| `THE EYRIE VINEYARDS` | 2 | 2019・2024 |
| `MARINE` | 1 | 2019 |
| `VOLCANIC` | 1 | 2019 |
| `WITNESS TREE VINEYARD` | 1 | 2023 |
| `TEMPERANCE HILL VINEYARD` | 1 | 2023 |
| `KOOSAH VINEYARD` | 1 | 2024 |
| `GREGORY RANCH VINEYARD` | 1 | 2026 |
| `XO` | 1 | 2026 |
| `YAMHILL VINEYARDS` / `SANDHI` / `LOUBEJAC` | 各 1 | 2017（🔴 **Lingua Franca 名義の時期**） |

🔍 **→ この生産者の骨格は「畑名を冠したシャルドネの単一畑シリーズ ＋ 畑名を持たない標準キュヴェ」である。**
⚠️ **`MARINE` / `VOLCANIC` は畑名ではなく土壌型の表示に見えるが、本書はそれを断定しない**（fanciful name 欄の文字列としてしか確認していない）。

### 🔴🔴 OBP の行 —— `'X Omni Vineyard,' Eola-Amity Hills Chardonnay` 2023 / $435

🏛 **COLA `23348001000805`（発行 2023-12-15・serial `230009`）**

| 申請書の欄 | 値 |
|---|---|
| 6. BRAND NAME | 🏛 `MORGEN LONG` |
| 7. FANCIFUL NAME | 🏛 **`X OMNI VINEYARD`** |
| 10. GRAPE VARIETAL(S) | 🏛 **`Chardonnay`** |
| 11. WINE APPELLATION (If on label) | 🏛 **`EOLA-AMITY HILLS`** |
| 2. PLANT REGISTRY | 🏛 `BWN-OR-21246` |
| 8. 申請人 | 🏛 `Morgen Long, Morgen Long Wine LLC` / 14865 NE NORTH VALLEY RD / Newberg OR 97132 |
| 18. 署名 | 🏛 `Seth Long` |
| Status | 🏛 `APPROVED` |

✅ **メニューの印字（`X Omni Vineyard` ＋ `Eola-Amity Hills` ＋ `Chardonnay`）は、COLA の第 7 欄・第 11 欄・第 10 欄と 3 点で一致する。**
🔴 **メニュー側に誤りは見つからなかった。**

### ✅ 行の一意性 —— **物理ラベル確認タスクは不要**

🔴 **懸念は「Morgen Long が `X Omni Vineyard` から複数のワインを出していて、メニューでは切り分けられないのではないか」だった。**
✅ **COLA 全数（36 件）で `X OMNI VINEYARD` を fanciful に持つのは 2 件だけで、2 件は別年の登録である。同一年に 2 本という構成は存在しない。**
✅ **`XO`（2026-01-12・`26007001000401`）は別の fanciful 文字列であり、2023 年の行とは無関係。**
→ ✅ **`obp-beverage-2026-08:27e5bf4bba` は、ブランド＋畑名＋AVA＋品種の 4 点で一意に定まる。**

### ⚠️ ただし COLA はヴィンテージを持たない

🔴 **TTB F 5100.31 にはヴィンテージ欄が無い。**
🏛 **TTB 自身が COLA 詳細ページで「Allowable Revisions to Approved Labels（指示書 第 V 節）により、
再承認なしに変更してよいラベル情報がある」と明示している。ヴィンテージ表示はその代表例である。**
🔴 **したがって「2023-12-15 承認の COLA ＝ 2023 ヴィンテージ」とは言えない。**
✅ **言えるのは「`X Omni Vineyard` の表示は 2022-11-08 の時点で既に TTB 承認を得ており、2023 ヴィンテージの瓶が
既存 COLA の下で出荷されうる」という一点である。**（→ §Open Questions）

### 🏛 このラベルに法的に効いている条文（**2023 ヴィンテージに対して日付検証済み**）

| 条文 | 内容 | 本件への当てはめ |
|---|---|---|
| 🏛 **27 CFR § 4.39(m)** | **「畑・果樹園・農場・牧場の名称は、容器内のワインの 95% が当該畑で育った一次原料から造られたのでなければ、ラベルに使用してはならない」** | 🔴 **`X Omni Vineyard` の表示 ＝ 95% が同畑産であることの法的言明** |
| 🏛 **27 CFR § 4.23(a)(b)** | 品種名を type designation にするには **appellation of origin の併記が必須**、かつ **75% 以上**が当該品種 | 🔍 **`Chardonnay` ＋ `Eola-Amity Hills` は義務的な「品種＋産地」のペアであって、キュヴェ名ではない** |
| 🏛 **27 CFR § 4.25(e)(3)(ii)(iv)** | AVA 表示は **85% 以上**が当該 AVA 産／US ワインは **当該 AVA が所在する州の中で完全に仕上げる**こと | 🏛 連邦の下限。オレゴン州法がこれを上回る（下記） |
| 🏛 **27 CFR § 4.27(a)(1)** | **AVA 表示 ＋ ヴィンテージ表示なら 95% が当該収穫年** | 🔴 **`2023` の表示 ＝ 95% が 2023 年収穫であることの言明** |
| 🏛 **27 CFR § 4.26(a)** | `Estate bottled` は **ラベルの AVA 内にワイナリーが所在し、自社所有/管理地でブドウを育て、連続工程で仕上げた**場合のみ | 🔴 **本件のワイナリーは Newberg（Eola-Amity Hills の外）。`Estate bottled` は法的に名乗れない** |
| 🏛 **OAR 845-010-0915(1)** | オレゴン: **単一品種名は 90% 以上**（連邦は 75%） | 🔴 **緩和リスト（(2) の 18 品種）に Chardonnay は入っていない → 90% が効く** |
| 🏛 **OAR 845-010-0920(2)** | オレゴン: **オレゴン内 AVA を名乗るなら全ブドウがオレゴン産、かつ 95% が当該 AVA 内産**（連邦は 85%） | 🔴 **Eola-Amity Hills は 95%** |
| 🏛 **OAR 845-010-0923(2)(3)(6)** | 🔴 **2023-01-01 以降にラベルを貼るワインで、Willamette Valley AVA に内包される nested AVA を名乗るものは、`Willamette Valley` を別個のフレーズとしてラベルに印字しなければならない。文字高は 187 ml 超の容器で 2 mm 以上。** | 🔴 **本件の実ラベルは `Eola-Amity Hills` と `Willamette Valley` を併記しているはず。**⚠️ **本書はラベル画像を見ていない**（→ §Open Questions） |

🔴🔴 **オレゴン州法の「効き方」——ブリーフが検証を求めた点**

🏛 **`27 CFR § 4.25(b)(1)` の書き出しは verbatim で次のとおり（eCFR 2026-07-01 版 title-27 part 4 XML から実読）:**
> 🏛 "An American wine is entitled to an appellation of origin **other than a multicounty or multistate appellation, or a viticultural area**, if: … (iii) it conforms to the laws and regulations of the named appellation area…"

🔴 **すなわち § 4.25(b)(1) は自らの書き出しで viticultural area を除外している。**
**AVA 表示について州法を連邦に取り込む条項は存在しない。**
🏛 **オレゴンの 90% / 95% は、`§ 4.25(b)(1)(iii)` 経由ではなく、**
**`ORS 471.030` / `ORS 471.730(1) & (5)` を授権根拠、`ORS 471.442` / `471.445` / `471.446` を実施対象として OLCC が定めた
オレゴン州法そのものとして効いている**（各 OAR 末尾の Statutory/Other Authority 欄に明記）。
✅ **結論（90% / 95% が効く）は変わらないが、経路は「連邦への取り込み」ではなく「州法直接」である。**

---

## Staff Notes

### ✅ 言ってよいこと（core 3・すべて公的層から出ている）

1. 🏛 **「オレゴン州ウィラメット・ヴァレーの、シャルドネだけを造る小さな造り手です。」**
   —— TTB COLA 36 件が **全件白ワイン**、確認した申請書は全て `Chardonnay`。自社ワイナリーは Newberg（Yamhill 郡）。
2. 🏛 **「`X Omni Vineyard` は畑の名前で、これは単一畑のシャルドネです。」**
   —— 米国法（27 CFR § 4.39(m)）で **畑名を名乗るには 95% がその畑産**でなければならない。
   さらにオレゴン州法で **品種 90%・AVA 95%** と連邦（75% / 85%）より厳しい。
3. 🏛 **「産地の Eola-Amity Hills は、ウィラメット・ヴァレーの中に入れ子になった AVA です。」**
   —— 2023 年以降、オレゴンでは入れ子 AVA を名乗るラベルに `Willamette Valley` の併記が義務づけられている（OAR 845-010-0923(6)）。
   **だからラベルに 2 つの地名が並んでいても、格下げでも二重表記のミスでもない。**

**（余力があれば）** 🏛 **「造り手は Seth Long。ブランド名の `Morgen Long` は本人のミドルネームと姓です。」**
—— 州登記の registered agent 欄が `SETH` / `MORGEN` / `LONG` に分解されている。**これは公的登記から言える。**

### 🔴🔴 言ってはならないこと（must-not-say）

- 🔴 **栽培について何も言わない。**有機・ビオディナミ・リュット・「畑は誰それの管理」——**本書は 1 件も根拠を持たない。**
  USDA Organic INTEGRITY の陽性対照が通らなかったため、**「認証を受けていない」とも言ってはならない。**
  🔴 **LIVE Certified の公開ディレクトリに載っていないことも、「LIVE 認証を受けていない」とは言えない**（同ディレクトリは畑・ワイナリー単位の掲載）。
- 🔴 **醸造について何も言わない。**新樽比率・MLF・野生酵母・澱・SO₂ ——**すべて未取得。**
- 🔴 **味の説明を「ムルソー的」「シャブリ的」などの比較で埋めない。**官能の根拠が 1 件も無い。
- 🔴 **`Estate bottled` と言わない／訳さない。**ワイナリーは Eola-Amity Hills の外（Newberg）にあり、
  27 CFR § 4.26(a)(1) の要件を満たさない。**「自社畑」「エステート」は口にしない。**
- 🔴 **「Seth Long は Lingua Franca の醸造家だった」と言わない。**
  公的層が示すのは「2017 年の 5 件の COLA が Lingua Franca の premises 名義で取られた」ことだけであり、**雇用関係は未確認。**
- 🔴 **「2015 年創業」と言い切らない。**2015-02-03 は **法人登記日**であって、初ヴィンテージでも創業でもない。
  **最初の COLA は 2017-03-30。**この 2 つを混ぜない。
- 🔴 **「このワインは 2023-12-15 に承認されたラベルです」と言わない。**
  COLA にヴィンテージ欄は無く、ヴィンテージは再承認なしに変更できる（TTB 自身の注記）。
- 🔴 **`X Omni Vineyard` の場所・面積・所有者・植栽年を言わない。**公的層・機関ディレクトリいずれにも 0 件。
- 🔴 **「AVA だからこういう規定がある」と言わない。**AVA は境界の定義だけで、農法も収量も醸造も一切規定しない。
- 🔴 **`Morgen Long` を「2 人の名前」「ドイツ語」「地名」と説明しない。**個人名（Seth **Morgen Long**）である。

---

## Akio's Insight

---

## Canonical Conflict

**🔒 以下は記録のみ。canonical も matcher も一切変更していない。**

### 1. 🔴 GAP —— 生産者が canonical に無く、**産地系統がまるごと無い**

🔍 **実測（`migration/out/export/db_wine_canonical.json`・Python `json` で明示読み込み・`grep` 不使用）**

**まず locus の存在（PRESENCE）を測ってから、値を照会した:**

| locus | 非空レコード数 |
|---|---|
| `producer` | **928 / 928** |
| `name` | **928 / 928** |
| `id` | **928 / 928** |
| `aliases` | 🔴 **0 / 928（フィールド自体が存在しない）** |
| `producer_aliases` | 🔴 **0 / 928（同上）** |
| `region` / `subregion` / `country` | **928 / 928** |
| `classification` | **856 / 928** |
| `description` / `description_en` | **854 / 928** |

⚠️ **`aliases` 系の locus は canonical に存在しないため、「別名一致 0」は測定ですらない。この 2 locus について本書は何も主張しない。**

**存在が確認できた locus に対する照会:**

| 照会 | 結果 |
|---|---|
| `producer == 'Morgen Long'`（バイト一致） | 🔴 **0** |
| `producer` の NFKC 小文字化 == `morgen long` | 🔴 **0** |
| `name == "'X Omni Vineyard,' Eola-Amity Hills Chardonnay"`（バイト一致） | 🔴 **0** |
| レコード全体を JSON 直列化・小文字化した全文 `morgen` | 🔴 **0** |
| 同 `omni` | 🔴 **0** |
| 同 `eola` / `amity` / `willamette` / `chehalem` / `dundee` / `ribbon ridge` / `mcminnville` / `yamhill` | 🔴 **すべて 0** |
| 同 `oregon` | ⚠️ **2** —— `leroux-auxey-duresses`（`description_en` に "Domaine Drouhin Oregon" で研修歴）・`stater-west-chapaudaises`（`description_en` に "is from Oregon"）。**いずれもフランス生産者の略歴中の人物記述であり、産地としてのオレゴンではない** |
| `country` が USA | **79 records / 55 producers** —— 🔴 **`region` は全件 `California`。オレゴンは 0** |

### 🔴 `name` / `classification` の衝突チェック（**バイト一致は `producer` 一致と連言でなければ意味を持たない**）

⚠️ **`Eola-Amity Hills Chardonnay` は「AVA ＋ 品種」型の文字列であり、生産者を跨いで衝突しやすい形である。**
**そこで本書は、識別 locus に対して「ヒットしたら、そのレコード自身の `producer` を見る」手順で測定した。**

| 照会 | 結果 |
|---|---|
| `name` バイト一致（印字全体 / `Eola-Amity Hills Chardonnay` / `X Omni Vineyard`） | 🔴 **すべて 0** |
| `classification` バイト一致（同上） | 🔴 **すべて 0** |
| `name` / `classification` の部分一致 `eola` `amity` `omni` `willamette` `oregon` `morgen` | 🔴 **12 通りすべて 0** |
| ⚠️ 参考: `name == 'Chardonnay'` | ⚠️ **1 件**（`mie-ikeno-chardonnay-2020` / **producer `Domaine Mie Ikeno`**）—— 🔴 **別生産者。衝突であって一致ではない** |
| 🔍 衝突の一般傾向 | 🔍 **`classification` の文字列のうち 85 種が 2 生産者以上に跨る**（`Extra Brut` は 28 records / 16 生産者）。**`classification` は単独では生産者を同定できない locus である** |

✅ **本件では `name` にも `classification` にもヒットが 1 件も無いため、「別生産者のレコードを誤って自分のものとする」危険は発生しなかった。**
🔴 **もしヒットしていたら、`producer` が `Morgen Long` でない限り GAP の結論は変わらなかった。**

🔴🔴 **したがって `producer_state: unresolved` は本件について *正しい*。**
**`CDX-135` 型の「実在するのにマッチャが読まないフィールドに隠れている」ケースではない —— バイト一致でも全文でも 0 だからである。**
🔴 **これは「生産者が 1 軒欠けている」のではなく「オレゴンという産地系統がまるごと欠けている」。**
**`Morgen Long` を昇格させると、それが canonical 初のオレゴン生産者になる。**

⑤ **推奨（実行しない）**: 新規 producer として起票。`country: USA` / `region: Oregon` / `subregion: Eola-Amity Hills`。
⚠️ **ただし `region` の語彙が現状 `California` のみであり、`subregion` は単一文字列なので
`Willamette Valley` と nested AVA（`Eola-Amity Hills`）を同時に保持できない。** ⑥ **confidence: 高（GAP であること自体は 5 locus 実測で確定）**

### 2. 🔍 `evidence` 文字列が誤った母数を刻印している

🔍 **本行の `evidence` は `"canonical 384 生産者に一致・別名・近似いずれも無し: 'Morgen Long'"`。**
🔴 **実測は 383。**さらに前段のとおり **`aliases` locus は canonical に存在しない**ため、
**「別名いずれも無し」という主張はそもそも測定に対応していない。**
🔒 **記録のみ。修正しない。**

### 3. 🔍 `proposed_canonical_*_id` は 4 つとも `null`

🔍 本行は `proposed_canonical_producer` / `_producer_id` / `_cuvee` / `_cuvee_id` の 4 つすべてが `null`。
🔒 **本書はこれらを join key として一切使っていない**（dereference 率 1/297 の既知欠陥）。**結論は自前の 5 locus 走査のみに依拠している。**

---

## Sources

### 🏛 到達した公的系統（**すべて陽性対照つき**）

| 出典 | 取得物 / 照会結果 |
|---|---|
| 🏛 **TTB FOIA List of Permittees**<br>`https://www.ttb.gov/system/files/2025-04/FRL_Wine_Producer_and_Blender_Permit_List.csv` | **HTTP 200・1,709,096 bytes・`text/csv`。`csv.DictReader` で 18,054 データ行**（`grep` 不使用）<br>⚠️ **`https://www.ttb.gov/images/pdfs/foia/frl-wine-producer-and-blender.csv` は HTTP 404 を「HTML ページ」として返す（58,368 B）** —— 拡張子 `.csv` を信じてはならない。正しい URL は `/public-information/foia/list-of-permittees` 頁から取得<br>🔴 **`MORGEN` → 1 件 `OR-W-21265 / MORGEN LONG WINE LLC / Morgen Long / 14865 NE NORTH VALLEY RD / NEWBERG / 97132 / YAMHILL`**<br>**陽性対照: `BERGSTROM` 1 ／ `CRISTOM` 1 ／ `ANTICA` 2 ／ `SEUFERT` 1 ／ `LINGUA FRANCA` 1（`OR-W-21555 / TPWC, INC.`）**<br>**陰性対照: `ZZZQQNOPE` 0 ／ `X OMNI` 0** |
| 🏛 **TTB COLA 公開レジストリ**<br>`ttbonline.gov/colasonline/` | ✅ **本セッションでは生きていた。**`publicSearchColasBasic.do?action=search` → HTTP 200・39,060 B・**CAPTCHA / support ID の痕跡 0**<br>🔴 **`productNameSearchType` を B / F / E の 3 通り走らせた**: `MORGEN LONG` → **B=36・F=0（"No results were found"）・E=36**<br>**陽性対照 `BOLLINGER` / B → `Total Matching Records: 292`**<br>**陰性対照 `ZZQQNOTAWINEXYZ` / B → "No results were found"（12,548 B）**<br>✅ **36 件全数は `publicSaveSearchResultsToFile.do?path=/publicSearchColasBasicProcess` の `application/csv`（3,724 B・36 行）で取得**（画面は 20 件で切れ、`publicPageBasicCola.do` の次ページ遷移はセッションを失って "No results" を返した）<br>✅ **申請書全文（TTB F 5100.31）は `viewColaDetails.do?action=publicFormDisplay&ttbid=…` で 3 通実読**（`23348001000805` / `22311001000864` / `17088001000027`） |
| 🏛 **eCFR versioner API**（title-27 part 4） | ⚠️ **`2026-08-09` / `2026-08-08` は HTTP 404 + `"past the title's most recent issue date of 2026-08-06"`。`2026-07-01` で HTTP 200・179,339 B を取得**<br>**§ 4.23 / § 4.25 / § 4.26 / § 4.27 / § 4.39(m) を verbatim 実読**<br>**抽出健全性の対照**: `viticultural area` 多数ヒット・`95 percent` 6 ヒット・`vineyard, orchard, farm` 4 ヒット → **抽出は生きている** |
| 🏛 **Oregon Secretary of State 事業登記**<br>`data.oregon.gov/resource/tckn-sxa6.json`（Socrata） | 🔴 **ファセット健全性の測定を先に行った**: `$where=upper(business_name) like '%MORGEN%'` は **陽性対照 `BERGSTROM` でも 0 を返す ＝ この演算子が効いていない**。<br>✅ **`$where=starts_with(business_name,'…')` に切り替えて再測定**: `MORGEN LONG` → **1 法人**（`108335290`）／`BERGSTROM` → **5 法人**／`CRISTOM` → **2 法人**／**陰性対照 `ZZZQQNOPEXYZ` → 0**<br>**`$where=registry_number='108335290'` で 3 行（REGISTERED AGENT / MAILING ADDRESS / PRINCIPAL PLACE OF BUSINESS）を全取得** |
| 🏛 **OLCC 酒類免許**<br>`data.oregon.gov/resource/srxe-qkm2.json` | `MORGEN` → **1 件（`379187`）**／**陽性対照 `BERGSTROM` 2 ／ `ANTICA` 2**／**陰性対照 `ZZZQQNOPEXYZ` 0** |
| 🏛 **OAR 845-010-0915 / -0920 / -0923**<br>`https://secure.sos.state.or.us/oard/view.action?ruleNumber=…` | ✅ **官定ホストから直接、条文本文を取得できた**（9,250 / 8,744 / 10,255 bytes）<br>✅ **陰性対照 `845-010-9999` → 本文に "845-010-9999 not found"（46,396 B の検索フォーム頁）**<br>⚠️ **`viewSingleRule.action?ruleVrsnRsn=<ruleNumber>` は 3 本とも 5,320 B の同一シェルを返す**（パラメータが数値 ID を要求するため）。**この 5,320 B を「チャレンジ」と読むと誤診する** |
| 🏢 **Chehalem Mountains Winegrowers** | `robots.txt`（448 B・`User-agent:` を本文に確認）→ `sitemap_index.xml` → `members_dir_ltg-sitemap.xml`（8,923 B）**会員 55 件全数列挙・`morgen` 0** |
| 🏢 **Eola-Amity Hills Winegrowers** | `robots.txt`（461 B・`User-agent:` 確認）→ `sitemap_index.xml` → `portfolio-sitemap.xml`（62,416 B）**掲載 44 件全数列挙・`morgen` 0**（`lingua-franca` / `antica-terra` / `cristom` は在る）<br>⚠️ **`www.eolaamityhills.com/sitemap.xml` は HTTP 404 を 150,554 B の HTML で返す** —— サイズで成功を判定してはならない |
| 🏢 **Willamette Valley Wineries Association** | `robots.txt`（121 B）→ `sitemap.xml`（939 URL）／`/wineries-and-vineyards/` **HTTP 200・499,936 B・`morgen long` 0・`omni` 0** |
| 🏢 **LIVE Certified**（`livecertified.org/visit`） | **HTTP 200・638,872 B。`morgen` 0**／**陽性対照 `bethel` 17・`stoller` 8・`cristom` 4**／**陰性対照 `zzzqqnope` 0**<br>⚠️ **`livecertified.org/robots.txt` は HTTP 404 を 193 B の *独自 HTML エラーページ* で返す**（`User-agent:` を含まない）。**SPA シェル型の偽 robots とは別の類型**。`sitemap.xml` も HTTP 404（18,726 B） |
| 📄 **Internet Archive CDX** | **陽性対照 `anticaterra.com` 1,364 URL ／ 陰性対照 0 行**（→ §手順 0） |

### 🔴 到達できなかった系統（**not retrieved ≠ not registered**）

| 系統 | 結果 |
|---|---|
| 🔴 **USPTO 商標** | **`tmsearch.uspto.gov/api-v1-0-0/tmsearch/select`（POST）→ HTTP 405・`application/xml`・S3 の `MethodNotAllowed`**<br>**`tsdrapi.uspto.gov/ts/cd/casestatus/…` → HTTP 401 + 「API キーが必要」の平文**<br>🔴 **陽性対照を通せていない。商標について本書は肯定も否定もしない。** |
| 🔴 **USDA Organic INTEGRITY** | 🔴 **自前で実測して陽性対照が死んだ**: `?name=Morgen%20Long` → HTTP 200・**9,526 B**・`text/html`、`?name=Bergstrom` → HTTP 200・**9,561 B**・`text/html`。**どちらも Angular SPA シェル。バイト長がクエリで変動するだけで、成否を判別できない。**<br>🔴 **したがって有機認証について、本書は「認証あり」とも「認証なし」とも書かない。** |
| 🔴 **Oregon Wine Board（`oregonwine.org`）** | 🔴 **`sitemap_index.xml` → HTTP 403（5,396 B・Cloudflare）。**`robots.txt` 自体は正規（`User-agent:` を含む）。 |
| 🔴 **生産者自身のドメイン** | 🔴 **導出 3 経路が全閉鎖（§手順 0-b）。推測は行っていない。** |
| 🔴 **COLA のラベル画像** | 🔴 **`23348001000805` の詳細頁・申請書頁のいずれにも `publicViewImage.do?id=…` のリンクが 0 個。**<br>→ **`Willamette Valley` 併記（OAR 845-010-0923(6)）の実物確認ができていない。** |

### 🔴🔴 測定した罠 —— **COLA の plant registry 番号を TTB permittee list の `Permit_Number` に join してはならない**

🏛 **COLA `17088001000027`（2017-03-30）の申請書 第 2 欄は `BWN-OR-21127`、第 8 欄の申請人は `LINGUA FRANCA, LLC`（Salem）。**
🏛 **ところが TTB permittee list（2025-04 版）で `OR-W-21127` を引くと、`THE RENTON FAMILY VINEYARDS, LLC` / `L'Angolo Estate`（Newberg）が返る。**
🏛 **同じリストで `LINGUA FRANCA` を引くと `OR-W-21555 / TPWC, INC.` である。**
🔴 **同様に Morgen Long 自身も、COLA では `BWN-OR-21246`、permittee list では `OR-W-21265` と番号が違う。**

→ 🔴 **`BWN-OR-<n>` と `OR-W-<n>` は文字列としてよく似ているが、同一の鍵ではない。**
**素朴に join すると、2017 年の Morgen Long のラベルを *L'Angolo Estate* の下で取られたものと誤読する。**
**本書は「2017 年の申請人は Lingua Franca, LLC である」という *申請書に印字された名前* のみを採用し、番号の突合は使っていない。**

### ⚠️ 404 のサイズは成功の指標にならない（本セッションで 3 例）

| URL | 結果 |
|---|---|
| `ttb.gov/images/pdfs/foia/frl-wine-producer-and-blender.csv` | **HTTP 404・58,368 B・`text/html`** —— 拡張子 `.csv` に騙されない |
| `www.eolaamityhills.com/sitemap.xml` | **HTTP 404・150,554 B・`text/html`** |
| `livecertified.org/sitemap.xml` | **HTTP 404・18,726 B・`text/html`** |

🔴 **いずれも「大きい 404」。**判定は **HTTP status ＋ MIME ＋ 本文の特徴**で行い、バイト長では行っていない。

### ⚠️ 出典として採用しなかったもの

⚠️ **一般 web 検索は本生産者について雑誌・輸入元・小売のテキストを返す。**
🔴 **brief「official/primary sources only」により、本書はそれらを 1 文字も採用していない。**
**創業経緯・栽培・醸造・スタイル・畑の位置は、そこに書いてあるが、本書は書かない。**

---

## Confidence

reached_70: YES

**根拠（70% ＝「ソムリエが OBP の行について、嘘を 1 つも言わずに語れる」）**

| 節 | 状態 |
|---|---|
| **Identity** | ✅ **強い。**法人名・登記番号・登記日・TTB permit・plant registry・OLCC 免許・所在地・名義人が **3 系統でバイト一致** |
| **Overview** | ✅ **公的層のみで書けた**（シャルドネ専業・自社 bonded premises・COLA 36 件の全数） |
| **Location** | ✅ **ワイナリー所在は確定。**畑の正確な位置は ❓ だが、**AVA と法定 95% から所在 AVA は導出済み** |
| **Farming** | 🔴 **空。**⚠️ **ただし「調べていない」ではなく「陽性対照が通らないので主張しない」**と明示し、must-not-say に落とした |
| **Winemaking / Style** | 🔴 **空。**同上 |
| **Important Cuvées** | ✅ **強い。**COLA 36 件の全数から商品構成を復元し、**OBP の行を一意に同定**（物理ラベル確認タスク不要） |
| **Staff Notes** | ✅ **core 3 ＋ must-not-say 10 項目** |

🔴 **`Farming` / `Winemaking` / `Style` が空であるにもかかわらず YES と判定する理由:**
**OBP の行が「単一畑・単一品種・単一 AVA・単一ヴィンテージ」という、法定の意味だけで完全に説明しきれる型だからである。**
**ソムリエはこの行について、造り手（Seth Long）・畑名の法的重み（95%）・産地の入れ子構造（`Willamette Valley` 併記義務）・
専業性（白のみ 36 件）を、すべて公的層の裏づけつきで語れる。**
🔴 **そして語ってはならない領域が、10 項目の must-not-say で明示的に囲われている。**

---

## Open Questions

1. 🔴 **生産者自身の声に到達する経路が無い。**機関ディレクトリ 3 つ（CM 55 / EAH 44 / WVWA）に掲載が無く、
   COLA のメール欄が空で、Oregon Wine Board が Cloudflare。**ドメインが導出できれば `Farming` / `Winemaking` / `Style` の 3 節が一気に埋まる。**
   → **Akio がドメインを 1 つ教えてくれれば、RDAP × 登記名義の突合で真正性を閉じられる。**
2. 🔴 **`X Omni Vineyard` の実体が未確定。**所在・面積・所有者・植栽年・自社所有か契約か。
   🏛 Oregon SoS に `X OMNI` の登記は 0、機関ディレクトリにも 0。**畑は不動産であって登記事業体ではないため、この経路では原理的に出ない。**
3. ⚠️ **`Willamette Valley` 併記（OAR 845-010-0923(6)）の実物確認ができていない。**
   COLA にラベル画像が添付されておらず、規則の要求は確認したが**このラベルが従っているかは未検証**。
   → **物理ボトルが手元にあれば裏ラベルで 5 秒で確定する。**（⚠️ これは行の同定タスクではなく、法令適合の確認タスク）
4. 🔴 **2023-12-15 の COLA が 2023 ヴィンテージのものか未確定。**COLA にヴィンテージ欄が無く、
   ヴィンテージは再承認なしに変更できる（TTB の Allowable Revisions）。**2022-11-08 と 2023-12-15 の 2 件のどちらが $435 の瓶に対応するかは決められない。**
5. ⚠️ **2017 年の Lingua Franca 名義の 5 件が意味する関係が未確定。**
   custom crush か alternating proprietorship か雇用か。**公的層は premises の共有しか示さない。**
6. 🔴 **canonical にオレゴンの語彙が無い。**昇格時に `region: Oregon` を新設する必要があり、
   `subregion` が単一文字列のため `Willamette Valley` と `Eola-Amity Hills` を同時に保持できない。**設計判断が要る。**
7. 🔴 **USPTO と USDA Organic INTEGRITY の 2 系統が本セッションで通らなかった。**
   前者が通れば商標の出願日から「ブランドとしての開始時期」が、後者が通れば有機認証の有無が確定する。
