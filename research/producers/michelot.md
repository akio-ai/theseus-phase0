# Michelot

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Michelot"` を持つレコードは実測 0 件。**5 locus（`producer` / `classification` / `subregion` / `name` / `id`）すべてで 0 件、さらに **prose を含む全レコード全文字列走査でも `michelot` は 0 件**。**本行は matcher の取り落とし（miss）ではなく、真正の GAP である。**
> 🔍 **locus 実在の確認（`CDX-149` 型の空振り回避）**: 928 件中 `producer` 928 / `subregion` 928 / `name` 928 / `id` 928 / `classification` **856**（72 件欠落）。**5 locus のうち 4 つは全件に在り、`Michelot` の 0 は「フィールドが無いから 0」ではない。**対照として同じ走査で `meursault` は `classification` 11 / `subregion` 13 / `name` 7 / `id` 8 を返す＝**走査自体は生きている。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の `evidence` 行は「canonical 384 生産者」と刷るが、384 は引用しない**（`CDX-69`）。
> 🔴 **`proposed_canonical_producer` は intake ファイル実測で `null`。**プロンプトが `Michelot` を同ラベルで渡してきたが、**それは RAW メニュー文字列である**（ブリーフ既知欠陥）。本書は intake ファイルを優先した。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`domaine-michelot.com`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・`geo.api.gouv.fr`・INAO cahier des charges・Agence Bio opendata・TTB COLA） ／ `🏢` **機関発行者**（Ecocert France 証明書登録簿） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:ff685d9790` | `FRANCE \| WHITE > BURGUNDY` | `'Perrières,' Meursault Premier Cru` | 2016 | $700 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔴 **同一メニューに `Lignier-Michelot` が別生産者として 3 行ある**（`dbb257eafa` / `7a919935dc` / `083dd48020`、いずれも Morey-Saint-Denis）。**メニュー自身がこの 2 者を書き分けている。**→ `Michelot` を alias / 正規化キーに使うと **2 生産者・2 コミューン・4 行が 1 つに潰れる** → `CDX-284`
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=domaine-michelot.com&matchType=domain&output=json&fl=timestamp,original,statuscode&collapse=urlkey`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **468** |
> | 月次 collapse 捕捉数 | **2,793** |
> | 日付幅 | **2012-11-13 → 2026（進行中）** |
> | 年別 | 2012:49 2013:103 2014:127 2015:254 **2016:258** 2017:122 2018:302 2019:382 2020:120 2021:292 2022:156 2023:120 2024:305 2025:127 2026:76 |
> | 🔴 **OBP のヴィンテージ（2016）を挟む捕捉** | **有り。2016 年に 258 捕捉。**旧版本文を 2016 年時点で直接読める。 |
> | 🔴 **旧版に残る当該キュヴェの直接資料** | 📄 **`http://www.domaine-michelot.com/images/bouteille-vin/meursault-perrieres.png`（捕捉 `2014-07-29`）** ＝ **当該キュヴェは 2016 ヴィンテージより前から自社ラインナップに在った。** |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
> | ⚠️ 別ドメイン `michelot.com` | **2003 年から捕捉が在るが無関係。**本書は一切用いない。`domaine-chantal-michelot.com` は **CDX 0 行**（登録自体が確認できない）。 |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `domaine-michelot.com/robots.txt`（**182 B**）は本文に **`User-agent: *` / `Disallow:`（空＝禁止パス無し）** ＋ `Sitemap: .../sitemap_index.xml` を持つ。**`robots.txt` が SPA 殻を返す型ではないことを、本文中の `User-agent:` の実在で確認した。**→ **辞退 0 本、失われた被覆 0。**
> ⚠️ `mentions légales` は「Toute utilisation ou reproduction … est interdite」と定めるが、これは**取得**ではなく**再利用**の制限。本書は複製せず、出典を明示した短い引用にとどめる。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 許された 3 経路が独立に閉じ、かつ RDAP 登録日と接合した**
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏛 **機関の外部リンク** | **Agence Bio opendata** の operateur フィシュ（`siret=48903441300018`、`numeroBio 55683`）が `typeSiteWeb: 'Site Officiel'` として **`https://www.domaine-michelot.com`** を掲げる。**推測ではなく機関側から張られたリンクである。** |
> | ② 🏛 **公的フィシュ本文のメールドメイン** | 同フィシュの `email` が **`contact@domaine-michelot.com`**。**①とは別フィールドで同一ドメインが独立に立つ。** |
> | ③ 🏛 **RDAP ↔ 登記 siège の一致** | ✅ `mentions-legales` 本文: **`Domaine Michelot / 31 rue de la Velle / 21190 Meursault / 03.80.21.23.17`**。🏛 SIRENE: **SIREN `489034413` = `MICHELOT`／siège SIRET `48903441300018`／`31 RUE DE LA VELLE 21190 MEURSAULT`。住所が完全一致。** |
> | 🔴 **RDAP 登録日との接合（`CDX-93` 型の乗っ取り検査）** | `rdap.org/domain/domaine-michelot.com` → **registration `2012-02-02`**／expiration `2027-02-02`／status **`client transfer prohibited`**（通常の移管ロック。**`client hold` ではない**）。**CDX 初捕捉 2012-11-13 は登録日の後**であり、**2012→2026 の年別捕捉に空白年が 1 つも無い。**→ **ドロップ窓も無捕捉ギャップも存在しない。依拠する資料はすべて登録日以降。** |
> | 📄 **旧版による三重確認** | 📄 2016-10-25 捕捉のヘッダも **`DOMAINE MICHELOT | Viticulteurs à Meursault | 31 rue de la Velle 21190 Meursault | 03.80.21.23.17`**。**同一ドメインが 2016 年時点で登記 siège と同じ住所・同じ電話を刷っている**＝ 📄 層は SIRENE と独立に真正化される。 |
>
> ⚠️ **ただし機関リンク（経路①）そのものは本バッチで「失効ドメインを掲げ続けた」実例が計測されている。**本書が経路①を採るのは、**②（別フィールドのメール）・③（登記住所一致）・RDAP 登録日・📄 の 4 つが独立に同じ結論を返したから**であって、①単独では採らない。

---

## Identity

🔴 **本行の最大の困難は「どの Michelot か」である。以下は推定ではなく、コミューン単位の登記列挙から始めた。**

🏛 **コミューンコードの確定（`CDX-217` 型の部分一致回避）**: `geo.api.gouv.fr/communes?nom=Meursault` → **`21412`（Côte-d'Or、単一ヒット）**。同名コミューンは存在せず、部分一致混入は起こらない。
🏛 **facet の実在証明**: `recherche-entreprises` に `code_commune=21412` を効かせ、**陽性対照 `Coche-Dury@21412` → 1 件**／**陰性対照 `Coche-Dury@21000` → 0 件**。**facet は実在し、両方向に効く。**

### Meursault（21412）で `Michelot` を名に持つ登記法人 —— 実測 7 件（全件列挙）

| 法人名 | SIREN | NAF | 設立 | 状態 / 閉鎖 | 2016 年に稼働 | 判定 |
|---|---|---|---|---|---|---|
| **`MICHELOT`**（SARL、31 rue de la Velle） | **`489034413`** | **`46.34Z`** 飲料卸 | **2006-02-01** | **`A` 活動中** | ✅ **稼働** | 🔴 **本命。ブランド「Domaine Michelot」を担う法人** |
| `MESTRE MICHELOT`（12bis rue de Mazeray） | `831154984` | `01.21Z` 葡萄栽培 | **2017-07-26** | `A` 活動中 | ❌ **存在せず** | **除外（ヴィンテージ後に設立）** |
| `CHANTAL MICHELOT`（33 rue de la Velle） | `314981622` | `01.21Z` 葡萄栽培 | 1979-01-01 | `C` / **2024-05-31 閉鎖** | ✅ **稼働** | ⚠️ **除外しきれない対抗候補** |
| `ODILE MESTRE (MICHELOT)` | `330349747` | `47.71Z`（siège は Beaune の衣料店） | 1983-10-01 | `C` / **2015-12-31 閉鎖** | ❌ **2016 収穫前に閉鎖** | **除外（日付）** |
| `BERNARD MICHELOT` | `778232660` | `01.1G` | （`1900-01-01` プレースホルダ） | `C` / **2009-08-31 閉鎖** | ❌ | **除外（日付）** |
| `GENEVIEVE MICHELOT`（24 rue de la Velle） | `314981523` | `01.1G` | 1979-01-01 | `C` / **2005-12-31 閉鎖** | ❌ | **除外（日付）** |
| `SCI MM`（12bis rue de Mazerey） | `503394181` | `68.20B` 不動産 | 2008-03-27 | `A` | ✅ | **除外（NAF＝不動産。ワインを造らない）** |

⚠️ **`ODILE MESTRE (MICHELOT)` は、entity 直下の `liste_enseignes` が `['BABY DOLL']` を返す。**これは **2008-12-01 に開設された Beaune の `47.71Z`（衣料小売）établissement の属性**であって、**同法人が 31 rue de la Velle に持っていた `01.21Z`（葡萄栽培）établissement とは別窓である。**🔴 **enseigne を法人属性として読むと「Odile Mestre = BABY DOLL という衣料事業」という誤結論に着地する。**ブリーフが警告した「enseigne は établissement 単位で独自の日付窓を持つ」型が、本生産者で実際に成立した。

### 県内に散る同姓 —— 実測（`departement=21` ＋ `activite_principale=01.21Z`、陽性/陰性対照済み）

**8 件**: `MESTRE MICHELOT`（Meursault） / **`LIGNIER MICHELOT`（Morey-Saint-Denis、SIREN `409069689`）** / `DOMAINE ALAIN MICHELOT`（Nuits-Saint-Georges、`492408430`） / `ALAIN MICHELOT`（同、`315861526`、2006 閉鎖） / `JEAN MICHELOT`（Pommard、`309882058`、2011 閉鎖） / `CHANTAL MICHELOT`（Meursault） / `MARIE DUBRULE (MICHELOT)`（Nuits-Saint-Georges、2017 閉鎖） / `INDIVISION JEAN MICHELOT`（Pommard、2012 閉鎖）。

🔴 **`Michelot` は Côte-d'Or だけで 4 コミューン（Meursault / Morey-Saint-Denis / Nuits-Saint-Georges / Pommard）に跨る姓である。**⚠️ **intake の `_collision_risk` は本行に `"LOW"` を付けているが、これは誤りである** → `CDX-288`

### 結論

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Michelot` ／ `'Perrières,' Meursault Premier Cru` ／ 2016 ／ $700 | 🔍 OBP |
| 造り手の自称 | **`Domaine Michelot`**（全ページの `<title>`・`mentions légales` 本文） | ✅ |
| 2016 年当時の自称 | **`DOMAINE MICHELOT | Viticulteurs à Meursault`**（📄 2016-10-25 捕捉） | 📄 |
| 輸出時の歴史的名義 | **`Michelot-Buisson`**（1960 年代以降の輸出名義。造り手の historique 本文） | ✅ |
| 法人（醸造・販売） | **`MICHELOT`（SARL）／SIREN `489034413`／siège SIRET `48903441300018`** | 🏛 |
| 法人（葡萄栽培・2017 年以降） | **`MESTRE MICHELOT`／SIREN `831154984`** | 🏛 |
| 住所 | **31 rue de la Velle, 21190 Meursault** | 🏛 ✅ 📄 |
| Gérant | **`MESTRE Jean-François Philippe`（生 1963-10）** | 🏛 |
| 現世代 | **Nicolas MESTRE**（`mentions légales` の Directeur de publication） | ✅ |
| ドメイン | `domaine-michelot.com`（WordPress + Yoast・制作 Calico・ホスティング O2SWITCH） | ✅ |

**Canonical Name（提案・実行しない）**: `Domaine Michelot`
**Aliases**: `Michelot`（メニュー印字） / `Michelot-Buisson`（歴史的輸出名義） / 🏛 SIRENE 表記 `MICHELOT`
🔴 **`Michelot` 単独は alias にも正規化キーにもしてはならない**（`CDX-284`）。

### 🔴 単一法人に絞りきれるか —— ブランドは絞れる／2016 年の栽培主体は絞れない

**絞れた部分（証拠）**
- Meursault で **Meursault 1er Cru Perrières を公表している `Michelot` は 1 者のみ**（✅ `/vins/meursault-perrieres-premier-cru/`、0.49 ha）。
- 📄 **2014 年時点で同ドメインに `meursault-perrieres.png` が在る**＝ 2016 ヴィンテージ以前からの常設キュヴェ。
- 🏢 **Ecocert 登録簿は `MICHELOT`（31 rue de la Velle）の活動を「Fabricant & Transformateur, Grossiste spécialisé」と記す**＝**醸造・瓶詰を行う主体である。**🏛 Agence Bio の production code も **`11.02 Vins de raisin`**。
- ⚠️ **したがって NAF `46.34Z`（飲料卸）は本件では「造り手でない証拠」にならない。** → `CDX-287`

**絞れなかった部分（正直に残す）**
- 🔴 **2016 年収穫時、31 rue de la Velle の「栽培」法人は登記上 空白である。**`ODILE MESTRE (MICHELOT)` の `01.21Z` établissement は **2015-12-31 に閉鎖**、後継 `MESTRE MICHELOT` の設立は **2017-07-26**。**2016 年の葡萄を誰の名義で栽培したかを、公的登記は閉じない。**
- ⚠️ **`DOMAINE CHANTAL MICHELOT`（SIREN `314981622`、33 rue de la Velle）は 2016 年に稼働していた別法人であり、商号に `Michelot` を含む。**現在は Domaine Michelot のチーム頁に「Chantal」として載り（✅）、自法人は 2024-05-31 に閉鎖、Ecocert 証明も 2024-10-26 に `ARRETEE`。🏛 Agence Bio の production code は **`01.21.12 Raisin de cuve`（醸造用葡萄）のみで `11.02` を持たない**＝**少なくとも 2020 年以降は瓶詰主体として登録されていない。**⚠️ **ただし 2016 年時点の登録は存在せず、これは 2016 年についての証拠ではない。**
- ❓ **`Domaine Chantal Michelot` 名義の Perrières の実在／不在は、いずれの公的経路でも肯定も否定もできなかった。**（TTB COLA は下記のとおり陽性対照が死んでおり、**不在を報告できない。**）

🔴 **判定**: **ブランド／醸造主体は `Domaine Michelot`（SARL `MICHELOT`, SIREN `489034413`）に高い確度で結びつく。**しかし **① 2016 年の栽培名義は登記上の空白、② 対抗候補 `Domaine Chantal Michelot` を陽性証拠で排除できていない。**→ **フロアでは「Meursault の Domaine Michelot」と言ってよいが、法人・栽培主体の断定はしない。**→ §Open Questions に **physical-label task** を立てた。

---

## Overview

✅ **Domaine Michelot は Côte-d'Or の Meursault 村、31 rue de la Velle に構える家族経営のドメーヌである。**造り手自身は「Au coeur de Meursault, depuis 7 générations（Meursault の中心で 7 世代）」と名乗り、**現在の栽培面積を 17 ヘクタール**、その大半を Meursault に置き、Santenay と Puligny-Montrachet の区画がレンジを補うと記す（✅ 現行トップ頁）。運営は **7 代目 Nicolas MESTRE が父 Jean-François MESTRE とともに**担う。

🔴 **ただし OBP 行のヴィンテージ（2016）当時、造り手は自分を「6 générations」「19 hectares」と記していた**（📄 2016-10-25 捕捉）。**世代表記は 6→7 に、面積は 19→17 ha に変化している。**⚠️ **現行サイトの 17 ha を 2016 年のボトルの説明に使ってはならない。**

🏛 **法人構造は「栽培」と「醸造・販売」に分かれている。**Ecocert 登録簿上、**`MICHELOT`（31 rue de la Velle）＝ Fabricant & Transformateur（醸造・加工）**、**`MESTRE-MICHELOT`（12bis rue de Mazeray）＝ Agriculteur, production végétale（栽培）**。この分割が SIRENE 上の NAF の食い違い（`46.34Z` と `01.21Z`）の正体である。

---

## History

✅ **以下はすべて造り手自身の `historique` 頁の記述である（🏛 登記の日付と矛盾しない範囲で採る）。**

- **1800 年代**: Michelot 家はもと**樽職人（tonneliers）**で、1800 年代に vigneron となった。
- **Alfred Michelot（1901 年生）**が叔父 Jules と父 Jean-Baptiste の畑を継ぐ。Jeanne Garnier（通称 Philomène）との間に **1926 年 Bernard 誕生**。
- **1949 年**: Bernard Michelot が **Lucie Buisson** と結婚。
- 🔴 **1960 年代 —— 決定的な転換点。**それまで**ワインを négoce に樽売り（en vrac）していた**が、**Bernard が自社瓶詰に踏み切る。**Alexis Lichine の Tastevin で **1964・1966・1971 年に受賞**し、これを足がかりに **`Michelot-Buisson` の名で輸出を開始**した。
- **1970 年代**: 1950〜60 年代生まれの「Michelot 姉妹」が畑・ラベリング・事務に加わり、個人客とフランスのレストラン、次いで海外へ直販を広げる。
- **1985 年**: 末娘 **Odile** が **Santenay の栽培家一族出身の Jean-François MESTRE** と結婚、Jean-François が Michelot 家に加わりドメーヌを近代化。
- **2000 年代**: Odile と Jean-François の長男 **Nicolas MESTRE** が畑と醸造の実験に取り組む。
- 📄 **2016 年 4 月 10 日、サイトに「Hommage à Bernard Michelot」の記事が立つ**（📄 2016-10-25 捕捉のトップ頁「Dernieres actus」）。**OBP のヴィンテージはこの年の収穫である。**

🏛 **登記はこの物語の骨格を裏づける**: `BERNARD MICHELOT`（SIREN `778232660`）は実在の登記法人で 2009-08-31 に閉鎖。娘たちの `GENEVIEVE MICHELOT`・`CHANTAL MICHELOT`・`ODILE MESTRE (MICHELOT)` も個別法人として 1979〜1983 年に登記されている。**Meursault の `Michelot` が複数法人に分かれているのは、この姉妹世代の分割に由来する。**

---

## Location

🏛 **AOC Meursault —— cahier des charges を自分で読んだ（節ごと）。**

**取得経路と真正性検査**: `https://extranet.inao.gouv.fr/fichier/pno-cdc-AOC-Meursault-cn250612.pdf`（**952,374 B・`Content-Type: application/pdf`・マジックバイト `%PDF-`**、19 頁）および `https://extranet.inao.gouv.fr/fichier/PNOCDC-Meursault.pdf`（**453,328 B・PDF**、15 頁）。
⚠️ **MIME 判別対照**: 同ホストの実在しないファイル名 `ZZZZ_control_none.pdf` は **HTTP 200 / `text/html` / 6,897 B** を返す。**ステータスもサイズも判別子にならず、MIME とマジックバイトだけが判別子である**（ブリーフの警告を本セッションで再現）。

⚠️ **両 PDF は「Procédure nationale d'opposition」文書である。**本文が明記する現行の根拠は **「cahier des charges … homologué par le décret n° 2011-1689 du 28 novembre 2011, JORF du 30 novembre 2011」**、AOC 自体は **1937 年 7 月 31 日の décret で当初認定**。**新しい方（`cn250612`）は 2025 年 6 月 11–12 日の Comité national の avis を受けた諮問稿であり、「現行法令そのもの」ではない。**本書が引く数値は**両稿で一致するものに限った。** → `CDX-290`

🔍 **抽出生存対照（zero を信じる前に走らせた）**
| 対照 | `cn250612` | `PNOCDC` |
|---|---|---|
| `MEURSAULT`（存在必須） | 3 | 4 |
| `appellation` | 57 | 67 |
| `é`（ダイアクリティカル生存） | 1,163 | 826 |
| `ZZQQXX`（陰性対照） | **0** | **0** |
| **`Perrières`（生・アクセント付）** | **5** | **7** |
| `Perrieres`（アクセント無） | 0 | 0 → **正規化＋脱アクセント後 5 / 7** |

🔴 **ハイフン折り返しの偽ゼロを本文で実測した**: `Côte-d'Or` の素の出現数は **`cn250612` で 0**。だが正規表現 `C[oô]te\s*-\s*d\s*['']\s*Or` では **3 件**ヒットする（本文には `Côte -d'Or` と空白が注入されている）。**PDF の 0 を「不在」と読んではならないことが、同一文書内で証明された。**

**節ごとの確認**

- 🏛 **II.3° —— `Perrières` は公式の premier cru climat リストに載る。**「Le nom de l'appellation d'origine contrôlée peut être suivi du nom d'un des climats énumérés ci-après, pour les vins répondant aux conditions de production fixées pour la mention « premier cru »」に続く **LISTE DES CLIMATS** に **« Perrières »** が明記される。**公式綴りは `Perrières`（アクセント・グラーヴ、複数形）。**
- 🔴 **`Clos des Perrières` は `Perrières` とは別の独立した climat として同リストに並ぶ。**⚠️ **両者を同一視してはならない。**旧稿の地籍対応表では **`Perrières` ＝ `Les Perrières Dessus`（一部）＋ `Aux Perrières`（一部）＋ `Les Perrières Dessous`（一部）**、**`Clos des Perrières` ＝ `Les Perrières Dessous`（一部）**と、**構成地籍が異なる。**
- ⚠️ **さらに `Chaumes des Perrières`（一部）は `Perrières` ではなく `Genevrières` に属する。**「Perrières と名の付く地籍＝ Perrières」ではない。
- 🏛 **`Perrières` は「Vins tranquilles blancs ou rouges」**＝赤白いずれも認められる。**本行が WHITE セクションに在ることは適法**（Chardonnay）。
- 🏛 **IV.1° 地理的範囲**: 「La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Meursault dans le département de la Côte-d'Or.」**収穫・醸造・熟成すべてが Meursault コミューン内。**
- 🏛 **VII.2° 成熟度（premier cru 白）**: **最低糖度 187 g/L**、**最低自然アルコール度 11.5%**（両稿一致。村名 blanc は 178 g/L・11%）。
- 🏛 **VIII.1° 収量（premier cru 白）**: **rendement 55 hl/ha ／ rendement butoir 62 hl/ha**（村名 blanc は 57 / 64）。
- 🏛 **VI.1°a 植密度**: **最低 9,000 pieds/ha**、畝間 ≤1.25 m、株間 ≥0.50 m。**灌漑は禁止（VI.3°）。**

🔴 **`Perrières` は Meursault 固有の名ではない。**🔍 THÉSEUS の canonical 内だけでも、`Domaine Arnaud Lambert / Saumur Blanc "Les Perrières"`（Loire・Saumur）と `Domaine de Bellevue "Granit" Clos des Perrières`（Loire・Muscadet Sèvre-et-Maine）が別 climat として存在する。**appellation を落として `Perrières` だけで突合してはならない。**

✅ **当該区画（造り手の記述）**: Perrières は **Meursault と Puligny-Montrachet のコミューン境**に位置する **2 区画**から成る。**第 1 区画は Clos des Perrières の左手**、粘土石灰質の土壌に溶岩質の下層土。**第 2 区画は Perrières の石切場（carrière）を見下ろす斜面上部**、白色マルヌと白色岩を含む非常に石灰質の土壌。**南向き・標高 250〜300 m・0.49 ha。**

---

## Farming

🔴🔴 **2016 年のボトルについて「オーガニック」と言ってはならない。これは本書で最も重要な事実である。**

✅ **造り手自身の記述（`pratiques-viticoles` 頁、逐語）**: 「**Nos vins sont certifiés BIO à partir du millésime 2023.** Nous utilisons uniquement des produits biologiques dans les vignes depuis 2012, nous nous sommes finalement lancés dans la certification à partir de 2021.」
→ **認証されたワインは 2023 ヴィンテージから。**畑で有機資材のみを使うのは 2012 年から（**自称であり認証ではない**）。

🏛 **Agence Bio opendata による独立確認**（対照: 陰性 `siret=99999999999999` → **0**／陽性 `nom=Coche` → **27**。**返却された `siret` を毎回突合した**）

| 主体 | SIRET | numeroBio | 認証機関 | `certificats[].etatCertification` | `dateEngagement` | production code |
|---|---|---|---|---|---|---|
| **`MICHELOT`（醸造・瓶詰）** | `48903441300018` | 55683 | Ecocert France | **`ENGAGEE`** | **`2023-06-06`** | **`11.02 Vins de raisin`** ほか |
| `MESTRE MICHELOT`（栽培） | `83115498400015` | 8517 | Ecocert France | **`ENGAGEE`** | **`2020-02-21`** | `01.21.12 Raisin de cuve` |
| `DOMAINE CHANTAL MICHELOT` | `31498162200017` | 8513 | Ecocert France | **`ARRETEE`（`dateArret 2024-10-26`）** | `2020-02-21` | `01.21.12 Raisin de cuve` |
| `ODILE MESTRE (MICHELOT)` | `33034974700015` | — | — | **登録無し（0 件）** | — | — |
| `BERNARD MICHELOT` / `GENEVIEVE MICHELOT` | `77823266000010` / `31498152300017` | — | — | **登録無し（0 件）** | — | — |

🔴 **どの主体の engagement も 2016 年収穫より後である（最も早いもので 2020-02-21、醸造主体は 2023-06-06）。**→ **2016 年 Perrières は有機認証ワインではない。**「ビオ」「オーガニック」「ビオディナミ」いずれも**このボトルについては言えない。**

⚠️ **`etatCertification` は API の**トップレベル**では `null` を返す。**実際の状態は **`certificats[].etatCertification` の入れ子**に在る（`ENGAGEE` / `ARRETEE`）。**トップレベルだけを読むと「認証状態不明」に落ちる。** → `CDX-285`
⚠️ **`recherche-entreprises` の `est_bio` は本件でも判断に使っていない**（ブリーフの警告どおり、有効な認証だけを追う挙動のため）。

✅ **2016 年について言える栽培の中身（造り手の記述。ただし年代が特定できるものと、できないものを分ける）**
- **年代の裏が取れるもの**: 「畑で有機資材のみ」＝ **2012 年以降**（造り手の自称、✅）。したがって **2016 年は「有機資材のみを使う無認証栽培」だった、という造り手の主張が存在する**——**認証ではない**と必ず添える。
- ⚠️ **年代が特定できないもの（2016 年のボトルに使わない）**: 「植密度は歴史的に **11,000 pieds/ha**」「**2020 年以降**、新植で低密度を試験中」「浅耕による除草管理」「BIO 資材に**煎じ液（tisanes）**を加える」「Guyot と Cordon de Royat、新植には **Guyot Poussard**」。**このうち `2020 年以降` と明記された低密度試験は 2016 年に存在しない。**tisanes は BIO 資材に添えるものとして書かれており、**BIO 転換前の 2016 年に行われていた保証は無い。**

⚠️ **造り手の「認証は 2021 年から」と 🏛 Agence Bio の栽培主体 `dateEngagement 2020-02-21` は 1 年ずれる。**どちらも一次だが一致しない。**年を断定せず「2020〜2021 年に転換着手、ワインの認証は 2023 ヴィンテージから」と言う。**

---

## Winemaking

⚠️🔴 **以下は現行サイトの記述であり、造り手はこれに年代を付していない。2016 年のボトルの説明に流用してはならない。**（`L'Effet Millésime` という頁を別に持つほど造り手はヴィンテージ差を意識するが、**過去の醸造法の履歴は公表していない。**）

✅ **Chardonnay（現行）**
- 収穫は**手摘み**。hotte で受け、box でキュヴリーへ運搬。
- ミレジムに応じ、**除梗・破砕**するか、**そのまま空気圧プレス**に入れるかを選ぶ。
- 果汁は**低温による静置デブルバージュ**。
- 🔴 **発酵容器を 3 素材に分ける**——**木（228 L / 500 L のオーク樽、新樽比率 10〜15%）**、**セラミック（400〜1,200 L の炻器・磁器のジャー）**、**ガラス（220 L の Wineglobe）**。造り手は各素材の寄与を「樽＝複雑さ・骨格・タンニン・微酸化」「ジャー＝緊張感・還元・柑橘・果実」「Wineglobe＝発酵のエネルギー、純度と冷涼で明るい側面」と説明する。
- アルコール発酵は各容器内で**数日**。
- **MLF は熟成中に進行**（12 ヶ月の élevage 中）。
- 澱引き後、**アペラシオンごとにステンレスタンクで 5〜6 ヶ月アッサンブラージュ**して均質化・再活性化してから瓶詰。
- **総熟成期間 16〜18 ヶ月**。⚠️ **例外は `Meursault Grès` のみで、炻器の卵でさらに 1 年延長。**

✅ **Pinot Noir（現行）**: 手摘み・カゴ運搬 → 自動選果台 → ミレジムに応じ除梗 → ステンレスタンクで軽い低温マセラシオン → **約 2 週間**のアルコール発酵（ルモンタージュ／ピジャージュは必要に応じ調整）→ 樽詰（Bourgogne の一部はタンク据置）。

❓ **2016 年の Perrières の醸造値（新樽比率・容器構成・熟成月数）は、✅ にも 📄 にも見つからなかった。**📄 2016 年当時のサイトは各キュヴェの技術頁を持たず、Wineglobe・炻器ジャーへの言及も無い。**「2016 年の Perrières は Wineglobe を使った」とは言えない。**

---

## Style

✅ **Meursault Perrières 1er Cru（造り手自身のテイスティング記述）**
- **柑橘（agrumes）のノート、強いミネラリティ、塩味（salinité）、スパイス。**「grande persistance aromatique（長い余韻）」。
- 🔴 **造り手が繰り返し挙げる固有の香り**: 「Nous trouvons **très régulièrement** lors des dégustations, des notes de **poivre blanc** et autres épices à la fois au nez et en bouche.」——**白胡椒。**造り手が「非常に規則的に」見出すと書く、このキュヴェ固有の記述子である。
- **飲み頃**: 「A boire généralement entre **5 et 10 ans après la mise en bouteilles** ou plus !」🔍 **2016 ヴィンテージは 2026 年 8 月現在、造り手の言う窓の上端かそれを超える位置に在る。**
- **相性**: 魚、甲殻類（**より熟成したものと**）、フォワグラ、リ・ド・ヴォー。

✅ **村としての Meursault（造り手の記述）**: 石灰質土壌とマルヌ質土壌の間で変化し、マグネシウム石灰岩のニュアンスを含む。**最良の土地は標高 260 m 前後。**Meursault の畑は約 400 ha、**95% 超が Chardonnay。**

---

## Important Cuvées

🔴 **OBP 行に対応するキュヴェ**

| 項目 | 値 | 層 |
|---|---|---|
| **メニュー印字** | `'Perrières,' Meursault Premier Cru` ／ **2016** ／ **$700** | 🔍 OBP |
| 造り手の頁 | `/vins/meursault-perrieres-premier-cru/`「**Meursault Perrières Premier Cru**」 | ✅ |
| 法定上の位置 | **AOC Meursault ＋ climat `Perrières` ＋ mention `premier cru`**（CDC II.3°） | 🏛 |
| 面積 | **0.49 ha**（**2 区画**） | ✅ |
| 品種 | **Chardonnay** | ✅ |
| 向き・標高 | **南向き・250〜300 m** | ✅ |
| 仕立て | **Cordon de Royat ＋ Guyot simple** | ✅ |
| ヴィンテージを挟む実在確認 | 📄 **`meursault-perrieres.png`（2014-07-29 捕捉）** | 📄 |
| 技術資料 | ✅ 頁に「Télécharger la fiche technique」リンクが在る（**本書は内容を取得していない**） | ✅ |

🔍 **メニュー印字と法定表記の整合**: CDC II.3° は「mention « premier cru » を付し、かつ climat 名を続ける」形と「climat 名のみを続ける」形の両方を認める。**`Perrières, Meursault Premier Cru` は適法な表記の並べ替えであり、メニュー側に誤りは無い。**

✅ **現行ラインナップ（`vins-sitemap.xml` 実測 19 URL、うち製品 18 件）**
**Meursault 1er Cru**: `Perrières` / `Charmes` / `Genevrières` / `Poruzot` ——**4 つ。**
**Meursault（村名・リュディ）**: `Les Narvaux` / `Grès` / `Sous la Velle` / `Clos Saint-Félix` / `Grands Charrons` / 素の `Meursault`。
**その他**: `Puligny-Montrachet` / `Santenay Gravières 1er Cru` / `Santenay La Comme 1er Cru` / `Bourgogne Côte d'Or`（＋ `Malpoiriers` / `Clos de Montmeix` / rouge） / `Vin de France "La Carrière"`。

⚠️ **`Perrières` と `Clos des Perrières` は別 climat（CDC）であり、Domaine Michelot が公表するのは `Perrières` のみ。**「Clos des Perrières を持っている」とは言えない。**造り手が書くのは「第 1 区画が Clos des Perrières の**左手**にある」ということだけである。**

---

## Staff Notes

**core 3（これだけ言えれば足りる）**
1. **Meursault 村の中心、31 rue de la Velle にある家族ドメーヌ。**もと樽職人の一族が 1800 年代に vigneron となり、**1960 年代に Bernard Michelot が樽売りをやめて自社瓶詰に踏み切ったこと**が転機。輸出は **`Michelot-Buisson`** の名で始まった。現在は 7 代目 **Nicolas Mestre** が父 Jean-François と運営。
2. **Perrières は Meursault 1er Cru の中でも Puligny との境にある区画で、ここは 0.49 ha の 2 区画のみ。**片方は **Clos des Perrières の隣**、もう片方は**石切場を見下ろす斜面上部**の非常に石灰質な土壌。
3. **味の軸は「柑橘＋強いミネラル＋塩味」、そして造り手自身が繰り返し挙げる白胡椒とスパイス。**魚・甲殻類のほか、**フォワグラやリ・ド・ヴォーにも合わせる**というのが造り手の提案。**2016 年は造り手の言う飲み頃の窓（瓶詰後 5〜10 年）の上端。**

⚠️ **must-not-say（本ドシエで最も重要な節）**

⚠️ ① 🔴🔴 **「オーガニック」「ビオ」「ビオディナミ」と言わない。**造り手自身が「**認証は 2023 ヴィンテージから**」と明記し、🏛 Agence Bio の engagement は醸造主体 **2023-06-06**、栽培主体 **2020-02-21**。**いずれも 2016 年収穫より後。**言えるのは「**畑で有機資材のみを使うようになったのは 2012 年からだと蔵は言っているが、2016 年は認証ワインではない**」まで。

⚠️ ② 🔴 **「Michelot」だけで producer を確定して語らない。**Meursault だけで **7 法人**、Côte-d'Or の葡萄栽培 NAF だけで **8 法人**が同姓を持つ。**同じメニューに `Lignier-Michelot`（Morey-Saint-Denis）が別行で 3 本ある。**さらに Nuits-Saint-Georges には `Domaine Alain Michelot`、Pommard には `Jean Michelot` が在る。**「Michelot＝この Meursault のドメーヌ」と即断しない。**

⚠️ ③ 🔴 **`Perrières` と `Clos des Perrières` を混同しない。**🏛 CDC はこの 2 つを**別々の climat** として列挙し、構成地籍も異なる。**Domaine Michelot が持つのは `Perrières` のみ。**「Clos des Perrières の隣の区画」であって「Clos des Perrières」ではない。⚠️ **`Chaumes des Perrières` に至っては `Genevrières` 側である。**

⚠️ ④ **現行サイトの数字を 2016 年のボトルに使わない。**📄 2016 年当時の自称は「**6 générations / 19 hectares**」、現行は「**7 générations / 17 hectares**」。**「7 世代 17 ヘクタールのドメーヌの 2016 年」は事実の混線である。**

⚠️ ⑤ 🔴 **Wineglobe・炻器ジャー・新樽 10〜15%・熟成 16〜18 ヶ月を 2016 年の Perrières に当てない。**これらは造り手が**年代を付さずに**現行の醸造として書いているもので、📄 2016 年当時のサイトには一切現れない。**聞かれたら「2016 年当時の仕込みの詳細を蔵は公表していない」と答える。**

⚠️ ⑥ **綴りは `Perrières`（アクセント・グラーヴ、複数形）。**🏛 CDC の公式リスト表記であり、造り手の表記でもある。**`Perrieres` は機械層（URL スラッグ）の表記である。**

⚠️ ⑦ **「Perrières＝Meursault の畑」と言い切らない。**`Perrières` という climat 名は他産地にも在る（🔍 THÉSEUS の canonical 内だけでも Saumur と Muscadet に実在）。**appellation とセットで言う。**

⚠️ ⑧ **点数・第三者評価は本書に無い。**⚠️ **`Michelot-Buisson` 時代の Tastevin 受賞（1964・1966・1971）は造り手の historique に基づく歴史的事実であって、このボトルの評価ではない。**混ぜない。

⚠️ ⑨ **「グラン・クリュ」と言わない。**Meursault に grand cru は無く、`Perrières` は **premier cru**。メニュー印字も `Premier Cru` で正しい。

---

## Akio's Insight

---

## Canonical Conflict

**なし。**

🔍 **実測の根拠**: canonical 928 レコードに対し、`producer` / `classification` / `subregion` / `name` / `id` の 5 locus すべてで `michelot` は **0 件**。**prose を含む全レコード全文字列走査でも 0 件。**→ **重複も競合も発生しえない。本行は canonical に存在しない生産者を指す純粋な GAP である。**

🔍 **近傍（衝突ではないが、昇格時に触れる相手）**: canonical には **Meursault 1er Cru `Les Perrières` が 3 件**存在する——`coche-dury-perrieres`（Domaine Coche-Dury）／`lafon-perrieres`（Domaine des Comtes Lafon）／`roulot-perrieres`（Domaine Roulot）。**いずれも producer が異なるため競合しない。**⚠️ **ただし `Perrières` を cuvée キーに使う正規化を導入すると、この 3 件と本行が同一キーに落ちる。**さらに canonical 内には別産地の `Perrières` が 2 件（`lambert-perrieres` = Saumur、`bretaudeau-granit` = Muscadet `Clos des Perrières`）在る。**cuvée キーは必ず appellation と対にすること。**

---

## Sources

**✅ 造り手の署名層（`domaine-michelot.com`、2026-08-09 取得）**
- `/`（トップ・109,104 B）／`/le-domaine/historique/`／`/le-domaine/lequipe-du-domaine/`／`/des-racines-au-verre/pratiques-viticoles/`／`/des-racines-au-verre/vinification/`／`/vins/meursault-perrieres-premier-cru/`／`/mentions-legales/`
- `/robots.txt`（182 B・`User-agent: *` / `Disallow:` 空）／`/sitemap.xml` → `sitemap_index.xml`／`/vins-sitemap.xml`（19 URL）／`/page-sitemap.xml`（11 URL）

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`：ユニーク URL **468**、月次 collapse **2,793**、2012-11-13 → 2026、**空白年ゼロ**
- `web/20161025171927/http://www.domaine-michelot.com/`（2016 年当時のトップ：**6 générations / 19 hectares** / 「Hommage à Bernard Michelot」2016-04-10）
- `web/20171116142046/...`（同内容を 2017 年にも確認）
- `web/20140729063448/.../images/bouteille-vin/meursault-perrieres.png`（**当該キュヴェの 2014 年時点の実在**）

**🏛 公的登記・法令**
- `geo.api.gouv.fr/communes?nom=Meursault` → **`21412`**（単一）
- `recherche-entreprises.api.gouv.fr`：`code_commune=21412` × `Michelot` → **7 法人**（陽性 `Coche-Dury@21412`=1／陰性 `@21000`=0）；`departement=21` × `activite_principale=01.21Z` × `Michelot` → **8 法人**（陽性/陰性対照済）
- `rdap.org/domain/domaine-michelot.com` → registration **2012-02-02**、status `client transfer prohibited`
- `opendata.agencebio.org/api/gouv/operateurs/`：陰性 `siret=99999999999999` → **0**、陽性 `nom=Coche` → **27**。対象 6 SIRET を個別照会し、返却 `siret` を毎回突合。
- INAO `extranet.inao.gouv.fr/fichier/pno-cdc-AOC-Meursault-cn250612.pdf`（952,374 B・PDF・19 頁）／`PNOCDC-Meursault.pdf`（453,328 B・PDF・15 頁）。判別対照 `ZZZZ_control_none.pdf` → 200 / `text/html` / 6,897 B。

**🏢 機関発行者**
- Ecocert France 証明書登録簿：`certificat.ecocert.com/entreprise/E358726B-…`（**`MICHELOT` / 31 rue de la velle / 活動 = Fabricant & Transformateur, Grossiste spécialisé**）／`…/91A1D6CC-…`（**`MESTRE-MICHELOT` / 12 Bis rue de Mazeray / 活動 = Agriculteur (production végétale)**）。⚠️ `DOMAINE CHANTAL MICHELOT` の旧式証明書 URL（`index.php?…id=221734`）は **404 Not Found**（Microsoft-Azure-Application-Gateway）。

**⚠️ 沈黙／不在を報告できない register**
- 🔴 **TTB COLA —— 陽性対照が死んだ。不在を報告しない。**`BOLLINGER` / `MEURSAULT` / `COCHE` / `MICHELOT` の 4 語すべてで **HTTP 200・46,618〜48,774 B・本文に `enable JavaScript`**（ブリーフが記載する第 6 の沈黙形態）。**陽性対照 3 語がいずれも壁に当たっているため、`MICHELOT` の結果は「COLA に登録が無い」ことを一切意味しない。**
- ⚠️ **eAmbrosia（EU GI 登録簿）は SPA 殻（1,881 B）**しか返さず、API エンドポイントを特定できなかった。**INAO の CDC で代替した（同一 AOC の一次法令であり、別 AOC の代用ではない）。**
- ⚠️ `www.inao.gouv.fr` の 404 頁は **49,986 B** と大きい。**サイズは判別子にならない。**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 全 7 法人列挙（対照済）＋ ✅ mentions légales ＋ 🏢 Ecocert ＋ 📄／🔴 **2016 年の栽培名義は登記上空白・対抗候補を排除しきれず** | **75%** |
| Overview | ✅ 現行 ＋ 📄 2016 年版（**差分を明示**）＋ 🏛 法人構造 | **90%** |
| History | ✅ 7 世代分の記述 ＋ 🏛 登記日付による裏づけ | **90%** |
| Location | 🏛 CDC 本文（II.3° / IV.1° / VI.1°/3° / VII.2° / VIII.1°）を節ごとに確認 ＋ 抽出生存対照 ＋ ✅ 区画記述 | **95%** |
| Farming | 🔴 **認証日 × ヴィンテージの判定が確定（2016＝非認証）**。✅ ＋ 🏛 Agence Bio ＋ 🏢 Ecocert が一致／⚠️ 2016 年の具体的な畑作業は不明 | **85%** |
| Winemaking | ✅ 現行は詳細／🔴 **2016 年の値は ✅ 📄 とも沈黙。年代付けができない** | **45%** |
| Style | ✅ 当該キュヴェ固有の記述（白胡椒・柑橘・塩味・飲み頃・相性）が一次で在る | **85%** |
| Important Cuvées | ✅ 区画・面積・仕立て ＋ 📄 ヴィンテージ前の実在 ＋ 🏛 法定表記の整合 ＋ ✅ 全 18 製品列挙 | **90%** |
| Canonical Conflict | 🔍 5 locus ＋ 全文字列走査で 0 を確定、locus 実在も確認 | **100%** |
| **総合** | | **🔴 82%** |

reached_70: YES

**帯**: **Medium-High**。✅ 一次層が 7 頁、🏛 が独立に 5 系統（SIRENE / INSEE geo / RDAP / INAO CDC / Agence Bio）、🏢 が 1 系統（Ecocert）、📄 が 468 ユニーク URL・空白年ゼロ。**ドメインの真正性は許された 3 経路すべてが独立に閉じ、RDAP 登録日（2012-02-02）が依拠資料のすべてを先行する。**
**天井の理由**: ① **2016 年収穫時の栽培法人が登記上の空白**（前身 2015-12-31 閉鎖／後継 2017-07-26 設立）であり、対抗候補 `Domaine Chantal Michelot` を陽性証拠で排除できない。② **TTB COLA の陽性対照が死んでおり、ラベル名義という最も決定的な register を引けない。**③ **2016 年当時の醸造値が造り手・Archive とも沈黙**（`Winemaking` が構造的に上限）。

---

## Open Questions

1. 🔴🔴 **【physical-label task】ボトル現物で確認すべき 3 点。**この行を単一法人に確定できるのは物理ラベルだけである。
   - ① **表ラベルに刷られたドメーヌ名の完全形**——`Domaine Michelot` か、`Michelot-Buisson` か、`Domaine Chantal Michelot` か、あるいは別の Michelot か。
   - ② **`mis en bouteille` 行**——`mis en bouteille au domaine` / `à la propriété` / `par …` のいずれか。**瓶詰主体名がここに出る。**
   - ③ **裏ラベルの郵便住所**——**`31 rue de la Velle`（Domaine Michelot）か `33 rue de la Velle`（Chantal Michelot）か。**この 2 番地の違いが唯一の決定打になる。
   - （④ あれば **`FR-BIO-01`（Ecocert）表示の有無**。**2016 年に在るはずが無く、在れば別ヴィンテージ／別主体を疑う。**）
2. ❓ **2016 年収穫の葡萄はどの法人名義で栽培されたか。**`ODILE MESTRE (MICHELOT)` 2015-12-31 閉鎖、`MESTRE MICHELOT` 2017-07-26 設立。**この 19 ヶ月の空白を公的登記は閉じない。**RNE/INPI の詳細登記（本セッションでは認証が必要で引けず）に手掛かりがある可能性。
3. ❓ **`Domaine Chantal Michelot`（SIREN `314981622`）は Perrières を瓶詰していたか。**Agence Bio の production code は `01.21.12 Raisin de cuve` のみ（**2020 年以降**）で `11.02` を持たない。**2016 年についての登録は存在しない。**Web 上の署名層も CDX 上のドメインも確認できなかった。
4. ❓ **2016 年 Perrières の醸造値**（発酵容器の構成・新樽比率・熟成月数）。造り手は現行のみ公表。**`Télécharger la fiche technique` の PDF にヴィンテージ別の記載がある可能性**（本書は未取得）。
5. ❓ **TTB COLA の再試行。**陽性対照が生きるセッションで `MICHELOT` / `MEURSAULT PERRIERES` を引き直せば、**米国輸入時のブランド名義と輸入者が確定し、Open Question 1 と 3 が同時に閉じる可能性が高い。**
6. ⚠️ **造り手の「認証は 2021 年から」と 🏛 Agence Bio の `2020-02-21` の 1 年のずれ。**どちらも一次。転換着手日と Ecocert への notification 日の差である可能性が高いが、確認できていない。
7. ⚠️ **`domaine-michelot.fr` の扱い。**📄 2024 年捕捉の頁は連絡先を `contact@domaine-michelot.fr` と刷り、現行 `.com` 頁は `contact@domaine-michelot.com` と刷る。**`.fr` 側の登記・所有は本書で検査していない。**
