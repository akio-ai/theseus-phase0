# Opus One

> **Research Layer / status: `research_in_progress` / published: false / canonical 既存（昇格作業は未実施）**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Opus One"` のレコードは 1 件ある（id `opus-one`）。本件は `hit` である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層** 🔴 **本ドシエではこの層は空である。**`opusonewinery.com` の ToS が自動取得と再掲を禁じているため取得しなかった（`CDX-45`）。→ §Sources
> `📄` **同一ドメインの Internet Archive 復元** 🔴 **同じ理由で使用していない（アーカイブは同一コンテンツである）。**
> `🏛` **公的登録・法令**（TTB 公開 COLA レジストリ ＝ TTB F 5100.31 と添付ラベル画像 ／ eCFR 27 CFR Part 4・Part 9 ／ フランス INSEE/RNE `recherche-entreprises.api.gouv.fr`）
> `🏢` **上場親会社・機関発行者**（SEC EDGAR: The Robert Mondavi Corporation 10-K/8-K、Constellation Brands, Inc. 10-K Exhibit 21.1・8-K）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:e9a6016014` ＝ inventory line 1290）
>
> ---
>
> 🔴 **① 本件は本シリーズで稀な「造り手の署名層を 1 行も使わずに 70% を超えた」ドシエである。**
> 🔴 **`opusonewinery.com` は `robots.txt` が全許可（`User-agent: *` / `Disallow:` 空 / `Crawl-delay: 10`）だが、ToS が `You may not use any automated or manual process to capture any content of the Website including, without limitation, by use of a bot, spider, or scraper` と書く。`CDX-45` の発火であり、**本バッチで 3 バッチ連続**である。本文頁は 1 つも取得していない。**
> 🔴 **代わりに **🏛 TTB COLA レジストリ**（ラベル実物画像 3 枚を実体取得）と **🏢 SEC EDGAR**（Robert Mondavi Corp の 10-K、Constellation Brands の Exhibit 21.1 と 8-K）で埋めた。この 2 層は造り手サイトより**強い**証拠である —— ラベルは偽証罪の下で TTB に提出された実物であり、10-K は監査済みの開示である。**
>
> 🔴 **② `_parts.label = null` は `absent` である。ラベル 2 枚の実読と TTB 第 6・7 欄の対照で決着した。**
> 🔴 **🏛 グラン・ヴァンのフロントラベル（COLA `23159001000663`、`BW-CA-5594`、実体取得済み JPEG 376×537 相当の原寸画像）に刷られているのは上から `2017` → `OPUS ONE` → `A NAPA VALLEY / RED WINE / VIN ROUGE / DE NAPA VALLEY` → `PRODUCED AND BOTTLED BY / PRODUIT ET EMBOUTEILLÉ PAR` → **Robert Mondavi と Baron Philippe de Rothschild の 2 つの署名** → `OPUS ONE / OAKVILLE, CALIFORNIA, USA / WINE PRODUCT OF USA` → `750 ml / alc 14.0% vol` である。**🔴 **キュヴェ行は存在しない。**
> 🔴 **🏛 セカンドの `Overture`（COLA `16168001000304`、同一 `BW-CA-5594`、実体取得済み）は `OVERTURE` → `A NAPA VALLEY / RED WINE / VIN ROUGE / DE NAPA VALLEY` → `PRODUCED AND BOTTLED BY … OPUS ONE, OAKVILLE, CA, USA` → `750 ml / 14.5% alc./vol.` の**完全に同一のテンプレート**である。違うのは最上段の 1 語だけである。**
> 🔴 **すなわちこの造り手は「同じラベルにキュヴェ名を足す」方式を採らない。ワインを分けるのは**最上段の固有名**であり、キュヴェを刷る欄が設計上存在しない。→ `absent`。**
> 🔴 **TTB 側の欄でも同じ結論が出る。蔵自身の申請では第 6 欄 `BRAND NAME` が `OPUS ONE` / `OVERTURE` と**別々のブランド**として立ち、第 7 欄 `FANCIFUL NAME`（キュヴェ名に相当する欄）は**両方とも空**である。**
>
> 🔴 **③ ただし `producer` 欄の過積載（Batch 21 の `producer_carried`）は本件にも成立する —— しかも canonical 側で 77 件の実測母数が取れた。**
> 🔍 **canonical 928 件のうち `producer == name` であるレコードは実測 **77 件**。うち 73 件がフランス（ボルドーのシャトー群）で、**USA は 4 件しかない**（`opus-one` / `quintessa` / `promontory` / `harlan-estate`）。**
> 🔴 **Batch 21 が Rieussec で「ボルドー型の病」として記述した形は、ボルドー特有ではない。Napa のアイコン生産者にも同型で存在し、canonical はそれを 4 件持っている。→ §Canonical Conflict ③**
>
> 🔴 **④ 🏢 SEC で所有と法人形態が閉じた。ただし**現在形の開示は矛盾している**。**
> 🏢 **Robert Mondavi Corp 10-K（FY2004）: `The Opus One joint venture is a general partnership, of which the Company has a 50% general partnership interest.` ／ 同 Exhibit 索引 `Third Restatement of Joint Venture Agreement of Opus One dated January 1, 1991, between Robert Mondavi Investments and B.Ph.R. (California), Inc.`**
> 🏢 **Constellation Brands 10-K Exhibit 21.1（FY2021、`As of March 1, 2021`）: `Opus One Winery LLC` / `Delaware` / 脚注 `1` ＝ `Less than wholly-owned entity that is an equity investment of the registrant; financial results of this entity are not consolidated with those of the registrant.`**
> 🔴 ⚠️ **ところが FY2022・FY2023・FY2024・FY2025・FY2026 の Exhibit 21.1 には `Opus One` が **1 件も出てこない**（`Robert Mondavi Investments / California` は 5 年とも残っている）。実測。**
> 🔴 **一方 2026-02-12 の 8-K Exhibit 10.2 は `Opus One Winery LLC (the "Joint Venture")` の `board of managers` と `Mondavi Director (as defined in the Limited Liability Agreement of the Joint Venture)` を現在形で書いている。**🔴 **すなわち JV は 2026 年 2 月時点で存在する。Exhibit 21.1 からの消失は「売却」ではなく「重要性基準による省略」の可能性が高いが、**断定しない**。→ §Canonical Conflict ④**
>
> 🔴 **⑤ ラベルのアペラシオンは `NAPA VALLEY` である。`Oakville` はラベルに**アペラシオンとしては刷られていない**。**
> 🏛 **COLA 第 11 欄（または第 14 欄）`WINE APPELLATION (If on label)` は、検分した 6 件**すべて**で `NAPA VALLEY` である。ラベル実物でも `A NAPA VALLEY / RED WINE`。**
> 🔴 **`OAKVILLE` が出てくるのは瓶詰め者住所（`OPUS ONE / OAKVILLE, CALIFORNIA, USA`）の 1 箇所だけである。**
> ⚠️ 🔍 **ところが canonical `opus-one` の `subregion` は `Napa Valley — Oakville` である。両立はする（蔵は Oakville にある）が、**ラベルの主張とは別の軸**である。卓上で「オークヴィル AVA のワインです」と言ってはならない。→ §Staff Notes ⚠️ ③**
>
> 🔴 **⑥ `Proprietary Blend` はラベルに存在しない。メニュー側のカテゴリ語である（Colgin ドシエの既存所見を実測で延長した）。**
> 🏛 **蔵自身の COLA 第 10 欄 `GRAPE VARIETAL(S) (Wine Only)` は `23159001000663`（Opus One 2017）も `16168001000304`（Overture 2016）も `N/A` である。**
> 🔴 **ラベルの class/type 行は `RED WINE` の 2 語であって、`Proprietary Blend` でも品種名でもない。**
> 🔍 **`research/producers/colgin.md` が記録した「`Proprietary Blend` はこのメニュー全体で 12 行・8 生産者」を本 run で再実測して確認した —— 12 行・8 生産者（Colgin / Dominus / Harlan / Hudson / Joseph Phelps / Mayacamas / Opus One / Ridge）。数字は一致する。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ 🔴 **① `opusonewinery.com` の本文頁を 1 つも取得していない（`CDX-45`）。**結果として **`✅` 層がゼロ**であり、Farming（栽培実務）・Winemaking（発酵・樽）・Style（官能）・2022 年の作柄記述は造り手の言葉では書けていない。**
> ⚠️ 🔴 **ただし `sitemap_index.xml` / `page-sitemap.xml` / `oow_products-sitemap.xml` は ToS を読む**前**に curl で取得してしまった。本書はそこから URL の存在（＝ slug）だけを使い、頁本文は一切引用していない。この順序の誤りを隠さず記録する。**
> ⚠️ 🔴 **② `bpdr.com`（Baron Philippe de Rothschild SA）は `robots.txt` が `User-agent: ClaudeBot` に対し `Disallow: /` を明示している。取得しなかった。フランス側は 🏛 企業登録のみで書いた。**
> ⚠️ **③ 2022 ヴィンテージ固有の分析値（度数・セパージュ比率・収穫日・樽熟月数）はどこからも取れていない。近接ヴィンテージ（2017 の `alc 14.0% vol` 等）を 2022 に代入していない。**
> ⚠️ **④ 面積 100 ha・To Kalon 地区・樽熟 17 か月・新樽 100%・創業 1979 年は、いずれも 🔍 canonical の散文にあるだけで、本 run では**一次資料で裏が取れていない**。→ §Staff Notes ⚠️ ②**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Opus One`**（`producer_heading` / `producer_or_brand`）＋ `classification_text: "Napa Valley Proprietary Blend"` ＋ `vintage_text: "2022"` ＋ `ignored_trailing_numeric: "1370"`。**`product_name` は空文字列** |
| 🔴 **ラベル実物の文字列（🏛 TTB 提出物）** | 🔴 **グラン・ヴァン（COLA `23159001000663`）:**<br>**`2017` ／ `OPUS ONE` ／ `A NAPA VALLEY` `RED WINE` `VIN ROUGE` `DE NAPA VALLEY` ／ `PRODUCED AND BOTTLED BY` `PRODUIT ET EMBOUTEILLÉ PAR` ／ 署名 `ROBERT MONDAVI`・`BARON PHILIPPE DE ROTHSCHILD` ／ `OPUS ONE` `OAKVILLE, CALIFORNIA, USA` `WINE PRODUCT OF USA` `PRODUIT DES ÉTATS-UNIS` ／ `750 ml` `alc 14.0% vol` ／ `© OPUS ONE 2019 L260819`**<br>🔴 **セカンド（COLA `16168001000304`）:**<br>**`OVERTURE` ／ `A NAPA VALLEY` `RED WINE` `VIN ROUGE` `DE NAPA VALLEY` ／ `PRODUCED AND BOTTLED BY` `PRODUIT ET EMBOUTEILLÉ PAR` ／ `OPUS ONE, OAKVILLE, CA, USA` `WINE PRODUCT OF USA` ／ `750 ml` `14.5% alc./vol.`**<br>🔴 **どちらにもキュヴェ行が無い。ヴィンテージ行はグラン・ヴァンにだけ在る** |
| 🔴 **醸造所（🏛 TTB 公的登録）** | 🔴 🏛 **`OPUS ONE WINERY, OPUS ONE WINERY LLC`**<br>🏛 **Plant Registry / Basic Permit No. **`BW-CA-5594`**（`BW` ＝ Bonded Winery）**<br>🏛 **`7900 ST. HELENA HWY, OAKVILLE, CA 94562`**<br>🏛 **第 8 欄の `(Used on label)` は `OPUS ONE`**<br>🏛 **`3. SOURCE OF PRODUCT` ＝ `Domestic`** |
| 🔴 **法人形態の変遷（🏢 SEC）** | 🏢 **1991-01-01 時点 ＝ **general partnership**。`Third Restatement of Joint Venture Agreement of Opus One dated January 1, 1991, between **Robert Mondavi Investments** and **B.Ph.R. (California), Inc.**`（RMC 10-K Exhibit 索引）**<br>🏢 **FY2004 10-K 注記 5: `The Opus One joint venture is a general partnership, of which the Company has a 50% general partnership interest.`**<br>🏢 **FY2021 Constellation Exhibit 21.1: **`Opus One Winery LLC` / `Delaware`**、脚注 1（equity investment・非連結）**<br>⚠️ **general partnership → Delaware LLC への転換の**時期を述べる資料には到達していない**** |
| 🔴 **米国側パートナー（🏢 SEC）** | 🏢 **`Robert Mondavi Investments`（California）。Constellation の Exhibit 21.1 に FY2021〜FY2026 の**全年**で記載がある（実測）** |
| 🔴 **フランス側パートナー（🏛 仏企業登録）** | 🏛 **`BARON PHILIPPE DE ROTHSCHILD SA` / SIREN **`459202644`** / `nature_juridique 5599`（SA à conseil d'administration）/ NAF `11.02B`（ブドウ酒製造）**<br>🏛 **siège `10 RUE DE GRASSI 33250 PAUILLAC` / SIRET `45920264400017` / `date_creation 1959-01-01` / `etat_administratif: A` / `categorie_entreprise: ETI` / `nombre_etablissements: 16`**<br>🏛 **`Président du conseil d'administration et directeur général` = `SEREYS DE ROTHSCHILD PHILIPPE JACQUES PAUL`（1963）／ `Vice-Président` = `DELARUE CARON DE BEAUMARCHAIS DE ROTHSCHILD JULIEN GABRIEL`（1971）／ `Administrateur` に `SEREYS DE ROTHSCHILD CAMILLE BEATRICE`（1961）**<br>🏛 **Commissaire aux comptes = `PRICEWATERHOUSECOOPERS AUDIT`**<br>🔴 **米国側 SEC 文書が言う `B.Ph.R. (California), Inc.` はこの SA の米国ヴィークルと読めるが、**両者を結ぶ登録上の証拠には到達していない**。断定しない** |
| **canonical id** | 🔍 **`opus-one`（1 件・hit）**（§Canonical Conflict） |
| **store 層 shell** | 🔍 🔴 **`rs:pro:bc9423fba9b1056c`（product）／ `rs:rel:b263f8b197921f0c`（release）の **2 段のみ**。**producer 段の shell が存在しない**（§Canonical Conflict ⑤）。2 者とも `canonical: {"producer_id": "producer:opus-one"}`、`identity_basis: source_exact`、`source_lines` は 1290 の 1 本のみ** |
| **ドメイン** | 🔴 **`www.opusonewinery.com`（WordPress + Yoast SEO）。**⚠️ **ToS により本文を取得していない（`CDX-45`）** |

### 🔴 🏢 所有連鎖 —— **SEC 開示で 2 系統に分かれ、片方が 2022 年以降に開示から消える**

🏢 **合弁の両側を、それぞれの側の一次開示で取った:**

| 側 | 主体 | 出典層 | 現在形の確認 |
|---|---|---|---|
| **米国** | 🔴 **Constellation Brands, Inc.（NYSE: STZ、CIK `0000016918`）**。2004-11-03 に The Robert Mondavi Corporation（NASDAQ: MOND）との合併契約を締結（$1.36 billion）し、Mondavi のポートフォリオを承継した | 🏢 **8-K `0000898822-04-001038` Ex-99.2** | 🔴 ⚠️ **Exhibit 21.1 では FY2021 を最後に `Opus One Winery LLC` が消える。しかし 2026-02-12 8-K Ex-10.2 が JV の存在を現在形で書く** |
| **フランス** | 🔴 **Baron Philippe de Rothschild SA（Pauillac）** | 🏛 **仏企業登録 SIREN 459202644**（🏢 自社サイトは `robots.txt` の `ClaudeBot: Disallow` により未取得） | 🏛 **`etat_administratif: A`（活動中）、2023 年基準の従業員区分あり** |

🔴 **持分は 🏢 SEC が明示している —— `50% general partnership interest`（RMC 10-K FY2004 注記 5）。Rieussec で「持分は登録が公表しない」と書いたのと対照的に、**本件は上場企業の開示なので持分が数字で取れる**。これが 🏢 institutional 層を追った最大の見返りである。**

🏢 **FY2004 時点の JV 投資簿価（RMC 側 50% 分、単位千ドル）: `Opus One (50%) …… $12,763`（2004-06-30）／ `$10,695`（2003-06-30）。**
🏢 **FY2001: `Opus One (50%) …… $13,671`（2001-06-30）／ `$12,360`（2000-06-30）。**
⚠️ **これは Mondavi 側の**持分法投資簿価**であって、Opus One 単体の売上でも資産でもない。数字を「Opus One の規模」として語らないこと。**

🏢 **2026-02-12 8-K Exhibit 10.2（Transition Agreement、Constellation Brands と `William A. Newlands` — 前 CEO）:**
🏢 **`Consultant shall continue to serve as a member of the board of managers (the "Joint Venture Board") of Opus One Winery LLC (the "Joint Venture")`**
🏢 **`Consultant agrees to execute and deliver an irrevocable proxy in favor of another Mondavi Director (as defined in the Limited Liability Agreement of the Joint Venture)`**
🔴 **`Mondavi Director` という定義語が 2026 年の契約書に生きている。すなわち LLC の運営文書は今も「Mondavi 側の取締役」と「もう一方」を分けて数えている。50/50 の統治構造が形として残っていることの、2026 年時点の institutional な証拠である。**

### ⚠️ 🔴 同名・近名（`CDX-43`）—— **`Opus` は米国の酒類ブランド名として繰り返し使われている**

🏛 **TTB COLA レジストリをブランド名 `OPUS%`（ワイルドカード）で 2011-08-09〜2026-08-08 の 15 年で引くと **80 件**。先頭 20 件のブランド名内訳（実測）:**

| ブランド | 件数 | 判定 |
|---|---|---|
| 🔴 **`OPUS ONE`** | **7** | 🔴 **本ドシエの対象を含む** |
| ❌ **`OPUS`** | **2** | ❌ **別ブランド** |
| ❌ **`OPUS ESPRESSO AND WINE BAR`**（`BW-NY-790`、ROSE WINE） | **1** | ❌ **ニューヨーク州の別の bonded winery** |
| ❌ **`OPUS VERT`** | **1** | ❌ **別ブランド** |
| ⚠️ **`RHAPSODY IN RED`**（`BW-WA-185`、**Fanciful Name = `OPUS I`**） | **1** | ⚠️ **ワシントン州の蔵が `OPUS I` を fanciful name に使っている。ブランド名検索では捕まらないが fanciful 検索では混じる** |
| ❌ **`ALTA ALELLA` / `PAGO DE CIRSUS` / `CHATEA MALIJAY` / `LEGUILLETTE-ROMELOT` / `CHATEAU DE QUINCAY` / `4 HANDS BREWING COMPANY`** | **各 1** | ❌ **`opus` を含む別語で引っかかったもの** |

🔴 **`OPUS ONE` 30 件（ブランド名完全一致・15 年）のうち、蔵自身の `BW-CA-5594` は **3 件だけ**である。残り 27 件は州別の輸入業者・卸（`CA-I-*` / `NY-I-*` / `FL-I-*` / `TX-I-*` / `GA-I-*` / `DC-I-*` / `IL-I-*` / `NC-I-*` / `WA-I-*`）が申請したものである。**
🔴 **COLA の申請者は蔵とは限らない。「COLA が誰の名前で出ているか」を見ずに件数を数えると、生産者の実態を誤る。**

---

## Overview

🏛 🔴 **Opus One は、米国カリフォルニア州ナパ郡オークヴィル（`7900 St. Helena Hwy, Oakville, CA 94562`）に所在する認可醸造所 `BW-CA-5594` を営む `OPUS ONE WINERY LLC` が造る、AVA `Napa Valley` を名乗る赤ワインである。**

🏢 🔴 **その法的な骨格は「合弁」である。米国側は The Robert Mondavi Corporation（2004 年末以降は Constellation Brands, Inc. がこれを承継）、フランス側は Château Mouton Rothschild の Baron Philippe de Rothschild 側であり、Mondavi 側の持分は 🏢 SEC 開示で **50%** と明記されている。**

🔴 **この「二人で 1 本を造る」という構造は、ラベルそのものに刷られている —— フロントラベルの中央には Robert Mondavi と Baron Philippe de Rothschild の**2 つの横顔が重なった意匠**と、**2 つの直筆署名**があり、その下にそれぞれの名が活字で添えられる。🏛 これは TTB に提出された実物ラベルで確認した。**

🏛 **ラベルが名乗るのは `A NAPA VALLEY / RED WINE` である。品種名も「Proprietary Blend」もラベルには無い。蔵自身の COLA 第 10 欄 `GRAPE VARIETAL(S)` は `N/A` である。**

🔍 **THÉSEUS における状態は「canonical にレコードが在り、matcher も producer id を持ち、shell も立っている」——つまり Rieussec（absent everywhere）とは正反対の、**上から下まで揃っている**側の例である。欠けているのは producer 段の shell と、キュヴェ／ヴィンテージの解決だけである。**

---

## History

⚠️ 🔴 **本節は薄い。理由は「歴史が無い」からではなく、**造り手の沿革頁を ToS のため取得していない**からである（`CDX-45`）。以下は 🏢 SEC 開示と 🏛 公的登録だけで組んだ、日付が確実な骨格である。第三者の歴史記述は採用していない（Wikipedia は使用していない）。**

- 🏛 **1959-01-01 —— フランス側パートナー `BARON PHILIPPE DE ROTHSCHILD SA`（SIREN `459202644`）の `date_creation`。**⚠️ **これは仏企業登録上の日付であり、家業の開始年ではない。**
- 🔴 🏢 **1991-01-01 —— `Third Restatement of Joint Venture Agreement of Opus One` の日付（RMC 10-K Exhibit 10.28）。当事者は `Robert Mondavi Investments` と `B.Ph.R. (California), Inc.`。**🔴 **「第 3 次改訂」であるから、原契約はこれより前に存在する。**⚠️ **原契約の年は本 run では取れていない。**
- 🏢 **1993-04-23 —— RMC の Form S-1 登録届出書（Exhibit 10.28 の incorporation by reference 元）。すなわち Opus One の JV 契約は Mondavi の株式公開時から開示物であった。**
- 🏢 **FY1999〜FY2004 —— Mondavi の 10-K は毎年 Opus One を持分法投資（50%）として計上している。`EQUITY IN NET INCOME OF JOINT VENTURES … increased by 44.0% due mainly to improved income from Opus One`（FY2001）など。**
- 🔴 🏢 **2004-11-03 —— Constellation Brands と The Robert Mondavi Corporation が合併契約に調印。`$1.36 billion`。プレスリリースは `The company also produces Opus One, in partnership with the Baroness Philippine de Rothschild of Chateau Mouton Rothschild of Bordeaux, France` と書く。**
- 🏢 **2005-11-18 —— Constellation のプレスリリースのブランド列挙に `Opus One` が入る（`… Robert Mondavi Winery brands and Opus One.`）。承継が完了している。**
- 🔴 🏢 **FY2012〜FY2021 —— Constellation の 10-K Exhibit 21.1 に `Opus One Winery LLC / Delaware` が継続的に記載される（2012・2013・2014・2015・2020・2021 を実測）。**
- 🔴 ⚠️ **FY2022（`As of March 1, 2022`）以降 —— Exhibit 21.1 から `Opus One` が消える。FY2023・FY2024・FY2025・FY2026 も同様（5 年連続、実測）。**⚠️ **理由は開示されていない。**
- 🔴 🏢 **2026-02-10 —— Constellation の Transition Agreement が `Opus One Winery LLC` を `the Joint Venture` として現在形で扱い、退任 CEO `William A. Newlands` が `Mondavi Director` として `board of managers` に留任することを定める。**

⚠️ 🔴 **canonical の散文は `1979年、ロバート・モンダヴィ（Napa）とフィリップ・ド・ロスチャイルド男爵（Mouton Rothschild）が… 設立` と書き、`chateau-mouton-rothschild` 側の `obp_note` も `Opus One（カリフォルニア、1979年〜）` と書く。**🔴 **本 run はこの 1979 年を**一次資料で確認できていない**。SEC の Exhibit 索引が示すのは「1991 年時点で第 3 次改訂だった」ことだけである。→ §Open Questions 1**

---

## Location

### 🏛 27 CFR Part 9 —— **AVA の法令定義を 2 本とも本文で確認した**

🔴 **`D-2026-08-08-03`（本文で名称を読む）の米国版として、eCFR の renderer API から section 単位で落とし、本文の見出しを 1 本ずつ読んだ。§ 9.51 は誤って引いた別 AVA（Isle St. George, Ohio）であり、本文を読んで落とした。**

| 条 | 本文冒頭の AVA 名 | 採否 |
|---|---|---|
| 🔴 **`27 CFR § 9.23`** | 🔴 **`§ 9.23 Napa Valley. (a) Name. The name of the viticultural area described in this section is "Napa Valley."`** | 🔴 **採用** |
| 🔴 **`27 CFR § 9.134`** | 🔴 **`§ 9.134 Oakville. (a) Name. The name of the viticultural area described in this section is "Oakville."`** | 🔴 **採用（参考）** |
| 🔴 ❌ **`27 CFR § 9.51`** | 🔴 ❌ **`§ 9.51 Isle St. George.`（オハイオ州 North Bass Island）** | 🔴 ❌ **別 AVA。不採用** |

### 🏛 § 9.23 Napa Valley —— **このボトルが名乗る AVA**

🏛 **`(c) Boundaries. The Napa Valley viticultural area is located within Napa County, California.` 境界は `Napa County-Lake County line` / `Putah Creek and the western and southern shores of Lake Berryessa` / `Napa County-Solano County line` / `Napa County-Sonoma County line` の 4 本で閉じる。**
🏛 **典拠: `T.D. ATF-79, 46 FR 9063, Jan. 28, 1981, as amended by T.D. ATF-201, 50 FR 12533, Mar. 29, 1985`。**
🔴 **すなわち Napa Valley AVA は「ナパ郡の郡界そのもの」で定義されている。ナパ郡内であれば地区を問わず名乗れる。**

### 🏛 § 9.134 Oakville —— **蔵の住所地の AVA。ただしラベルは名乗っていない**

🏛 **`(c) Boundary. The Oakville viticultural area is located in Napa County in the State of California.` 起点は `the point where the county road known as the Silverado Trail intersects Skellenger Lane`。**
🔴 🏛 **境界記述の中に `a point which is approximately 435 feet north of the centerline of the entry road to Robert Mondavi Winery (shown on the map)` という一節がある。**🔴 **すなわち Oakville AVA の法令境界は、Robert Mondavi Winery の進入路を目印に引かれている。Opus One の米国側パートナーの本拠が、AVA の法文そのものに現れている。**
🔴 **ただし —— 🏛 COLA 第 11/14 欄は検分した 6 件すべてで `NAPA VALLEY` であり、ラベル実物も `A NAPA VALLEY`。**Oakville は名乗られていない**。**
⚠️ **本ドシエは「Opus One の畑がどの AVA にあるか」を主張しない。確認できたのは「**醸造所の住所が Oakville である**」（🏛 TTB 第 8 欄）ことだけである。畑の所在を述べる一次資料には到達していない（造り手サイト未取得のため）。**

### 🏛 27 CFR Part 4 —— **ラベルの 3 つの表示に効く規定**

| 表示 | 🏛 規定 | 効果 |
|---|---|---|
| 🔴 **`A NAPA VALLEY`（AVA アペラシオン）** | 🔴 **`§ 4.25(e)(3)`: `A wine may be labeled with a viticultural area appellation if: … (ii) Not less than **85 percent** of the wine is derived from grapes grown within the boundaries of the viticultural area; … (iv) In the case of American wine, it has been fully finished within the State … within which the labeled viticultural area is located`** | 🔴 **`Napa Valley` を刷る以上、ナパ郡産ブドウ 85% 以上・カリフォルニア州内で完全仕上げ、が法的に保証される** |
| 🔴 **`2017`（ヴィンテージ）** | 🔴 **`§ 4.27(a)(1)`: `If an American or imported wine is labeled with a viticultural area appellation of origin …, at least **95 percent** of the wine must have been derived from grapes harvested in the labeled calendar year`**<br>🏛 **同 `(a)`: `The wine must be labeled with an appellation of origin.`** | 🔴 **`2022` と刷るなら 2022 年収穫が 95% 以上。OBP の `2022` は法的にこの水準を意味する** |
| 🔴 **品種名が**無い**こと** | 🏛 **`§ 4.23(b)`: `the name of a single grape variety may be used as the type designation if not less than **75 percent** of the wine is derived from grapes of that variety`**<br>🏛 **`§ 4.23(d)`: 2 品種以上を型名にするには `All of the grapes used to make the wine are of the labeled varieties` かつ `The percentage of the wine derived from each variety is shown on the label`** | 🔴 **蔵は品種名を刷らない道を選んでいる（第 10 欄 `N/A`）。したがって `§ 4.23` の 75% 制約も比率表示義務もこのラベルには掛からない。**🔴 **「Proprietary Blend」はこの「品種名を刷らない」という選択の**業界的な呼び名**であって、法令上の class/type ではない** |

🔴 **ラベルの class/type 行は `RED WINE` である。🏛 COLA の `CLASS/TYPE DESCRIPTION` 欄も `TABLE RED WINE`（コード 80）が正である。**
⚠️ 🔴 **ただし COLA の class/type コードは信用できない —— 蔵自身の `16258001000415`（Opus One）と `16168001000304`（Overture）は、どちらも辛口の赤であるのに **`88 DESSERT /PORT/SHERRY/(COOKING) WINE`** に分類されている。30 件中の相当数が同じコードである。→ §Canonical Conflict ⑥（工学的所見）**

---

## Farming

🔴 ⚠️ **本節は本ドシエで最も薄い。造り手の栽培記述を ToS により取得していないためである（`CDX-45`）。**

🔴 **本 run が確認できた栽培関連の事実は、以下の 3 点だけである:**

1. 🏛 **AVA `Napa Valley` を刷っている以上、`§ 4.25(e)(3)(ii)` によりブドウの **85% 以上がナパ郡内産**である。これは法令が保証する下限である。**
2. 🏛 **`§ 4.27(a)(1)` により、`2022` を刷るなら **95% 以上が 2022 年収穫**である。**
3. 🏛 **蔵は `BW-CA-5594` という **bonded winery**（自家醸造所）の免許で申請しており、`3. SOURCE OF PRODUCT` は `Domestic` である。すなわち自ら醸造している。**

🔴 ⚠️ **有機・バイオダイナミック・サステナブルの各認証について、本 run は **何も確認していない**。**
🔴 **米国には Agence Bio や HVE annuaire に相当する、生産者単位で機械的に引ける公的認証レジストリが本 run の射程に無かった。USDA Organic Integrity Database・Napa Green・California Certified Organic Farmers（CCOF）のいずれも照会していない。**
🔴 **したがって「オーガニックである」とも「オーガミックでない」とも言ってはならない。これは Rieussec と同じ扱いだが、あちらは**登録を引いた上での不在**であり、こちらは**引いていないだけ**である。性質が違う。→ §Open Questions 4 / §Staff Notes ⚠️ ⑤**

⚠️ 🔍 **canonical の散文は `Oakvilleの東側、ナパ・トー・カロン地区に位置する100haの自家畑` と書く。本 run はこれを**確認していない**。`To Kalon` は 🏛 27 CFR Part 9 の AVA 名ではなく（AVA は `Oakville`）、canonical 内では `Beckstoffer To Kalon` として Schrader・Maybach の単一畑名に現れる語である（🔍 実測 3 件）。同じ語が「地区」と「特定の畑」の 2 通りに使われている。丸めない。**

---

## Winemaking

⚠️ 🔴 **造り手の醸造記述は取得していない（`CDX-45`）。以下は 🏛 TTB 提出物から機械的に読めるものだけである。数字を「Opus One の造り」として一般化しないこと。**

| 項目 | 🏛 出典と値 |
|---|---|
| 🔴 **アルコール度数（グラン・ヴァン 2017）** | 🔴 **ラベル実読 `alc 14.0% vol`（COLA `23159001000663`）** |
| 🔴 **アルコール度数（Overture、2016 年申請）** | 🔴 **ラベル実読 `14.5% alc./vol.`／COLA 第 13 欄 `14.5`（`16168001000304`）** |
| **容量** | 🏛 **第 12 欄 `750 MILLILITERS`。ラベルにも `750 ml`** |
| 🔴 **品種構成（ただし Overture の申請書）** | 🔴 🏛 **COLA `18263001000023` 第 10 欄 `GRAPE VARIETAL(S)`: **`CABERNET SAUVIGNON, CABERNET FRANC, MERLOT, PETIT VERDOT, MALBEC`**。**⚠️ **これは輸入業者 `JJ BUCKLEY, LLC`（`CA-I-16655`）が Overture について申告したものであり、**蔵の申告ではない**し、グラン・ヴァンのものでもない。**🔴 **蔵自身の申請では第 10 欄は `N/A` である** |
| 🔴 **瓶の刻印** | 🔴 🏛 **第 19 欄（ラベルに無い刻印の申告）: `OPUS ONE BLOWN INTO CONTAINER, OPUS BLOWN INTO CONTAINER`。すなわちボトルのガラス自体に `OPUS ONE` と `OPUS` が型押しされている** |
| ⚠️ **発酵・樽・熟成期間** | 🔴 **取れていない。**⚠️ 🔍 **canonical の散文は `樽熟成17ヶ月、新樽100%` と書くが、本 run は一次資料で確認していない。代用も外挿もしていない** |

🔴 **1 件だけ、蔵の生産規模に触れる 🏛 記述がある —— COLA `23159001000663` の `QUALIFICATIONS` 欄:**
🏛 **`This certificate is operative for the release of not more than the following number of bottle cases/ kegs. (10,604 6-bottle cases )`**
⚠️ 🔴 **これは「この use-up 承認の下で放出できる上限」であって、年産でも生産量でもない。同欄には `NO MORE USE-UPS WILL BE GRANTED.` ／ `This use-up authorizes the depletion of product and labels that are currently in existence as of the date the use-up was requested. No additional product may be made and no additional labels may be printed.` とある。**年産として引用してはならない。****

⚠️ 🔴 **同 COLA には `Other (if a product is exported and reimported it needs to read "re imported by Name city and state")` という条件が付く。実際、2026 年の COLA `26008001000157`（`WINE CELLARS LTD.`, Somers NY）の添付画像 3 枚のうち 1 枚は `REIMPORTED SOMERS.png` である。**
🔴 **さらに 2015 年の COLA `15012001000291`（`NY-I-15547`）は Origin コードが **`51 FRANCE`** になっている。カリフォルニアのワインに France の産地コードが付いている。**
→ 🔴 **すなわち Opus One のボトルには「一度輸出され、米国に再輸入されて流通する」経路が実在する。米国の店で買う 1 本が必ずしも蔵から直に来ているとは限らない。→ §Open Questions 5**

---

## Style

🔴 **本節は空に近い。造り手の官能記述を ToS により取得していないためである。第三者の評点・評言は本プロジェクトの規律により一切採用しない。**

🔴 **本 run が言えるのは、ラベルが自らを何と呼んでいるかだけである:**
🏛 **`A NAPA VALLEY / RED WINE / VIN ROUGE / DE NAPA VALLEY` —— 英仏 2 言語併記の「ナパ・ヴァレーの赤ワイン」。**
🔴 **品種名も、樹齢も、畑名も、味わいの語も、ラベルには 1 語も無い。この「何も言わない」ラベルは、造り手の意図的な選択である（🏛 第 10 欄 `N/A`）。**

⚠️ 🔍 **canonical は `カシス、ブラックベリー、シダー、グラファイト、エスプレッソ、東洋スパイス、ヴァニラのレイヤー` という tasting を持つが、本 run は出典を確認していない。卓上でこれを「蔵の言葉」として引いてはならない。**

⚠️ 🔴 **2022 年ヴィンテージの官能記述は、本 run のどの層にも存在しない。近接ヴィンテージで代用していない。**

---

## Important Cuvées

### 🏛 蔵のレンジ —— **TTB のブランド欄で 2 本。両方とも `BW-CA-5594` から出ている**

| ワイン | 🏛 COLA 第 6 欄 `BRAND NAME` | 🏛 第 7 欄 `FANCIFUL NAME` | 🏛 第 11/14 欄 `WINE APPELLATION` | 🏛 第 10 欄 `GRAPE VARIETAL(S)` | ラベル最上段 | ヴィンテージ行 |
|---|---|---|---|---|---|---|
| 🔴 **グラン・ヴァン** | 🔴 **`OPUS ONE`** | 🔴 **（空）** | **`NAPA VALLEY`** | 🔴 **`N/A`** | 🔴 **`OPUS ONE`** | 🔴 **有り（`2017`）** |
| 🔴 **セカンド** | 🔴 **`OVERTURE`** | 🔴 **（空）** | **`NAPA VALLEY`** | 🔴 **`N/A`** | 🔴 **`OVERTURE`** | 🔴 **無し（2016 年申請時点）** |

🔴 **決定的な点 —— 蔵自身の申請では、`Overture` は `Opus One` の**キュヴェではなくブランドである**。第 6 欄が別々に立ち、第 7 欄（キュヴェ名に相当する欄）は両方とも空である。**

⚠️ 🔴 **ところが第三者（輸入業者）はこれを**逆に**書く。実測:**

| COLA | 申請者 | 第 6 欄 BRAND | 第 7 欄 FANCIFUL |
|---|---|---|---|
| 🔴 **`18263001000023`** | **`JJ BUCKLEY, LLC`（`CA-I-16655`）** | 🔴 **`OPUS ONE`** | 🔴 **`OVERTURE`** |
| 🔴 **`23279001000617`** | **`CA-I-23488`** | 🔴 **`OPUS ONE`** | 🔴 **`OVERTURE`** |
| 🔴 **`17110001000269`** | **`NY-I-21212`** | 🔴 **`OPUS ONE`** | 🔴 **`OVERTURE`** |
| 🔴 ❌ **`23324001000183`** | **`GA-I-21116`** | 🔴 **`OPUS ONE`** | 🔴 ❌ **`OUVERTURE`（綴り違い）** |
| ⚠️ **`15012001000291`** | **`NY-I-15547`** | **`OPUS ONE`** | ⚠️ **`ROBERT MONDAVI`** |

🔴 **すなわち「Overture は Opus One のセカンドか、それとも別ブランドか」は、**申請者によって答えが違う**。蔵は「別ブランド」、流通は「Opus One の中のひとつ」と申告している。両論を保存する。**
🔴 **これは `_parts.label` の分類にとって重要である —— **もし流通側の見方を採れば `Overture` はキュヴェ名になり、蔵の見方を採れば `Overture` はブランド名になる**。本ドシエは **ラベル実物**と**蔵自身の申請**を優先し、`absent` と判定する（下記）。**

⚠️ **蔵自身の申請の中にも 1 件の不整合がある —— `16258001000415` は第 6 欄が `OPUS ONE`・第 10 欄が `Cabernet Sauvignon` でありながら、添付画像のファイル名は `OvertureFA.jpg` / `OVERTUREBK.jpg` である。⚠️ **画像実体は本 run で取得していない（同一セッションでのキャッシュ衝突を避けるため 1 件 1 セッションで取得したが、この 1 件は取得対象から漏れた）。断定しない。** → §Open Questions 3**

### 🔴 OBP 1 行 —— `obp-beverage-2026-08:e9a6016014`

🔍 **【store 層 / `research/out/t-01/inventory.json`】line 1290:**
```
document: beverage_menu_bottles.doc / menu: WINE / section_path: ["UNITED STATES | RED", "NAPA"]
section_start_page: 25 / layout: producer_heading
producer_heading: "Opus One" / producer_or_brand: "Opus One"
product_name: ""            ← 空文字列
classification_text: "Napa Valley Proprietary Blend"
vintage_text: "2022" / ignored_trailing_numeric: "1370"
original_raw_line: "2022\t\tNapa Valley Proprietary Blend\t\t\t\t\t1370"
flags: []
```
🔍 **【intake / `obp_intake_normalized_20260804.json`、704 行】:**
```
proposed_canonical_producer: "Opus One" / producer_id: "producer:opus-one" / producer_state: "exact"
proposed_canonical_cuvee: null / cuvee_state: "unresolved" / vintage_state: "unresolved"
match_state: "unresolved" / confidence: 0.0
evidence[0]: "正規化トークン集合一致: 'Opus One' ≡ 'Opus One'"
evidence[1]: "'Opus One' の canonical キュヴェ 1 件に一致無し: 'napa valley'"
_parts: label=null / appellation="napa valley" / appellation_display="Napa Valley Proprietary Blend"
        / varietal="proprietary blend" / style=null / rank=null / _collision_risk: LOW
```
🔍 **【store 層 / `mapping.json`】`resolved_to: "research_shell"` / `shell_id: "rs:pro:bc9423fba9b1056c"` / `canonical: {"producer": "producer:opus-one"}`。**
🔍 **【store 層 / `shells.json`】product と release の 2 段のみ。両者とも `canonical: {"producer_id": "producer:opus-one"}`。**🔴 **producer 段の shell は存在しない。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | **`2022  Napa Valley Proprietary Blend`**（line 1290） | **$1,370** | 🔍 **`opus-one`（producer は exact 一致・cuvée は unresolved）** | 🔴 **AVA Napa Valley、2022 年、`OPUS ONE WINERY LLC`（`BW-CA-5594`）のワイン。**<br>🔴 **グラン・ヴァン `Opus One` である蓋然性が非常に高い。**<br>⚠️ **ただし印字だけでは `Overture` を**完全には**排除できない —— Overture も同じ蔵・同じ AVA `NAPA VALLEY`・同じ class/type `RED WINE` であり、流通側の COLA は Overture を `OPUS ONE` ブランドの下に置いている。**<br>🔴 **排除に効く 2 点: ① 🏛 2016 年時点の Overture ラベルには**ヴィンテージ行が無い**（第 15 欄も空）のに、OBP 行は `2022` を刷る。② `$1,370` という価格。**⚠️ **①は 2016 年時点の観測であり、2022 年の Overture がヴィンテージ表示に変わっていない保証はない。**<br>⚠️ **2022 の分析値・セパージュ・収穫日を述べる資料には到達していない** |

### 🔴 `_parts.label = null` の分類 —— **`absent`**

🔴 **`CDX-62` / `CDX-73` の 4 分類のうち `absent` である。根拠は 4 つ、いずれも実測。名前からは 1 つも推論していない:**

1. 🔴 **ラベル・テンプレートにキュヴェ行が無い（label-template control・本則）。**🏛 **グラン・ヴァンとセカンドのラベル画像を 2 枚とも実体取得して読んだ。両者は `固有名` → `A NAPA VALLEY / RED WINE / VIN ROUGE / DE NAPA VALLEY` → `PRODUCED AND BOTTLED BY …` という**同一の 3 ブロック構成**であり、違うのは最上段の 1 語だけである。**🔴 **キュヴェを刷る欄が設計上存在しない。**
2. 🔴 **TTB の欄でも同じ結論になる。**🏛 **蔵自身の申請では第 6 欄 `BRAND NAME` が `OPUS ONE` / `OVERTURE` と**別々のブランド**として立ち、キュヴェ名に相当する第 7 欄 `FANCIFUL NAME` は**両方とも空**である。**
3. 🔴 **メニュー節内の対照。**🔍 **`UNITED STATES | RED > NAPA` 節は 52 行・19 生産者。うち `product_name` が空なのは 18 行で、**全行が空である生産者は 5 軒**（Dominus / Dunn / Mayacamas / Opus One / Promontory）。残り 14 軒は `Las Posadas` `Madrona` `Thorevilos` `Signature` `Pritchard Hill` `Jubilation` `Cariad` `The Montelena Estate` `5500 Estate` `Estate` `Paradise Block` `The Mascot` `Phoenix` `Insignia` `Fortunate Son, The Dreamer` `Ark` `Skellenger Vineyard` `Hayne Vineyard` `Rattlesnake Ridge` 等を現に刷っている。**
4. 🔴 **転記経路の陽性対照。**🔍 **上記のとおり同一節内・同一 `layout: producer_heading` の 34 行がキュヴェ名を運べている。転記はキュヴェを運べる。運ぶものが無かっただけである。**

🔴 **`unprinted` ではない（刷られなかったキュヴェが存在しない —— ラベルにもキュヴェ欄が無い）。`section_carried` でもない（識別情報は `source_section` ではなく `producer_heading` にある）。`unknown` でもない（ラベル 2 枚と TTB 第 6・7 欄で決着した）。**
🔴 **新しい第 5 型を立てる必要も無かった。Batch 21 が Zind-Humbrecht で提案した `overloaded`（法定表示が label 欄に融合）は本件では起きていない —— `Napa Valley` は `_parts.appellation` に正しく入り、`proprietary blend` は `_parts.varietal` に入り、`label` は正しく `null` である。**パーサは本件を正しく読んでいる。**

### 🔴 残る欠陥 —— **`producer` 欄の過積載（`producer_carried`）。ただし Batch 21 より軽い**

🔴 **`Opus One` という 1 語が「生産者」と「グラン・ヴァンの固有名」を同時に担う。canonical `opus-one` も `producer` と `name` が同一文字列である。**
🔍 🔴 **これは canonical 全体で **77 件**ある形である（実測、928 件中）。内訳は France 73 / USA 4（`opus-one` / `quintessa` / `promontory` / `harlan-estate`）。**
🔴 **Batch 21 は Rieussec でこれを「ボルドー型の病」と記述したが、**ボルドー特有ではない**。Napa のアイコン生産者にも同型で存在する。ただし canonical 上の分布は 73:4 で圧倒的にボルドーに偏る。**

🔴 **ただし本件は Rieussec より**軽い**。理由は 2 つ:**
- 🔴 **Rieussec は同一 AOC で 2〜3 本を出しており、`producer + appellation + vintage` がどれとも整合した。Opus One は同一 AVA で 2 本だが、**セカンドの名前が producer 名を含まない**（`OVERTURE` であって `Overture de Opus One` ではない）。メニューがセカンドを載せるなら `producer_heading` は `Overture` になる可能性が高い。**
- 🔴 **さらに 🏛 ヴィンテージ行の有無という物理的な差がある（2016 年時点）。**
→ 🔴 **したがって本件の残存曖昧性は「排除できない」ではなく「**ほぼ確実だが 100% ではない**」である。→ §Staff Notes ⚠️ ④**

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① 「ナパとムートンが半分ずつ持つ合弁で、それがラベルに刷ってある」——ここが本質であり、一次資料で完全に裏が取れている。**
🏢 **`The Opus One joint venture is a general partnership, of which the Company has a **50%** general partnership interest.`（Robert Mondavi Corp 10-K, FY2004）**
🔴 🏛 **フロントラベルには Robert Mondavi と Baron Philippe de Rothschild の**2 つの直筆署名と 2 つの横顔の意匠**が並ぶ。TTB 提出物の実物で確認済み。**
🏢 **米国側は 2004 年末以降 Constellation Brands（NYSE: STZ）が承継。2026 年 2 月の 8-K も `Opus One Winery LLC` を `the Joint Venture` として現在形で扱い、`Mondavi Director` という定義語が生きている。**

🔴 **② 「ラベルは `NAPA VALLEY` としか名乗らない。品種も書かない」——この沈黙が造り手の選択である。**
🏛 **ラベル実読: `OPUS ONE` → `A NAPA VALLEY / RED WINE / VIN ROUGE / DE NAPA VALLEY`。それだけである。**
🏛 **蔵の COLA 第 10 欄 `GRAPE VARIETAL(S)` は `N/A`。品種を刷らないと自ら申告している。**
🏛 **`Napa Valley` を刷る以上、`27 CFR § 4.25(e)(3)` によりナパ郡産 85% 以上が法的に保証される。`2022` を刷るなら `§ 4.27(a)(1)` により 2022 年収穫 95% 以上。**この 2 つは「法令が保証する下限」として自信を持って言える。**

🔴 **③ 醸造所は Oakville にあり、法令の中にまで Mondavi の名が出てくる。**
🏛 **TTB 第 8 欄: `OPUS ONE WINERY, OPUS ONE WINERY LLC / 7900 ST. HELENA HWY / OAKVILLE, CA 94562`、免許 `BW-CA-5594`（bonded winery）。**
🔴 🏛 **`27 CFR § 9.134`（Oakville AVA）の境界記述には `a point which is approximately 435 feet north of the centerline of the entry road to Robert Mondavi Winery` という一節が現に入っている。**
⚠️ **ただし「Oakville AVA のワイン」とは言わない（下記 ⚠️ ③）。**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 「これはオークヴィルのワインです」と言わない。ラベルが名乗るのは `Napa Valley` である。**
🏛 **検分した COLA 6 件すべてで第 11/14 欄 `WINE APPELLATION (If on label)` は `NAPA VALLEY`。ラベル実物も `A NAPA VALLEY`。**
🔴 **`OAKVILLE` が出るのは瓶詰め者住所の 1 箇所だけである。**
⚠️ **THÉSEUS の canonical が `subregion: "Napa Valley — Oakville"` と持っていることと、ラベルの主張は別の軸である。混同しない。**

⚠️ 🔴 **② 「100 ヘクタール」「トー・カロン」「樽熟 17 か月」「新樽 100%」「1979 年創業」を言わない。**
🔍 **これらはすべて canonical の散文にあるだけで、本 run では**一次資料で 1 つも裏が取れていない**（造り手サイトを ToS により取得していないため）。**
🔴 **SEC が確認できたのは「1991 年 1 月 1 日付の JV 契約が**第 3 次改訂**だった」ことまでで、1979 年ではない。**
🔴 **`To Kalon` は canonical 内で `Beckstoffer To Kalon` として**別の 3 生産者の単一畑名**にも使われている語である。**

⚠️ 🔴 **③ 2022 年の度数・セパージュ・収穫日・味わいを数字で言わない。**
🔴 **本 run が持つ度数はグラン・ヴァン **2017** の `alc 14.0% vol` と Overture **2016** の `14.5%` だけである。隣の年から借りない。**
🔴 **品種構成 `CABERNET SAUVIGNON, CABERNET FRANC, MERLOT, PETIT VERDOT, MALBEC` は、**輸入業者が Overture について申告したもの**であって、蔵の申告でもグラン・ヴァンのものでもない。**

⚠️ 🔴 **④ 「これは Opus One のグラン・ヴァンです」と 100% 断定しない（ただし、ほぼそう言ってよい）。**
🔴 **メニューが刷るのは `Opus One / Napa Valley Proprietary Blend / 2022` の 3 要素だけである。セカンドの `Overture` も同じ蔵・同じ AVA・同じ class/type `RED WINE` である。**
🔴 **排除に効くのは、2016 年時点の Overture ラベルに**ヴィンテージ行が無かった**ことと、`$1,370` という価格である。**
🔴 **ラベルの一番上の行を読めば 1 秒で決まる（`OPUS ONE` か `OVERTURE` か）。**

⚠️ 🔴 **⑤ 「オーガニックです」とも「認証を持っていません」とも言わない。**
🔴 **本 run は米国側の認証レジストリ（USDA Organic Integrity Database / CCOF / Napa Green 等）を **1 つも照会していない**。これは「引いた上で不在」ではなく「引いていない」である。**
🔴 **Rieussec のように「認証はあるが 2020 年産には届かない」という形とは**性質が違う**。混同しない。**

⚠️ 🔴 **⑥ 「Opus One は Château Lafite との合弁です」と言わない。ロスチャイルドは別の枝である。**
🔴 🏛 **ラベルの署名は `BARON PHILIPPE DE ROTHSCHILD`（＝ Mouton の枝）である。**
🏢 **SEC の Mondavi 10-K も一貫して `the Baroness Philippine de Rothschild of Chateau Mouton Rothschild of Bordeaux, France` と書く。**
🔴 **`DOMAINES BARONS DE ROTHSCHILD /LAFITE/` は SEC に別 CIK（`0001015327`）で登録された**別法人**であり、2004 年には Chalone Wine Group の件で登場する。EDGAR 全文検索で `Opus One` を引くと両方の Rothschild が結果に混じる。混同しない。**

⚠️ 🔴 **⑦ 「Overture は Opus One のセカンド・ラベルです」と断定形で言わない。**
🏛 **蔵自身は TTB で `OVERTURE` を**別のブランド名（第 6 欄）**として申請し、キュヴェ名の欄（第 7 欄）は空にしている。**
🏛 **一方で複数の輸入業者は `BRAND = OPUS ONE` / `FANCIFUL = OVERTURE` と申請している（1 件は `OUVERTURE` と綴りを誤っている）。**
🔴 **「同じ蔵のもう 1 本」と言うのが安全である。**

⚠️ 🔴 **⑧ 「Proprietary Blend という品種／カテゴリのワインです」と言わない。ラベルに存在しない語である。**
🏛 **ラベルの class/type 行は `RED WINE` の 2 語。蔵の COLA 第 10 欄は `N/A`。**
🔍 **`Proprietary Blend` はこのメニュー全体で **12 行・8 生産者**（Colgin / Dominus / Harlan / Hudson / Joseph Phelps / Mayacamas / Opus One / Ridge）に使われる**メニュー側のカテゴリ語**である（実測）。**

⚠️ **⑨ 年産・生産規模を言わない。**
🏛 **本 run が持つ数字は COLA `23159001000663` の `(10,604 6-bottle cases )` だけだが、これは **use-up 承認の放出上限**であって年産ではない。同欄は `No additional product may be made` と明記する。**
🏢 **Mondavi 10-K の `Opus One (50%) …… $12,763`（2004-06-30）も**持分法投資簿価**であって売上でも生産量でもない。**

⚠️ **⑩ 「必ずカリフォルニアから直接来たボトルです」と言わない。**
🏛 **COLA `23159001000663` の条件欄に `if a product is exported and reimported it needs to read "re imported by Name city and state"` があり、2026 年の COLA `26008001000157` の添付には `REIMPORTED SOMERS.png` がある。2015 年の COLA `15012001000291` は Origin コードが `51 FRANCE` である。**
🔴 **再輸入の経路が実在する。**

⚠️ 🔴 **⑪ 「THÉSEUS の DB に無いワインです」と言わない —— 本件は在る。**
🔍 **canonical 928 件に `producer == "Opus One"` のレコードが 1 件（`opus-one`）在り、matcher の `mapping.json` も `producer:opus-one` を持ち、shell も 2 段立っている。**
🔍 **未解決なのは**キュヴェとヴィンテージ**だけである（`cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence 0.0`）。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer == "Opus One"`** | 🔴 **1 件（`opus-one`）。これは **hit** である** |
| 🔴 **全レコードの全フィールドを JSON 文字列化して `opus`（大小無視）に当てる** | 🔴 **2 件。`opus-one`（`id` / `producer` / `name` に当たる ＝ hit）と `mouton-rothschild-1855`（`obp_note` / `obp_note_en` に当たる ＝ **collision**）** |
| 🔴 **`overture` を全文走査** | 🔴 **2 件。いずれも無関係（`savart-louverture` ＝ Frédéric Savart の `L'Ouverture`／`grand-puy-ducasse-1855` の散文）。**🔴 **Opus One のセカンド `Overture` は canonical に無い** |
| **`subregion` に `Napa` を含む** | 🔍 **34 件・18 種の subregion 値。`Napa Valley — Oakville` は 10 件** |
| 🔍 **`research/out/t-01/mapping.json`（768 行）の line 1290** | 🔍 **`canonical: {"producer": "producer:opus-one"}` ＝ matcher 側も producer id を持つ** |
| 🔍 **`research/store/t-01/shells.json`（1047 shell）で Opus One を持つ shell** | 🔴 **2 件（product / release）。**producer 段が無い**** |

---

### 🔴 ① **hit である。ただし解決しているのは producer だけで、cuvée も vintage も未解決である**

🔍 **`opus-one` の実体（抜粋）:**
```
id: "opus-one" / producer: "Opus One" / name: "Opus One" / vintage: "—"
country: "USA" / region: "California" / subregion: "Napa Valley — Oakville"
type: "Wine" / color: "Rouge" / classification: "Napa Valley Bordeaux Blend"
```

🔴 **intake の evidence 第 2 行 `'Opus One' の canonical キュヴェ 1 件に一致無し: 'napa valley'` は、機械的には正しい —— canonical には `Opus One` の名を持つレコードが 1 件しかなく、その `name` は `Opus One` であって `napa valley` ではないからである。**
🔴 **しかし**この不一致は欠陥ではない**。メニューの `Napa Valley Proprietary Blend` はキュヴェ名ではなくアペラシオン＋カテゴリ語であり、このワインにキュヴェ名は**存在しない**（§Important Cuvées）。**
→ 🔴 **すなわち `cuvee_state: unresolved` は「解決できていない」のではなく「**解決すべき対象が無い**」である。matcher は「キュヴェ名が在るはずだ」という前提で照合しており、`_parts.label = null` かつ `absent` である行に対しては、その前提自体が誤っている。→ ②**

---

### 🔴 ② **`absent` な行に対して `cuvee_state: unresolved` を返すのは、状態の取り違えである**

🔴 **形の記述:**
> **`_parts.label = null` かつラベル上にキュヴェ欄が存在しない（`absent`）行に対して、matcher は `cuvee_state: unresolved` / `confidence: 0.0` を返す。だが `unresolved`（＝ 解決先が在るはずだが見つからない）と `absent`（＝ 解決先が存在しない）は別の状態である。前者は「調査を続けるべき」を意味し、後者は「調査は完了した」を意味する。両者が同じ値に潰れているため、**完了した行と未着手の行が区別できない**。**

🔴 **本件の具体:** **`opus-one` は canonical に在り、producer は `exact` で当たり、キュヴェは存在しないことがラベル 2 枚と TTB 第 6・7 欄で確定している。にもかかわらず `match_state: unresolved` / `confidence: 0.0` である。**
🔴 **`confidence 0.0` は「何も分かっていない」を意味する値だが、本件は「必要なことはすべて分かっている」行である。**
⚠️ **`unnumbered — CTO's call`。本ドシエは修正を実行していない。**

---

### 🔴 ③ **`producer_carried`（Batch 21 提案）の母数が canonical で取れた —— 77 件・USA は 4 件**

🔴 **Batch 21 の Rieussec ドシエは、`producer` 欄が「生産者」と「ワインの固有名」を兼ねる形を仮称 `producer_carried` として記述し、「ボルドー型の生産者では」と限定して書いた。**
🔍 🔴 **本 run で canonical 928 件を実測した結果、`producer == name` であるレコードは **77 件**あり、内訳は **France 73 / USA 4** である。**

| USA の 4 件 | subregion | classification |
|---|---|---|
| 🔴 **`opus-one`** | **Napa Valley — Oakville** | **Napa Valley Bordeaux Blend** |
| **`quintessa`** | **Napa Valley — Rutherford** | **Rutherford Bordeaux Blend** |
| **`promontory`** | **Napa Valley — Oakville (Western Hills)** | **Napa Valley Cabernet Sauvignon** |
| **`harlan-estate`** | **Napa Valley — Oakville (Western Hills)** | **Napa Valley Bordeaux Blend** |

🔴 **したがって `producer_carried` は「ボルドー型」ではなく「**ワインの固有名が事業体の名前と一致する型**」と記述すべきである。Napa のアイコン生産者は同じ形を持つ。**
🔴 **さらに重要な差 —— ボルドー 73 件では同一 AOC で複数本（グラン・ヴァン＋セカンド）を出すため曖昧性が残るが、Napa の 4 件のうち少なくとも Opus One では**セカンドが producer 名を含まない別名（`Overture`）**であり、曖昧性が実質的に消える。同じ形でも severity が違う。**
⚠️ **`unnumbered — CTO's call`。**

---

### 🔴 ④ **🏢 Constellation の開示が内部で食い違っている —— 記録のみ**

| 開示 | 日付 | `Opus One Winery LLC` の扱い |
|---|---|---|
| 🏢 **10-K Exhibit 21.1（FY2021）** | **As of March 1, 2021** | 🔴 **記載あり。`Delaware`、脚注 1（equity investment・非連結）** |
| 🔴 ⚠️ **10-K Exhibit 21.1（FY2022〜FY2026）** | **As of March 1, 2022 / 2023 / 2024 / 2025 / 2026** | 🔴 ⚠️ **5 年連続で **記載なし**（実測）。`Robert Mondavi Investments / California` は 5 年とも残る** |
| 🔴 🏢 **8-K Exhibit 10.2** | **2026-02-10 締結・2026-02-12 提出** | 🔴 **`Opus One Winery LLC (the "Joint Venture")` を現在形で扱い、`board of managers`・`Mondavi Director`・`Limited Liability Agreement of the Joint Venture` に言及** |

🔴 **Exhibit 21.1 自身の注記は `The names of certain subsidiaries are omitted from the above schedule because such subsidiaries, considered in the aggregate as a single subsidiary, would not constitute a significant subsidiary.` である。**
🔴 **したがって「消えた ＝ 売却した」とは**言えない**。2026 年 2 月の 8-K が JV の存在を明示しているのだから、少なくとも売却ではない。**
⚠️ 🔴 **本ドシエは理由を断定しない。両論を保存する。** → §Open Questions 2

---

### 🔴 ⑤ **producer 段の shell が立っていない —— 選択規則が層をまたいで一貫していない**

🔍 **`shells.json` 1047 shell の内訳（実測）: `release` 485 / `product` 442 / `producer` 120。**
🔍 **`(producer_or_brand, menu)` の組は **224 種**あり、うち producer 段の shell を持つのは **120 種**、持たないのは **104 種** である。**
🔍 **`layout` との相関（実測）:**

| layout | producer shell あり | producer shell なし |
|---|---|---|
| **`inline_producer`** | 🔴 **64** | 🔴 **0** |
| **`producer_heading`** | 🔴 **56** | 🔴 **104** |

🔴 **すなわち `inline_producer` は必ず producer shell を持つが、`producer_heading` は 56:104 で割れている。**同じ layout・同じ節・同じ 1 行でも結果が違う**:**

| 生産者 | layout | 行数 | producer shell |
|---|---|---|---|
| **Rieussec**（`FRANCE | WHITE > BORDEAUX`） | `producer_heading` | **1** | 🔴 **有り（`rs:pro:527def173476a878`）** |
| 🔴 **Opus One**（`UNITED STATES | RED > NAPA`） | `producer_heading` | **1** | 🔴 **無し** |
| **Dunn**（同 NAPA 節） | `producer_heading` | **2** | 🔴 **有り** |
| **Harlan**（同 NAPA 節） | `producer_heading` | **5** | 🔴 **無し** |
| **Dominus**（同 NAPA 節） | `producer_heading` | **3** | 🔴 **無し** |

🔴 **形の記述:**
> **producer 段 shell の生成規則が `layout` からも行数からも節からも説明できない。同一節・同一 layout の隣接する生産者どうしで結果が分かれる。結果として、producer 段の研究成果（本ドシエのような生産者ドシエ）を格納する先が、生産者によって在ったり無かったりする。**

⚠️ **`unnumbered — CTO's call`。本ドシエは調査していない。**

---

### 🔴 ⑥ 工学的所見（記録のみ。調査しない）

🔴 **(a) 🏛 TTB COLA の `class/type` コードは、ワインのスタイルの証拠にならない。**
🏛 **蔵自身が申請した `16258001000415`（Opus One）と `16168001000304`（Overture）は、どちらも辛口の赤ワインであるのに `CLASS/TYPE DESCRIPTION` が **`DESSERT /PORT/SHERRY/(COOKING) WINE`（コード 88）** である。ブランド名 `OPUS ONE` の 30 件中、コード 88 が 17 件、コード 80（`TABLE RED WINE`）が 13 件で、**同じワインが両方のコードで登録されている**。**
🔴 **陽性対照として `DOMINUS` を同条件で引くと 18 件中 13 件がコード 88 である。すなわち Opus One 固有の誤りではなく、レジストリ全体に及ぶ入力慣行である。**
⚠️ **`class/type` を機械的に読んで「デザートワイン」と分類する処理は、この登録簿に対しては壊れる。CODEX 候補として記録する。調査はしていない。**

🔴 **(b) 🏛 COLA のラベル画像エンドポイントが、**セッション内で直前の要求を返す**（キャッシュ衝突）。**
🔍 **`publicViewAttachment.do?filename=…&filetype=l` を同一 cookie jar で連続 7 回叩いたところ、**7 件中 7 件が同一のバイト列**（md5 `68cc527385276655cfebe37c8f38253d`、32 334 B）を返した。`filename` が全部違うにもかかわらず、である。**
🔴 **1 リクエストごとに新しいセッション（basic search → COLA 詳細頁 → 画像）を張り直したところ、5 件が 5 件とも別のバイト列（109 933〜212 677 B）になった。**
🔴 **これは「陰性の証明」ではなく「**偽陽性の証明**」を壊す形である —— 別々のラベルを取ったつもりで同じ 1 枚を 7 回見ており、しかも 200 と正しい `Content-Type` が返るので気づけない。`CDX-78`（latin-1 の grep 偽陰性）の鏡像であり、あちらは偽陰性、こちらは**偽陽性**である。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(c) `robots.txt` が全許可なのに ToS が全面禁止する（`CDX-45` の 3 バッチ連続の再現）。**
🔴 **`opusonewinery.com/robots.txt` は `Crawl-delay: 10` / `User-agent: *` / `Disallow:`（空）/ `Sitemap: …`。機械的取得を 1 パスも禁じていない。**
🔴 **同サイトの `/terms-and-conditions/` は `You may not use any automated or manual process to capture any content of the Website including, without limitation, by use of a bot, spider, or scraper` / `no portion of the content or information contained within the Website … may be reprinted, republished, modified, or distributed in any form without the express written permission of Opus One` / `You may not deep-link to any portion of the Website without the written authorization of Opus One` と書く。**
🔴 **実測コスト: **`✅` 層がゼロ**。栽培・醸造・官能・2022 年の作柄が造り手の言葉で 1 語も書けなかった。Bollinger（153 頁中 21 頁）より重い —— あちらは部分取得だったが、本件は**全面不取得**である。**
🔴 **なお別の形も同時に踏んだ: `bpdr.com`（フランス側パートナー）は `robots.txt` が `User-agent: ClaudeBot` に対し `Disallow: /` を明示している。こちらは ToS ではなく **robots.txt 自身が名指しで拒否**しており、`CDX-45` とは逆向きの形である。**
⚠️ **法的解釈は一切行っていない。Akio の裁定待ちの材料として記録する。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09`）

| ドメイン | 判定 | 根拠 |
|---|---|---|
| 🔴 ⚠️ **`www.opusonewinery.com`** | 🔴 **真正だが `CDX-45` により本文を取得しなかった** | 🏛 **TTB COLA 第 8 欄の蔵の所在（`OAKVILLE, CA 94562`）および `(Used on label) OPUS ONE` と、ドメイン名・ToS の自称主体（`Opus One Winery`）が一致する。**🔴 **真正性は通ったが、ToS が自動取得と再掲を禁じるため本文頁を 1 つも開いていない** |
| 🔴 ⚠️ **`www.bpdr.com`** | 🔴 **取得しなかった** | 🔴 **`robots.txt` が `User-agent: ClaudeBot` に `Disallow: /` を明示。ほかに `GPTBot` / `OAI-SearchBot` / `ChatGPT-User` / `Google-Extended` / `Bytespider` / `CCBot` / `Yandex` / `SemrushBot` 等を名指しで拒否** |
| ✅ 🏛 **`ttbonline.gov` / `www.ttb.gov`** | ✅ **採用（連邦の公的登録そのもの）** | 🏛 **Alcohol and Tobacco Tax and Trade Bureau、Public COLA Registry。頁自身が `TTB F 5100.31` と `THIS SYSTEM IS THE PROPERTY OF THE UNITED STATES DEPARTMENT OF TREASURY` を名乗る** |
| ✅ 🏛 **`www.ecfr.gov`** | ✅ **採用（連邦規則の公式版）** | 🏛 **Electronic Code of Federal Regulations。renderer API から section 単位で取得し、本文の条名を 1 本ずつ読んだ** |
| ✅ 🏢 **`www.sec.gov` / `efts.sec.gov` / `data.sec.gov`** | ✅ **採用（上場企業の法定開示）** | 🏢 **EDGAR。Robert Mondavi Corp（CIK `0000902276`）と Constellation Brands（CIK `0000016918`）の原本 URL から直接取得** |
| ✅ 🏛 **`recherche-entreprises.api.gouv.fr`** | ✅ **採用（仏 INSEE/RNE 公式 API）** | 🏛 **`BARON PHILIPPE DE ROTHSCHILD SA` / SIREN `459202644` を取得** |
| 🔴 ❌ **小売・評論・オークション・アグリゲータ** | 🔴 **事実源として全面却下** | 🔴 **本 run では 1 件も開いていない。**🔴 **Wikipedia は使用していない** |

### 🔴 🏛 TTB —— **本 run の COLA probe（`CDX-46` / `D-2026-08-08-07`：何も継承せず自分で叩いた）**

🔴 **`D-2026-08-08-07` に従い、Batch 21 の Rieussec ドシエが報告した「challenge に遭遇」という状態を**一切継承せず**、本セッションで自分で probe した。**

| probe | エンドポイント | 結果 |
|---|---|---|
| **陽性対照** | 🏛 **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 519 B / md5 `94903821a16960e48f337fb1849ebf49`。`captcha` / `TSPD` の出現回数 **0**。経路は生きている** |
| **A** | 🔴 **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 39 060 B / md5 `7b4d20759d67d61beb26f457bbed087f`。`captcha` / `TSPD` の出現回数 **0**。**🔴 **正規の検索フォーム（`searchCriteria.dateCompletedFrom` ほか）が返った** |
| **B** | 🔴 **`POST /colasonline/publicSearchColasBasicProcess.do?action=search`（`productOrFancifulName=OPUS ONE` / `productNameSearchType=B` / 2011-08-09〜2026-08-08 ＝ 15 年以内）** | 🔴 **HTTP 200 / 28 657 B。**`Total Matching Records: 30`**。captcha 0** |
| **C** | 🔴 **`GET /colasonline/viewColaDetails.do?action=publicFormDisplay&ttbid=…`（6 件）** | 🔴 **全件 HTTP 200。TTB F 5100.31 の全欄が読めた。**🔴 **Batch 21 で「一度も到達していない」と記録された `publicFormDisplay` に、本 run では到達した** |
| **D** | 🔴 **`GET /colasonline/publicViewAttachment.do?filename=…&filetype=l`（ラベル画像）** | 🔴 **実体取得成功。JPEG / PNG を `file` で検証済み。**⚠️ **ただしセッション内キャッシュ衝突あり（§Canonical Conflict ⑥(b)）** |

🔴 **結論: 本セッションにおいて COLA 経路は **開いていた**。CAPTCHA には一度も遭遇していないので、解答も回避も行っていない。**
🔴 ⚠️ **これは Batch 21 の観測（基点の `publicSearchColasBasic.do` 自体が challenge）と**正反対**である。`D-2026-08-08-07` の「session-scoped」という訂正を、本 run が**逆方向から追認**した —— 「開いている」も「閉じている」も、どちらもセッションを越えて一般化してはならない。**

🏛 **取得した COLA（すべて 2026-08-08）:**

| TTB ID | 申請者 / 免許 | ブランド / fanciful | 完了日 | 取得物 |
|---|---|---|---|---|
| 🔴 **`23159001000663`** | 🔴 **`OPUS ONE WINERY, OPUS ONE WINERY LLC` / `BW-CA-5594`** | **`OPUS ONE` / （空）** | **2023-06-20 発行・2023-12-20 失効** | 🔴 **フォーム全欄＋ラベル画像 2 枚（`Opus One 2017 750 INT LBF.jpg` 178 953 B / `Opus One 2017 750 OVERLAY LBB.jpg` 167 857 B）** |
| 🔴 **`16168001000304`** | 🔴 **同 `BW-CA-5594`** | **`OVERTURE` / （空）** | **2016-07-12** | 🔴 **フォーム全欄＋フロントラベル画像（`overtureft.jpg` 130 589 B）** |
| **`16258001000415`** | **同 `BW-CA-5594`** | **`OPUS ONE` / （空）** | **2016-10-20** | **フォーム全欄（第 10 欄 `Cabernet Sauvignon`）**⚠️ **画像は未取得** |
| **`18263001000023`** | **`JJ BUCKLEY, LLC` / `CA-I-16655`** | **`OPUS ONE` / `OVERTURE`** | **2018-11-17** | **フォーム全欄（第 10 欄に 5 品種）** |
| **`26008001000157`** | **`WINE CELLARS LTD.`（Somers NY）/ `NY-I-1179`** | **`OPUS ONE` / （空）** | **2026-01-13** | **フォーム全欄＋画像 2 枚（`opus one.png` 109 933 B / `opus one back.png` 212 677 B）** |
| ⚠️ **`12199002000049`** | **`BW-CA-5594`** | **`OPUS ONE`** | **2012-08-01** | ⚠️ **詳細頁が `Unable to process request.` を返した。取得できず** |

🏛 **検索結果セット（実体保存済み）: ブランド `OPUS ONE` 30 件（2 頁）／ ブランド `OVERTURE` 2 件（うち 1 件は `BR-CA-20441` の ALE で無関係）／ ワイルドカード `OPUS%` 80 件／ 陽性対照 `DOMINUS` 18 件。**

### ✅ 🏢 SEC EDGAR（すべて 2026-08-08 取得、`User-Agent` に連絡先を明記）

| 出典 | 取得内容 |
|---|---|
| 🏢 **`efts.sec.gov/LATEST/search-index?q="Opus One"`** | 🔴 **全文検索 `Total: 312`。先頭 100 件を保存。主要 filer は MONDAVI ROBERT CORP（CIK `0000902276`）と CONSTELLATION BRANDS（CIK `0000016918`）。**⚠️ **EDGAR 全文検索は 2001 年以降しか索引していない。1979〜2000 の開示はこの経路では出ない** |
| 🔴 🏢 **`.../902276/000115752304008406/a4716475.txt`（RMC 10-K, FY2004）** | 🔴 **`The Opus One joint venture is a general partnership, of which the Company has a 50% general partnership interest.` ／ `The Opus One joint venture owns and operates the Opus One winery in Oakville, California.` ／ `The Company produces Opus One in partnership with the Baroness Philippine de Rothschild of Chateau Mouton Rothschild of Bordeaux, France` ／ 投資簿価 `Opus One (50%) $12,763 / $10,695` ／ Exhibit 10.28 `Third Restatement of Joint Venture Agreement of Opus One dated January 1, 1991, between Robert Mondavi Investments and B.Ph.R. (California), Inc.`** |
| 🏢 **`.../902276/000095014901501448/f75816e10-k.txt`（RMC 10-K, FY2001）** | **`The Company operates six wineries, including … and Opus One, which is co-managed with the owners of Chateau Mouton Rothschild.` ／ 投資簿価 `Opus One (50%) $13,671 / $12,360`** |
| 🔴 🏢 **`.../16918/000001691821000060/stzex211_228202110k.htm`（STZ 10-K Ex-21.1, FY2021）** | 🔴 **`Opus One Winery LLC` `1` `Delaware`。脚注 1 = `Less than wholly-owned entity that is an equity investment of the registrant; financial results of this entity are not consolidated with those of the registrant.`** |
| 🔴 🏢 **同 Ex-21.1 FY2022 / FY2023 / FY2024 / FY2025 / FY2026** | 🔴 **5 年とも `Opus One` の記載**なし**。`Robert Mondavi Investments / California` は 5 年とも記載あり（実測）** |
| 🔴 🏢 **`.../16918/000119312526048815/d31913dex102.htm`（STZ 8-K Ex-10.2, 2026-02-12）** | 🔴 **`Transition Agreement … by and between Constellation Brands, Inc. … and William A. Newlands ("Consultant")` ／ `Consultant shall continue to serve as a member of the board of managers (the "Joint Venture Board") of Opus One Winery LLC (the "Joint Venture")` ／ `another Mondavi Director (as defined in the Limited Liability Agreement of the Joint Venture)`** |
| 🏢 **`.../16918/000119312526048815/d31913d8k.htm`** | **`On February 10, 2026, the Board … appointed Nicholas I. Fink to serve as the Company's President and Chief Executive Officer … effective April 13, 2026`** |
| 🏢 **`.../16918/000089882204001038/ex992.txt`（STZ/MOND 8-K, 2004-11-04）** | **`CONSTELLATION AND MONDAVI SIGN DEFINITIVE MERGER AGREEMENT … The total value of this transaction is approximately $1.36 billion` ／ `The company also produces Opus One, in partnership with the Baroness Philippine de Rothschild of Chateau Mouton Rothschild of Bordeaux, France`** |
| 🏢 **`.../16918/000001691805000067/ex99-1.htm`（STZ 8-K, 2005-11-18）** | **ブランド列挙に `… Robert Mondavi Winery brands and Opus One.`** |
| 🏢 **`data.sec.gov/submissions/CIK0000016918.json`** | **STZ の 10-K 提出履歴（FY2018〜FY2026）を機械取得** |

### 🏛 eCFR（すべて 2026-08-08 取得、renderer API・section 単位）

| 条 | 取得内容 |
|---|---|
| 🔴 **`27 CFR § 9.23 Napa Valley`** | 🔴 **`(c) Boundaries. The Napa Valley viticultural area is located within Napa County, California.` ／ `T.D. ATF-79, 46 FR 9063, Jan. 28, 1981, as amended by T.D. ATF-201, 50 FR 12533, Mar. 29, 1985`** |
| 🔴 **`27 CFR § 9.134 Oakville`** | 🔴 **`(c) Boundary. The Oakville viticultural area is located in Napa County in the State of California.` ／ 境界に `the entry road to Robert Mondavi Winery` が現れる** |
| 🔴 ❌ **`27 CFR § 9.51`** | 🔴 ❌ **本文は `Isle St. George.`（オハイオ州）。条番号を誤って引いた。本文の条名を読んで落とした（`D-2026-08-08-03` の米国版）** |
| 🔴 **`27 CFR § 4.25 Appellations of origin`** | 🔴 **`(e)(3) … (ii) Not less than 85 percent of the wine is derived from grapes grown within the boundaries of the viticultural area`** |
| 🔴 **`27 CFR § 4.27 Vintage wine`** | 🔴 **`(a)(1) … at least 95 percent of the wine must have been derived from grapes harvested in the labeled calendar year`** |
| 🔴 **`27 CFR § 4.23 Varietal (grape type) labeling`** | 🔴 **`(b) … not less than 75 percent of the wine is derived from grapes of that variety` ／ `(d)` 複数品種表示の要件** |
| ❌ **`27 CFR § 4.34`** | ❌ **`subpart=C` では HTTP 404。取得できず。本ドシエは同条を引用していない** |

### 🏛 フランス企業登録（2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Baron Philippe de Rothschild`** | **`total_results: 8`。うちワイン事業は `BARON PHILIPPE DE ROTHSCHILD SA`（459202644）1 件** |
| 🏛 **同 `?q=459202644`** | 🔴 **SA（5599）／ NAF `11.02B` ／ `10 RUE DE GRASSI 33250 PAUILLAC` ／ `date_creation 1959-01-01` ／ `categorie_entreprise ETI` ／ `nombre_etablissements 16` ／ 役員 15 名（`SEREYS DE ROTHSCHILD PHILIPPE` = 会長兼 DG ほか）／ CAC = `PRICEWATERHOUSECOOPERS AUDIT`** |

### 🔴 意図的に取得しなかった URL（`CDX-45`）

| URL | 理由 |
|---|---|
| 🔴 **`https://www.opusonewinery.com/` 配下の全本文頁**<br>（`/estate/`・`/estate/winemaking/`・`/vintage-notes/`・`/overture/`・`/globally-responsible/`・`/current-releases/`・`/collecting-wine/`・`/opus-one-2022-domestic/`・`/opus-one-2023/`・`/overture-2022-domestic/`・`/overture-2023/`・`/moments/products/` 配下の 60 頁ほか、`page-sitemap.xml` の 49 URL と `oow_products-sitemap.xml` の 60 URL のすべて） | 🔴 **ToS が `You may not use any automated or manual process to capture any content of the Website including, without limitation, by use of a bot, spider, or scraper` と `no portion of the content or information contained within the Website … may be reprinted, republished, modified, or distributed in any form without the express written permission of Opus One` を定める。**🔴 **`robots.txt` は全許可だが、`CDX-45` に従い ToS を優先して不取得とした。**🔴 **実測コスト: `✅` 層がゼロ。栽培・醸造・官能・2022 年作柄が造り手の言葉で書けなかった** |
| ⚠️ 🔴 **`opusonewinery.com` の Internet Archive 復元（`📄` 層）** | 🔴 **アーカイブは同一コンテンツであり、ToS の再掲禁止は復元経路でも変わらないと判断して着手しなかった。**⚠️ **これは本ドシエの運用判断であり、プロジェクトの確定規則ではない。CTO の裁定を仰ぐ** → §Open Questions 6 |
| 🔴 **`https://www.bpdr.com/` 配下のすべて** | 🔴 **`robots.txt` が `User-agent: ClaudeBot` / `Disallow: /` を明示。ToS 以前に robots.txt が名指しで拒否している** |
| 🔴 **小売・評論・オークション・アグリゲータ** | 🔴 **本 run では検索エンジンを一度も使っておらず、これらの URL は結果として 1 件も現れていない。したがって隔離ファイルも作成していない** |
| 🔴 **`en.wikipedia.org`** | 🔴 **Wikipedia はプロジェクト全体で禁止。開いていない** |

⚠️ 🔴 **取得順序の誤りを 1 件開示する —— `robots.txt` / `sitemap_index.xml` / `page-sitemap.xml` / `oow_products-sitemap.xml` の 4 ファイルは、ToS を読む**前**に curl で取得してしまった。本書はそこから **URL の存在（slug）のみ**を事実として使い、頁本文は 1 語も引用していない。`D-2026-08-05-09`（サイト真正性チェックを先に行う）と `CDX-45`（ToS チェック）の実行順序が逆になったのが原因である。**

**キャッシュ先**: `research/producers/_sources/opus-one/`（gitignored）
（`edgar/`：`fts_all.json`・`rmc_10k_2001.txt`・`rmc_10k_2004.txt`・`stz_ex211_2021.htm`〜`stz_ex211_2026.htm`・`stz_8k_2026.htm`・`stz_8k_2026_ex102.htm`・`stz_8k_20041104_ex992.txt`・`stz_8k_20051118_ex991.htm`・`stz_submissions.json` ／ `ttb/`：`ttbgov_positive_control.html`・`cola_basic_search.html`・`res_opusone.html`・`res_opusone_p2.html`・`res_overture.html`・`res_opus_wildcard.html`・`res_positive_control_dominus.html`・`cola_*.html` 6 件 ／ `labels/`：`opusone_2017_INT_LBF.jpg`・`opusone_2017_OVERLAY_LBB.jpg`・`overture_2016_front.jpg`・`opusone_2026_front.png`・`opusone_2026_back.png` ／ `ecfr/`：`cfr_9_23.html`・`cfr_9_134.html`・`cfr_9_51.html`・`cfr_4_23.html`・`cfr_4_25.html`・`cfr_4_27.html`・`search_oakville.json` ／ `insee_bpdr.json` ／ `site/`：`sitemap_index.xml`・`page-sitemap.xml`・`products-sitemap.xml`（**URL 一覧のみ。本文なし**））

---

## Confidence

reached_70: YES
estimated_completeness: 78%
confidence: Medium-High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **醸造所を 🏛 TTB の免許番号 `BW-CA-5594` と住所まで確定し、法人名 `OPUS ONE WINERY LLC` を TTB と 🏢 SEC の 2 系統で一致させた。**🔴 **合弁の両側を、それぞれの側の一次開示（🏢 SEC / 🏛 仏企業登録）で取った。**🔴 **持分 50% が 🏢 監査済み開示に明記されているのは本シリーズで稀な強度である**（Rieussec では持分比率が unconfirmed のままだった） |
| 🔴 **Overview** | 🔴 **Medium-High** | 🏛 **ラベル実物と法令で「何を名乗るワインか」が完全に固まった。**⚠️ **一方で畑・規模・歴史の厚みは造り手の言葉が無いため薄い** |
| ⚠️ **History** | ⚠️ **Low-Medium** | 🏢 **1991 年の JV 契約、2004 年の Constellation 買収、2012〜2021 年の Exhibit 21.1 掲載、2022 年以降の消失、2026 年の JV 継続まで、**日付の確実な骨格**が SEC で組めた。**🔴 **しかし創業年（canonical は 1979 年）が一次資料で確認できていない。EDGAR 全文検索が 2001 年以降しか索引しないという構造的限界による** |
| 🔴 **Location** | 🔴 **High** | 🔴 **`§ 9.23` と `§ 9.134` を本文で読み、誤って引いた `§ 9.51`（オハイオ）を本文の条名で落とした。**🔴 **ラベルが名乗るのは `NAPA VALLEY` であって `Oakville` ではないことを COLA 6 件で確定した。**🔴 **`§ 4.25(e)(3)` `§ 4.27(a)(1)` `§ 4.23(b)` の 3 条で、ラベルの各表示が法的に何を保証するかを固定した** |
| 🔴 **Farming** | 🔴 **Low** | 🔴 **本ドシエ最大の欠落。**造り手サイト不取得により栽培実務が 1 行も書けず、米国側の認証レジストリを 1 つも照会していない。**🔴 **言えるのは `§ 4.25(e)(3)(ii)` の 85% と `BW-CA-5594` が bonded winery であることだけ。**🔴 **「引いた上での不在」ではなく「引いていない」であることを明示した** |
| ⚠️ **Winemaking** | ⚠️ **Low-Medium** | 🏛 **度数（2017 = 14.0% / Overture 2016 = 14.5%）・容量・瓶の刻印・品種申告（ただし Overture・輸入業者申告）を TTB から取った。**🔴 **発酵・樽・熟成期間は皆無。canonical の `17ヶ月/新樽100%` を採用していない** |
| ⚠️ **Style** | ⚠️ **Low** | 🔴 **ラベルの自称（`A NAPA VALLEY / RED WINE`）以外に何も無い。第三者は使えないので官能記述を書いていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **`_parts.label = null` を `absent` と、**ラベル画像 2 枚の実読 ＋ TTB 第 6・7 欄の対照 ＋ 節内 52 行（19 生産者）の対照 ＋ 転記経路の陽性対照**の 4 点で決着させた。**🔴 **さらに「蔵は Overture を別ブランドとして申請し、輸入業者は Opus One の fanciful name として申請する」という**申請者による見解の割れ**を実測で摘出した。これは本シリーズで初めての形である** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **hit / collision を分離し、`producer == name` の母数 77 件（France 73 / USA 4）を実測して Batch 21 の `producer_carried` を「ボルドー型」から一般型へ訂正した。**🔴 **producer 段 shell の生成規則の不整合を 224 組の実測で示した。**🔴 **STZ の Exhibit 21.1 と 8-K の食い違いを、断定せずに記録した。**🔴 **工学的所見 3 件を記録した（うち画像キャッシュ衝突は `CDX-78` の鏡像）** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 11 項目。Oakville を名乗らせない、canonical の未検証数値を言わせない、Lafite と混同させない、Overture を断定的にセカンドと呼ばせない、認証を語らせない、再輸入経路を無視させない、の 6 経路を塞いだ** |
| **総合** | 🔴 **Medium-High — staff-usable。reached_70: YES（~78%）。** | **卓上で嘘をつく経路は塞いである。言えるのは「モンダヴィとムートンの 50/50 合弁、ラベルに 2 つの署名、オークヴィルの自家醸造所 `BW-CA-5594`、名乗るのは Napa Valley、品種は刷らない、2022 と刷るなら 2022 年収穫 95% 以上」までで、ここは**すべて連邦の公的登録か上場企業の法定開示**で裏づけがある。**<br>🔴 **欠けているのは ① 栽培実務と認証、② 発酵・樽・熟成、③ 官能記述、④ 創業年、⑤ 2022 年固有のデータ、⑥ 畑の所在と面積。**<br>🔴 **①②③⑥ の欠落は**単一の原因**に由来する —— `CDX-45` により造り手サイトを取得しなかったこと。証明された不在ではなく、**規律に従って放棄した取得**である。この点は Rieussec（造り手が公開をやめた＝証明された不在）とは性質が違う。正直に区別して記録する。**<br>🔴 **逆に本ドシエは、造り手層ゼロでも 🏛 TTB ＋ 🏛 eCFR ＋ 🏢 SEC の 3 層だけで 78% に達することを示した。**institutional 層が造り手層の代替になりうる範囲**の実測値である** |

---

## Open Questions

1. 🔴 **Opus One の創業年はいつか。1979 年は一次資料で裏が取れるか。**
   🔍 **canonical は `1979年…設立` と書き、`mouton-rothschild-1855` の `obp_note` も `Opus One（カリフォルニア、1979年〜）` と書く。**
   🏢 **本 run が SEC で取れたのは `Third Restatement of Joint Venture Agreement of Opus One dated **January 1, 1991**`（＝第 3 次改訂）までである。原契約はそれより前にある。**
   🔴 **EDGAR 全文検索は 2001 年以降しか索引しない。RMC の 1993 年 Form S-1（Exhibit 10.28 の incorporation by reference 元）を EDGAR の年次アーカイブから直接引けば、原契約の年に届く可能性がある。本 run では時間内に到達していない。**

2. 🔴 **なぜ `Opus One Winery LLC` は Constellation の Exhibit 21.1 から FY2022 に消えたのか。**
   🏢 **FY2012〜FY2021 は記載あり、FY2022〜FY2026 は 5 年連続で記載なし（実測）。`Robert Mondavi Investments` は残っている。**
   🏢 **同 Exhibit の注記は「重要性の総和が significant subsidiary に達しないものは省略しうる」と定める。**
   🔴 **2026-02-12 の 8-K が JV の存在を現在形で書いているので、売却ではない。**⚠️ **省略基準の変更か、持分構造の変更か、単なる編集判断かを述べる開示に到達していない。10-K 本文の Equity Method Investments 注記を年次で追えば分かる可能性がある。**

3. ⚠️ **COLA `16258001000415` は Opus One のラベルか Overture のラベルか。**
   🏛 **第 6 欄 `BRAND NAME` = `OPUS ONE`、第 10 欄 = `Cabernet Sauvignon` でありながら、添付画像のファイル名は `OvertureFA.jpg` / `OVERTUREBK.jpg` である。**
   ⚠️ **本 run は画像実体を取得していない（1 件 1 セッションで取り直した際に対象から漏れた）。画像を読めば 1 秒で決まる。**

4. 🔴 **【最重要の欠落】Opus One は有機／サステナブルの認証を持つか。**
   🔴 **本 run は USDA Organic Integrity Database・CCOF・Napa Green・Demeter USA のいずれも照会していない。**
   🔴 **したがって現状は「持っていない」ではなく「**調べていない**」である。次バッチで米国側の公的認証レジストリを 1 本、機械的に引ける経路として確立すべきである（フランス側の Agence Bio / HVE annuaire に相当するもの）。**
   ⚠️ **これは Opus One 固有の問題ではなく、**本プロジェクトが米国生産者に対して持っていない層**である。Napa の生産者ドシエ全体に効く。**

5. ⚠️ **OBP の 1 本は蔵から直接来たか、再輸入品か。**
   🏛 **COLA `23159001000663` の条件欄に再輸入時の表示義務が付き、`26008001000157`（2026 年、NY の輸入業者）の添付には `REIMPORTED SOMERS.png` がある。`15012001000291` は Origin コードが `51 FRANCE` である。**
   🔴 **バックラベルに `RE IMPORTED BY …` の記載があるかどうかで判別できる。物理ラベル・タスク。**

6. 🔴 **【運用判断】ToS が再掲を禁じるサイトについて、Internet Archive 経由の `📄` 層は使ってよいか。**
   🔴 **本ドシエは「アーカイブは同一コンテンツだから同じ制限が及ぶ」と判断して使わなかった。その結果 `✅` も `📄` も空になり、Farming と Style がほぼ書けなくなった。**
   ⚠️ **Rieussec では `lafite.com` の旧サイトを `📄` として大量に使い、ドシエの厚みの相当部分がそこから来ている。**両者の扱いが揃っていない。**
   🔴 **`CDX-45` の裁定と一体で Akio / CTO に上げる。**

7. 🔴 **【物理ラベル・タスク】目の前のボトルは `Opus One` か `Overture` か。**
   🔴 **ラベル最上段の 1 語で決まる（`OPUS ONE` か `OVERTURE` か）。`$1,370` はグラン・ヴァンを強く示唆するが、価格は証拠として弱い。**
   🔴 **併せて確認すべき: ヴィンテージ行が `2022` と刷られているか（2016 年時点の Overture には**ヴィンテージ行が無かった**）。**

8. 🔴 **【工学】`absent` と `unresolved` を区別する状態値が要るのではないか。**
   🔍 **本件は `producer_state: exact` かつキュヴェが**存在しない**ことがラベルで確定しているのに、`cuvee_state: unresolved` / `match_state: unresolved` / `confidence: 0.0` である。**
   🔴 **「調べ終わって解決先が無いと分かった行」と「まだ調べていない行」が同じ値で表現されているため、Closing Mode で残作業を数える際に前者が後者に混ざる。設計判断として CTO に上げる。**

9. 🔴 **【工学】producer 段 shell の生成規則は何か。**
   🔍 **`(producer_or_brand, menu)` 224 組のうち producer shell を持つのは 120 組。`inline_producer` は 64/64 で必ず持つが、`producer_heading` は 56:104 で割れる。同一節・同一 layout の Dunn（有り）と Harlan（無し）、Rieussec（有り）と Opus One（無し）が分かれる理由が説明できない。**
   🔴 **生産者ドシエの格納先が生産者によって在ったり無かったりするので、Research Layer の完了定義（`policy_research_completion_criteria`）にも影響する。**

10. ⚠️ **canonical `opus-one` の `subregion: "Napa Valley — Oakville"` と `classification: "Napa Valley Bordeaux Blend"` は、ラベルの主張とどう整合させるか。**
    🏛 **ラベルは `A NAPA VALLEY / RED WINE` としか言わない。`Oakville` は瓶詰め者住所、`Bordeaux Blend` はラベルに存在しない語である。**
    🔍 **canonical の `subregion` は「蔵の所在地」を持つのか「AVA の主張」を持つのかが定義されていない。10 件ある `Napa Valley — Oakville` レコードの他 9 件がどちらの意味で入っているかは本 run では確認していない。**
    🔴 **どちらの意味で持つかを決めないと、ラベル実読との突合が生産者ごとに違う結果になる。方針判断。**
