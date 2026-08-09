# Domaine Dugat-Py

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Dugat-Py"` を持つレコードは実測 3 件。**全文字列走査（`dugat`）でも同一性フィールド（`producer` / `id`）のヒットは 4 件で、うち 1 件は別生産者 `Claude Dugat` である。**同定に使えるのは 3 件。**
> 🔍 **intake evidence が刷る「`'Domaine Dugat-Py'` の canonical キュヴェ 3 件」は本書の実測と一致する。**⚠️ 本バッチで evidence の集約行が両方向に外れた例が報告されているが、**本行では外れていない。**（`CDX-69` の型は立たない）
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`dugat-py.com` / `dugat-py.fr`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・Agence Bio opendata・TTB COLA・Légifrance・INAO） ／ `🏢` **機関発行者**（INAO 製品頁・Bureau Veritas 認証ポータル・Demeter France・Biodyvin） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:24d344a41a` | `FRANCE \| RED > BURGUNDY` | `Gevrey-Chambertin` | 2021 | $600 | `unresolved` 0.0（`producer:exact` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔴🔴 **本行の核心は「canonical に無い」ではない。**🔍 **canonical は `dugat-py-vv-2021`（`producer: "Domaine Dugat-Py"` / `vintage: "2021"` / `classification: "Gevrey-Chambertin"`）を保有しており、`classification` と `subregion` はメニュー印字 `Gevrey-Chambertin` と `b'Gevrey-Chambertin'` レベルで**バイト同一**、ヴィンテージも 2021 で一致する。**それでも matcher は unresolved を返す。**
> 🔴🔴 **しかし「だから fallback を焚けばよい」は誤りである。**✅ 造り手自身が **village Gevrey-Chambertin を 3 本**（`Cuvée Cœur de Roy "Très Vieilles Vignes"` / `Les Evocelles "Très Vieilles Vignes"` / `Vieilles Vignes`）出しており、**印字がベア・アペラシオンである以上、メニュー情報だけでは 3 本を分離できない。**`dugat-py-vv-2021` に自動接続することは **1/3 の当て推量**である。→ `CDX-340`・§Open Questions 1（物理ラベル課題）
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない。`/` だけで probe していない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）／`limit=60000`**
> 🔴 **`limit` 切り詰めの検査**: 実測値 302 / 236 はいずれも `limit` 値 60000 と一致しない → **切り詰めではない。**
>
> | 項目 | `dugat-py.com` | `dugat-py.fr` |
> |---|---|---|
> | ユニーク URL（`collapse=urlkey`） | **302** | **236** |
> | 日付幅 | **2001-11-20 → 2025-03-22** | **2009-10-17 → 2026-01-05** |
> | 全捕捉数（`collapse` 無し） | **3,140** | — |
> | ステータス内訳 | 200:289 / 404:9 / 302:3 / 403:1 | 200:231 / 404:3 / 403:2 |
> | ホスト内訳 | `www.dugat-py.com` 146 ／ `…:80` 130 ／ `dugat-py.com:80` 24 ／ `dugat-py.com` 2 | `www.dugat-py.fr:80` 151 ／ `www.dugat-py.fr` 81 ／ `dugat-py.fr` 4 |
> | MIME | text/html 242 ／ gif 26 ／ png 14 ／ jpeg 11 | text/html 195 ／ png 14 ／ jpeg 11 |
> | PDF | **0** | **0** |
> | 🔴 **年別に見た「取りこぼし窓」** | 2001:45 2002:28 2003:9 2004:13 2005:6 2006:13 2007:21 2008:61 2009:7 2010:12 2011:63 … 2021:150 … 2026:60 — **ゼロ年は 1 つも無い** | — |
> | 🔴 **OBP のヴィンテージ（2021）を挟む捕捉** | **有り。2021 年に 150 捕捉。**うち **2021-09-24 の `appellations.1_4__.php`** が本書の中核証拠 | — |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） | **0 本** |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `http://www.dugat-py.com/robots.txt` は **HTTP 404（328 B・Apache の既定 404 本文）**。**取得を禁じる規範が存在しない**ため、辞退した URL は 0 本、失われた被覆は 0。
> ⚠️ **`CDX-156` の型（`robots.txt` が SPA 殻を返す）ではない**ことを本文で確認した——返ってきたのは `User-agent:` を含まない Apache の 404 であり、`robots.txt` を装った 200 ではない。
> ⚠️ ✅ サイトの `terms-and-conditions` は**再利用**を制限する（`This information is only to be used for personal purposes and in no case for commercial purposes` / 出典明示を要求）。**これは取得の禁止ではない。**本書は複製せず、出典を明示した短い引用にとどめる。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性——「ドメイン文字列がそれらしい」で採用していない**
>
> 🔴🔴 **経路 ③ の古い形（RDAP registrant ↔ siège）は本件では閉じない。**RDAP の registrant は秘匿され、見えるのは registrar `Gandi SAS` のみ。**さらに SIRENE 側の住所が `[NON-DIFFUSIBLE]`** であるため、「登記住所との突合」も SIRENE 単独では不可能である。
> ✅ **代わりに、住所を *別の公的登録簿から* 回収して閉じた。**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 機関の外部リンク | 🏛 Agence Bio の当該レコードの `siteWebs` は **`[]`（空）**。🏢 Bureau Veritas 認証ポータル（`certificat` 相当）にも造り手サイトへの発リンクは**無い** | ❌ 閉じない |
> | ② ✅ 公式フィシュ本文のメールドメイン | ✅ `contact.1_6__.php` 本文: **`Email : contact@dugat-py.fr`** — 当該ドメイン自身と一致 | ⚠️ 自己言及のため単独では弱い |
> | ③ 🏛 **登記情報との一致（住所版）** | ✅ サイト本文（`contact` / `terms-and-conditions`）が刷る住所: **`Rue Planteligone / Cour de L'Aumônerie / BP 31 / 21220 Gevrey-Chambertin`**。🏛 **Agence Bio**（`siret=39900195700014` → `numeroBio 151497`）の `adressesOperateurs`: **`RUE DE PLANTELIGONE BP 31 / 21220 / GEVREY CHAMBERTIN`（`codeCommune 21295`）**。🏢 **Bureau Veritas 認証ポータル `/organisme/85734`** 本文: **`SAS DUGAT - PY / Adresse : RUE DE PLANTELIGONE BP 31 / Code postal : 21220 / Ville : GEVREY CHAMBERTIN`** | ✅ **閉じた（2 つの独立した登録簿がサイトの住所を裏書きする）** |
> | 🔴 **RDAP 登録日との連結**（本バッチの必須要件） | 🏛 `.com` RDAP: **registration 2011-02-11 / expiration 2027-02-11 / registrar Gandi SAS**。🏛 `.fr` RDAP（AFNIC）: **registration 2008-12-06 / status `active`**。📄 **CDX に 2001→2026 で捕捉ゼロの年が 1 つも無く、ドロップ窓（無捕捉ギャップ）が存在しない。** | ✅ **本書が依拠する資料（2021 年以降）はすべて登録日より後**。テナント交代の痕跡なし |
>
> 🔍 **Bureau Veritas ポータルの陰性対照**: `/organisme/99999999` は **HTTP 200 / 8,667 B** を返す（soft-404）。**本物は 8,746 B で本文に `DUGAT` を含み、陰性対照は含まない。**→ **ステータスでもサイズでもなく本文特異性で判定した。**
> ⚠️ **`.com` は HTTPS で接続できない**（443 が timeout、`curl` は code 000 / 0 B）。**サイトは HTTP のみで供用されている**（`185.51.177.25` = `pasiphae2.reseau-concept.net`、ホスティングは ✅ 自認どおり `Réseau CONCEPT`, 21000 Dijon）。本書のすべての取得は HTTP 経由。
>
> 🔴🔴 **`CDX-338`（本書で新規計測・方法論上もっとも危険だった事象）**
> 上記 443 timeout の際、`curl -o live.html` は **ファイルを作成しなかった**（code 000 / size 0）。ところが共有 `/tmp` には**姉妹エージェントが 11 時間前（mtime 00:51）に書いた同名ファイルが残っており**、素朴に読んだ結果 **`Domaine Arlaud` のサイト本文と、オレゴンのワイナリー `eolaamityhills.com` の `robots.txt`** が「Dugat-Py のもの」として手元に出現した。**HTTP エラーは出ない。**発見は mtime の確認による。**以降の取得はすべて session 専用 scratchpad に隔離してやり直した。**
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Dugat-Py` ／ `Gevrey-Chambertin` ／ 2021 ／ $600 | 🔍 OBP |
| 造り手の自称（サイト表題） | **`Dugat-Py, Vintage wine of Burgundy`** | ✅ |
| 造り手の自称（contact 頁） | **`Domaine Bernard Dugat-Py`** | ✅ |
| 生産法人 | **`SAS DUGAT-PY`** | 🏛 |
| SIREN / siège SIRET | **`399001957`** ／ **`39900195700014`** | 🏛 |
| 設立 / 状態 | **1994-09-28** ／ **`A`（活動中）・`date_fermeture` 無し・`nombre_etablissements_ouverts: 1`** | 🏛 |
| NAF / 法形態 | **`01.21Z` Culture de la vigne** ／ **`5710`（SAS）** | 🏛 |
| 従業員規模 | **`03`（2023 年基準）**・`caractere_employeur: O` | 🏛 |
| Dirigeants | ⚠️ **`[NON-DIFFUSIBLE]`**。判るのは役職のみ（`Président de SAS` ／ `Directeur Général` の 2 名） | 🏛 |
| 住所 | **Rue (de) Planteligone, Cour de L'Aumônerie, BP 31, 21220 Gevrey-Chambertin**（INSEE `21295`） | ✅ 🏛 🏢 |
| 販売法人（別法人） | **`SARL DUGAT-PY`** / SIREN **`451008817`** / SIRET **`45100881700012`** / NAF **`47.25Z`**（飲料小売）/ 設立 **2003-11-27** | 🏛 |
| Agence Bio | **`numeroBio 151497`**（SAS）／ **`16251`**（SARL） | 🏛 |
| 現行ドメイン | `dugat-py.com`（HTTP のみ）／ `dugat-py.fr`（同一ホスト・404 本文が `Server at www.dugat-py.fr` を刷る） | ✅ |
| 世代 | **Bernard = 12 代目、Loïc = 13 代目** | ✅ |

**Aliases**
🔴🔴 **`Dugat` を alias にも正規化キーにも使ってはならない。**このメニュー 1 枚の上に、**Gevrey-Chambertin の同一コミューンに登記された別々の Dugat が 2 軒**載っている。さらに登記上は**3 軒目**が存在する。

| 実体 | SIREN | 住所 | NAF / 法形態 | 設立 | Agence Bio | 判定 |
|---|---|---|---|---|---|---|
| **`SAS DUGAT-PY`** ← **本書** | `399001957` | Rue de Planteligone, BP 31（**`[NON-DIFFUSIBLE]`**／Agence Bio から回収） | `01.21Z` / SAS | **1994-09-28** | ✅ `151497`・**`ENGAGEE`** | **本行の生産者** |
| `SCEV DUGAT CLAUDE` | `413375478` | **1 Place de la Cure**, 21220 Gevrey-Chambertin | `01.21Z` / SCEV `6597` | **1997-05-01** | ❌ `liste_id_bio: null`／SIRET 照会 `nbTotal: 0` | ❌ **別法人**（姉妹ドシエの担当。本書は同定にのみ用い、内容には触れない） |
| `FRANCOISE DUGAT` | `392992244` | **4 rue des Gémeaux**, 21220 Gevrey-Chambertin | `01.21Z` / EI `1000` | **1990-01-01** | ❌ `null` | ❌ **別法人**（第 3 の Dugat。どちらでもない） |

🔍 **除外した軸を明示する**: **SIREN**（3 つとも相異なる）／**住所**（Planteligone ／ Place de la Cure ／ rue des Gémeaux、いずれも別番地）／**設立日**（1994 / 1997 / 1990）／**法形態**（SAS / SCEV / EI）／**Agence Bio 登録の有無**（有 / 無 / 無）。
⚠️ **`NAF` は 3 つとも `01.21Z` で同一——NAF は本件では判別子にならない。**（ブリーフの「NAF 単独で除外するな」は、ここでは「NAF 単独で*同定*もするな」として効く）
⚠️ **`dirigeants` 軸は片側でしか使えない**: `SCEV DUGAT CLAUDE` は氏名が開示され（`DUGAT CLAUDE FERNAND ROGER` 1956 ほか 4 名）、**`SAS DUGAT-PY` は `[NON-DIFFUSIBLE]`**。**「Dugat-Py の dirigeants に Claude がいない」ことは登記からは言えない。**除外は上の 5 軸で足りている。

🔴 **姓トークンの罠を、トークン長ではなく *フィールド* で分解した（ブリーフの警告どおり「長さでは効かない」）**
canonical 928 件を全フィールド走査したときの `dugat` ヒット内訳:

| フィールド | ヒット | 真陽性 | 内訳 |
|---|---|---|---|
| `producer` | 4 | **4** | 同定フィールド。**偽陽性ゼロ** |
| `id` | 4 | **4** | 同上 |
| `classification` / `subregion` / `name` | **0** | 0 | — |
| `description_en` | 3 | 2 | 🔴 **`Yatsugatake`**（`mie-ikeno-*`、八ヶ岳） |
| `obp_note_en` | 3 | 2 | 🔴 **`centrifugation`**（`drappier-oenotheque-2007`） |
| `tasting_en` | 2+ | 2 | 🔴 **`nougat` / `Nougat`**（Krug・Cristal・Gatinois・Selosse・Pouillon・Philipponnat・Egly-Ouriet・Gosset） |
| `winemaking_en` | 1 | 0 | 🔴 `centrifugation` |

✅ **同定フィールド（`producer` / `id`）の精度は 4/4 = 100%、散文フィールドの偽陽性は `nougat` 系だけで 8 件。**→ **判別子はフィールドであってトークン長ではない**という本バッチの計測を、別の生産者・別の混入語（`nougat` / `Yatsugatake` / `centrifugation`）で再現した。**散文フィールドを matching に混ぜてはならない。**

🔴 **locus PRESENCE を先に測った**（ゼロを欠損アーティファクトと取り違えないため）: `producer` **928/928**・`name` **928/928**・`id` **928/928**・`subregion` **928/928**・`classification` **856/928**。→ **`classification` にだけ 72 件の欠損があるが、本行の関連レコードはすべて `classification` を持つ。**

---

## Overview

✅ Gevrey-Chambertin の村内、Combe de Lavaux の麓にある **`L'Aumônerie`（9 世紀に Dijon の Saint-Bénigne 修道院に属した小修道院）の 11〜12 世紀の地下蔵**を本拠とする、**15 ha** の家族経営ドメーヌ。✅ 造り手自身の記述では、Dugat 家は **17 世紀初頭から** Gevrey-Chambertin で葡萄を栽培しており、現当主 **Bernard（12 代目）と息子 Loïc（13 代目）**が営む。✅ 所有は **Grand Cru 6 つ・1er Cru 12 つ**に加え村名・地方名で構成される。✅ **葡萄もワインも一切買わない**（`we buy neither grapes nor wine from elsewhere`）自社葡萄のみの造り手であり、✅ 自らの様式を **`Très Vieilles Vignes`（＝造り手の定義で**樹齢 65 年超**）の区画での作業と「有機の調剤（organic preparations）」の使用**で説明する。🏛 有機認証は **Agence Bio に `numeroBio 151497`・`datePremierEngagement 2012-02-22`・`certificats[].etatCertification: ENGAGEE`**（認証機関 Bureau Veritas Certification France）。
🔴 **本 OBP 行（$600 / 2021 / 印字は裸の `Gevrey-Chambertin`）は、この造り手の村名 Gevrey-Chambertin 3 本のいずれかであり、メニュー情報だけでは確定できない。**

---

## History

✅ **造り手自身が刷る年表（`history.1_1__.php`）**——これ以外の年代を本書は主張しない。

| 年 | ✅ 造り手の記述 |
|---|---|
| **17 世紀初頭** | Dugat 家が Gevrey-Chambertin のアペラシオンで葡萄栽培を始める（`since the beginning of the 17th century`・「4 世紀にわたる知」） |
| **1645** | `Hugues Bollenot` 誕生（Gevrey Chambertin の finage の葡萄栽培者 `Etienne Bollenot` の子） |
| **1923** | **`Fernand Dugat` が `Jeanne Bolnot` と結婚し、その結果 Dugat ドメーヌが成立**（`resulting in the creation of the Dugat Domaine`） |
| **1972** | `Pierre` と `Michèle Dugat`（Bernard の両親）が **Alexis Lichine 主催の `Tasse d'Or`** を受賞。**1972 年ヴィンテージの Charmes-Chambertin が赤 Grand Cru 最優秀** |
| **1975** | **Bernard Dugat の最初の醸造と最初の畑の購入** |

🏛 **登記側の年**: `SAS DUGAT-PY` は **1994-09-28** 設立、`SARL DUGAT-PY`（販売）は **2003-11-27** 設立。
🔴🔴 **canonical が 2 レコードで主張する「1989 年に Bernard Dugat と Christine Py が Domaine Claude Dugat から分離して設立」は、本書が取得したどの一次資料とも一致しない。**✅ 造り手の年表は 1923 と 1975 を挙げ、1989 も「分離」も書かない。🏛 登記では **`SAS DUGAT-PY`（1994）のほうが `SCEV DUGAT CLAUDE`（1997）より 3 年早い**——「Claude Dugat から分かれた」という語り口とは**順序が逆**である。
⚠️ **ただし本書は「分離が無かった」とは主張しない。**法人設立日は家族間で畑を分けた時期と一致しないのが普通であり、**言えるのは「1989 年という年と Christine Py という名に一次的裏づけが無い」ことだけ**である。→ §Canonical Conflict `C-1`
⚠️ 🏛 `SAS DUGAT-PY` の `dirigeants` は **`[NON-DIFFUSIBLE]`** であり、**配偶者の名を登記から確認する経路は存在しない。**

---

## Location

| 項目 | 実測 | 層 |
|---|---|---|
| 本拠 | **Rue (de) Planteligone / Cour de L'Aumônerie / BP 31 / 21220 Gevrey-Chambertin**（INSEE `21295`・Agence Bio の座標 `47.223256, 4.962653`） | ✅ 🏛 🏢 |
| 蔵 | ✅ **`L'Aumônerie`**——9 世紀から Dijon の **Saint-Bénigne 修道院**に属した小修道院。現存するのはほぼ**地下蔵のみで、11〜12 世紀に `Aumônier Halinard` の指示で築かれた**。✅ **900 年続く用途として、Dugat-Py のワインはこの穹窿の蔵で 18〜24 か月熟成される** | ✅ |
| 立地 | ✅ 村の旧市街、**Combe de Lavaux の麓**（`at the foot of the Combe de Lavaux`） | ✅ |
| 総面積 | ✅ **15 ha**（`appellations` 頁・トップ頁とも一致） | ✅ |
| 構成 | ✅ **Grand Cru 6・1er Cru 12 ＋ 村名・地方名** | ✅ |

🏢 **AOP Gevrey-Chambertin そのもの（INAO 製品頁の登録簿記述）**
- **赤のみ**（`un vin de Bourgogne uniquement rouge`）。Côte de Nuits に属する。
- **地理的領域は 2 コミューン——Gevrey-Chambertin と Brochon。**Dijon の南。
- **1er Cru に格付けされた lieu-dit（ブルゴーニュでいう「climat」）は 26。**
- **Grand Cru に格付けされた climat は 9**（Chapelle-Chambertin / Charmes-Chambertin / Griottes-Chambertin / Latricières-Chambertin / Mazis-Chambertin / Mazoyères-Chambertin / Ruchottes-Chambertin / Chambertin / Chambertin-Clos de Bèze）——**これらはそれぞれ別個の AOP である。**

🔴 **法令の同定（décret を名指しする）**
🏛 **`Décret n° 2011-1381 du 25 octobre 2011 relatif à l'appellation d'origine contrôlée « Gevrey-Chambertin »`**、**JORF n°0251 du 28 octobre 2011, page 18201, texte n°32**。🏛 Légifrance にて **2026-08-09 時点で「en vigueur」**。⚠️ **Légifrance が載せるのは同意条文のみで、cahier des charges 本体は複製されていない**（本文は Bulletin officiel 掲載と定める）。🏢 INAO 製品頁は `BO 44 du 4 novembre 2011` による改訂・補完を併記する。

🔴🔴 **INAO から homologué な CDC 本文に到達する経路は、本 run では存在しなかった。**
- 🏢 INAO 製品頁の「**Accéder au cahier des charges**」ボタンのリンク先は `https://www.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf` だが、**これは HTTP 404（49,813 B の HTML）である。INAO 自身の CDC リンクが死んでいる。**→ `CDX-345`
- 取得できたのは `extranet.inao.gouv.fr` ミラーのみで、**それは PNO（procédure nationale d'opposition）ドラフト**である。文書冒頭が自ら `Version n° 2.2 du 20/10/2010` と名乗り、`AVERTISSEMENT` に「最終的な文言を予断するものではない」と書く。

✅ **ただし、本バッチで警告された「別のアペラシオンが配られる」事故ではないことは確認した。**
| 同定検査 | 実測 |
|---|---|
| MIME（陰性対照付き） | 実在ファイル **`application/pdf` / 452,802 B**。存在しないファイル名 `PNOCDCZzzNotARealAppellation.pdf` は **HTTP 200 / `text/html` / 6,908 B** → **ステータスでもサイズでもなく MIME で判別した** |
| 文書表題 | `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « GEVREY-CHAMBERTIN »` |
| 出現数（ハイフン変種を振った） | `Gevrey-Chambertin`（U+002D）**22**。`Gevrey ‑Chambertin` 系（空白注入）**0**。大小無視の正規表現 `gevrey.{0,3}chambertin` **24** |
| アポストロフィ対照 | U+2019 **313** 個 / U+0027 **42** 個 が同一抽出内に共存 → **抽出は両方を保持しており、U+2019 起因の偽ゼロは起きていない** |
| 他アペラシオンの混入 | `Cassis` **0** ／ `Chambolle` **1** ／ `Bourgogne` **1** → **Cassis 事故の型ではない** |

⚠️ **したがって本書は、下の表示規則を「in force の法文」としてではなく「PNO ドラフト v2.2 の文言」として記録する。**（ブリーフ「PNO を cahier des charges と呼ぶな」に従う）

> 🏛📄 **PNO ドラフト XII.-Règles de présentation et étiquetage, 2°（抜粋・要旨）**
> 1er cru 区画由来のワインでは、アペラシオンに climat 名を添える場合、**アペラシオンの後**に置き、**高さ・幅ともアペラシオンの文字を超えない**こと。
> **それ以外の区画由来のワイン**（＝村名クラス）では、climat 名を添える場合、**アペラシオンの後**に置き、**高さ・幅ともアペラシオンの文字の半分を超えない**こと。

🔍 **これが本行に効く点**: **村名 Gevrey-Chambertin でも climat / lieu-dit をラベルに刷ることは許される**（1er cru より厳しい半分ルールの下で）。✅ 実際 `Les Evocelles` は lieu-dit であり、造り手は村名クラスでこれを刷っている。**したがって「印字が裸の `Gevrey-Chambertin` である」ことは「ラベルに区画名が無い」ことを意味しない。**→ §Open Questions 1

---

## Farming

🔴 **すべて 2021 ヴィンテージに対して日付照合した。**

| 主張 | 実測 | 2021 との関係 | 層 |
|---|---|---|---|
| **有機（AB）認証** | 🏛 Agence Bio `numeroBio 151497`（`siret 39900195700014` で照会、返却 `siret` がバイト一致）。**`certificats[].etatCertification: ENGAGEE`**、認証機関 **`Bureau Veritas Certification France`** | ✅ **`datePremierEngagement: 2012-02-22`——2021 年産の 9 年前。2021 ヴィンテージは有機認証期間の内側にある** | 🏛 |
| 認証対象の生産 | 🏛 `01.21.12 Raisin de cuve` ／ `11.02 Vins de raisin` ／ `11.01.1 Boissons alcoolisées distillées` | — | 🏛 |
| 事業区分 | 🏛 `activites`: **`Production` / `Préparation` / `Exportation`** | — | 🏛 |
| 造り手自身の言い方 | ✅ `the use of organic preparations which have defined the Dugat-Py style`（`inimitable-dugat-py`） | ✅ 2021-09-24 の 📄 捕捉時点でも同文 | ✅ |
| **ビオディナミ** | 🏢 **Demeter France: 見つからない。**🏢 **Biodyvin: 会員名簿に不在** | — | 🏢 |
| 販売法人の認証 | 🏛 `SARL DUGAT-PY` = `numeroBio 16251`・`datePremierEngagement` **2020-07-21**・`ENGAGEE` | ✅ 2021 の前 | 🏛 |

🔴 **Agence Bio の読み方（ブリーフの訂正どおり）**: **top-level `etatCertification` は本レコードでも `None`。**値は **`certificats[].etatCertification`** から読んだ。`datePremierEngagement` は top-level に実在し、これを用いた。
🔴 **facet の実在証明と対照**: 陽性対照 = 実在 SIRET 2 件（`39900195700014` / `45100881700012`）がいずれも `nbTotal: 1` を返し、**返却 `siret` が要求値とバイト一致**。陰性対照 = **`99999999999999` → `nbTotal: 0`**（`00000000000000` は使っていない）。→ **`siret=` は実在 facet であり、そのゼロは信じてよい。**
🔍 **`liste_id_bio` からの結合**: 🏛 `recherche-entreprises` の siège が **`liste_id_bio: [151497]`（SAS）/ `[16251]`（SARL）** を持っており、**SIRET を経ずに numeroBio へ直接結合できた。**両経路が同じ numeroBio を返す（相互検算）。
⚠️ **法人承継（`SIRENE siège drift`）の型は立たない。**`SAS DUGAT-PY` は 1994 年設立で現在も `A`、`nombre_etablissements: 1`・`nombre_etablissements_ouverts: 1`、`date_fermeture` 無し。**2021 年の収穫時にこの法人は存在しており、旧 SIRET は存在しない。**照会すべき「古い SIRET」が無いことを確認済み。
⚠️ **`est_bio` の扱い**: 本件では `recherche-entreprises` の `est_bio` は両法人とも `true` で Agence Bio と整合するが、**本書はこれを証拠に使っていない**（ブリーフの `est_bio: false` 反例に従い、Agence Bio 側の `certificats[]` を一次とした）。

🔴🔴 **「全区画が有機」とは言えない。**🏛 Agence Bio の `productions[0] = 01.21.12 Raisin de cuve` の `etatProductions` は **`AB` と同時に `C1` / `C2` / `C3`（転換 1〜3 年目）を並列に持つ**——**転換中の区画が併存している。**✅ 実際、造り手のトップ頁の news は **`New vines in Corton Charlemagne Grand Cru`（新植）** を告げている。
🔴 **しかも `anneeReferenceControle` は `2026` であって `2021` ではない。**→ **2021 年時点の区画ごとの AB/転換の内訳は、本 run では取得できていない。**言えるのは「**事業者として 2012-02-22 以来 AB に engagé であり、2021 はその内側**」までである。→ §Open Questions 3

🔍 **Demeter の実測（不在の報告に必要な対照を全部通した）**
- 🏢 `adherents-sitemap.xml` を使用（WP サイト内検索 `?s=` は使っていない）。**会員 URL 実測 993 件。**
- **陽性対照 5 件すべて通過**: `chapoutier` 9 / `pontet-canet` 1 / `huet` 1 / `rossignol-trapet` 1 / `pommard` 1。
- **`dugat` → 0 件。`gevrey` → 0 件。**
- ⚠️ **「登記実体スラッグで索引される」ケースに備えて `py` でも引いた** → 2 件ヒットしたが、`s-c-e-a-domaine-boris-champy`（語中一致）と **`domaine-py`**。**後者は本文で `AOP Corbières` / `IGP Pays d'Oc` / オリーブ・ピスタチオを扱う Languedoc の生産者であり、本文に `GEVREY` も `21220` も `DUGAT` も現れない。別者として除外。**
- → 🔴 **結論は「Demeter に見つからない」であって「ビオディナミではない」ではない。**

🔍 **Biodyvin の実測**
- ⚠️ **会員個別ページの soft-404 を避け、名簿一括頁 `/fr/liste-des-membres-biodyvin.html`（HTTP 200 / 114,521 B / 表形式で全会員を列挙）を用いた。**サイトは自ら **`224 adhérents en 2025`** と刷る。`robots.txt`（60 B）は `User-agent: *` と sitemap 宣言のみで、禁止指定なし。
- **陽性対照**: `ZIND` ✓ / `HUMBRECHT` ✓ / `TRAPET` ✓ が本文に存在。
- **`DUGAT` → 本文に不在**（`GEVREY` は他会員として存在するので、頁が Gevrey を落としているわけではない）。
- → 🔍 **名簿が完全列挙型で陽性対照が通っているため、これは比較的強い不在である。**それでも本書は「Biodyvin 会員ではない」までとし、農法そのものの否定には使わない。

---

## Winemaking

⚠️ **造り手が公表している醸造情報はきわめて少ない。**本節は 70% バーの「deferrable」に該当し、**canonical が持つ数値の大半に一次的裏づけが無い。**

| 項目 | ✅ 造り手の記述 | 判定 |
|---|---|---|
| **熟成期間** | ✅ **`aged from 18 to 24 months`**（`l-aumonerie`） | ✅ **公表あり** |
| **熟成場所** | ✅ **`L'Aumônerie` の 11〜12 世紀の穹窿の地下蔵** | ✅ |
| 葡萄・ワインの購入 | ✅ **一切しない**（`we buy neither grapes nor wine from elsewhere`）＝ **ネゴシアン部分を持たない自社畑のみ** | ✅ |
| 選抜 | ✅ **古いピノ・ノワールのうち最も強健な株の目視選抜**（`Visual selection of the most robust vineplants of old Pinot Noirs`）＝ **マサル・セレクション的な自家選抜** | ✅ |
| 「調剤」 | ✅ **`the use of organic preparations`** | ✅（⚠️ 内容は非公表） |
| **新樽比率** | ⚠️ **非公表。サイトに `oak` / `new oak` / `barrel` の記述は無い** | 🔴 **canonical の「新樽 100%」に一次的裏づけ無し** → `C-3` |
| MLF・マセラシオン期間・酵母・収量 | ⚠️ **非公表** | 🔴 canonical の「長期マセラシオン」「15hl/ha 未満」も同様 |
| 飲み頃（造り手の推奨） | ✅ **`after a minimum 6-8 years of ageing`** | ✅ **フロアで使える一次の数字** |

---

## Style

✅ **造り手自身による様式の定義（`inimitable-dugat-py`、3 項目）**——本書はこれを言い換えない。
1. ✅ **13 世代にわたって蓄積された知と手仕事。**
2. ✅ **古いピノ・ノワールのうち最も強健な株の目視選抜。**
3. ✅ **区画の大半が `Très Vieilles Vignes`——造り手の定義で「樹齢 65 年超」——であり続けること、および「有機の調剤」の使用。この 2 つが Dugat-Py の様式を定義してきた。**

✅ **造り手が語る味の方向**（最小 6〜8 年熟成後に開くもの）: `deeply coloured, rich, full-bodied and elegant` ——そして ✅ **「1970〜80 年代より前のブルゴーニュの名声を作ったワインを再発見することになる」**という、**自らを「以前の様式への回帰」として位置づける自己規定。**
⚠️ **これ以上の香味語（黒果実・鉄・スモーク等）は造り手の言葉ではない。**canonical の `tasting` 群がそれを持つが、出典は不明である。→ `C-3`

---

## Important Cuvées

🔴🔴 **本節が本行の結論そのものである。**

✅ **造り手の `appellations` 3 頁が列挙する全ライン**（2026-08-09 ライブ実測）:

| 区分 | ✅ 造り手の列挙 |
|---|---|
| **Grand Cru（Côte de Nuits 赤）** | Chambertin `"Très Vieilles Vignes"` ／ **Mazis-Chambertin Hauts** `"Vieilles Vignes"` ／ **Mazis-Chambertin** `"Très Vieilles Vignes"` ／ Charmes-Chambertin `"Vieilles Vignes"` ／ Mazoyères-Chambertin `"Vieilles Vignes"` |
| **Gevrey-Chambertin 1er Cru** | Lavaux St-Jacques `"VV"` ／ Petite Chapelle `"VV"` ／ Champeaux `"TVV"` ／ Fonteny `"VV"` ／ Les Corbeaux `"TVV"` ／ La Perrière `"VV"` |
| 🔴 **Village — Gevrey-Chambertin** | **① `Cuvée Cœur de Roy "Très Vieilles Vignes"` ② `Les Evocelles "Très Vieilles Vignes"` ③ `Vieilles Vignes`** |
| Village — その他 Côte de Nuits | Vosne-Romanée `"TVV"` ／ Fixin `Clos de Fixey Monopole` |
| Côte de Beaune 赤 | Beaune 1er Cru Les Grèves `"TVV"` ／ Beaune 1er Cru Clos des Avaux `"VV"` ／ Monthelie 1er Cru Les Riottes `"VV"` ／ Pommard Les Vaumuriens Hauts ／ Pommard La Levrière ／ Aloxe-Corton Les Paulands ／ Savigny-lès-Beaune ／ Auxey-Duresses ／ Chorey-lès-Beaune ／ Monthelie ／ Beaune Les Beaux Fougets |
| Côte de Beaune 白 | Corton-Charlemagne GC `"VV"` ／ Chassagne-Montrachet 1er Cru Morgeot `"TVV"` ／ Pernand-Vergelesses 1er Cru Sous Frétille `"VV"` ／ Puligny-Montrachet 1er Cru Champ Gains `"TVV"` ／ Meursault `"TVV"` ／ Monthelie La Combe Danay |
| 地方名 | Bourgogne `Cuvée Halinard` ／ Bourgogne |

### 🔴 OBP 行の帰属——分離不能である

✅ **村名 Gevrey-Chambertin は 3 本ある。**メニューは裸の `Gevrey-Chambertin` としか刷らない。**→ 3 本のいずれとも決められない。**

✅📄 **この 3 本構成が 2021 ヴィンテージ当時から不変であることを、独立に 2 通りで確かめた。**
1. 📄 **2021-09-24 捕捉**（`web.archive.org/web/20210924211022id_/…/appellations.1_4__.php`、12,133 B）の `Village / Gevrey-Chambertin` ブロックは **`Cuvée Cœur de Roy "Très Vieilles Vignes"` / `Les Evocelles "Très Vieilles Vignes"` / `Vieilles Vignes` の 3 本で、現行と同一。**
   🔍 **同じ捕捉で Côte de Beaune 側は現行より短い**（当時は Pommard・Chorey のみ、現在は 11 本）——**つまりこの頁は実際に更新されており、Gevrey 村名 3 本の一致は「頁が固まっているだけ」ではない。**
2. ✅ **md5 による日付統制（ブリーフ推奨の統制、合格）**: 📄 `2025-07-14` 捕捉の Côte de Nuits 頁と **2026-08-09 のライブ本体が md5 完全一致**（`267e1b766114e297accbd055ffc544da`、13,086 B）。→ **現行サイトの散文を過去ヴィンテージに適用することが、この頁については licence される。**

🏛 **さらに米国の法定ラベル登録簿（TTB COLA）が、3 本すべてを別個のラベルとして裏書きする。**
- **陽性対照 `BOLLINGER` が生存**（`Total Matching Records: 292`、JS 殻なし）。**陰性対照 `ZZQXNOTREAL` は 12,548 B・count 行なし。**→ 本 session の COLA は**開いている**。
- **brand `DUGAT-PY` の COLA 実測 134 件**（`01/01/2012`〜`08/09/2026`、14.6 年 ＝ 15 年制限内）。⚠️ **うち本書が実際に読めたのは 20 件**（ページング引数を解けなかった。114 件は未読）。
- 読めた 20 件の fanciful name 内訳: **`LES EVOCELLES` ×2** ／ **`VIEILLES VIGNES` ×1** ／ `VIELLES VIGNES` ×1（**綴り違いのまま承認されたラベル**）／ `CUVEE HALINARD` ×3 ／ `LES CORBEAUX` ／ `LA PERRIERE` ／ `LA LEVRIERE` ／ `LAVAUX-ST-JACQUES` ／ `SOUS FRETILLE` ／ **空欄 8 件**。
- 🏛 **`CUVEE COEUR DE ROY` は fanciful name ではなく *brand* として 1 件登録**（COLA `12072001000774`、承認 2012-03-30）。
- → **3 本とも米国で独立にラベル承認されている。「実質 1 本で残りは幻」という逃げ道は無い。**

🔴🔴 **そして、物理ラベルを見ても決まらない可能性がある。**🏛 **読めた 20 件のうち 8 件（40%）は fanciful name 欄が空である**——つまり**ブランド名＋アペラシオンだけのラベル**が承認されている。⚠️ **これは「申請者が欄を空にした」だけの可能性もあり、実ラベルにキュヴェ名が無いことの証明ではない。**しかし **「$600 の Gevrey-Chambertin 2021」という印字が、ラベルの忠実な転記でありうる**ことは示す。→ §Open Questions 1 の物理ラベル課題は、**表ラベルだけでなく裏ラベル／輸入者インボイス／COLA ID まで含めて指定する。**

🔍 **canonical 側の 3 レコード**（本行に関係する範囲）

| id | name | vintage | classification | 中身 |
|---|---|---|---|---|
| **`dugat-py-vv-2021`** | `"Vieilles Vignes"` | **2021** | **`Gevrey-Chambertin`** | 🔴 **14 フィールドのみの骨格。`description` / `tasting` / `grapes` / `obp_note` を 1 つも持たない** |
| `dugat-py-mazis` | `Mazis-Chambertin` | `—` | `Grand Cru` | 散文あり（`C-1`〜`C-3` の対象） |
| `dugat-py-chambertin` | `Chambertin` | `—` | `Grand Cru` | 散文あり（同上） |

🔴 **`dugat-py-vv-2021` は、本行に接続*しうる*唯一のレコードでありながら、ソムリエがフロアで使える情報を 1 つも持たない。**→ `CDX-341`

---

## Staff Notes

**core 3（この 3 つだけ覚えれば $600 のボトルを外さずに売れる）**
1. ✅ **「Gevrey の旧修道院 `L'Aumônerie` の 11〜12 世紀の地下蔵で 18〜24 か月寝かせる、15 ha・13 代目の家族ドメーヌ。葡萄もワインも一切買わない自社畑のみ。」**——すべて造り手の署名層。
2. ✅ **「Dugat-Py の看板は樹齢。造り手自身が `Très Vieilles Vignes` を『樹齢 65 年超』と定義していて、区画の大半がそれ。」**——数字は造り手の定義そのもの。
3. ✅🏛 **「有機認証（AB）。Agence Bio に 2012 年 2 月からの登録で、2021 年産はその内側。」**——年を添えて言えば安全。

⚠️ **must-not-say（薄いドシエほど重要。ここが本書で最も重要な節である）**

⚠️ ① 🔴🔴 **「これは Vieilles Vignes です」と言ってはいけない。**✅ 造り手は**村名 Gevrey-Chambertin を 3 本**（`Cuvée Cœur de Roy TVV` / `Les Evocelles TVV` / `Vieilles Vignes`）出しており、**メニューの印字は裸の `Gevrey-Chambertin`。どれかは決まっていない。**🏛 3 本とも TTB に別ラベルとして登録がある。**正しい応答は「村名のジュヴレです。この蔵は村名を 3 種類出しているので、どのキュヴェかはボトルを確認します」。**

⚠️ ② 🔴 **「Claude Dugat と同じ蔵／親戚が同じ蔵をやっている」と言ってはいけない。**🏛 **別法人である**——`SAS DUGAT-PY`（SIREN `399001957`・Rue de Planteligone・1994 年）と `SCEV DUGAT CLAUDE`（SIREN `413375478`・1 Place de la Cure・1997 年）。**同じ村・同じ NAF だが別番地・別法人・有機登録の有無も違う。**⚠️ **同じリストに両方載っている。**（血縁関係については本書は何も確認していない——**「親戚です」も「他人です」も言わない。**）

⚠️ ③ 🔴🔴 **「1989 年に Claude Dugat から分かれて創設」と言ってはいけない。**canonical の 2 レコードがそう書くが、✅ 造り手の年表は **1923 年（Fernand Dugat の結婚によるドメーヌ成立）と 1975 年（Bernard の初醸造・初購入）**を挙げ、1989 も分離も書かない。🏛 登記は **Dugat-Py（1994）が Claude Dugat（1997）より早い**。**言うなら「17 世紀から Gevrey にいる家で、今は 12 代目 Bernard と 13 代目 Loïc」。**

⚠️ ④ 🔴 **「Christine Py」という名を出してはいけない。**canonical の 2 レコードにあるが、✅ 造り手のサイトが名を出すのは **Bernard と Loïc だけ**、🏛 登記の `dirigeants` は **`[NON-DIFFUSIBLE]`**。**本書はこの名の一次的裏づけを 1 件も得ていない。**

⚠️ ⑤ 🔴 **「ビオディナミ」と言ってはいけない。**🏢 **Demeter の会員名簿 993 件（陽性対照 5/5 通過）に不在**、🏢 **Biodyvin の全会員名簿（224 名・陽性対照通過）にも不在**。✅ 造り手の語は `organic preparations` であって `biodynamie` ではない。**言えるのは有機（AB）まで。**

⚠️ ⑥ ⚠️ **「全部の畑が有機」とは言ってはいけない。**🏛 Agence Bio の `Raisin de cuve` は **`AB` と `C1`/`C2`/`C3`（転換中）を同時に持つ**。✅ 造り手も **Corton-Charlemagne に新植**を告知している。**「事業者として 2012 年から有機認証、ただし転換中の区画も併存」が正確。**

⚠️ ⑦ 🔴 **「新樽 100%」と言ってはいけない。**canonical の 2 レコードが書くが、✅ **造り手のサイトに樽の記述は 1 語も無い。**同様に「マセラシオン長期」「15hl/ha 未満」も非公表。**聞かれたら「蔵は公表していません」。**✅ **公表されているのは熟成 18〜24 か月だけ。**

⚠️ ⑧ ⚠️ **2021 年の熟成を聞かれたら。**✅ 造り手の推奨は **「最低 6〜8 年の熟成後」**。**2021 年産は 2026 年時点でまだその窓に入っていない**——これは造り手自身の言葉なので、そのまま伝えてよい（デカンタの提案根拠になる）。

⚠️ ⑨ ⚠️ **`Gevrey-Chambertin` の格付けの話になったら。**🏢 INAO 登録簿では **AOP Gevrey-Chambertin は赤のみ、2 コミューン（Gevrey-Chambertin と Brochon）、1er cru の climat は 26、Grand Cru の 9 つは*それぞれ別の AOP*。**「Gevrey-Chambertin の Grand Cru」ではなく「Chambertin という別の AOP」と言うのが正確。**白の Gevrey-Chambertin は存在しない。**

⚠️ ⑩ ⚠️ **「村名だから区画名は付かない」と言ってはいけない。**✅ この蔵の `Les Evocelles` は村名クラスの lieu-dit 表記である。🏛📄 PNO ドラフト XII.2° も、**1er cru 以外の区画で climat 名を添えることを（アペラシオン文字の半分以下という条件で）認めている。**⚠️ **ただし本書は homologué な条文本体を取得できていない**（INAO のリンクが 404、入手できたのは PNO ドラフト）ので、**法文の細部を客に断言しない。**依拠できるのは **`décret n° 2011-1381 du 25 octobre 2011`（2026-08-09 時点で在効）**という名指しまで。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。優先順位も勝者も決めていない。**

### `C-1` — 🔴🔴 創設の物語が 2 レコードで一次資料と一致しない

① **canonical ID**: `dugat-py-mazis` / `dugat-py-chambertin`（`description` / `description_en` / `obp_note` / `obp_note_en` の 4 フィールド × 2 レコード）
② **なぜ衝突に見えるか**: 両レコードが **「1989 年にベルナール・デュガとクリスティーヌ・ピーが設立（ドメーヌ・クロード・デュガから分離）」/「created in 1989 when Bernard Dugat and Christine Py separated from Domaine Claude Dugat」** と書く。**同一メニューに `Claude Dugat` の行が別に存在する**ため、この一文は 2 生産者の関係についての主張になっている。
③ **証拠**:

| 主張 | canonical | ✅ 造り手（`history.1_1__.php`） | 🏛 登記 |
|---|---|---|---|
| 創設年 | **1989** | **1923**（Fernand Dugat × Jeanne Bolnot による Dugat ドメーヌ成立）／ **1975**（Bernard の初醸造・初購入） | `SAS DUGAT-PY` **1994-09-28** |
| Claude Dugat からの分離 | **「分離」と明記** | **記述なし。**Bernard は「12 代目」、家は「17 世紀初頭から Gevrey」 | 🔴 **`SCEV DUGAT CLAUDE` は 1997-05-01 設立＝ Dugat-Py より 3 年遅い（順序が逆）** |
| 配偶者名 | **Christine Py** | ✅ サイトが名を出すのは **Bernard と Loïc のみ** | ⚠️ `dirigeants` が **`[NON-DIFFUSIBLE]`** で確認経路なし |

⚠️ **本書は「1989 年の分離が無かった」とは主張しない。**法人設立日は家族の畑分割時期と一致しないのが通例であり、**証明されたのは「1989」「Christine Py」「Claude Dugat からの分離」のいずれにも一次的裏づけが取れないこと**である。
④ **OBP への影響**: **中〜高。**当該 2 レコードは本 OBP 行のマッチ先ではないが、**`Domaine Dugat-Py` の説明文はソムリエが生産者を語るときの原稿になる**。しかも**同じメニューに Claude Dugat の $4,800 の行があるため、2 生産者の関係を誤って語る事故が起きやすい。**
⑤ **推奨（未実行）**: **「1989 年設立」「Christine Py」「Claude Dugat から分離」の 3 要素を削除し、✅ 造り手の年表（17 世紀初頭から Gevrey／1923 ドメーヌ成立／1975 Bernard 初醸造／Bernard 12 代目・Loïc 13 代目）に差し替える。**⚠️ **実行前に、姉妹ドシエ `claude-dugat.md` 側と記述が衝突しないことを orchestrator が確認すること**（本書は当該ファイルに触れていない）。
⑥ **Confidence**: **High**（✅ 造り手の署名層 ＋ 🏛 2 法人の登記日が独立に一致）

### `C-2` — 🔴 「全区画が樹齢 50〜80 年以上」が造り手の記述より強い

① **canonical ID**: `dugat-py-mazis` / `dugat-py-chambertin`
② **なぜ衝突に見えるか**: 「**平均樹齢 50〜80 年以上の畑のみを管理**」/「**all their parcels average 50–80+ years**」「老木専門ドメーヌ」——**全称命題**になっている。
③ **証拠**: ✅ 造り手は **`Constant work in plots of vines which are mostly Très Vieilles Vignes (very old vines of more than 65 years old)`** と書く。**`mostly` であって `all` ではない。**✅ さらにトップ頁の news は **`New vines in Corton Charlemagne Grand Cru`（新植）**を告知し、✅ `appellations` は地方名 `Bourgogne` を 2 本含む。🏛 Agence Bio の `Raisin de cuve` に **`C1`/`C2`/`C3` の転換中区画が併存**することも、区画構成が均一でないことと整合する。
④ **OBP への影響**: **中。**「老木だけ」と断言すると、新植区画や地方名キュヴェの話が出た瞬間に崩れる。
⑤ **推奨（未実行）**: **`only` / `all their parcels` を `mostly` に緩める。**あわせて **`Très Vieilles Vignes` の定義を造り手の値（樹齢 65 年超）で明示する**と、フロアでの精度が上がる。
⑥ **Confidence**: **High**（✅ 造り手の原文が `mostly` と限定している）

### `C-3` — 🔴 醸造 3 値と香味語に一次的裏づけが無い

① **canonical ID**: `dugat-py-mazis` / `dugat-py-chambertin`
② **なぜ衝突に見えるか**: 両レコードが **`新樽 100%` / `長期マセラシオン` / `超低収量（15hl/ha 未満）`** を断定し、`tasting` / `tasting_en` に具体的な香味語（黒果実・鉄分・大地・スモーク・松露 等）を並べる。
③ **証拠**: ✅ **造り手のサイト全 7 頁に `oak` / `barrel` / `new oak` / `maceration` / `hl/ha` の語は 1 つも無い。**✅ 公表されている醸造情報は **`aged from 18 to 24 months`** と熟成場所（L'Aumônerie の地下蔵）**のみ**。
✅ **canonical の `18〜24ヶ月熟成` は造り手の記述と一致する**（両レコードとも）——**この 1 項目だけは裏づけがある。**
⚠️ 香味語についても、✅ 造り手の語は `deeply coloured, rich, full-bodied and elegant` に尽き、canonical の具体語のいずれとも対応しない。**誤りとまでは言えないが、出典が示せない。**
④ **OBP への影響**: **低〜中。**本 OBP 行のマッチ先レコード（`dugat-py-vv-2021`）はこれらのフィールドを**そもそも持たない**ため、$600 のボトルの説明が直接汚染されることはない。
⑤ **推奨（未実行）**: **`新樽 100%` / `長期マセラシオン` / `15hl/ha 未満` を「非公表」に落とすか、一次出典を付す。**`18〜24 か月熟成`は**維持**してよい。
⑥ **Confidence**: **Medium-High**（不在の証明はサイト全頁走査に基づく。造り手が別媒体で公表している可能性は排除していない）

### `C-4` — 🔴🔴 本 OBP 行が接続しうる唯一のレコードが空である

① **canonical ID**: `dugat-py-vv-2021`
② **なぜ衝突に見えるか**: **`producer` / `vintage` / `classification` / `subregion` の 4 つすべてが本 OBP 行と一致する**（`classification` と `subregion` は印字とバイト同一、`vintage` は `2021` で一致）**のに、レコードは 14 フィールドしか持たない。**`description` / `description_en` / `tasting` / `tasting_en` / `obp_note` / `grapes` / `drinking_window` / `food_pairings` を**すべて欠く。**
③ **証拠**: 実測フィールド = `id` `producer` `name` `vintage` `country` `region` `subregion` `type` `color` `classification` `glassware` `indicator` `obp_format` `serving_temp` `tags`。🔍 canonical 全体では `description` は 854/928、`tasting_en` は 853/928 に存在する——**このレコードは多数派から外れている。**
④ **OBP への影響**: 🔴 **高い。**仮に matcher の fallback を焚いてこのレコードに接続しても、**ソムリエが得る情報はゼロである。**「unresolved を解消する」ことと「フロアで使えるようになる」ことが**別物**であることを、この行は示している。
⑤ **推奨（未実行）**: **接続の可否とは独立に、レコード自体の充填を要する。**⚠️ **ただし充填の前に `C-5` / §Open Questions 1 の帰属問題を解くこと**——**どのキュヴェか未確定のまま `"Vieilles Vignes"` の内容を書き込むと、誤りを固定化する。**
⑥ **Confidence**: **High**（フィールド数の実測）

### `C-5` — ⚠️ `dugat-py-mazis` 1 件に対し、造り手は Mazis を 2 本出している

① **canonical ID**: `dugat-py-mazis`（`name: "Mazis-Chambertin"` / `vintage: "—"`）
② **なぜ衝突に見えるか**: ✅ 造り手の `appellations` は **`Mazis-Chambertin Hauts "Vieilles Vignes"`** と **`Mazis-Chambertin "Très Vieilles Vignes"`** を**別行で列挙する**。canonical はこれを 1 レコードに畳んでいる。
③ **証拠**: ✅ ライブ（2026-08-09）および 📄 `2025-07-14` 捕捉（**md5 一致**）の Côte de Nuits 頁。⚠️ 📄 `2021-09-24` 捕捉では `Mazis - Chambertin "Très Vieilles Vignes"` の 1 行のみで、**`Mazis-Chambertin Hauts` は当時まだ列挙されていない**——**2 本化は 2021 年より後の変化である可能性がある。**
④ **OBP への影響**: **現時点で無し**（Mazis の OBP 行は存在しない）。**ただし本 OBP 行とまったく同じ形の曖昧さであり、将来 Mazis の行が入ったときに再発する。**
⑤ **推奨（未実行）**: **`dugat-py-mazis` を 2 レコードに分けるかは、実物ラベル／輸入者情報が取れるまで保留。**⚠️ **`vintage: "—"` のままでは、どちらの Mazis かを決める材料が構造的に存在しない。**
⑥ **Confidence**: **Medium**（造り手の列挙は明確。ただし 2 本が併売なのか置き換わったのかは未確認）

---

## Sources

**✅ 造り手の署名層**（`dugat-py.com`、HTTP のみ・全頁 2026-08-09 実測）
- `/`（7,996 B・`Dugat-Py, Vintage wine of Burgundy`・15 ha・Loïc & Bernard・13 代目・news `New vines in Corton Charlemagne Grand Cru`）
- `/history.1_1__.php`（8,293 B・年表 1645 / 1923 / 1972 / 1975）
- `/l-aumonerie.1_2__.php`（7,318 B・9 世紀 Saint-Bénigne／11–12 世紀の蔵／`Aumônier Halinard`／熟成 18–24 か月）
- `/inimitable-dugat-py.1_3__.php`（7,832 B・TVV = 65 年超／`organic preparations`／葡萄もワインも買わない／6–8 年後）
- `/appellations.1_4__.php`（7,161 B）＋ `/appellations/vin-bourgogne.1_4_79184_{193985,193986,193987}.php`（13,086 / 7,132 / 8,242 B・全キュヴェ列挙）
- `/contact.1_6__.php`（6,382 B・`Domaine Bernard Dugat-Py`／住所／`contact@dugat-py.fr`）
- `/terms-and-conditions.1_7__.php`（10,537 B・`Publication Editor : Mr. DUGAT-PY`／住所／ホスティング Réseau CONCEPT）

**📄 Internet Archive（同一ドメインの旧版）**
- `web/20210924211022id_/…/appellations.1_4__.php`（12,133 B）— 🔴 **2021 ヴィンテージ年内の捕捉。村名 Gevrey 3 本を確認**
- `web/20250714023947id_/…/vin-bourgogne.1_4_79184_193985.php`（13,086 B）— ✅ **ライブと md5 一致 `267e1b766114e297accbd055ffc544da`（日付統制・合格）**
- CDX `matchType=domain` / `limit=60000`: `dugat-py.com` 302 ユニーク URL（全 3,140 捕捉・2001-11-20→2025-03-22・無捕捉年ゼロ）／`dugat-py.fr` 236 ユニーク URL（2009-10-17→2026-01-05）

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr`: `SAS DUGAT-PY` `399001957`／`SARL DUGAT-PY` `451008817`／`SCEV DUGAT CLAUDE` `413375478`／`FRANCOISE DUGAT` `392992244`。⚠️ **`q=dugat` は `total_results: 373` を返す（姓トークンの罠）。**同定は SIREN・住所・設立日・法形態・`liste_id_bio` で行った
- `opendata.agencebio.org/api/gouv/operateurs/`: `siret=39900195700014` → `numeroBio 151497`・`datePremierEngagement 2012-02-22`・`certificats[].etatCertification: ENGAGEE`（Bureau Veritas）。`siret=45100881700012` → `16251`・`2020-07-21`。**陰性対照 `99999999999999` → `nbTotal 0`。**top-level `etatCertification` は **`None`**（ブリーフの訂正を再確認）
- RDAP: `rdap.org/domain/dugat-py.com`（registration 2011-02-11・Gandi SAS・registrant 秘匿）／`rdap.nic.fr/domain/dugat-py.fr`（registration 2008-12-06・`active`）
- TTB COLA（`ttbonline.gov`・`curl` 経由・**本 session は開いている**）: 陽性対照 `BOLLINGER` 292／陰性対照 `ZZQXNOTREAL` count 行なし／brand `DUGAT-PY` **134**（20 件のみ読了）／`CUVEE COEUR DE ROY` 1（`12072001000774`, 2012-03-30）
- Légifrance `JORFTEXT000024720711`: **`Décret n° 2011-1381 du 25 octobre 2011`**、**2026-08-09 時点で在効**。⚠️ 同意条文のみで CDC 本体は非収録
- 🏛📄 `extranet.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf`（452,802 B・`application/pdf`・**PNO ドラフト `Version n° 2.2 du 20/10/2010`**）— **XII.2° の表示規則にのみ用い、in force の法文としては引用していない**

**🏢 機関発行者**
- INAO 製品頁 `inao.gouv.fr/produit/gevrey-chambertin-7700`（420,192 B・赤のみ／2 コミューン／1er cru 26／GC 9／décret 2011-1381）。🔴 **同頁の CDC リンク `www.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf` は HTTP 404**
- Bureau Veritas 認証ポータル `/organisme/85734`（8,746 B・`SAS DUGAT - PY`／`RUE DE PLANTELIGONE BP 31`／`21220`／`GEVREY CHAMBERTIN`）。陰性対照 `/organisme/99999999` = 8,667 B・`DUGAT` を含まない
- Demeter France `adherents-sitemap.xml`（130,694 B・**993 会員**・陽性対照 5/5・`dugat` 0・`gevrey` 0）＋ `/adherents/domaine-py/`（別者と確認）
- Biodyvin `/fr/liste-des-membres-biodyvin.html`（114,521 B・**224 adhérents en 2025**・陽性対照 `ZIND`/`HUMBRECHT`/`TRAPET` 通過・`DUGAT` 不在）

**⚠️ 取得できなかった／使わなかったもの**
- ⚠️ **homologué な cahier des charges 本文**（INAO リンク 404・Légifrance 非収録・BO 44 の頁に `gevrey` 0 件・eAmbrosia API は 404）
- ⚠️ **COLA 134 件のうち 114 件**（ページング引数を解けず）
- ⚠️ **`SAS DUGAT-PY` の `dirigeants` 氏名・siège 住所**（SIRENE で `[NON-DIFFUSIBLE]`。住所のみ Agence Bio / Bureau Veritas から回収）
- ⚠️ **商人・輸入業者・雑誌の散文は一切使っていない**（事実の出所としない）

---

## Confidence

reached_70: YES

🔍 **概算 78%。**

**満たしているもの**: Identity（🏛 3 法人を 5 軸で分別）／ Overview ／ History（✅ 造り手の年表）／ Location（✅ 蔵の実体 ＋ 🏢 AOP の制度的事実 ＋ 🏛 décret の名指し）／ **Farming（🏛 有機認証をヴィンテージに対して日付照合済み・ビオディナミ 2 機関の不在も対照付きで測定）**／ Important Cuvées（✅ 全ライン列挙 ＋ 🔴 本行の帰属を 3 通りの独立証拠で「分離不能」と確定）／ Staff Notes core 3 ＋ **⚠️ must-not-say 10 項目**／ Canonical Conflict 5 件。

**強度の根拠**: 本行の中心的な問い（「この $600 のボトルは何か」）に対して、**✅ 造り手の現行署名層・📄 2021 年内の捕捉・🏛 米国の法定ラベル登録簿の 3 つが、独立に同じ答え（村名 Gevrey は 3 本ある）を返した。**さらに ✅ **md5 による日付統制が合格**しており、現行サイトの記述を 2021 年に適用する licence が形式的に取れている。

**満たしていないもの（意図的に埋めていない）**: Winemaking の数値（✅ 造り手が非公表——**推測で埋めなかったことが正しい**）／ 区画別 ha ／ 2021 年時点の区画別 AB・転換内訳 ／ homologué な CDC 条文 ／ COLA 114 件 ／ 第三者スコア（不使用）。

🔴 **`confidence: 0.0` を欠陥の証拠として読んでいない。**ブリーフの計測どおり `confidence` は `vintage_state` の AND ゲートであり、本行は `vintage_state: unresolved` なので 0.0 に潰れる。**本行の実質的な問題は `cuvee_state` の側にあり、それは §Open Questions 1 の物理的問題である。**

---

## Open Questions

**1.** 🔴🔴 **【物理ラベル課題——本行の唯一の決定打】** `obp-beverage-2026-08:24d344a41a`（$600 / 2021）が、✅ 造り手の村名 Gevrey-Chambertin **3 本**（`Cuvée Cœur de Roy "TVV"` / `Les Evocelles "TVV"` / `Vieilles Vignes`）のどれかを確定する。
🔴 **確定に必要なものを具体的に指定する（表ラベルだけでは足りない可能性があるため）**:
 ① **表ラベルの、`Gevrey-Chambertin` の直後に来る文字列**（🏛📄 PNO XII.2° により、村名クラスでは climat 名がアペラシオンの**半分以下の文字**で刷られる——**小さいので見落としやすい**）
 ② **裏ラベル／輸入者ストリップの記載**
 ③ **TTB COLA ID または輸入者名**（🏛 brand `DUGAT-PY` の 134 件、および brand `CUVEE COEUR DE ROY` と突合できる）
 ④ **仕入インボイスの品名**
⚠️ **①だけでは決まらない可能性がある**——🏛 読めた COLA 20 件のうち **8 件（40%）は fanciful name 欄が空**であり、ブランド名＋アペラシオンだけのラベルが承認されている。

**2.** ❓ **`SAS DUGAT-PY` の代表者は誰か。**🏛 登記が `[NON-DIFFUSIBLE]`（役職のみ: `Président de SAS` / `Directeur Général` の 2 名）。✅ サイトは `Bernard`（12 代目）と `Loïc`（13 代目）を挙げるが、**どちらがどの役職かは不明。**2021 年時点の体制も未確定。→ `C-1` の「Christine Py」問題もここに接続する。

**3.** ❓ **2021 年時点の区画別 AB / 転換内訳。**🏛 Agence Bio の `etatProductions` は `AB` と `C1`/`C2`/`C3` を併記するが、**`anneeReferenceControle` は `2026`**。2021 年の断面は取得できていない。**「2021 年産のこのボトルの畑が AB だったか転換中だったか」は現状 未確定。**（事業者として 2012-02-22 以来 engagé であることは確定している）

**4.** ❓ **homologué な Gevrey-Chambertin cahier des charges 本文。**🏛 `décret n° 2011-1381`（2026-08-09 在効）は特定できたが、条文本体に到達する経路が無い（INAO の自己リンクが 404・Légifrance 非収録・BO 44 頁に該当なし・eAmbrosia API 404）。**PNO ドラフト XII.2° の「半分ルール」が homologué 版でも同一かは未検証。**→ 残る経路: BO の PDF 直接指定、EU eAmbrosia の product specification（UI 経由）、INAO Dijon（53 rue de Mulhouse, 21000 Dijon）への照会。

**5.** ❓ **`Mazis-Chambertin Hauts` はいつ加わったか。**📄 2021-09-24 捕捉には無く、✅ 現行と 📄 2025-07-14 捕捉には有る。**2021→2025 の間の捕捉を絞れば時期が出る**（本 run では未実施）。→ `C-5`

**6.** ❓ **TTB COLA 134 件のうち未読 114 件。**ページング引数（`action=page` 系）を解けなかった。**全件読めば、村名 Gevrey 3 本それぞれの米国流通の有無と輸入者が確定し、§1 の ③ が強化される。**

**7.** ❓ **`Dugat` 3 法人の血縁関係。**🏛 登記からは `SCEV DUGAT CLAUDE` 側の氏名しか見えず（`DUGAT CLAUDE FERNAND ROGER` 1956 ほか）、`SAS DUGAT-PY` 側が秘匿のため**突合できない。**⚠️ **本書は血縁について肯定も否定もしていない。**（`FRANCOISE DUGAT` `392992244` も同様）
