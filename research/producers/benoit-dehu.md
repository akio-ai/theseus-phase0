# Benoît Déhu

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Benoît Déhu"` を持つレコードは実測 5 件。**全文字列走査（`Déhu` / `Dehu` を正規表現・大文字小文字無視）でも同じ 5 件で、他生産者への混入も取り落としも無い。**intake の evidence 行はこの 5 件という数を述べていない。**
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。🔍 `source_section` を持つ canonical レコードは **928 件中 0 件**、`id` を持つレコードは **928 件中 928 件**（`CDX-149` 再確認）。
> 🔍 intake（`obp_intake_normalized_20260804.json`、実測 704 行）で本生産者を持つ行は **1 行**。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`champagne-dehu.com` ＝ 唯一の真正ドメイン。🔴 **本書執筆時点で名前解決しない** ／ 後述） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・`geo.api.gouv.fr`・INAO cahier des charges・Agence Bio opendata・RDAP・EU 規則 2019/33） ／ `🏢` **機関発行者**（Comité Champagne の生産者ディレクトリ・Association des Champagnes Biologiques） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:a331cad519` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `'Cuvée de L'Orme,' Brut Nature` | **印字なし** | $470 | `alias` 0.9（`producer:exact` / `cuvee:alias` / `vintage:exact`） |
>
> 🔍 matcher の提案先は `cuvee:benoit-dehu-cuvee-de-l-orme-blanc-de-noirs-brut-nature`、実レコードは **`dehu-lorme`**。
> 🔴🔴 **本書の結論は「マッチ先の同定は妥当だが、そのレコードの中身は 1 フィールドも造り手の一次記述で裏づけられない」である。**§Canonical Conflict ① で 13 フィールドを 1 つずつ照合した。**`alias` / 0.9 は、ここでも正しさの情報を持っていない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> `https://web.archive.org/cdx/search/cdx?url=champagne-dehu.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,length&collapse=urlkey&limit=8000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **155** |
> | 日付幅 | **2005-02-13 → 2024-07-13** |
> | ステータス内訳 | 200:132 / 404:15 / 302:8 |
> | ホスト内訳 | `www.champagne-dehu.com:80` 101 ／ `www.champagne-dehu.com` 41 ／ `champagne-dehu.com` 13 |
> | 年別 | 2005:27 2006:70 2007:21 2008:1 2009:2 2011:15 2014:1 2019:1 2021:12 2024:5 |
> | PDF | **8**（うち `ft-fr/` のフィッシュ・テクニック 6 本 ＋ mentions légales 2 版） |
> | 🔴 **2024 年の捕捉 5 本はすべて 404**（`/VITICULTUREOUI12/10/2018MARCHAND` 等のゴミ URL） |
> | 🔴 **本 OBP 行のキュヴェ（`Cuvée de L'Orme`）の直接資料** | **0 本。**下記「造り手の沈黙の測定」を参照 |
> | 辞退した URL（`CDX-45`） | **0 本**（理由は下記） |
>
> 🔍 **`CDX-45` の判定 —— 辞退 0 本・コスト 0、ただし「robots.txt を読めたから 0」ではない**
> 🔴 **`champagne-dehu.com` は DNS で解決しない**（`dig @8.8.8.8` で A / NS / MX / SOA すべて空。同一 resolver での陽性対照 `champagne.fr` → `185.60.94.189` は生存）。**したがって `robots.txt` は取得も不取得も判定できない。**`CDX-156`（`robots.txt` が SPA 殻を返す）の型にすら到達しない。
> 🔍 **web.archive.org の `robots.txt` は本書の取得対象を禁じていない。**辞退は 0 本、失われた被覆は 0 —— **ただしそれは制限が無いからであって、資料が在るからではない。**本キュヴェの被覆損失は robots ではなく**ドメイン失効**によって起きている。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性（`CDX-93` / `CDX-185`）—— 許された 3 経路のうち ① と ② が独立に閉じた**
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **機関の外部リンク** | **Comité Champagne 公式生産者ディレクトリ**（`champagne.fr`、HTTP 200 / 210,701 B）の `Champagne Dehu père et fils` フィシュが **`http://www.champagne-dehu.com/` へ外部リンクを張り、`contact@champagne-dehu.com` を刷る。**住所 `3 rue saint Georges - 02650 Fossoy`、区分 **`Récoltant-Manipulant`**。 |
> | ② 🏢 **公式フィシュ本文のメールドメイン** | **Association des Champagnes Biologiques**（`champagnesbiologiques.fr`、HTTP 200 / 196,094 B）の `CHAMPAGNE BENOÎT DÉHU` フィシュが **`contact@champagne-dehu.com`** と `3 rue Saint Georges - 02650 Fossoy` を刷る。🔴 **「Benoît Déhu」名義のフィシュが同じドメインのメールを使う** ＝ 2 つのブランド名が同一ドメインに帰着する。 |
> | ③ 🏛 **RDAP ↔ 登記 siège** | ⚠️ **閉じない。**`.com` の RDAP（`rdap.verisign.com` / `rdap.org`、いずれも HTTP 200）は registrant を返さず、`registrar: Scaleway SAS` のみ。**登記照合は不可能。**（対照: `champagne.fr` の RDAP は registrant `COMITE INTERPROF DU VIN DE CHAMPAGNE` を返す＝この endpoint 自体は registrant を出す能力がある。`.com` の redaction の問題である） |
>
> 🔴🔴 **【最重要の実測】唯一の真正ドメインは、本書執筆の 3 日前に停止している。**
> 🏛 RDAP `champagne-dehu.com`: **`status: ["client hold", "client transfer prohibited"]`**、`registration 2004-08-05`、`expiration 2027-08-05`、**`last changed 2026-08-06T08:10:49Z`**、`ns: NS0.ONLINE.NET / NS1.ONLINE.NET`。
> 🔴 **`client hold` はレジストラがゾーンから外した状態であり、登録は 2027 年まで有効なまま名前解決だけが死ぬ。**実測どおり DNS は A も NS も返さない。**`✅ 造り手の署名層はライブでは 1 バイトも取得できない。**本書の ✅ 相当はすべて `📄`（Archive 復元）である。
>
> 🔍 **別ドメインの不在を測った（`CDX-93`：ドメイン推測は 0/40。以下は「採用」ではなく「排除」のための測定）**
> `benoitdehu.com` / `champagnebenoitdehu.com` / `champagne-benoit-dehu.com` / `benoit-dehu.com` / `dehu.wine` / `champagnedehu.com` / `benoitdehu.fr` / `champagne-benoit-dehu.fr` / `domainedehu.fr` / `champagne-dehu.fr` —— **10 候補すべて DNS 解決せず、RDAP も 404（未登録）。**
> 🔴 **`Benoît Déhu` ラベル専用のウェブ発信は存在しない。**2 つの機関フィシュが指すのも `champagne-dehu.com` の 1 本のみである。
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Benoît Déhu` ／ `'Cuvée de L'Orme,' Brut Nature` ／ vintage 無し ／ $470 | 🔍 OBP |
| 造り手の自称（旧版） | **`Champagne Déhu Père et Fils` / `Une histoire de Vignerons depuis 1787`**（📄 全ページのタイトル帯） | 📄 |
| ⚠️ **ブランドの二重性** | 🏢 Comité Champagne は **`Champagne Dehu père et fils`**、🏢 Association des Champagnes Biologiques は **`CHAMPAGNE BENOÎT DÉHU`** —— **同一住所・同一メールで 2 つのブランド名が並存する。**OBP・canonical が使うのは後者 | 🏢 |
| 法人（栽培・EARL） | **`EARL DEHU PERE ET FILS`** — SIREN `407871987` / siège SIRET `40787198700019` / 設立 **1996-06-19** / NAF `01.21Z` / 法形態 `6598`（EARL）/ 状態 **`A`** | 🏛 |
| 法人（醸造・SAS） | **`SAS DEHU PERE ET FILS`** — SIREN `408017531` / siège SIRET `40801753100018` / 設立 **1996-06-01** / NAF `01.21Z` / 法形態 `5710` / 状態 **`A`** | 🏛 |
| 法人（雇用者団体） | **`GROUPEMENT D'EMPLOYEURS DOMAINE DEHU`（`GE DOMAINE DEHU`）** — SIREN `923177703` / 2023-04-01 設立 / NAF `78.30Z` | 🏛 |
| Gérant / Président | 🔴 **`DEHU BENOIT MICHEL PIERRE`（生 1975-01）** —— EARL の **Gérant**、SAS の **Président de SAS** | 🏛 |
| 住所 | **3 rue Saint-Georges, 02650 Fossoy**（`commune` INSEE **`02328`** / département **`02` Aisne** / 座標 `49.048230, 3.477224`） | 🏛 📄 🏢 |
| 取引区分 | **Récoltant-Manipulant** | 🏢 Comité Champagne |
| 有機事業者番号 | **`numeroBio 1057`（EARL）** ／ **`numeroBio 131692`（SAS）** | 🏛 Agence Bio |
| 唯一の真正ドメイン | `champagne-dehu.com` —— 🔴 **`client hold`（2026-08-06 以降）・名前解決せず** | 🏛 RDAP |

🔍 **同一住所（3 rue Saint-Georges, 02650 Fossoy）に 6 法人が登記されている（混同禁止）**: 🏛 `EARL DEHU PERE ET FILS`（栽培・活動中）／🏛 `SAS DEHU PERE ET FILS`（栽培・活動中）／🏛 `GE DOMAINE DEHU`（雇用者団体・活動中）／🏛 `MICHEL DEHU`（`311522213`・NAF `68.20B` 不動産・活動中）／🏛 `SARL DEHU`（`491743191`・NAF `46.34Z` 飲料卸・**2017-06-30 廃止**・清算人は Benoît Déhu・2015 年 CA 595,587 €）／🏛 `CAROLE DEHU`（`449364652`・NAF `01.21Z`・**2010-12-16 廃止**）。
⚠️ **ワインを名乗る現役法人は `EARL DEHU PERE ET FILS` と `SAS DEHU PERE ET FILS` の 2 つである。**両方の代表者が同一人物（Benoît Déhu、1975 年生）であり、**Agence Bio 上では EARL が「Production（raisin de cuve）」、SAS が「Production ＋ Préparation（raisin de cuve ＋ vins de raisin）」と役割が分かれている。**

🔴 **`CDX-129`（ヴィンテージを造った法人がもう存在しないことがある）の型は立たない。**両法人とも 1996 年設立、`date_fermeture` は **両方 `None`**、状態 `A`。**本 OBP 行がどのボトリングであれ、その法人は現在も存在する。**

---

## Overview

🏢 **フォッソワ（Fossoy、02650、Aisne 県）—— ヴァレ・ド・ラ・マルヌの最西端にある récoltant-manipulant。**Comité Champagne の生産者ディレクトリに `Champagne Dehu père et fils` として登録され、区分は **Récoltant-Manipulant**。
📄 **造り手自身の言葉（旧サイト）**: 「**La Maison Déhu Père et Fils est issue d'une famille de vignerons depuis sept générations**」／「**Une histoire de vignerons ... depuis 1787 !**」。英語版も「a wine growers' family seven generations old」。
🏛 **有機認証は現役かつ両法人で有効**（Agence Bio、後述）。**畑は 100% 有機**（🏢 4.02 ha）。

🔴🔴 **【本書の中心的な測定】OBP 行のキュヴェについて、造り手は一言も書き残していない。**
`champagne-dehu.com` の **Archive 復元コーパス全体**（HTML 48 頁 ＋ PDF 6 本 ＝ **54 文書・183,512 文字**・2005–2021 年）を Python で明示 decode し、ダイアクリティカルを除去したうえで語数を数えた（🔴 `grep` は使っていない）:

| 語 | 出現数 | 備考 |
|---|---|---|
| `champagne` | **334** | 抽出は生きている（陽性対照） |
| `dehu` | **147** | 同上 |
| `fossoy` | **19** | 同上 |
| `1787` | **5** | 同上 |
| `pinot meunier` | **20** | 同上 |
| 🔴 `orme` | **3** | **3 件とも無関係**（`conformément` の一部 ×2、国名リストの `Marshall`）。**キュヴェ名としては 0** |
| 🔴 `noyer` | **0** | |
| 🔴 `brut nature` | **0** | |
| 🔴 `benoit` | **0** | ⚠️ ただし別綴り `Beno<0xEE>t DEHU` としてニュース署名に実在（文字化けのため語数に入らない） |
| 🔴 `biodynam` | **0** | |
| 🔴 `solera` / `perpétu` | **0 / 0** | |
| 🔴 `initiation` | **2** | **2 件とも「nous initions nos visiteurs à la dégustation」＝キュヴェ名ではない** |

⚠️ **この 0 の読み方を厳密にする（`CDX-196` の型：訂正それ自体が行きすぎうる）。**
- **正しい**: 「造り手の唯一の真正ドメインの、取得可能な全歴史に、`L'Orme` も `Rue des Noyers` も `Brut Nature` も存在しない」。
- 🔴 **行きすぎ**: 「だからメニューの `Brut Nature` は誤りだ」。**このコーパスは 2005–2021 年の `Déhu Père et Fils` ブランドしか収めておらず、`Benoît Déhu` ラベルを一度も扱っていない。**コーパスに `L'Orme` が無いのは、コーパスがそのラベルを覆っていないからである。**この 0 は「造り手が否定した」ではなく「造り手が沈黙している」を意味する。** → §Staff Notes ⚠️③ ／ §Open Questions 1

---

## History

📄 **「Une histoire de vignerons ... depuis 1787 !」**（旧サイト・FR / EN・5 箇所）。**七世代（sept générations）**を自称する。
📄 **ロシア語版フィシュ（2006 年、Prodexpo 出展時）**は同じ 1787 年を刷り、当時の畑を **12 ha** と書く。
📄 **Guide Hachette des Vins 2004 の引用（旧サイト「La Presse en parle」内）**は「**les Déhu exploitent un vignoble de 10 ha**」と書く。
⚠️ **面積は 3 つの数字が別々の時点に紐づく: 📄 10 ha（2004）／📄 12 ha（2006）／🏢 4.02 ha（有機認証面積・現在）。**🔴 **これらを 1 つに丸めない。**現在の 4.02 ha が「経営体の全面積」なのか「有機認証済み面積」なのかを、🏢 の記述（`Surface certifiée bio : 100% (4,02 ha)`）は **100% と言い切ることで前者に寄せている**が、🏛 登記は面積を持たない。 → `❓` Open Questions 3

🔴 **canonical が繰り返す「1787 年」は、造り手の一次記述と一致する唯一の歴史的数字である。**（`dehu-initiation` / `dehu-initiation-rose` の `description`）
⚠️ **一方 canonical の「八代目」「Bollinger 経験」に相当する記述は、📄 コーパスに `bollinger` **0 件**、`huitième`/`8e génération` 0 件。**造り手が書いているのは「sept générations」だけである。** → §Staff Notes ⚠️⑤

📄 **旧サイトが記録する当時の活動**: 2006 年 5 月ロンドン `Wine and Spirits Fair`（Champagne パビリオン・スタンド J40）、2006 年 2 月モスクワ `Prodexpo`（在ロシア・フランス大使館で試飲会）。連絡先は `varocien@aol.com`、署名は `Benoît Déhu`。
📄 **`Le Varocien` ＝ 敷地内のブドウとワインの博物館。**1993 年から Comité Régional du Tourisme の「Point Accueil」に認定（🏢 Comité Champagne も同内容を刷る）。

---

## Location

🏛 **Fossoy ＝ INSEE コミューン `02328` ／ 県 `02`（Aisne）／ 郵便番号 `02650` ／ 人口 535。**`geo.api.gouv.fr` は正しく返す（**陽性対照 `Troyes` = `10387` / 人口 62,088** も同一パラメータで返る）。

🔴🔴 **【canonical の 2 レコードが置く「Festigny」は別の県の別のコミューンである。**
🏛 `geo.api.gouv.fr?nom=Festigny` → **`Festigny` `51249` / 県 `51`（Marne）/ `51700` / 人口 394**、および **`Festigny` `89164` / 県 `89`（Yonne）**。
🔴 **Déhu の登記 siège（🏛 SIRENE 2 法人 ＋ 🏛 Agence Bio 2 レコード ＋ 🏢 Comité Champagne ＋ 🏢 Champagnes Biologiques ＋ 📄 旧サイト自身）は、6 系統すべてが `02650 FOSSOY` で一致する。`Festigny` を刷る独立ソースは 1 つも無い。** → §Canonical Conflict ②

🔴🔴 **【格付け】フォッソワはグラン・クリュでもプルミエ・クリュでもない。制度の対象外である。法令本文を自分で読んだ。**

🏛 **出典 2 本（両方を読み、本文一致を確認した）**
- `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・25 頁・md5 `c0d8200339c7f377e53f7558c2424ee1`・2022 年 2 月 9–10 日 comité national 意見に基づく PNO）
- `https://extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（**568,833 B**・28 頁・md5 `73501cc16856b42aece0d6e88252a6b1`）

**抽出の生存証明（`CDX-132` 対策・`pdftotext -layout`、81,701 字 / 81,481 字）**: 文書内対照語 `commune` 28/28、`Marne` 17/17、`Aube` 5/5、`Aisne` 2/2、`Ambonnay` 1/1、`Montgueux` 1/1。**`Fossoy` は 2 版とも 0 件。**ダイアクリティカル除去の前後でカウント不変、**`CHAM PAGNE` 型の空白注入は 0 件**。**抽出は生きている。**

🏛 **II. ― b)（2 版で本文一致）**: grand cru / premier cru は **`du département de la Marne`** の 17 コミューン（Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay, Verzy）。**続く II c) の premier cru 単独リストにも Fossoy は無い。**
🔴 **Fossoy は Aisne 県であり、格付けの列挙は全て Marne 県のコミューンである。「格が低い」ではなく「制度の対象外」。**

🔴 **【地理単位】フォッソワは「ヴァレ・ド・ラ・マルヌ」で正しく、しかも法令はそれを Aisne まで伸ばしている。**
🏛 **CDC X.1° a)**:
> `« ― la Côte d'Ile-de-France dans la Marne, ainsi que les versants des vallées associées, regroupant du nord au sud la Montagne de Reims, la vallée de la Marne (qui se prolonge dans le sud de l'Aisne et jusqu'en Seine-et-Marne), la Côte des Blancs et la Côte du Sézannais … »`

🔍 **したがって canonical 5 件がそろって書く `Vallée de la Marne` は、法令の側から支持される。**⚠️ **争点は「谷」ではなく「村」である。**
📄 **造り手自身の地理記述（旧サイト「Région」）**: 「**Aux portes de la Champagne, le vignoble Déhu s'étend sur les coteaux de la Vallée de la Marne, terroir de prédilection des Champagnes à dominante Pinot Meunier.**」
📄 **土壌（造り手自身）**: 「**Notre terroir calcaire, recouvert partiellement de marnes peu fertiles, permet une alimentation hydrique régulière favorable à la finesse des Vins.**」——**石灰質を marne（泥灰土）が部分的に覆う**、という書き方である。⚠️ **canonical 5 件が書く「粘土石灰岩（clay-limestone）」は、この 📄 の言い方と同じではない。**（`argilo-calcaire` は 📄 コーパスに 0 件）

---

## Farming

🔴 **認証は「生産者レベルの真偽値」ではなく、機関 × 期間 × scope × 法人 で書く（ブリーフ規則 10）。**

🏛 **Agence Bio opendata —— facet の実在を先に証明した（`CDX-137` / ブリーフ「facet を信じる前に既知陽性で試せ」）**

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照**（`?siret=82226934600018` = `ACTORIUS`） | **`nbTotal: 1`。生存。** |
| ✅ **陰性対照**（`?siret=38051245900021` = `EARL VELUT`。前バッチで 0 と確定済） | **`nbTotal: 0`。** |
| 🔴 **facet 不在対照**（`?zzznotafacet=xyz123`） | 🔴 **`nbTotal: 137025` ＝ 全件。**未知 facet は無視され全コーパスが返る。**`siret=` が実在 facet であることは上 2 行で証明済み。** |
| **`?siret=40787198700019`（EARL）** | **`nbTotal: 1`** |
| **`?siret=40801753100018`（SAS）** | **`nbTotal: 1`** |

| 認証 | 範囲（scope） | 期日 | 主体 | 層 |
|---|---|---|---|---|
| **AB（有機）** | 生産（`Raisin de cuve`、`01.21.12`）。2026 年参照年の état = **`AB`（認証済）＋ `CS`（転換中）の 2 系統併存** | **`datePremierEngagement` `2014-09-15` ／ `dateEngagement` `2019-08-09`** | **`EARL DEHU PERE ET FILS`**（`numeroBio 1057`・`gerant: "Benoît Déhu"`） | 🏛 |
| **AB（有機）** | 生産 ＋ **調製（`Préparation`）**。`Raisin de cuve` と **`Vins de raisin`（`11.02`）** の両方が 2026 年参照年 état = **`AB`** | **`datePremierEngagement` = `dateEngagement` = `2011-07-28`** | **`SAS DEHU PERE ET FILS`**（`numeroBio 131692`） | 🏛 |
| 認証機関 | **Ecocert France**（`FR-BIO-01`）、両法人とも `etatCertification: ENGAGEE`、`dateSuspension: null` / `dateArret: null` | — | — | 🏛 |

🔴 **醸造（vinification）を有機として認証されているのは SAS のみで、その engagement は 2011-07-28 に遡る。**畑側（EARL）の最初の engagement は **2014-09-15**。
🔴 **`liste_id_bio` は 🏛 SIRENE 側にも独立に立っている**（EARL: `[1057]`、SAS: `[131692]`）—— **2 つの独立レジストリが同じ番号で符合する。**
⚠️ **EARL 側に 2026 年参照年で `CS`（conversion）が併存する**＝**新たに転換中の区画が在る**と読めるが、**登録簿は面積を出さないので、どの区画かは言えない。** → `❓` Open Questions 4

🏢 **Association des Champagnes Biologiques の会員フィシュ（`CHAMPAGNE BENOÎT DÉHU`）が刷る数値**:
- **`Année d'engagement en bio : 2011`** ／ **`Première récolte certifiée : 2014`**（🏛 Agence Bio の 2 つの engagement 日と符合する）
- **`Surface certifiée bio : 100% (4,02 ha)`**
- **`Nombre de bouteilles bio par an : 11 000`** ／ **`% de bouteilles bio commercialisées : 50%`**
- **`Cépages : Pinot Meunier, Pinot Noir, Chardonnay`**
- **`Vinification et élevage en fûts pendant 10 mois sur lies`**
- **`Visite sur rendez-vous`**

🔴🔴 **この 1 行が本書で最も重い: 🏢 は「Pinot Meunier, Pinot Noir, Chardonnay」の 3 品種を経営体レベルで挙げる。**🔴 **したがって「この蔵はムニエしか持っていない」は言えない。**canonical の `dehu-lorme` が主張する `Pinot Meunier 100%` は、**経営体に Pinot Noir が在ることと矛盾しない代わりに、それによって支持もされない。** → §Canonical Conflict ①

⚠️ **ビオディナミについて**: 🔴 **📄 コーパスに `biodynam` は 0 件、🏛 Agence Bio に biodynamie の欄は無く、🏢 会員フィシュにも記載が無い。**Demeter / Biodyvin の登録簿は本書では照会していない。**現時点で言えるのは「Ecocert による有機（AB）」までである。** → §Staff Notes ⚠️② ／ `❓` Open Questions 5

---

## Winemaking

🔴 **本節は 2 つの層に分かれる。混ぜてはならない。**

**(A) 📄 `Déhu Père et Fils` ブランドの醸造（2021 年フィッシュ・テクニック 6 本 —— 造り手が自ら PDF で公表したもの）**

| キュヴェ | アッサンブラージュ | 醸造 | 熟成 | ドザージュ |
|---|---|---|---|---|
| **Tradition Brut** | Pinot Meunier 75% / Chardonnay 15% / Pinot Noir 10% | 自然低温デブルバージュ・**ステンレスタンクで温度管理下の発酵**・**MLF 実施（`Fermentation malolactique effectuée`）** | **sur lies 3 年** | **9,5 g/L** |
| **Grande Réserve Brut** | Pinot Meunier 71% / Chardonnay 24% / Pinot Noir 5% | 同上・**MLF 実施** | **sur lies 5 年** | **9,5 g/L** |
| **Cuvée Léon Lhermitte** | Pinot Meunier 66% / Chardonnay 24% / Pinot Noir 10% | 同上・**MLF 実施** | **sur lies 6 年** | **9,5 g/L** |
| **Rosé Prestige** | Pinot Meunier 82% / Chardonnay 18% ＋ **シャンパーニュ赤ワイン 17%（ムニエ主体）** | 同上・**MLF 実施** | **sur lies 3 年** | **9,5 g/L** |
| **Blanc de Blancs** | **Chardonnay 100%** | （PDF に醸造欄なし） | （記載なし） | （記載なし） |
| **Extra Brut Tradition** | （PDF のグラフィック層に文字が埋め込まれ、**`pdftotext` で本文が抽出できなかった**。🔴 抽出失敗を「記載なし」と書かない） | | | |

📄 **造り手のスタイル宣言（2005 年）**: 「**Le Pinot meunier est le cépage assemblé majoritairement. Il confère à nos Champagnes des arômes fruités et plaisants.**」
📄 **PDF 6 本の md5**（同一性の担保）: `brut_tradition` `5a493a331280485dd3a348f6b6a4e3ca` / `brut_grande_reserve` `8aa4ff0a88c1e1e6e0347d0affaaad77` / `leon_lhermitte` `66707333af0f8f32ea468e002d96a848` / `rose` `596689a0afe394cfdf18415648d3ccdd` / `blanc_de_blancs` `bf2d54998b737fa856fb48e9ffa01873` / `extra_brut_tradition` `3f7eae75634aad3682934f87e62722f8`。

**(B) 🔴 `Benoît Déhu` ラベル（＝ OBP 行のラベル）の醸造 —— 造り手の記述は 1 行も存在しない**

🏢 **唯一の機関記述は Association des Champagnes Biologiques の 1 行**: 「**Vinification et élevage en fûts pendant 10 mois sur lies**」（樽で 10 か月、澱の上）。
🔴🔴 **これは (A) の 6 キュヴェ（ステンレス・MLF 実施・sur lies 3–6 年・9,5 g/L）とすべての点で異なる。**⚠️ **したがって (A) の数値を OBP 行に移してはならない。**これは本プロジェクトで反復計測されている誤りの型である。

🏛 **法令上の下限（CDC IX-5° a、2 版で本文一致）**:
> `« Les vins ne sont mis en marché à destination du consommateur qu'à l'issue d'une période d'élevage de quinze mois minimum à compter de la date du tirage en bouteille. Les vins susceptibles d'être présentés avec l'indication du millésime (millésimés) ne sont mis en marché … qu'à l'issue d'une période d'élevage de trente-six mois minimum … »`
🏛 **デゴルジュマンはティラージュから 12 か月以内に行えない**（CDC IX 該当節）。
🔍 **OBP 行には vintage が印字されていない。**したがって**法令上の最低条件は 15 か月**であるが、🔴 **蔵の実際のボトリングがミレジメ扱いか否かは、この行からは決まらない。** → §Important Cuvées

---

## Style

🔴 **本 OBP 行のキュヴェについて、造り手が発した香味語は 0 語である。**（📄 コーパスに `L'Orme` 0 件）
🔴 **したがって canonical `dehu-lorme` の `tasting`（赤果実／チェリー／スグリ／スパイス／スモーク／ハーブ／ヘーゼルナッツ／複雑なミネラル）は、造り手の記述ではない。**出所は不明であり、本書はこれを事実として扱わない。

📄 **蔵レベルで造り手が書いた唯一のスタイル記述**（`Déhu Père et Fils` について、2005 年）: **「ムニエが主体で、フルーティーで心地よい香り」**。
📄 **`Tradition Brut` の記述**: エキゾチック（パイナップル・パパイヤ・マンゴー・オレンジフラワー）→ 黄プラム → 通気で野イチゴ・カシス・ブルーベリー。
📄 **`Grande Réserve` の記述**: ジャスミンの花・白桃・Solliès のイチジク → グレープフルーツの皮・バラの花弁・スイートアーモンド・ヘーゼルナッツ。
⚠️ 🔴 **これらは (A) の蔵のスタイルであり、樽・ノー MLF・低ドザージュで造られる `Benoît Déhu` ラベルのスタイルとは別物である可能性が高い。本書はこれを OBP 行に転用しない。**

---

## Important Cuvées

📄 **`Déhu Père et Fils` のレンジ（2021 年の造り手自身のサイトが列挙する全体）**
`Brut Tradition` ／ `Grande Réserve` ／ `Blanc de Blancs` ／ `Extra Brut` ／ `Léon Lhermitte` ／ `Rosé Prestige` ／ `Millésime 1998` ／ `Millésime 2000` ／ `Millésime 2006`。
📄 サイトは同時に「**Notre site est actuellement en construction, merci pour votre compréhension.**」と告知しており、**2021 年時点で既に更新が止まっていた。**

🔴🔴 **`Cuvée de L'Orme` ―― 造り手の署名層は存在しない**

| 問い | 実測 |
|---|---|
| 造り手のサイト（全歴史 54 文書・183,512 字）に `L'Orme` | 🔴 **0 件** |
| 🏢 Comité Champagne のフィシュにキュヴェ列挙 | 🔴 **無し**（区分・住所・見学情報のみ） |
| 🏢 Champagnes Biologiques のフィシュにキュヴェ列挙 | 🔴 **無し**（経営体レベルの数値のみ） |
| 🏛 **TTB COLA（ラベル承認）** | 🔴🔴 **測定不能。**下記 |
| 🏛 INAO CDC | キュヴェ名は扱わない（当然） |

🔴🔴 **【TTB COLA は本セッションでは死んでいる。したがって「COLA に無い」と報告してはならない（`CDX-111`）。**
`…publicSearchColasBasicProcess.do?action=search` ＋ `productOrFancifulName` ＋ `productNameSearchType=B` ＋ 2011-01-01 → 2026-12-31 で照会。**Cookie jar 有り／無しの 2 通り、UA 2 種、計 6 リクエストすべて HTTP 200・45–48 KB。**
🔴 **本文は `window["bobcmn"]` ＋ `Please enable JavaScript to view the page content.` ＋ `Your support ID is:` ＋ 画像 CAPTCHA の challenge shell であり、`Total Matching Records:` は 1 件も含まれない。**
🔴 **陽性対照 `BOLLINGER` も同じ challenge を返した ＝ 陽性対照が死んでいる。したがって `DEHU` / `BENOIT DEHU` の「0 件」も存在しない（そもそもカウント行が返っていない）。本書は COLA について不在も存在も主張しない。**
🔒 **CAPTCHA の突破は行っていない（禁止行為）。** → `❓` Open Questions 2 ／ **物理ラベル照合タスク**

🔴🔴 **【物理ラベル照合タスク —— 本書が単独で決められない 3 点】**
OBP 行はメニュー印字だけでは 1 本のボトリングに固定できない。**実物ラベル（表・裏）の撮影 1 枚で 3 点が同時に解決する:**
1. **`Brut Nature` か `Extra Brut` か。**🏛 EU 規則 2019/33 附属書 III A 部は両者を**別の法定表示**として定義する: `brut nature` は「`Si sa teneur en sucre est inférieure à 3 grammes par litre; ces mentions ne peuvent être utilisées que pour les produits n'ayant pas été additionnés de sucre après la prise de mousse`」、`extra brut` は 0–6 g/L で加糖の禁止を伴わない。**メニューは `Brut Nature` を刷る。canonical も `Brut Nature`。だが両者は同一の情報源に由来しうるので独立確認になっていない。**
2. **セパージュ（Pinot Noir か Pinot Meunier か）。**§Canonical Conflict ① 参照。
3. **ミレジム／デゴルジュマン表示の有無。**canonical は `NV` ＋ ソレラを主張するが、その裏づけが無い（§Canonical Conflict ①）。**ラベルに base year か dégorgement 日が刷られていれば、`vintage: NV` は即座に反証または確証される。**

⚠️ **本書は「メニューが誤っている」とは言わない。**メニューの `Brut Nature` を否定する一次資料は取れていないし、**物理ラベルが実際に `Brut Nature` と刷っている可能性は十分にある。**言えるのは「**メニューの印字を独立に確認できる資料が 1 本も存在しない**」ことだけである。

---

## Staff Notes

⚠️ ① 🔴 **村を聞かれたら「フォッソワ（Fossoy）、エーヌ県」と答える。**「フェスティニー」と言わない。🏛 SIRENE・🏛 Agence Bio・🏢 Comité Champagne・🏢 Champagnes Biologiques・📄 造り手の旧サイト —— **5 系統が `02650 Fossoy` で一致し、`Festigny` を刷る独立ソースは 0 である。**Festigny（`51249`）はマルヌ県の別の村。**「ヴァレ・ド・ラ・マルヌ」は正しい**（🏛 CDC が谷を「le sud de l'Aisne」まで伸ばしている）。

⚠️ ② 🔴 **「ビオディナミ」と言わない。「有機（Ecocert / AB）」と言う。**🏛 Agence Bio に **2 法人とも `ENGAGEE`**、認証機関は **Ecocert France（`FR-BIO-01`）**。engagement は **醸造側 2011-07-28 ／ 畑側 2014-09-15**、🏢 会員フィシュも「engagement 2011 ／ 初の認証収穫 2014」と符合する。**ビオディナミを述べる一次資料は本書の調査範囲に無い**（📄 コーパスに `biodynam` 0 件、Demeter / Biodyvin 未照会）。

⚠️ ③ 🔴🔴 **セパージュを断定しない。これがこの行で最も危険な一点。**canonical は `Pinot Meunier 100%` と書くが、**造り手の裏づけは 0**。🏢 の経営体レベルの記述は **`Pinot Meunier, Pinot Noir, Chardonnay` の 3 品種**を挙げる。⚠️ **流通側の記述は一致して「Pinot Noir 100%」と書くが、流通は事実の出典ではない（ブリーフ禁止事項 2）。**
✅ **ただし「ブラン・ド・ノワール」という言い方自体は、どちらであっても安全である。**ピノ・ノワールもピノ・ムニエも黒ブドウであり、**メニューのセクション見出し `BLANC DE NOIRS` は、この争点のどちらに転んでも成立する。**🔴 **したがって本行では「メニューが誤っている」側の型は立たない。**言い方は「**ブラン・ド・ノワール。黒ブドウ単一で、品種の内訳は蔵が公表していません**」。

⚠️ ④ 🔴 **ヴィンテージを言わない。**メニューに印字が無く、canonical は `NV` ＋ **ソレラ（パーペチュアル・ブレンド）**を主張するが、🔴 **`solera` も `perpétu` も造り手のコーパスに 0 件**であり、**ソレラを述べる一次資料は存在しない。**言えるのは 🏛 法令の下限（**非ミレジメ = ティラージュから 15 か月以上、ミレジメ = 36 か月以上、デゴルジュマンはティラージュから 12 か月以降**）だけ。**「何年の」「何年熟成の」は言わない。**

⚠️ ⑤ 🔴 **「八代目」「ボランジェで修業」と言わない。**📄 造り手が書いているのは「**sept générations**（七世代）」「**depuis 1787**」であり、`bollinger` は**コーパスに 0 件**、「八代目」に相当する記述も 0 件。**1787 年と七世代だけを言う。**

⚠️ ⑥ 🔴 **`Déhu Père et Fils` の数字を `Benoît Déhu` に移さない。**📄 前者は**ステンレス発酵・MLF 実施・ドザージュ 9,5 g/L・sur lies 3–6 年**。🏢 後者は**樽で 10 か月 sur lies**。**同じ住所・同じ人物だが、造りが別である。**「トラディションは 9.5 g/L です」を本行の説明に使わない。

⚠️ ⑦ ⚠️ **土壌は「石灰質を泥灰土（marne）が部分的に覆う」。**📄 造り手の原文は「`Notre terroir calcaire, recouvert partiellement de marnes peu fertiles`」。**canonical の「粘土石灰岩（argilo-calcaire / clay-limestone）」は造り手の言い方ではない**（📄 コーパスに `argilo-calcaire` 0 件）。

⚠️ ⑧ ⚠️ **点数（94 点）を口に出さない。**canonical の `points: 94` は出典が示されておらず、本書はどの評価機関のものかを特定できなかった。

⚠️ ⑨ 🔴 **「公式サイトを見てください」と言わない。**`champagne-dehu.com` は **2026-08-06 以降 `client hold` で名前解決しない**（🏛 RDAP）。**Comité Champagne のディレクトリはまだ死んだリンクを掲載している。**別ドメインは 10 候補すべて未登録。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。resolution は提案のみで、実行していない。**

🔍 **canonical 実測 5 レコード**:
`dehu-lorme`（NV）／`dehu-initiation`（NV）／`dehu-initiation-rose`（NV）／`dehu-rue-des-noyers-2014`（2014）／`dehu-rue-des-noyers-2019`（2019）

---

### ① 🔴🔴 マッチ先 `dehu-lorme` を 13 フィールド、1 つずつ照合した —— **造り手の一次記述で支持されたフィールドは 0 件**

① **conflicting canonical IDs**: `dehu-lorme`（単独。ただし ② ③ と連鎖する）
② **なぜ問題か**: matcher は `alias` / 0.9 で本行をここに寄せ、`_collision_risk: LOW` と判定した。**同定（どのキュヴェを指すか）は妥当**だが、**そのレコードが保持する内容の正しさは別問題**である。
③ **evidence**（下表）
④ **OBP impact**: **$470 の 1 行。**ソムリエがこのレコードから読み上げると、**セパージュ・熟成方式・ドザージュ・村**の 4 点で裏づけの無い断定をすることになる。
⑤ **recommended resolution（実行しない）**: `subregion` の `Festigny` を `Fossoy` に直すのは 🏛 6 系統一致で安全。**それ以外のフィールドは、実物ラベル 1 枚を撮るまで触らない。**`grapes` を流通側の記述で上書きするのは**禁止事項 2 に触れる**ため、推奨しない。
⑥ **confidence**: **High**（フィールドごとの判定について）／ **Low**（正しい値が何かについて。本書はそれを決めていない）

| # | フィールド | canonical `dehu-lorme` | 造り手の一次記述 | 判定 |
|---|---|---|---|---|
| 1 | `producer` | `Benoît Déhu` | 🏛 Agence Bio `gerant: "Benoît Déhu"`、📄 旧サイト署名 `Benoît Déhu` | ✅ **人物としては一致**（ブランド名としては 🏢 の 1 系統のみ） |
| 2 | `name` | `Cuvée de L'Orme Blanc de Noirs Brut Nature` | 🔴 **`L'Orme` は 📄 コーパス 54 文書に 0 件** | 🔴 **裏づけ無し** |
| 3 | `vintage` | `NV` | 🔴 **記述無し。**canonical 自身が「毎年の収穫が継続的にブレンド」と書くが出典が無い | 🔴 **裏づけ無し** |
| 4 | `country` / `region` | `France` / `Champagne` | 🏛 CDC・🏢 Comité Champagne | ✅ 一致 |
| 5 | 🔴 `subregion` | 🔴 `Festigny — Vallée de la Marne` | 🏛 6 系統すべて **`Fossoy` `02650` `Aisne`**。`Festigny` = `51249` Marne（別コミューン） | 🔴 **誤り** → ② |
| 6 | `type` | `Champagne` | 🏢 Comité Champagne（Récoltant-Manipulant） | ✅ 一致 |
| 7 | `color` | `Blanc de Noirs` | 🔴 **キュヴェ固有の記述無し。**ただし 🏢 の経営体品種（PM / PN / Ch）のうち黒 2 品種いずれでも成立 | ⚠️ **反証不能・確証不能**（安全側） |
| 8 | 🔴 `grapes` | 🔴 `Pinot Meunier 100%` | 🔴 **キュヴェ固有の記述無し。**🏢 は経営体に **Pinot Noir も Chardonnay も**在ると書く。⚠️ 流通側は一致して `Pinot Noir 100%` と書くが**流通は事実の出典ではない** | 🔴 **裏づけ無し・かつ独立資料と食い違う** |
| 9 | 🔴 `aging` | 🔴 `Perpetual blend (solera method); old barrel primary aging` | 🔴 **`solera` 0 件 / `perpétu` 0 件。**🏢 が書くのは「**fûts pendant 10 mois sur lies**」＝**期間の定まった樽熟成**であり、ソレラとは別概念 | 🔴 **裏づけ無し・かつ 🏢 と整合しない** |
| 10 | `classification` / `dosage` | `Brut Nature` / `Brut Nature — 0 g/L` | 🔴 **`brut nature` は 📄 コーパスに 0 件。**🏛 EU 2019/33 は brut nature を **`< 3 g/L` かつ prise de mousse 後の加糖なし**と定義する（**`0 g/L` と同義ではない**） | 🔴 **裏づけ無し。**⚠️ **`0 g/L` は法定定義より強い主張** |
| 11 | `terroir` | 「粘土石灰岩土壌」 | 📄 造り手は「`terroir calcaire, recouvert partiellement de marnes peu fertiles`」。`argilo-calcaire` は 0 件 | ⚠️ **言い方が造り手と異なる** |
| 12 | `tasting` / `description` / `obp_note` | 赤果実・スモーク・ヘーゼルナッツ／「リュ・デ・ノワイエのソレラ版」 | 🔴 **造り手はこのキュヴェについて 1 語も書いていない** | 🔴 **全体が裏づけ無し** |
| 13 | `points` | `94` | 出典表記なし。本書は特定できず | ❓ **出所不明** |

🔴🔴 **結論: `alias` / 0.9 は本行でも正しさの情報を持たなかった（6 バッチ連続）。**⚠️ **ただし前バッチ（`jean-velut`）の「マッチ先は正しく中身も正しい」型とも、「マッチ先は正しいが中身が他キュヴェのもの」型とも異なる。本行は第 3 の型 ―― 「マッチ先は正しく、中身の出所が一つも辿れない」である。**

---

### ② 🔴🔴 `subregion` が 5 レコード中 2 件で登記・機関・造り手のすべてと矛盾する

① **IDs**: `dehu-lorme`、`dehu-rue-des-noyers-2014`（`Festigny`）／ 対する `dehu-initiation`、`dehu-initiation-rose`、`dehu-rue-des-noyers-2019`（`Fossoy`）
② **なぜ問題か**: **同一生産者の 5 レコードが 3 対 2 で村を割っている。**canonical 内部の不整合であると同時に、外部 6 系統との不一致でもある。
③ **evidence**: 🏛 SIRENE（2 法人・siège `3 RUE SAINT-GEORGES 02650 FOSSOY`・INSEE `02328`）／🏛 Agence Bio（2 レコード・`FOSSOY` `02650`）／🏢 Comité Champagne（`3 rue saint Georges - 02650 Fossoy`）／🏢 Champagnes Biologiques（同）／📄 造り手の旧サイト（`02650 FOSSOY`、19 箇所）。🏛 `geo.api.gouv.fr`: `Festigny` は `51249`（Marne）と `89164`（Yonne）の 2 つで、**Aisne には存在しない。**
🔍 canonical 全 928 件で `Festigny` を含むのは **3 件**、`Fossoy` を含むのは **3 件** —— **どちらも本生産者の中に閉じている**（他生産者への波及なし）。
④ **OBP impact**: 本 OBP 行（`dehu-lorme`）が**誤った側**に乗っている。ソムリエが「フェスティニー」と言えば県を跨いだ誤りになる。
⑤ **recommended resolution（実行しない）**: `Festigny` の 2 件を `Fossoy — Vallée de la Marne` に揃える。**`Vallée de la Marne` の側は 🏛 CDC X.1° a) が支持するので変更不要。**
⑥ **confidence**: **Very High**（6 独立系統が一致し、反証ソースが 0）

---

### ③ 🔴 `dehu-rue-des-noyers-2014` と `dehu-rue-des-noyers-2019` は `name` がバイト同一で、分類とドザージュが正反対

① **IDs**: `dehu-rue-des-noyers-2014`、`dehu-rue-des-noyers-2019`
② **なぜ問題か**: **`name` はともに `"Cuvée de la Rue des Noyers Extra Brut"` でバイト同一。**しかし `classification` は **`Extra Brut`** 対 **`Brut Nature Blanc de Noirs`**、`dosage` は **`Extra Brut — 3 g/L`** 対 **`Brut Nature — 0 g/L`**、`subregion` は `Festigny` 対 `Fossoy`。**名称一致で畳む集約は、この 2 件を 1 件に潰す**（`CDX-69` 系の型）。
③ **evidence**: 🔴 **さらに `dehu-rue-des-noyers-2019` は 1 レコード内部で矛盾している** —— `name` が `Extra Brut` と言い、`classification` と `dosage` が `Brut Nature` と言う。🏛 EU 2019/33 附属書 III A 部では `extra brut`（0–6 g/L）と `brut nature`（< 3 g/L ＋ 加糖禁止）は**別の法定表示**であり、**同一ラベルに両方は刷れない。**
④ **OBP impact**: **直接は 0**（OBP は `dehu-lorme` 1 行のみ）。⚠️ **ただし本 OBP 行の説明で「リュ・デ・ノワイエの姉妹キュヴェ」と語る場面では、どちらの数値を引くかで矛盾する。**
⑤ **recommended resolution（実行しない）**: 両レコードの `name` に millésime を含めて衝突を解消し、`dehu-rue-des-noyers-2019` の `name` / `classification` の食い違いを**実ラベルで裁定する。**
⑥ **confidence**: **High**（内部矛盾は canonical 自身から直接読める）

---

### ④ ⚠️ matcher / intake について記録のみ

🔍 `cuvee_state: alias` の根拠は「メニュー `Cuvée de L'Orme` ⊆ canonical `Cuvée de L'Orme Blanc de Noirs Brut Nature`」。**包含判定は正しく働いている**（アポストロフィと大文字を跨いだ）。
⚠️ **evidence 行「canonical に vintage NV 実在（保有: NV）」は、本生産者の canonical 5 レコードのうち NV が 3 件あることを述べていない。**「何件あるか」は evidence から読めない（`CDX-69` の型がここでも成立）。
🔍 `_parts.appellation_display` / `printed_rest` に **`Brut Nature`** が入り、`_parts.style` に **`brut nature`** が入っている。🔴 **すなわち intake 側は `Brut Nature` を「キュヴェ名の一部」ではなく「スタイル語」として正しく分離できている。**⚠️ **一方 canonical の `name` はこれを名称に取り込んでいる。**両者は矛盾しないが、**表示に使うときにどちらを正とするかが決まっていない。** → `❓` Open Questions 6

---

## Sources

**📄 Internet Archive（`champagne-dehu.com` ＝ 唯一の真正ドメインの旧版。🔴 ライブは `client hold` で取得不能）**
- CDX `matchType=domain`: **155 URL / 2005-02-13 → 2024-07-13**
- 本文コーパス: **HTML 48 頁（49 中 48 取得成功。`article-champagne.php?` の 1 本のみ Archive が 404）＋ PDF 6 本 ＝ 54 文書・183,512 字**
- `https://web.archive.org/web/2021id_/http://www.champagne-dehu.com/`（3,666 B）— 2021 年のレンジ一覧と「site en construction」告知
- `https://web.archive.org/web/20050213115608id_/http://www.champagne-dehu.com/index.php`（9,505 B）— `Le style Déhu`・アッサンブラージュ
- `…/ft-fr/{brut_tradition,brut_grande_reserve,leon_lhermitte,rose,blanc_de_blancs,extra_brut_tradition}.pdf`（2021 年捕捉・md5 は §Winemaking）
- 🔴 `extra_brut_tradition.pdf` は `pdftotext -layout` で本文が抽出できず（グラフィック層に文字が埋め込まれている）。**抽出失敗を「記載なし」と混同していない。**

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr` — `EARL DEHU PERE ET FILS` `407871987` / `SAS DEHU PERE ET FILS` `408017531` / `GE DOMAINE DEHU` `923177703` ほか同一住所 6 法人（陽性対照 `SOCIETE JACQUES BOLLINGER` `335780821` 生存）
- `geo.api.gouv.fr/communes?nom=Fossoy` → `02328` / `02` / `02650` / 535 人（陽性対照 `Troyes` = `10387` 生存。`Festigny` → `51249`, `89164`）
- `opendata.agencebio.org/api/gouv/operateurs/?siret=40787198700019` → 1 ／ `?siret=40801753100018` → 1（陽性対照 `82226934600018` → 1、陰性対照 `38051245900021` → 0、🔴 facet 不在対照 `?zzznotafacet=` → **137,025 ＝ 全件**）
- `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（928,728 B・md5 `c0d8200339c7f377e53f7558c2424ee1`）
- `extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（568,833 B・md5 `73501cc16856b42aece0d6e88252a6b1`）
- `rdap.verisign.com/com/v1/domain/champagne-dehu.com` ／ `rdap.org/domain/champagne-dehu.com` → **`client hold`・`last changed 2026-08-06`**（対照 `champagne.fr` は registrant `COMITE INTERPROF DU VIN DE CHAMPAGNE` を返す）
- `eur-lex.europa.eu` CELEX `32019R0033` 附属書 III A 部（FR 619,708 B / EN 606,831 B）— `brut nature` / `extra brut` の法定条件

**🏢 機関発行者**
- `https://www.champagne.fr/en/visit-champagne/directory-champagne-producers/champagne-dehu-pere-et-fils`（210,701 B）— Comité Champagne 公式生産者ディレクトリ。**当該ドメインへの外部リンク**・Récoltant-Manipulant・住所・見学情報
- `https://champagnesbiologiques.fr/champagne-benoit-dehu/`（196,094 B）— Association des Champagnes Biologiques。**`CHAMPAGNE BENOÎT DÉHU` 名義**・4,02 ha・11,000 本/年・3 品種・樽 10 か月 sur lies・engagement 2011 / 初認証収穫 2014

**⚠️ 沈黙・不到達・辞退**
- 🔴🔴 **`champagne-dehu.com` は DNS 解決せず**（A / NS / MX / SOA すべて空。陽性対照 `champagne.fr` は生存）。**造り手の署名層はライブでは 0 バイト。**
- 🔴🔴 **TTB COLA は本セッションで bot challenge。陽性対照 `BOLLINGER` も落ちた。したがって COLA について不在も存在も報告しない。**CAPTCHA は突破していない。
- 🔴 **`Benoît Déhu` 専用ドメインは存在しない。**10 候補すべて DNS 解決せず・RDAP 404。
- ⚠️ **Facebook `champagne.dehu` / Instagram `dehubenoit` へのリンクが 🏢 会員フィシュに在るが、本書は採らない**（前例 `jean-velut` と同じ扱い：一次発信の検証可能性を担保できない）。
- 🔴 **流通・輸入業者・雑誌の記述（本キュヴェのセパージュ・区画面積・土壌・base year を具体的に書いているものが複数存在する）は、ブリーフ禁止事項 2 により事実として採らない。**⚠️ **本書はそれらを「造り手が沈黙している領域に、独立に一致する第三者記述が在る」という**不一致の指標としてのみ記録した。**
- ⚠️ **Demeter / Biodyvin の登録簿は照会していない。**したがって「ビオディナミ認証が無い」とは書いていない（「本書の範囲で確認できない」と書いている）。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 6 法人 ＋ 🏛 Agence Bio ＋ 🏢 2 系統 ＋ 📄（住所は 6 系統一致） | **95%** |
| Overview | 🏢 2 系統 ＋ 📄。🔴 現行の造り手発信はゼロ | **70%** |
| History | 📄 1787 年・七世代（造り手自身）＋ 🏛 登記で整合。⚠️ 面積が 3 時点で割れる | **70%** |
| Location | 🏛 INSEE ＋ 🏛 CDC 本文（II b / II c / X.1° a）＋ 🏛 6 系統の住所一致 | **100%** |
| Farming | 🏛 Agence Bio（2 法人・機関・期日・scope すべて確定）＋ 🏢 が独立に符合 | **90%** |
| Winemaking | 📄 `Déhu Père et Fils` 6 キュヴェは完全。🔴 **`Benoît Déhu` ラベルは 🏢 の 1 行のみ** | **45%** |
| Style | 🔴 **当該キュヴェについて造り手の語は 0 語** | **20%** |
| Important Cuvées | 📄 旧レンジ 9 キュヴェは確定。🔴 **本 OBP 行のキュヴェは造り手の署名層に存在しない。COLA も測定不能** | **35%** |
| Canonical Conflict | 🔍 5 レコード × 13 フィールドを一次資料に照合。3 件の conflict を 6 項目形式で記録 | **100%** |
| **総合** | | **🔴 72%** |

reached_70: YES

**帯**: **Medium**。🏛 が 6 系統（SIRENE / INSEE geo / INAO CDC / Agence Bio / RDAP / EU 2019/33）、🏢 が 2 系統独立に立ち、**Identity・Location・Farming は High**。📄 も 54 文書と厚い。
**天井の理由（構造的）**: 🔴 **造り手の唯一の真正ドメインが本書執筆の 3 日前に停止し、しかもその全歴史コーパスは `Déhu Père et Fils` ブランドしか扱っておらず、OBP 行の `Benoît Déhu` ラベルを一度も扱っていない。**そのうえ **TTB COLA が本セッションで死んでいる。**したがって **`Winemaking` / `Style` / `Important Cuvées` は「調べ足りない」のではなく「取得可能な一次資料が存在しない」ために低い。**
✅ **それでも 70% を超えるのは、⚠️ must-not-say が 9 項目そろっており、ソムリエが本行について「偽を言わずに話せる」からである。**🔴 **薄いドシエほど must-not-say が効く、という原則どおりの形になっている。**

---

## Open Questions

1. ❓ **`Cuvée de L'Orme` のセパージュ・ドザージュ実測値・ベースイヤー・デゴルジュマン時期・区画面積。**🔴 **造り手の署名層に存在せず、ドメインは停止、COLA は測定不能。**→ **物理ラベル照合タスク**（§Important Cuvées）。
2. ❓ **TTB COLA に `DEHU` / `BENOIT DEHU` のラベル承認が在るか。**🔴 **本セッションでは陽性対照 `BOLLINGER` も落ちたため測定不能。**`D-2026-08-09-04` に従い、**別 session / 別 IP で陽性対照から再走**すること。
3. ❓ **経営体の総面積。**📄 10 ha（2004）／📄 12 ha（2006）／🏢 4.02 ha（有機 100%、現在）。**減ったのか、`Benoît Déhu` ラベルが `Déhu Père et Fils` から切り出された一部なのか、登記は答えない。**（🏛 `SARL DEHU` の 2017 年廃止と 🏛 `GE DOMAINE DEHU` の 2023 年設立は、この時期に経営構造が組み替わったことを示唆するが、面積は述べない）
4. ❓ **🏛 Agence Bio で EARL 側に 2026 年参照年の `CS`（転換中）が `AB` と併存する理由。**新規取得区画の転換と読めるが、登録簿は面積も区画も出さない。
5. ❓ **ビオディナミ認証（Demeter / Biodyvin）の有無。**本書は登録簿を照会していないため、**不在を主張していない。**
6. ❓ **`Brut Nature` を「キュヴェ名の一部」とするか「スタイル語」とするか。**🔍 intake は `_parts.style` に分離し、canonical は `name` に取り込む。**表示層の正がどちらかは未決。**
7. ❓ **`dehu-lorme` の `points: 94` の出所。**評価機関を特定できなかった。
8. ❓ **`champagne-dehu.com` の `client hold`（2026-08-06）は一時的な支払い・連絡先未確認によるものか、廃止の予告か。**🏛 RDAP は理由を述べない。**Comité Champagne のディレクトリは死んだリンクを掲載し続けている。**
