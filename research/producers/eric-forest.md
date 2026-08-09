# Eric Forest

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
>
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に この生産者のレコードは 0 件。これは matcher の取り落としではなく、canonical 側の GAP である。**（測定は下表）
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔴 **intake の evidence 行は「canonical 384 生産者に一致・別名・近似いずれも無し」と刷るが、本書はその 384 を採らず、自分で 928 件を走査した。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`ericforest.fr`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・`geo.api.gouv.fr`・Agence Bio opendata・RDAP AFNIC・TTB COLA） ／ `🏢` **機関発行者**（Union des Producteurs de Pouilly-Fuissé＝AOP の生産者組合／Mairie de Vergisson＝コミューン） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:512753102d` | `FRANCE \| WHITE > BURGUNDY` | `"Bourgogne Blanc"` | 2023 | $135 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **実測した行の実フィールド**: `source_producer_raw: "Eric Forest"` ／ `proposed_canonical_producer: null` ／ `proposed_canonical_producer_id: null` ／ `proposed_canonical_cuvee_id: null` ／ `_parts.label: null`（`_parts.appellation: "bourgogne blanc"`・`_parts.printed_rest: "Bourgogne Blanc"`）／ `_collision_risk: LOW`。
> ⚠️ **`"Eric Forest"` は「生の印字文字列」であって canonical のフィールド値ではない。**本書は intake ファイルから行を自分で引いており、この点を外部の申し送りに依存していない。
>
> 🔴 **`vintage: 2023` は本メニュー全体で最も新しい年である。**したがって ① あらゆる認証・法人構造の主張は **2023 年時点**で検証しなければならず、② Archive が当該年の記述を保持している保証が薄い。本書は ① を §Farming／§Identity で、② を §Sources で明示的に扱った。
>
> ---
>
> 🔴 **【canonical 不在の機械的確定】——「substring が当たらない」で済ませていない**
>
> | 走査 | 実測 |
> |---|---|
> | `producer == "Eric Forest"`（バイト一致） | **0 件** |
> | `producer` を NFKD＋ASCII 化＋小文字化して `"eric forest"` | **0 件** |
> | **全 928 レコードの全文字列走査** `"eric forest"` | **0 件** |
> | **全 928 レコードの全文字列走査** `"forest"` | **33 件** ⚠️ **すべて誤検出**（下段で内訳を出す） |
> | locus `producer`（存在 928 / 928） | **0 件** |
> | locus `classification`（存在 **856** / 928） | **0 件** |
> | locus `subregion`（存在 928 / 928） | **0 件** |
> | locus `name`（存在 928 / 928） | **0 件** |
> | locus `id`（存在 928 / 928） | **0 件** |
> | locus `region` / `country` | **0 件** |
>
> 🔴 **`Forest` は姓であると同時に英語の普通名詞であり、全文字列走査の 33 件は 1 件もこの生産者ではない。**フィールド単位に分解すると出現は **英語散文フィールドにしか無い**: `tasting_en` 23 ／ `obp_note_en` 10 ／ `description_en` 7 ／ `winemaking_en` 3 ／ `aging` 2 ／ `terroir_en` 1。文脈は `forest floor`（テイスティング用語）・`argonne forest`（シャンパーニュの樽材）・`the temple forest (aube)`・`sheltered by forest`・`forest-themed cellar` など。**同定に使える locus（`producer`/`name`/`id`/`classification`/`subregion`）での出現は 0 である。**
> ⚠️ **`arlot-clos-des-forets-2021`（`foret`/`forêt` の唯一のヒット）は Nuits-Saint-Georges 1er Cru `Clos des Forêts Saint-Georges` であり、無関係。**
> ✅ **したがって本書は substring 一致を 1 件も同定として採用していない。**（下記の「排除した同名」も参照）
>
> 🔍 **周辺の対照（この生産者が canonical に居ないことの傍証）**: canonical で `vergisson` を含むのは **3 件**（すべて Barraud / Merlin）、`pouilly-fuisse` は **6 件**、`Bourgogne Blanc` を `name` か `classification` に持つのは **6 件**（Ramonet / Bize / Galeyrand / Bernard Moreau / PYCM / Parigot&Richard）——**いずれにも Forest は無い。**
>
> 🔍 **intake 側の同名衝突（実測）**: 704 行のうち `forest` を含む行は **2 行**。本行と、`obp-beverage-2026-08:fdca9facc9` = **`René & Vincent Dauvissat / "La Forest," Chablis Premier Cru / 2021 / $700`**。**後者の `Forest` はシャブリ 1er Cru の畑名であり、人名ではない。**⚠️ **生産者名の照合を全文一致に広げると、この 2 行は同一生産者に潰れうる**（`CDX-135` / `CDX-211` の型）。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=ericforest.fr&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype,length&collapse=urlkey&limit=8000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **689** |
> | 日付幅 | **2011-02-15 → 2026-04-11** |
> | ステータス内訳 | 200:646 / 301:26 / 403:8 / 404:7 / 400:1 / 405:1 |
> | ホスト内訳 | `www.ericforest.fr` 541 ／ `ericforest.fr` 125 ／ `www.ericforest.fr:80` 23 |
> | 年別 | 2011:10 2013:50 2014:6 2015:23 2016:35 2017:344 2018:3 2019:66 **2021:16 2022:23 2023:18 2024:1 2025:83 2026:11** |
> | mimetype | text/html 175 ／ image/png 164 ／ js 103 ／ css 81 ／ jpeg 78 ／ **application/pdf 10** |
> | 🔴 **OBP のヴィンテージ（2023）を挟む捕捉** | **有り。**2022:23・2023:18・2025:83。**2023 年当時の版を実際に取得して現行版と突合した**（→ §Important Cuvées） |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
> | ⚠️ 捕捉ゼロの年 | **2012 と 2020 の 2 年**。いずれも **単年**であり、前後で同一の名義・住所・電話が刷られ続けている（→ 手順 0-b の「継続テナンシー」） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `https://www.ericforest.fr/robots.txt`（**253 B**）は本文に **`User-agent: *` を実際に確認した**（`robots.txt` が SPA 殻を返す型ではない）。内容は `Disallow: /wp-content/uploads/wpo/wpo-plugins-tables-list.json` と、Yoast ブロックの **`User-agent: * / Disallow:`（＝空＝全面許可）**、および sitemap 宣言。**本書が読んだページはいずれも禁止対象外。辞退 0 本、失われた被覆 0。**
> ⚠️ **ただし `mentions-legales` は「Toute reproduction, distribution, modification, adaptation, retransmission ou publication, même partielle, de ces différents éléments est strictement interdite.」と定める。これは取得ではなく再利用の制限である。**本書は複製せず、出典を明示した短い引用にとどめる。
> 🔍 **sitemap 列挙**: `sitemap_index.xml`（1,342 B）→ `page-sitemap.xml`（1,079 B）が返す URL は **3 本のみ**（`/`・`/home/`・`/mentions-legales/`）。**現行サイトは実質 1 ページ構成（アンカー遷移）であり、本書は全ページを読んだ。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 3 経路のうち ①②③ すべてが閉じた**
>
> 🔴 **`ericforest.fr` は「文字列がそれらしい」から採ったのではない。**検索結果に出たことは根拠に数えていない。
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **機関の外部リンク** | **Union des Producteurs de Pouilly-Fuissé**（AOP ポイイィ＝フュイッセの生産者組合。サイトのゲート文言に `Bienvenue sur le site de l'Union des Producteurs de Pouilly-Fuissé`）の生産者名簿 `https://www.pouilly-fuisse.net/producteurs/`（**304,335 B**）の `Forest Eric` フィシュに、**`href="http://www.ericforest.fr/"` の外部リンクが立っている。** |
> | ② 🏢 **公式フィシュ本文のメールドメイン** | **同フィシュ本文が `Mail. contact@ericforest.fr` を刷る**（`href="mailto:contact@ericforest.fr"`）。**メールドメインがサイトドメインと一致する。** |
> | ③ 🏛 **登記 siège との一致** | **同フィシュが刷る `56 Rue du Martelet – 71960 VERGISSON` は、🏛 SIRENE の現行 siège `56 RUE DU MARTELET 71960 VERGISSON`（SIRET `98955298900018`）とバイト水準で一致する。**電話 `06 22 41 42 55` も ✅ 自社サイトの `+33(0)6 22 414 255` と同一番号。 |
>
> 🔴🔴 **経路 ① を RDAP の登録日検査と連結した（機関のリンクは真正性を示すが「生存」も「同一テナント」も示さないため）。**
>
> | RDAP（`https://rdap.nic.fr/domain/ericforest.fr`・7,137 B） | 実測 |
> |---|---|
> | `registration` | **2010-10-19T17:39:48Z** |
> | `expiration` | 2026-10-19T17:39:48Z |
> | `last changed` | 2025-11-30 |
> | `status` | **`['active']`** ——⚠️ `client hold` 等の停止状態は**無い** |
> | registrant | 🔴 **`ANO00-FRNIC` / `Ano Nymous`（AFNIC の自然人匿名化）。したがって RDAP は「登記名義との一致」を示さない。** |
> | registrar / NS | OVH ／ `dns17.ovh.net`・`ns17.ovh.net` |
>
> 🔴 **登録日 2010-10-19 は、本書が依拠するすべての資料に先行する。**さらに **失効→他者再登録**の型を積極的に排除した:
> 📄 **最古の捕捉 `2011-02-15`（`http://www.ericforest.fr/contact.html`・5,398 B）が既に刷っている**——**`Eric FOREST / 56 rue du Martelet / 71 960 Vergisson / contact@ericforest.fr / Tel : +33(0)6 22 414 255`**。
> 🔴 **2011 年の旧版・2016 年の旧版・2026 年の現行サイト・2026 年の機関フィシュの 4 層が、同一の氏名・同一の番地・同一のメール・同一の電話番号を刷る。15 年間、テナントは変わっていない。**捕捉ゼロの年は 2012 と 2020 の**単年 2 つ**のみで、ドロップ窓を示す連続空白は無い。
> ⚠️ **`domaine-eric-forest.fr` / `ericforest.com` は RDAP で `NOT_FOUND`（未登録）。**同名の別ドメインは存在しない。
>
> ⚠️ 🔴 **`mentions-legales` が刷る `SIRET : 43965826100` は生産者のものではない。**これは制作会社 **`IMS ON LINE`（94 Rue de la Pompe, 01750 REPLONGES）**の欄に属する数字であり、しかも **11 桁**で SIRET（14 桁）として不完全である。**同ページに生産者自身の SIREN / SIRET / TVA は一切刷られていない。**→ `CDX-185` の型（サイトに刷られた登記番号が house のものとは限らない）が**本ドシエで再現した**。本書は経路 ③ を**この数字ではなく、機関フィシュの住所と SIRENE の siège の一致**で閉じている。
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Eric Forest` ／ `Bourgogne Blanc` ／ 2023 ／ $135 | 🔍 OBP |
| 造り手の自称 | **`Eric Forest` / `Domaine Eric Forest`**（`<title>`: `Pouilly-Fuissé, domaine Eric Forest, Vergisson, grands vins de Bourgogne`） | ✅ |
| 機関名簿の表記 | **`Forest Eric`**（Union des Producteurs de Pouilly-Fuissé 生産者名簿） | 🏢 |
| 🔴 **法人（現行）** | **`ERIC FOREST`／商号 `DOMAINE ERIC FOREST`・SIREN `989552989`・siège SIRET `98955298900018`** | 🏛 |
| 現行法人の設立 / 状態 | 🔴 **2025-07-22 設立** ／ `A`（活動中）・`date_fermeture` 無し | 🏛 |
| 現行法人の法形態 / NAF | `5499`（société） ／ `01.21Z` Culture de la vigne | 🏛 |
| 🔴 **法人（2023 年ヴィンテージ当時）** | 🔴 **`ERIC FOREST`・SIREN `428188767`・siège SIRET `42818876700019`・`LE MARTELET 71960 VERGISSON`** | 🏛 |
| 旧法人の設立 / 閉鎖 | **1999-11-11 設立** ／ 🔴 **2025-07-31 閉鎖（`etat_administratif: C`・`date_fermeture: 2025-07-31`）** | 🏛 |
| 旧法人の法形態 | `1000`（entreprise individuelle・`est_entrepreneur_individuel: true`）・被用者区分 `01`（2023 年時点） | 🏛 |
| 代表者（両法人で同一） | **`FOREST ERIC`（生 1976-06）** | 🏛 |
| 住所 | **56 rue du Martelet, 71960 Vergisson**（旧登記は番地なしの `LE MARTELET`） | 🏛 🏢 ✅ 📄 |
| ドメイン | `ericforest.fr`（WordPress・OVH・制作 IMS ON LINE・2010-10-19 登録） | ✅ 🏛 RDAP |
| 連絡先 | `contact@ericforest.fr` ／ `+33(0)6 22 414 255` | ✅ 🏢 📄 |

🔴🔴 **【最重要・法人】2023 年のワインを造った法人は、もう存在しない。**
🏛 **`SIREN 428188767`（entreprise individuelle・1999-11-11 設立）が 2025-07-31 に閉鎖され、`SIREN 989552989`（société・商号 `DOMAINE ERIC FOREST`）が 2025-07-22 に設立されている。**両者は **gérant が同一人物（`FOREST ERIC`・生 1976-06）**、**同一コミューン・同一街路**であり、**個人事業から会社への法形態転換**と読むのが自然である。
🔴 **しかし本書はこれを「同一経営体の継続」と断定しない。**🏛 登記は承継関係を明示していないし、✅ 造り手自身も転換について何も公表していない。**言えるのは「2023 年収穫時に活動していた法人は `428188767` であり、それは 2025-07-31 に閉じた」ことだけである。**
🔍 **この 2 法人の並存は、後述する Agence Bio 照会を「現 siège の SIRET だけで引くと取り落とす」型（siège ドリフト）に直結する。本書は 2 つの SIRET の双方で引いた。** → §Farming

✅ **登記と造り手の記述が独立に一致する（強い相互確認）**: 造り手は `ÂME Forest` の説明で **「repris par Éric en 1999」**と書く。🏛 旧法人 `428188767` の `date_creation` は **1999-11-11**。**年が一致する。**

🔍 **排除した同名（`Forest` は Vergisson 界隈で密集する姓である。substring では同定しない）**
🏛 `recherche-entreprises` を `code_postal=71960` で引くと `forest` を含む法人が **14 件**。うちワイン（NAF `01.21Z` / `01.1G`）で Vergisson に居るものだけでも次のとおり:

| SIREN | 名称 | 住所 | 状態 | 本書の扱い |
|---|---|---|---|---|
| `989552989` | **ERIC FOREST（DOMAINE ERIC FOREST）** | 56 RUE DU MARTELET, VERGISSON | `A` | ✅ **本生産者（現行）** |
| `428188767` | **ERIC FOREST** | LE MARTELET, VERGISSON | `C`（2025-07-31 閉鎖） | ✅ **本生産者（2023 年当時）** |
| `306480955` | `MICHEL FOREST` | LD LES CRAYS, VERGISSON | `C`（2006-07-31 閉鎖） | ⚠️ **別法人。**✅ 造り手が「Michel mon père」と書く人物と名・地が一致するが、**登記は親子関係を述べていない** |
| `778638148` | `ANDRE FOREST` | VERGISSON | `C`（2007-12-30 閉鎖） | ⚠️ **別法人。**✅ 造り手の「André mon grand-père」と名・地が一致するが、**登記は親子関係を述べていない** |
| `328716147` | `PHILIPPE FOREST` | SOLUTRE-POUILLY | `C` | 🔴 **別コミューン・別人。混同禁止** |
| `430406470` | `JOSETTE DUBOIS (FOREST)` | LE MARTELET, VERGISSON | `A` | 🔴 **別法人（現に活動中・同じ街路）。混同禁止** |
| `400861068` | `GISELE DUBOIS (FOREST)` | AU BOURG, VERGISSON | `C` | 🔴 別法人 |
| `490269826` | `ANNIE CLAIRE FOREST (GUYENNON)` | LES CRAYS, VERGISSON | `C` | 🔴 別法人 |
| `343902458` | `SUZANNE BILLION (FOREST)` | LAPALUE, **VERZE** | `A` | 🔴 別コミューン |
| `322921875` | `MARIE FOREST (MOISSENET)` | CHEVIGNE, PRISSE | `C` | 🔴 **NAF `64.23`＝金融。ワインではない** |

🔴 **`JOSETTE DUBOIS (FOREST)`（`430406470`）は同じ `LE MARTELET` に現に活動中の `01.21Z` 法人である。**住所文字列だけで突合すると本生産者と衝突する。**本書は SIREN と gérant 名で分離した。**

---

## Overview

✅ **ヴェルジソン（Vergisson、ソーヌ＝エ＝ロワール県、71960、マコネ）の栽培醸造家。**AOP ポイイィ＝フュイッセを軸に、サン＝ヴェラン、マコン＝ヴェルジソン、マコン＝ピエルクロを手がける。**シャルドネのみ。**

✅ **造り手自身の要約（一人称で書かれた唯一の自己記述）**:
> 「A la tête de l'exploitation viticole transmise de père en fils depuis huit générations, je produis sur des parcelles de vigne plantées entre 1930 et 1979, sept cuvées confidentielles de Pouilly-Fuissé, Saint-Véran, et Mâcon-Vergisson.」

🔍 **＝ 父子相伝 8 代目、1930〜1979 年に植えられた区画、「7 つの少量キュヴェ」。**
⚠️ **ただし同じページの「Mes vins」節は 8 つのワインを列挙する**（下表・§Important Cuvées）。**「sept cuvées」という自己申告と、実際に列挙される 8 つが一致しない。**差分は **`Mâcon-Pierreclos « Le Clos des Charmes »`** であり、これは冒頭文が挙げる 3 アペラシオン（Pouilly-Fuissé / Saint-Véran / Mâcon-Vergisson）にも含まれない。🔍 **冒頭文が更新されずに 1 キュヴェ増えた、と読むのが最も素直だが、造り手はそう述べていない。** → `❓` Open Questions

🔴 **栽培面積を本書は書かない。**✅ 造り手は面積を一切公表していない（現行サイト・2011〜2026 年の全捕捉で ha 表記は個別区画の `2.16 hectares`（Les Crays）のみ）。⚠️ **流通側に「6 ha」「8.9 ha」という相互に矛盾する数字があるが、いずれも小売・輸入業者の散文であり、本書は採らない。** → `❓`

🏢 **村の規模（Union des Producteurs de Pouilly-Fuissé「Vergisson」頁）**: **住民 260 人 ／ 生産中 190 ha ／ 生産者 45 軒。**
⚠️ **住民数は 🏛 INSEE と食い違う**（`geo.api.gouv.fr` → Vergisson `71567` / `71960` / **人口 222**）。**機関の数字は 260、国の統計は 222。本書はどちらかを正としない。**（陽性対照 `Mâcon` = `71270` は同一パラメータで返る）

---

## History

✅ **造り手の自称は「父子相伝 8 代」**（「transmise de père en fils depuis huit générations」）。⚠️ **一次史料は提示されておらず、本書はこれを自称以上のものとして扱わない。**

✅ **直近 3 代を、造り手は名指しで書く**（`ÂME Forest` の項）:
> 「ces parcelles plantés par **André mon grand-père**, cultivés par **Michel mon père**, et repris par **Éric** en 1999.」

🏛 **登記はこの 3 代と整合する（ただし親子関係そのものは登記に無い）**:
- `ANDRE FOREST`（SIREN `778638148`・Vergisson・NAF `01.21Z`・2007-12-30 閉鎖）
- `MICHEL FOREST`（SIREN `306480955`・**LD LES CRAYS** Vergisson・NAF `01.1G`＝旧分類のブドウ栽培・2006-07-31 閉鎖）
- `ERIC FOREST`（SIREN `428188767`・**1999-11-11 設立**・2025-07-31 閉鎖）→ `989552989`（2025-07-22 設立）

🔴 **`Éric` の「1999 年に引き継いだ」という自己申告と、登記の `1999-11-11` が独立に一致する。**さらに **父 `Michel` の登記が 2006 年、祖父 `André` の登記が 2007 年に閉じている**のは、世代交代の順序と矛盾しない。⚠️ **順序が矛盾しないことは、親子であることの証明ではない。**

🏢 **祖父 André Forest について、コミューンが独立に発信している**: Mairie de Vergisson 公式サイトの記事 **`L'adama 71 fête les 100 ans d'André Forest`（2022-06-21）**——ソーヌ＝エ＝ロワール県元市町村長会が **「M. André Forest, ancien Maire」の 100 歳**を祝う会を催し、ヴェルジソン村長も出席した、と記す。
🔍 **100 歳が 2022 年 → 生年は 1922 年前後。**Éric（生 1976）の祖父として世代が合う。
⚠️ 🔴 **ただしコミューンの記事は「元村長」としか書いておらず、「ヴィニュロン」とも「Éric の祖父」とも述べていない。**突合は**姓・名・コミューンの一致のみ**である。**同定として断定しない。** → `❓` Open Questions

📄 **サイトの構成史（同一ドメインの旧版）**: 2011 年版は静的 HTML の数ページ（`/`・`/contact.html`・`/english/`・`/english/pouilly-fuisse.html`）で、掲げるアペラシオンは **`Pouilly-Fuissé, Mâcon-Vergisson, Saint Véran` の 3 つ**。**`Mâcon-Pierreclos` は当時のラインナップに無い。**2017 年前後に WordPress の 1 ページ構成へ移行（footer は現在も `© 2017`）。

---

## Location

🏛 **Vergisson ＝ INSEE コミューン `71567`／県 `71`（Saône-et-Loire）／郵便番号 `71960`／人口 222。**（陽性対照 `Mâcon` = `71270` が同一パラメータで返る）
🔍 **拠点は `56 rue du Martelet`（村内の hameau `Le Martelet`）。**

🏢 **AOP ポイイィ＝フュイッセの枠組み（Union des Producteurs de Pouilly-Fuissé）**
- **1936 年に AOC 制定。**
- **Chaintré / Fuissé / Solutré-Pouilly / Vergisson の 4 村のみ**が生産地域。**760 ha。**
- **セパージュはシャルドネ単一。**
- **1er Cru は 22 climats・194 ha ＝ AOP 面積の 24%。**
- **Vergisson: 190 ha 生産中・45 生産者。**ロッシュ・ド・ヴェルジソンは **標高 485 m**、ソリュトレの岩と「双子」。**2013 年 5 月に Grand Site de France ラベル。**

✅ **造り手が書く区画の地質（キュヴェごと・一次記述）**
| 区画 | 造り手の記述 |
|---|---|
| `La Roche` | **標高 401 m**、南東向き、**バジョシアン期の割れた岩盤**の上の強い石灰質土壌 |
| `Les Crays` | **プリンスバッキアン期の青い泥灰土（marnes bleues）**の上の**石灰質崖錐（éboulis calcaires）**、真南向き、北風から守られる。**1930〜1966 年植樹の複数区画・計 2.16 ha** |
| `La Côte` | 泥灰土。構造と口中の長さを与える |
| `Les Tilliers` / `Le Bois Rosier` | 粘土石灰質。繊細さ・柑橘・核果 |
| `Carmentrants` | 古樹。厚みと深さ |
| Mâcon-Vergisson `Sur la roche` | **脱灰による鉄分を帯びた粘土**の浅い土壌、根はバジョシアンの母岩へ。**標高 400 m・北東向き・緩斜面** |
| Saint-Véran `La Renommée` | ロッシュ・ド・ヴェルジソンの急斜面、`Les Crays` が谷底へ伸びた延長。**石灰質で非常に暑く、風から守られ日に焼ける** |
| Saint-Véran `Terre Noire` | **Davayé 上部**の南斜面の**樹齢 100 年**。表層 60 cm が暗色の排水性粘土、その下は白い割れた石灰岩 |
| Mâcon-Pierreclos `Le Clos des Charmes` | 🔴 **「dont j'ai le Monopole」（モノポール）**。真南向き、粘土と色づいた泥灰土、石灰岩が露出。ほぼ樹齢 100 年 |

🔴🔴 **【格付け】造り手が売る 8 本のうち、`1er Cru` を名乗るものは 1 本も無い。**✅ **現行サイト・2023 年当時の版とも、`1er Cru` / `Premier Cru` の表示はどのキュヴェにも付いていない。**
✅ **`La Roche` について造り手は、格付けされなかったことを明記している**:
> 「Cette magnifique parcelle plantée à 401 mètres d'altitude ne connaîtra pas la valorisation en 1er Cru ! La route qui borde cette vigne à exactement 400 mètres d'altitude est une limite administrative…」

⚠️ 🔴 **本書はこの「400 m の道が行政的境界」という説明を、造り手の主張としてのみ記録する。**INAO の Pouilly-Fuissé cahier des charges 本文を取得できなかった（→ §Sources の不到達）。**したがって「1er Cru の下限は標高 400 m である」とは本書は言わない。**言えるのは **✅ 造り手が『La Roche は 1er Cru にならない』と自ら書いている**ことだけである。 → `❓` Open Questions

🔴🔴 **【混同注意・機関側の一次事実】`Les Crays` と `Sur la Roche` は、いずれも AOP Pouilly-Fuissé の 22 の 1er Cru climat 名として実在する。**🏢 Union des Producteurs の 1ers crus 頁が列挙する 22 climats に **`LES CRAYS`** と **`SUR LA ROCHE`** の両方が含まれる。
🔴 **にもかかわらず、造り手の `Les Crays` は `Pouilly-Fuissé « Les Crays »`（1er Cru 表示なし）であり、`Sur la roche` に至っては `Mâcon-Vergisson « Sur la roche »` ＝ 別のアペラシオンである。**→ §Staff Notes ②③

---

## Farming

✅ **造り手自身の記述（現行サイト「Le domaine」・2023 年当時の捕捉と同一本文）**
- **「Je réalise tous les travaux manuellement pour être rigoureusement précis.」** ——**畑仕事は全て手作業。**
- **短梢剪定（taille courte）**により「pieds aérés」＝風通しの良い株姿を作り、**「réduire au maximum les produits de traitement phytosanitaire」＝植物防疫剤を最大限減らす**ことを目的とする。
- **除草は「écologiquement」**——**補完的な耕耘（labours complémentaires）**で土を生かし、根を深部へ向かわせる。
- **収穫は手摘み（cueillies à la main）**、圧搾は「délicatement」。

🔴🔴 **【最重要・2023 年ヴィンテージとの照合】有機認証も、ビオディナミ認証も、無い。**

🏛 **Agence Bio opendata の実測（rule: `est_bio` は証拠にしない。facet の実在を先に証明する）**

| 照会 | 結果 |
|---|---|
| **陽性対照** `?nom=ACTORIUS` | **`nbTotal: 1`**（`siret 82226934600018`・`datePremierEngagement 2016-10-14`・`ENGAGEE`）→ **register 生存** |
| **陰性対照** `?nom=ZZZQQQNONSENSE` | **`nbTotal: 0`** → **`nom` は実在する facet である** |
| **facet 罠の再現** `?commune=VERGISSON` | 🔴 **`nbTotal: 137025`（＝全コーパス）。`commune` は存在しない facet。** |
| **facet 罠の再現** `?codePostal=71960` | 🔴 **`nbTotal: 137025`。`codePostal` も存在しない facet。** |
| **facet 罠の再現** `?denominationCourante=FOREST` | 🔴 **`nbTotal: 137025`。存在しない facet。** |
| **ナンセンス SIRET の罠** `?siret=00000000000000` | ⚠️ **`nbTotal: 2`。**返る 2 件の `siret` は文字どおり `00000000000000`（33380 Mios / 31530 Bellegarde）。**count が非零でも一致ではない —— 返った `siret` を突合して排除した。** |
| **`departements` の実在確認** | `?departements=10` → **658**、`?departements=71` → **1297**（≠ 137025）→ **実在する facet** |
| 🔴 **現行 siège** `?siret=98955298900018` | **`nbTotal: 0`** |
| 🔴 **2023 年当時の siège** `?siret=42818876700019` | **`nbTotal: 0`** |
| `?nom=ERIC FOREST` / `?nom=DOMAINE ERIC FOREST` / `?nom=FOREST ERIC` | **いずれも `nbTotal: 0`** |
| `?nom=FOREST`（90 件を全件取得） | **90 件中、`71960` / `VERGISSON` に所在するものは 0 件** |

🔴 **siège ドリフト対策として、閉鎖済み旧法人の SIRET でも引いた。両方 0 である。**（現 siège だけで引いて偽の「非認証」を出す型を踏んでいない）
✅ **さらに「この register が Vergisson を見落としていない」ことを局所的に確認した**: `?departements=71` の走査で **Vergisson（71960）の認証事業者が 7 件実在する**——`EARL DOMAINE BARRAUD`(2019-02-01 ENGAGEE)・`BARRAUD DENIS`(2019-03-01 ARRETEE 2023-03-14)・`DANIEL ET MARTINE BARRAUD`(2024-09-10 ENGAGEE)・`COTTIN MICHEL`(2023-06-26 ENGAGEE)・`EARL DOMAINE CARRETTE`(2020-09-14)・`EARL L'ORÉE`(2022-01-26 ENGAGEE)・`Charmond julien`(2025-08-01 ENGAGEE)。
🔴 **つまり register は当該村のヴィニュロンを現に収録している。Eric Forest の不在は「register がこの村を知らない」からではない。有効な不在である。**
⚠️ **`departements=71` のページングは実測で壊れており（`page` を進めても同一 500 件が返り、`nbTotal` 1297 に対しユニーク 500 件しか取れない）、この 7 件は「Vergisson の認証事業者の全部」ではない可能性がある。**→ `CDX-272`。**ただし本生産者の不在は、ページングに依存しない `?siret=`（2 本）と `?nom=`（4 本・うち `nom=FOREST` は 90 件全件取得）で独立に確定している。**

🔴🔴 **【2023 年ヴィンテージとの照合の結論】`datePremierEngagement` は両法人とも存在しない（レコードが無い）。**したがって「2023 年に有機だった」も「今は有機だ」も、**どちらも言えない。**⚠️ **不在は栽培内容の評価ではなく、「認証登録が無い」ことのみを意味する。**

🔴🔴 **【最も危険な誤読】「ビオディナミ」と言ってはいけない。**
✅ **造り手が書いているのは、実践ではなく継承である**:
> 「Je me suis forgé une philosophie de la vigne sous l'influence de mon grand-père, qui m'a transmis ses connaissances sur la Nature et la Biodynamie.」

🔍 **＝「祖父が自然とビオディナミについての知識を私に伝えてくれ、その影響下で私は畑の哲学を築いた」。**
🔴 **これは「ビオディナミで栽培している」という言明ではない。**造り手は **Demeter / Biodyvin いずれの認証も名乗らず**、🏛 Agence Bio に登録も無い（有機はビオディナミ認証の前提である）。**さらに造り手自身が「植物防疫剤を*最大限減らす*」と書いており、使用を否定していない。** → §Staff Notes ①

---

## Winemaking

✅ **造り手の一次記述（現行サイト・2023 年当時の捕捉と本文同一）**
- **醸造は圧搾から始まる**——「Les grappes sont cueillies à la main et pressées délicatement. Là commence la vinification.」
- 🔴 **熟成: 「L'élevage se fait sur lies pendant 12 à 18 mois en fûts de chêne avec des doses réduites de sulfites.」** ＝ **オーク樽で澱の上（sur lies）12〜18 か月、亜硫酸は低減量。**
- 🔴 **瓶詰め: 「la mise en bouteilles que j'effectue moi-même par gravité et souvent sans filtration.」** ＝ **自身の手で、重力により瓶詰め、しばしば無濾過。**
- ✅ 「J'apporte un soin extrême à toutes les étapes de l'élaboration du vin」。

⚠️ **造り手が公表していない項目（本書は書かない）**: **新樽比率**、樽の産地・容量、**マロラクティック発酵の有無**、酵母（天然／培養）、**バトナージュ**、圧搾機の型、収量、生産本数、アルコール度数。→ `❓` Open Questions
🔴 **上の「12〜18 か月・樽・sur lies・重力瓶詰め・しばしば無濾過」は蔵全体の方針として書かれており、キュヴェ別の数値ではない。**特定のキュヴェに固有の熟成期間として語ってはならない。

---

## Style

✅ **造り手が自ら掲げる方向性**——「en quête de la juste expression d'un terroir et d'un millésime」（テロワールとミレジムの正しい表現の探求）。この一文は **2011 年の旧版・2026 年の現行サイト・2026 年の機関フィシュの 3 層で同一**に刷られており、**蔵のステートメントとして安定している。**

✅ **キュヴェ別に造り手が使う語（外挿していない・原文の語のみ）**
| キュヴェ | 造り手の語 |
|---|---|
| PF `La Roche` | **塩気のあるミネラリティ（minéralité saline）**、**レモンの気高さ（noblesse citronnée）**、**「un grand vin de garde」＝長熟型** |
| PF `Les Crays` | **豊か（gras）**、**削り出したようなミネラリティ（minéralité ciselée）**、**柑橘の香りが豊富かつ多層** |
| PF `ÂME Forest` | `La Côte` の**力強く鉱物的な構造と口中の長さ**、`Tilliers`/`Bois Rosier` の**繊細さ・柑橘・核果**、`Carmentrants` の**厚みと深さ** |
| Mâcon-Vergisson `Sur la roche` | **フレッシュで鉱物的、繊細に塩気があり、非常に精緻** |
| SV `La Renommée` | **「vin gastronomique」・ample・rond**（ふくよかで丸い） |
| SV `Terre Noire` | **極度に凝縮（concentré à l'extrême）** |
| M-Pierreclos `Le Clos des Charmes` | **「Très grand vins riche et vibrant」** |
| PF `24 Carats` | ⚠️ **風味語なし。**「蔵の best 3〜4 樽のアッサンブラージュ」という説明のみ |

🔴 **造り手は料理の合わせ（food pairing）を一切公表していない。**サイト・機関フィシュとも 0 件。**本書は合わせを書かない。**

---

## Important Cuvées

🔴🔴 **【本 OBP 行はキュヴェに紐づけられない —— これは調査の失敗ではなく、測定された事実である。】**

**造り手が公表する 8 本（現行サイト。🔍 2023-01 の捕捉と本文・順序・構成が同一であることを突合済み）**

| # | アペラシオン | キュヴェ | 造り手が公表する仕様 |
|---|---|---|---|
| 1 | Pouilly-Fuissé | **`La Roche`** | 標高 401 m の単一区画・南東向き・バジョシアン。**1er Cru 表示なし（造り手が理由を明記）** |
| 2 | Pouilly-Fuissé | **`Les Crays`** | 1930〜1966 年植樹の複数区画・**計 2.16 ha**・真南・プリンスバッキアンの青い泥灰土 |
| 3 | Pouilly-Fuissé | **`ÂME Forest`** | **東・北向きの冷涼な 4 テロワールのアッサンブラージュ**（La Côte / Les Tilliers / Le Bois Rosier / Carmentrants） |
| 4 | Pouilly-Fuissé | **`24 Carats`** | **蔵の 3〜4 樽のみ。**🔴 **「Elle n'est pas produite pour chaque millésime.」＝毎年は造られない** |
| 5 | Mâcon-Vergisson | **`Sur la roche`** | 標高 400 m・北東向き緩斜面・脱灰粘土 |
| 6 | Saint-Véran | **`La Renommée`** | `Les Crays` の谷底への延長・急斜面 |
| 7 | Saint-Véran | **`Terre Noire`** | **Davayé 上部・樹齢 100 年** |
| 8 | Mâcon-Pierreclos | **`Le Clos des Charmes`** | 🔴 **モノポール。**ほぼ樹齢 100 年 |

🔴🔴 **この 8 本に `Bourgogne Blanc` は無い。**

🔴 **「無い」を、沈黙ではなく測定として示す（`Bourgogne` AOC は地方全域の広域アペラシオンであり、Vergisson でも法的には生産可能である。だからこそ機械的に確かめる必要がある）**

| チャネル | `Bourgogne Blanc` の出現 |
|---|---|
| ✅ 現行サイト全文（`/`・`/home/`・`/mentions-legales/` ＝ sitemap の全 3 頁） | **0** |
| 📄 `2011-02-15` 捕捉 | **0**（掲げるアペラシオンは PF / Mâcon-Vergisson / Saint-Véran の 3 つ） |
| 📄 `2013-04-14` 捕捉 | **0** |
| 📄 `2017-01-16` 捕捉 | **0** |
| 📄 `2019-07-10` 捕捉 | **0** |
| 📄 🔴 **`2023-01-01` 捕捉（＝当該ヴィンテージ期）** | **0** ——**ワインリストは現行と同一の 8 本** |
| 📄 `2025-07-07` 捕捉（`/accueil/mes-vins/`） | **0** |
| 🏢 Union des Producteurs 生産者名簿の `Forest Eric` フィシュ | **0** |

✅ **この最後の 1 行は、facet の実在証明と同じ論法で有効化されている**: **同じ名簿頁の他の生産者のフィシュは `Bourgogne Blanc` を現に 2 回刷っている**（Leynes の生産者と Chânes の生産者）。**つまりこの名簿は「Bourgogne Blanc」と書く語彙を持っており、Forest のフィシュにそれが無いのは、名簿の書式上の欠落ではない。**

🔴 **TTB COLA は使えない。**陽性対照 `BOLLINGER` が **死亡**（HTTP 200・**48,790 B**・F5/BIG-IP TSPD チャレンジ殻・本文に `Please enable JavaScript`）。**したがって本書は COLA からいかなる不在も報告しない。**（`FOREST` 側も同型の 52,278 B の殻）

🔴🔴 **【結論と申し送り】`obp-beverage-2026-08:512753102d` は、メニュー上の情報だけではどのワインとも同定できない。**
- `_parts.label` は `null`、印字は**裸のアペラシオン名 `Bourgogne Blanc`** のみ。**キュヴェ名の手掛かりが 1 文字も無い。**
- 造り手は 2011 年から 2026 年まで一貫して `Bourgogne Blanc` を公表していない。
- 🔴 **したがって候補は少なくとも 2 系統ある**: **(a)** 造り手が公表していない `Bourgogne` AOC のワインが実在する（広域 AOC は法的に可能で、公表義務も無い）。**(b)** メニュー側が、公表 8 本のいずれか（マコン＝ヴェルジソン／サン＝ヴェランなど）を「ブルゴーニュ白」と総称的に印字した。
- 🔴 **本書はどちらかを選ばない。**$135 という価格からキュヴェを逆推定することもしない（オンプレミス価格は輸入・流通・店舗マージンを跨ぐ）。
- ✅ 🔴 **物理ラベル確認タスクを起票する（`CDX-273`）。**確認すべきは **① ラベル上のアペラシオン表記 ② キュヴェ名の有無 ③ 輸入者 ④ 瓶詰者表記（`Mis en bouteille par` の法人名 —— 2023 年なら旧法人 `ERIC FOREST` の可能性が高いが、これも推定してはならない）**。
- ⚠️ **メニュー側が誤っている可能性は排除されていない**（本プロジェクトでは「メニューが誤りの側」だった実測例が 2 件ある）。**本書はどちらが誤りかを裁定しない。**

---

## Staff Notes

⚠️ ① 🔴🔴 **「ビオディナミ」「オーガニック」と言ってはならない。**🏛 Agence Bio に**現行 SIRET・2023 年当時の SIRET のいずれでも登録が無い**（有効な不在。陽性対照・facet 実在証明・同村 7 軒の収録を確認済み）。✅ 造り手が書いているのは **「祖父がビオディナミの知識を伝えてくれ、その影響下で自分の哲学を築いた」**という**継承の話**であって、実践の宣言ではない。**言ってよいのは「全て手作業」「短梢剪定で防疫剤を最大限減らす」「機械的・耕耘による除草」「手摘み」「亜硫酸低減」「しばしば無濾過」——すべて造り手自身の言葉である。**

⚠️ ② 🔴🔴 **`Sur la roche` を「1er Cru」と言ってはならない。**`SUR LA ROCHE` は確かに 🏢 AOP Pouilly-Fuissé の 22 の 1er Cru climat の 1 つだが、**この蔵の `Sur la roche` は `Mâcon-Vergisson` ＝ 別のアペラシオンである。**同名の別物。**アペラシオンを先に言う癖をつける。**

⚠️ ③ 🔴 **`Les Crays` も同様。**`LES CRAYS` は 1er Cru climat 名として実在するが、**造り手はこれを `Pouilly-Fuissé « Les Crays »` として売っており、1er Cru 表示は付いていない。**✅ 8 本のいずれにも `1er Cru` 表示は無い。**「1er Cru ですか」と聞かれたら「この蔵は 1er Cru を名乗っていません」。**

⚠️ ④ 🔴 **`La Roche` の「400 m の話」は、造り手の言葉として引く。**✅ 「標高 401 m のこの区画は 1er Cru にはならない。畑に接する道がちょうど標高 400 m で、それが行政上の境界だ」——**これは造り手の説明である。**🔴 **「Pouilly-Fuissé の 1er Cru は標高 400 m 以下」と一般化して言ってはならない**（本書は INAO 本文を取得できていない）。

⚠️ ⑤ 🔴🔴 **このボトル（2023）が何のワインなのか、店は確定できていない。**造り手は 2011 年から 2026 年まで **`Bourgogne Blanc` を一度も公表していない**（7 チャネルで実測 0）。**推測でキュヴェ名を言わない。**聞かれたら「ヴェルジソンの Eric Forest のシャルドネで、蔵はブルゴーニュ広域名のワインを公表していないため、詳細は現物ラベルで確認します」。**`La Roche` や `Les Crays` の説明を、この行に流用してはならない。**

⚠️ ⑥ **面積を言わない。**✅ 造り手は総面積を公表していない。流通側の「6 ha」「8.9 ha」は**互いに矛盾**しており、いずれも小売の散文である。**言えるのは `Les Crays` が 2.16 ha ということだけ。**

⚠️ ⑦ **「8 代」は造り手の自称。**「父子相伝 8 代」は ✅ 造り手の言葉として引き、史料の裏づけがあるかのように言わない。**3 代（André → Michel → Éric）までは 🏛 登記が名と地で整合する**が、**登記は親子関係を書いていない。**

⚠️ ⑧ **樽・MLF を聞かれたら「蔵は樽の詳細を公表していない」。**✅ 言えるのは **「オーク樽で澱とともに 12〜18 か月」「亜硫酸低減」「重力による自家瓶詰め」「しばしば無濾過」**まで。**新樽比率・MLF の有無・酵母は非公表。**

⚠️ ⑨ **`24 Carats` は毎年あるわけではない。**✅ 「Elle n'est pas produite pour chaque millésime.」——**在庫を聞かれる前に、そもそも当該年に存在しない可能性がある。**

⚠️ ⑩ **`Le Clos des Charmes` は Mâcon-Pierreclos の**モノポール**（造り手の言葉）。**ヴェルジソンではない別コミューンのワインである。**「全部ヴェルジソン」と言わない。**

⚠️ ⑪ 🔴 **ヴェルジソンには `Forest` 姓の別のワイン法人が複数ある**（🏛 実測: 同一街路 `Le Martelet` に現に活動中の `JOSETTE DUBOIS (FOREST)` を含む）。**「Forest」だけで話を進めない。必ず `Eric Forest` と言う。**

---

## Akio's Insight

---

## Canonical Conflict

**なし。**

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。**

🔍 **本生産者は canonical に 1 件も存在しないため、レコード間の矛盾も、OBP 行とレコードの矛盾も、構造的に発生しない。**上掲の 5 locus 走査と全文字列走査（計 7 通り）で 0 件を確認した。

🔴 **ただしこれは「問題が無い」ことを意味しない。canonical の GAP である。**
- **OBP 影響**: `obp-beverage-2026-08:512753102d`（$135・2023）は昇格先が無く、`unresolved` のまま残る。
- 🔴 **推奨（実行しない）**: canonical へ新規生産者レコードを起こす前に、**§Important Cuvées の物理ラベルタスク（`CDX-273`）を先に解決すること。**`Bourgogne Blanc` が実在するのか、メニューの総称印字なのかが未確定のまま canonical にレコードを作ると、**存在しないキュヴェを canonical が主張する**型（本プロジェクトで既知）を新規に作り込むことになる。
- ⚠️ **同時に、canonical に起こす際の `producer` 表記も未決である**: 🏛 SIRENE `ERIC FOREST` ／ 🏛 商号 `DOMAINE ERIC FOREST` ／ ✅ 自称 `Eric Forest`・`Domaine Eric Forest` ／ 🏢 機関名簿 `Forest Eric`。**本書はどれを正とも主張しない。**
- **確度**: **High**（不在の測定について）／ **N/A**（矛盾は存在しない）

---

## Sources

**✅ 造り手の署名層（`ericforest.fr` — 経路 ①②③ すべてで真正性確認済・RDAP 2010-10-19 登録・`active`）**
- `https://www.ericforest.fr/`（**84,565 B** ／ 本文抽出 4,919 字）— 「Le domaine」「Mes vins」「Contact」全文。8 キュヴェの区画・地質・熟成方針
- `https://www.ericforest.fr/mentions-legales/`（**63,937 B** ／ 4,622 字）— `Eric Forest / Le Martelet / 71960 Vergisson / +33(0)6 22 414 255`。⚠️ **生産者自身の SIREN/SIRET/TVA は無い**（刷られている `SIRET : 43965826100` は制作会社 IMS ON LINE のもので、11 桁と不完全）
- `https://www.ericforest.fr/robots.txt`（**253 B**・本文に `User-agent:` を確認）／ `sitemap_index.xml`（1,342 B）／ `page-sitemap.xml`（1,079 B・URL 3 本）

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: **689 URL / 2011-02-15 → 2026-04-11**
- `https://web.archive.org/web/20110215131740id_/http://www.ericforest.fr/contact.html`（**5,398 B**）— 🔴 **`Eric FOREST / 56 rue du Martelet / 71 960 Vergisson / contact@ericforest.fr / +33(0)6 22 414 255`。テナンシー継続の証拠**
- `https://web.archive.org/web/20110215131736id_/http://www.ericforest.fr/`（5,861 B）— 掲げるアペラシオンは PF / Mâcon-Vergisson / Saint-Véran の 3 つ
- `https://web.archive.org/web/20160329210852id_/http://ericforest.fr/contact.html`（6,396 B）
- 🔴 `https://web.archive.org/web/20230101/https://www.ericforest.fr/`（**81,127 B**）— **当該ヴィンテージ期の版。ワインリストは現行と同一の 8 本、`Bourgogne Blanc` は 0**
- 同 `20130414` / `20170116` / `20190710` / `20250707`（`/accueil/mes-vins/`）—`Bourgogne Blanc` いずれも 0

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search?q=forest&code_postal=71960` — **14 法人**。`ERIC FOREST (DOMAINE ERIC FOREST)` SIREN `989552989`（2025-07-22 設立・`A`）／`ERIC FOREST` SIREN `428188767`（1999-11-11 設立・**2025-07-31 閉鎖**）。陽性対照 `EARL VELUT`+`10300` → 1 件
- `geo.api.gouv.fr/communes?nom=Vergisson` — `71567` / `71` / `71960` / 人口 **222**（陽性対照 `Mâcon` = `71270`）
- `opendata.agencebio.org/api/gouv/operateurs/` — `?siret=98955298900018` → **0**、`?siret=42818876700019` → **0**、`?nom=FOREST` → 90（うち 71960 は 0）。陽性対照 `?nom=ACTORIUS` → 1、陰性対照 `?nom=ZZZQQQNONSENSE` → 0。🔴 **`?commune=` / `?codePostal=` / `?denominationCourante=` は存在しない facet（全 137,025 件を返す）**
- `rdap.nic.fr/domain/ericforest.fr`（**7,137 B**）— registration **2010-10-19T17:39:48Z**・status `['active']`・registrant 匿名化（`ANO00-FRNIC`）

**🏢 機関発行者**
- 🔴 `https://www.pouilly-fuisse.net/producteurs/`（**304,335 B**）— **Union des Producteurs de Pouilly-Fuissé** の生産者名簿。`Forest Eric` フィシュ: **`56 Rue du Martelet – 71960 VERGISSON` / `Mobile. 06 22 41 42 55` / `Mail. contact@ericforest.fr` / `Web. http://www.ericforest.fr`**。**経路 ①②③ がここで同時に閉じた**
- `https://www.pouilly-fuisse.net/1ers-crus/`（39,992 B）— **22 の 1er Cru climat 名（`LES CRAYS` / `SUR LA ROCHE` を含む）・194 ha・AOP 面積の 24%**
- `https://www.pouilly-fuisse.net/vergisson/`（23,497 B）— 住民 260・生産中 190 ha・生産者 45・ロッシュ 485 m・2013 年 5 月 Grand Site de France
- `https://www.pouilly-fuisse.net/`（64,749 B）— AOC 1936 年制定・4 村・760 ha・シャルドネ単一
- `https://vergisson.fr/ladama-71-fete-les-100-ans-dandre-forest/`（**96,537 B**）— **Mairie de Vergisson**（コミューン公式）。2022-06-21、**`M. André Forest, ancien Maire` の 100 歳**。⚠️ **記事は「ヴィニュロン」とも「Éric の祖父」とも書いていない**

**⚠️ 沈黙・不到達（絶対に不在の証拠として使わない）**
- 🔴 **TTB COLA は封鎖。**陽性対照 `BOLLINGER` が **HTTP 200 / 48,790 B / F5 BIG-IP TSPD チャレンジ殻 / 本文 `Please enable JavaScript`** で死亡。**本書は COLA からいかなる不在も報告しない。**⚠️ **既知の第 6 形態（44–47 KB・`Support ID` 併記）とは異なり、本セッションでは 48.8 KB・`Support ID` 文字列**無し**であった** → `CDX-270`
- 🔴 **INAO の Pouilly-Fuissé cahier des charges を取得できなかった。**`extranet.inao.gouv.fr/fichier/` 配下に 6 通りのファイル名で試行 → **すべて HTTP 200 で 6,896〜6,904 B の HTML 殻（`INAO Extranet` エラーページ）**。`www.inao.gouv.fr/rechercher-un-produit`（839,907 B）は取れるが Pouilly-Fuissé の produit URL も `fichier` リンクも含まない（`/produit/pouilly-fuisse-16563` は **404 / 49,814 B**）。**陽性対照 `3-CDC-Champagne-PNO.pdf` は同一ホストから 928,728 B の実 PDF を返す** → **ホストは生きており、失敗はファイル名の導出にある。**🔴 **ファイル名の推測はドメイン推測と同型の禁止行為なので、これ以上試行していない。** → `CDX-271`
- 🔴 **BIVB（`bourgogne-wines.com`）の生産者名簿に Eric Forest は無い。**sitemap（1,387,087 B・4,194 URL）に `vergisson-71960` のフィシュは **14 本**あるが（Carrette / Charmond / Château de Vergisson / Delorme / Drouin / Gonon / Guerrin / Lassarat / Morat / Rey / Sangouard-Guyot / Saumaize / Saumaize-Michelin / Simonin）、**`forest` を含む URL は 0。**⚠️ **BIVB 名簿は任意掲載とみられ、不掲載は非実在を意味しない。**本書はこれを不在の証拠に使わず、経路 ① は ODG 名簿で閉じている
- 🔴 **輸入業者・小売・ワイン誌の記述（面積 6 ha / 8.9 ha、栽培の性格づけ等）は一切採らない。**互いに矛盾し、かつ一次発信ではない
- ⚠️ **造り手の `Presse` 節がリンクする PDF（Decanter 2021・Parker 2021・RVF 2023 等・Archive に 10 本）は雑誌の散文であり、事実の出典にしていない**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 2 法人＋10 同名排除 ＋ 🏢 機関フィシュ ＋ ✅ ＋ 📄（4 層一致） | **95%** |
| Overview | ✅ 一次（8 代・1930–1979・キュヴェ数）／⚠️ 面積は蔵が非公表 | **75%** |
| History | ✅ 3 代の実名 ＋ 🏛 登記が名・地・年で独立に整合（1999 一致）＋ 🏢 コミューン記事 ／⚠️ 親子関係は登記に無い | **80%** |
| Location | 🏛 INSEE ＋ 🏢 ODG（AOC 1936・4 村・760 ha・22 climats）＋ ✅ 区画別地質 8 件 ／🔴 INAO 本文は未取得 | **85%** |
| Farming | ✅ 手作業・短梢・耕耘・手摘み ＋ 🏛 Agence Bio 有効な不在（2 SIRET × 4 nom・facet 実在証明・同村 7 軒の対照）／🔴 **2023 年時点でも認証なしを確認** | **90%** |
| Winemaking | ✅ 樽 12–18 か月 sur lies・亜硫酸低減・重力瓶詰め・しばしば無濾過 ／⚠️ 新樽率・MLF・酵母は非公表 | **70%** |
| Style | ✅ キュヴェ別の造り手の語 8 件（外挿なし）／🔴 料理合わせは蔵が非公表 | **70%** |
| Important Cuvées | ✅ 全 8 キュヴェの仕様 ＋ 📄 2023 年版との突合 ／🔴 **OBP 行はキュヴェに紐づかないことを 7 チャネルで測定** | **75%** |
| Canonical 不在の確定 | 🔍 5 locus ＋ 全文字列 ＋ 誤検出 33 件の内訳分解 | **100%** |
| ドメイン真正性 | 🏢 経路①② ＋ 🏛 経路③ ＋ RDAP 登録日 ＋ 📄 15 年テナンシー継続 | **100%** |
| **総合** | | **🔴 84%** |

reached_70: YES

**帯**: **Medium-High**。✅ 一次層は「薄いが密度が高い」——サイトは実質 1 ページだが、**8 区画の地質・熟成方針・3 世代の実名を、造り手が一人称で書いている。**🏛 が独立に 4 系統（SIRENE / INSEE geo / Agence Bio / RDAP）、🏢 が 2 系統（ODG / コミューン）、📄 が 689 URL・15 年。**ドメイン真正性は許された 3 経路すべてが閉じた稀なケースである。**
**天井の理由**: ① **蔵が総面積・新樽率・MLF・酵母・生産本数・料理合わせを一切公表していない。**② **INAO 本文と TTB COLA の 2 チャネルが本セッションで不到達**（前者はファイル名不明、後者は封鎖）。③ 🔴 **最大の欠損は OBP 行そのもの**——`Bourgogne Blanc` が蔵の公表 8 本に無く、**メニュー情報だけでは同定不能であることが確定した。**これは知識の欠落ではなく、**証拠が示した限界**であり、物理ラベルでしか閉じない。

---

## Open Questions

1. 🔴❓ **OBP 行 `obp-beverage-2026-08:512753102d`（`Bourgogne Blanc` 2023 / $135）は、実際には何のワインか。**✅ 蔵は 2011〜2026 年の全チャネルで `Bourgogne Blanc` を公表していない（実測 0 / 7 チャネル）。**(a) 非公表の広域 Bourgogne AOC が実在する** か **(b) メニューが公表 8 本のいずれかを総称印字した** か。🔴 **物理ラベル確認タスク（`CDX-273`）。確認項目: アペラシオン表記・キュヴェ名・輸入者・`Mis en bouteille par` の法人名。**
2. 🔴❓ **2023 年ヴィンテージの瓶詰者はどちらの法人か。**🏛 収穫時に活動していたのは `SIREN 428188767`（2025-07-31 閉鎖）、現行は `989552989`（2025-07-22 設立）。**熟成 12〜18 か月なら瓶詰めは 2024〜2025 年で、法人転換の窓に重なる。**🔒 推定しない。ラベルで確認する。
3. ❓ **`428188767` → `989552989` の承継関係。**🏛 登記は明示せず、✅ 造り手も公表していない。gérant 同一・同一街路という状況証拠のみ。
4. ❓ **総栽培面積。**✅ 蔵は非公表。流通側の「6 ha」「8.9 ha」は互いに矛盾し、採らない。
5. ❓ **「sept cuvées」と実際の 8 本の不一致。**差分は `Mâcon-Pierreclos « Le Clos des Charmes »`。冒頭文の更新漏れか、意図的な区別か。
6. ❓ **醸造の非公表項目**: 新樽比率・樽の産地と容量・**MLF の有無**・酵母・バトナージュ・圧搾機・収量・生産本数・アルコール度数。**他キュヴェ・他蔵から移してはならない。**
7. ❓ **`La Roche` の「標高 400 m の道が 1er Cru の行政的境界」という説明の法的裏づけ。**✅ 造り手の主張のみ。🔴 INAO の Pouilly-Fuissé cahier des charges を本セッションで取得できず（`CDX-271`）。
8. ❓ **`Les Crays` の 2.16 ha は、1er Cru climat `LES CRAYS` の画定域と重なるのか。**造り手は 1er Cru 表示をしていないが、理由を述べていない（`La Roche` については述べている）。
9. ❓ **🏢 コミューンが報じた「元村長 André Forest（2022 年に 100 歳）」は、✅ 造り手が言う祖父 André と同一人物か。**突合は姓名・コミューンの一致のみ。
10. ❓ **米国輸入者。**🔴 TTB COLA が封鎖されており（陽性対照死亡）、**照会そのものが成立していない。**次セッションで再試行する。
11. ❓ **canonical に起こす際の `producer` 正規表記。**🏛 `ERIC FOREST` ／ 🏛 商号 `DOMAINE ERIC FOREST` ／ ✅ `Eric Forest` ／ 🏢 `Forest Eric` の 4 通り。🔒 本書は選ばない。
