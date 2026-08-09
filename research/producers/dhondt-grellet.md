# Dhondt-Grellet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Dhondt-Grellet"` を持つレコードは実測 3 件。**全文字列走査（全レコードを JSON 化して `dhondt` を探索）でも **同じ 3 件**、他生産者への混入なし。intake の集約主張には依存していない。
> 🔍 3 件は `dhondt-grellet-dans-un-premier-temps`（NV）／`dhondt-grellet-cramant`（NV）／`dhondt-grellet-sld-2016`（2016）。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。🔍 `source_section` を持つ canonical レコードは **928 件中 0 件**、`id` は **928 件中 928 件**（`CDX-149` 再確認）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版**（本書ではこれが事実上の一次層。理由は【手順 0-b】） ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・RNE・`geo.api.gouv.fr`・INAO cahier des charges・Agence Bio opendata・Verisign RDAP） ／ `🏢` **機関発行者**（Vignerons indépendants de Champagne・Club Trésors de Champagne・Comité Champagne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:b0dbfd46bf` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE BLANCS` | `'Cramant,' Grand Cru Extra Brut` | 2021 | $440 | `unresolved` 0.0（`producer:exact` / `cuvee:alias` / `vintage:unresolved`） |
>
> 🔴 **`producer:exact` ＋ `cuvee:alias` なのに `confidence 0.0` という組み合わせは、状態フィールドと信頼度の「不整合」ではなかった。**intake 704 行を自分で集計した結果、**`confidence` は `vintage_state` の完全な AND ゲートである**ことが判明した（下表）。alias 先の canonical キュヴェは**実在する**（`dhondt-grellet-cramant`・`name` が evidence の引用とバイト同一）。壊れているのは alias ではなく **0.0 という値の情報量**である。→ `CDX-230`
>
> | `producer_state` / `cuvee_state` / `vintage_state` | 行数 | `confidence` |
> |---|---|---|
> | exact / exact / **exact** | 89 | 1.0 |
> | alias / exact / **exact** | 7 | 0.95 |
> | exact / alias / **exact** | 54 ＋ 2 | 0.9 ／ 0.93 |
> | exact / exact / **unresolved** | 116 | **0.0** |
> | **exact / alias / unresolved（本行）** | **16** | **0.0** |
> | alias / exact / unresolved | 4 | **0.0** |
> | unresolved / unresolved / unresolved | 153 | **0.0** |
> | candidate 系 | 15 | **0.0** |
>
> 🔴 **`vintage_state != exact` の 304 行はすべて 0.0 に潰れる。**「生産者もキュヴェも同定済みで、canonical にそのヴィンテージが無いだけ」の 136 行と、「何ひとつ当たらなかった」153 行が**同じ 0.0** を持つ。**トリアージが順序づけできない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> `https://web.archive.org/cdx/search/cdx?url=dhondt-grellet.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype,length&collapse=urlkey&limit=8000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **224** |
> | 日付幅 | **2012-01-13 → 2024-04-18** |
> | ステータス内訳 | 200:215 / 404:6 / 301:1 / 400:1 / 405:1 |
> | ホスト内訳 | `www.dhondt-grellet.com` 171 ／ `dhondt-grellet.com` 52 ／ `www.dhondt-grellet.com:80` 1 |
> | 年別 | 2012:1 2013:37 2015:91 2016:27 **［2017–2018 = 0］** 2019:2 2021:11 2022:53 2023:1 2024:1 |
> | MIME | png 88 / html 43 / jpeg 40 / js 21 / css 11 / gif 10 / xml 5 ほか |
> | 🔴 **OBP のヴィンテージ（2021）を挟む捕捉** | **有り（2021:11・2022:53）。しかしそれは造り手の頁ではない**（下記の 3 期構造） |
> | 🔴 **当該キュヴェ（`Cramant` 2021）の直接資料** | **0 本。**理由は「アーカイブが薄い」ではなく「**2018 年以降このドメインは造り手のものではない**」 |
> | 辞退した URL（`CDX-45`） | **0 本**（`robots.txt` は 404。禁止指示そのものが存在しない） |
>
> 🔴🔴 **CDX は 1 ドメインに 3 つの別人格が並んでいることを示した。**
>
> | 期 | 年 | 内容 | 判定 |
> |---|---|---|---|
> | **第 1 期** | 2012–2016 | `/fr/?page_id=…`（WordPress・テーマ `mustang`）。`<title>` **`CHAMPAGNE DHONDT-GRELLET｜Propriétaire-Récoltant & Vigneron Indépendant`**。連絡先 **`Ferme du Moulin 51190 Flavigny`／`+33 (0)3 26 57 97 09`／`dhondt-grellet@wanadoo.fr`** | 📄 **造り手本人。本書の一次層はここだけ** |
> | **第 2 期** | 2021 | `/index.html`・`/boil.html`・`/melt.html`・`/flour.html`・`/prize.html`・`/federal.html`・`/witness.html`・`/moment.html`・`/frame.html`・`/luggage.html`・`/represent.html`（無関係な英単語 11 頁・各 2.3–3.5 KB） | 🔴 **失効ドメイン再取得後の SEO 用ページ群** |
> | **第 3 期** | 2022–2024 | `/leaseback002/?adv_id=11232&audience_id=…`・`/contact-leaseback/`（`ai_satei` = AI 査定）・`/leaseback_ranking/` | 🔴 **日本語のリースバック（不動産）業者サイト** |
>
> ---
>
> 🔴🔴 **【手順 0-b】ドメインの真正性 —— 経路 ① は閉じたが、閉じた先は造り手のドメインではなかった**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 **機関の外部リンク** | **Vignerons indépendants de Champagne**（Drupal・SGV 系）の会員フィシュ `champagne-dhondt-grellet` が **`Site internet : http://www.dhondt-grellet.com`** を掲示。フィシュ本文は `Dirigeant(s) : Edith et Eric DHONDT`／`FERME DU MOULIN, Le Vieux Moulin, 51190 FLAVIGNY`／`Téléphone 0326579709`／`Région viticole : La Côte des Blancs` | ⚠️ **リンクは在る。だが現在の宛先は造り手ではない** |
> | ② 🏢 **フィシュ本文のメールドメイン** | **`dhondt-grellet@wanadoo.fr`** —— **ISP（Orange/Wanadoo）のアドレスであり、自社ドメインではない。** | 🔴 **閉じない。経路 ② はこの生産者では原理的に使えない** |
> | ③ 🏛 **RDAP ↔ 登記 siège** | 🏛 Verisign RDAP `dhondt-grellet.com`: **registration `2018-02-04T19:49:21Z`** ／ expiration 2027-02-04 ／ last changed 2026-01-19 ／ registrar **`GMO Internet Group, Inc. d/b/a Onamae.com`（IANA ID 49・日本）** ／ NS **`DNS0.HETEML.JP` / `DNS1.HETEML.JP`** ／ A `157.7.189.191` ／ MX `mx.hetemail.jp` | 🔴🔴 **反証。登記 siège（51190 Flavigny）とは無関係な日本のレジストラ・ホスティング** |
>
> 🔴🔴 **結論: `dhondt-grellet.com` は 2016 年以降に一度失効し、2018-02-04 に日本の第三者が再取得した。**CDX の **2017–2018 年 = 捕捉 0 本**という空白が、その落下期間と一致する。**現在このドメインを ✅（造り手の署名層）として引用してはならない。**ライブは全パスで **HTTP 403**（239 B・Apache 既定ページ）、`robots.txt` は **404**（236 B）。
>
> ✅🔴 **`CDX-93` / `CDX-185` に対する本バッチの訂正 —— 節を限定して述べる。**
> 「① 機関の外部リンクからドメインを導出せよ」は**正しい**（推測 0/40 よりはるかに強い）。しかし **「① が閉じればドメインは真正である」は誤りである。**機関ディレクトリはリンクの**失効を追跡しない**。**経路 ① は必ず「登録日 ＜ 造り手の在籍期間」の照合と連言でなければならない。**本件は経路 ① 単独運用なら、シャンパーニュ生産者の公式サイトとして**日本のリースバック業者**を採用していた。→ `CDX-233`
>
> 🔍 **一方、📄 第 1 期の真正性は経路 ③ で独立に閉じている。**📄 2016 年 `Contact` 頁の **`Ferme du Moulin 51190 Flavigny`** は 🏛 SIRENE の siège **`LE MOULIN 77 CHEMIN DU BOIS 51190 FLAVIGNY`** と一致し、電話 `0326579709` は 🏢 機関フィシュと一致する。**したがって 📄 第 1 期（2012–2016）は造り手の署名層として扱ってよい。第 2・3 期は扱ってはならない。**
>
> 🔴 **現行の造り手ドメインは、許された 3 経路のいずれでも導出できなかった。**🏛 Comité Champagne（`champagne.fr`）の `annuaire-caves-champagne` を照会したが、`dhondt` の該当は **`Champagne Richard-Dhondt`（Dizy）のみ**で別法人。🏢 Vignerons indépendants の直販サイト（`boutique.vignerons-independants.com`）は `dhondt` **0 件**。🏢 SGV（`sgv-champagne.fr`）も **0 件**。**⚠️ ドメイン推測は行っていない（`D-2026-08-08-14`）。**
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Dhondt-Grellet` ／ `'Cramant,' Grand Cru Extra Brut` ／ 2021 ／ $440 | 🔍 OBP |
| 造り手の自称 | **`CHAMPAGNE DHONDT-GRELLET`／`Propriétaire-Récoltant & Vigneron Indépendant`**（📄 2016 年・全頁の見出し） | 📄 |
| 法人 | **`DHONDT-GRELLET`**（SIRENE `nom_complet`・`nom_raison_sociale`） | 🏛 |
| SIREN / siège SIRET | **`789558814`** ／ **`78955881400016`** | 🏛 |
| TVA | **`FR86789558814`**（下 9 桁 = SIREN） | 🏛 |
| 設立 / 状態 | **2012-11-01** ／ **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| NAF / 法形態 | **`01.21Z` Culture de la vigne** ／ **`6597`**（société civile 系） | 🏛 |
| 住所 | **Le Moulin, 77 chemin du Bois, 51190 Flavigny**（INSEE `51251`・Marne） | 🏛 📄 🏢 |
| Gérant（RNE 最新 `2024-11-06`） | **`DHONDT Adrien Maurice Valère`（生 1991-05）**・**`DHONDT Alice Yvonne Roberte`（生 1986-02）** — ともに gérant et associé indéfiniment responsable | 🏛 |
| Associés | **`DHONDT Eric Joseph`（生 1959-08）**・**`DHONDT (GRELLET) Edith Alice Lucienne`（生 1962-01）** | 🏛 |
| 有機登録 | **numéro bio `56010`**／gérant `ADRIEN DHONDT` | 🏛 |
| 従業員規模 | `tranche_effectif_salarie` `02`（2023 年）・`caractere_employeur: O` | 🏛 |

🔴 **法人名は「Dhondt-Grellet」だが、それは 2 家の姓の合成である。**🏛 RNE の associé 欄が **`DHONDT (GRELLET) Edith`** と両姓を併記しており、**Dhondt 家（Eric）と Grellet 家（Edith）の結婚に由来する屋号**であることが登記側から直接読める。**メニューの `Dhondt-Grellet` は生産者名であって、キュヴェ名でも地名でもない。**

⚠️ **登記法人（2012-11-01）はメゾンの起源ではない。**📄 2016 年の複数キュヴェ頁が **「réserve perpétuelle débutée en 1986」／「perpetual reserve started in 1986」**と繰り返し刷る。**1986 年から自家醸造の連続性がある**ことは造り手自身の記述で確認できるが、**1986 年時点の法人は本 SIREN ではない。**🔴 **`CDX-129` の型（ヴィンテージを造った法人がもう存在しない）は、逆向きにここでも起きうる ——「法人設立 2012 年」を「創業 2012 年」と読んではならない。**

🔍 **同姓・同業・混同禁止（🏛 SIRENE を NAF `01.21Z` で絞り、18 法人を実測）**
🔴 **同じ Flavigny に Dhondt 姓の別法人が 2 つある**: 🏛 **`SCEV DHONDT PERE ET FILS`**（SIREN `411224934`・1970-05-28・`A`）／🏛 **`SOC CIVILE DHONDT PITOIS`**（`314537945`・1978-01-01・`A`）。
⚠️ さらに 🏛 `SCEV CHAMPAGNE RICHARD-DHONDT`（`402147284`・Dizy）＝ **Comité Champagne の annuaire に載るのはこちらであって本生産者ではない**、🏛 `EARL JOSE DHONDT`（`438763161`・Blancs-Coteaux）、🏛 `SCEA DANIEL DHONDT PERE ET FILS`（`444485130`・Barzy-sur-Marne）、🏛 `JEREMY DHONDT`（`818385924`・Passy-sur-Marne）。
⚠️ Grellet 側にも 🏛 **`J & C GRELLET`（`952163277`・Cuis・NAF `01.21Z`）** が実在する。**Cuis は本生産者の主要畑の村でもあるため、特に紛らわしい。**

---

## Overview

📄 **フラヴィニー（Flavigny、Marne 県、51190、INSEE `51251`、人口 172）に本拠を置く propriétaire-récoltant。**造り手自身の言葉では「**Notre domaine est situé à Flavigny, aux portes d'Avize, au cœur de la Prestigieuse Côte des Blancs**」——アヴィーズの門口、コート・デ・ブランの中心。

📄 **畑はコート・デ・ブランのグラン・クリュとプルミエ・クリュに分散する**: 「Notre vignoble est situé principalement dans les Grands et Premiers Crus de la Côte des Blancs à savoir : **Cramant, Chouilly, Cuis** mais aussi à **Sezanne** pour les Chardonnays. Nous cultivons aussi quelques vignes de **Pinot Noir à Avenay-val-d'or** dans la Grande Vallée de la Marne.」

🏛 **登記側は 2020 年代の畑の広がりを別経路から裏づける。**Agence Bio の `adressesOperateurs` は siège（Flavigny）に加えて **`Barbonne Fayel`（INSEE `51036`・Sézannais）** と **`Pévy`（INSEE `51429`・Massif de Saint-Thierry）** を `Lieux d'activité` として登録する。📄 2016 年が挙げる `Sezanne` は Barbonne-Fayel と地理的に整合するが、**`Pévy` は 📄 2016 年の記述に無い。→ 2016 年以降の拡張である可能性が高いが、造り手の言明は取得できていない（❓）。**

⚠️ **経営規模（ha・年産本数）を述べる造り手の記述は、取得できたどの層にも存在しない。**📄 2016 年はキュヴェ別の生産本数（`Le Bateau` 789 本／`Millésimé 2009` 8,000 本／`Prestige du Moulin` 8,000 本）を刷るが、**総面積は刷らない。**🔴 **canonical が刷る「8 ha」「6 ha」は本書では採らない**（§Canonical Conflict ②）。

---

## History

📄 **1986 年 —— réserve perpétuelle の開始年。**造り手は 3 つのキュヴェ頁（`Tradition`・`Selection`・`Prestige du Moulin`）で独立に **「réserve perpétuelle débutée en 1986」**と記す。**造り手自身が 1986 年を基準年として繰り返し刷っている**ことは確実である。⚠️ **ただし「1986 年に設立した」とは書いていない。**書いてあるのは「1986 年に永久リザーヴを開始した」である。**この 2 つを同一視しない。**

📄 **「Propriétaires-Récoltants de Père en Fils」**（父から子へ）と自称し、**「Vignerons indépendants depuis plusieurs années」**とする。

🏛 **世代交代は登記から読める。**現 gérant は **Adrien（生 1991-05）と Alice（生 1986-02）**、associé に **Eric（生 1959-08）と Edith（旧姓 Grellet・生 1962-01）**。**法人の設立が 2012-11-01 で、Adrien は当時 21 歳。**🏢 Vignerons indépendants の会員フィシュは **いまも `Dirigeant(s) : Edith et Eric DHONDT`** と表示しており、**機関ディレクトリが RNE より古い状態で固まっている。**⚠️ **登記は親子関係を明示していない**（姓・生年・持分から整合的というにとどまる）。

⚠️ **2016 年以降のメゾンの物語（誰がいつ何を変えたか）は、許された経路のいずれからも回収できなかった。**ドメイン失効（【手順 0-b】）により、造り手の署名層が 2016 年で途切れているためである。

---

## Location

🏛 **Flavigny ＝ INSEE コミューン `51251`／県 `51`（Marne）／郵便番号 `51190`／人口 172。**`geo.api.gouv.fr` は `?code=51251` と `?nom=Flavigny&codeDepartement=51` の**両方で同一の 1 件**を返す。
⚠️ **`CDX-183` 型（コミューン併合で旧名が register 上 0 を返す）はここでは起きていない**が、**存在しないことを確認した**: 陽性対照として `Reims`（`51454`）・`Épernay`（`51230`）・`Cramant`（`51196`）・`Avize`（`51029`）・`Grauves`（`51281`）を同一パラメータで引き、すべて解決した。**ファセット `code` / `nom` が生きていることを既知陽性で先に証明してから 0 を読んでいる。**
🔍 **なお CDC 本文自体が併合の実例を含む**: II c) の premier cru 列挙は **`Coligny (Val-des-Marais)`** と旧名・新名を併記する。**法令テキストの側が INSEE ドリフトを明示的に処理している。**

🔴🔴 **【格付け】メニューの `Grand Cru` 主張は正しい。Cramant は CDC II b) に列挙されている。法令本文を自分で読んで確認した（他ドシエの記述には依拠していない）。**

🏛 **出典 2 本（両方を読み、本文一致を確認した）**
- `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・md5 `c0d8200339c7f377e53f7558c2424ee1`・2022 年 2 月 9-10 日 comité national 意見に基づく PNO）
- `https://extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（**568,833 B**・md5 `73501cc16856b42aece0d6e88252a6b1`・décret n° 2010-1441 で homologué された版）

**抽出の生存証明（`CDX-132` 対策・`pdftotext -layout`、それぞれ 81,701 字 / 81,481 字）**: 文書内対照語 `commune` **28 / 28**、`Cramant` **1 / 1**、`Avize` **1 / 1**、`Grauves` **1 / 1**、`Oger` **2 / 2**、`Ay` **3 / 3**、`grand cru` **1 / 1**、`premier cru` **2 / 2**。**ダイアクリティカル除去（NFD＋Mn 除去）後も `Cramant` 1 / `commune` 28 で不変。`CHAM PAGNE` 型の空白注入は 0 件。抽出は生きている。**

🏛 **II. ― Dénominations géographiques…, b)**（2 版で本文一致）:
> `« En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`

✅ **`Cramant` は 17 コミューンの 7 番目に明記されている。→ メニューの `Grand Cru` は法令上正しい。**

🏛 **II c)**（premier cru 単独・40 コミューン）は `Avenay-Val-d'Or`／`Chouilly` は含まず（Chouilly は II b 側）／**`Cuis`・`Grauves`・`Avenay-Val-d'Or` を含む。**
🔴 **`Flavigny` は II b) にも II c) にも無い。両 PDF で出現回数 0 / 0。**→ **本拠地の村そのものは無格付けである。**⚠️ **これは「Flavigny のブドウが格付けされない」ことを意味するにとどまり、「Flavigny がシャンパーニュ生産地域外」を意味しない。**🏛 **CDC IV は生産地域そのものを列挙せず、`« les territoires délimités par l'article 17 de la loi du 6 mai 1919 »` に委任する**（例外規定として Vitry-le-François 管内と Aube の数コミューンのみ名指しする）。**したがって Flavigny の AOC 内外は CDC 本文からは判定できない。**
🔍 **`CDX-186` / `CDX-196`（b）の型がここでも再現した。**「CDC はコミューンを列挙する」は **II b / II c について真**、「CDC はコミューンを列挙しない」は **IV について真**。**節を指定せずに真偽は決まらない。**

🏛 **【地理単位】Cramant・Avize・Cuis・Chouilly・Grauves はいずれも Côte des Blancs、CDC X.1° a) の分類では `la Côte d'Ile-de-France` の内側である。**
> `« ― la Côte d'Ile-de-France dans la Marne, ainsi que les versants des vallées associées, regroupant du nord au sud la Montagne de Reims, la vallée de la Marne …, la Côte des Blancs et la Côte du Sézannais pour les secteurs les plus emblématiques ; ― la Côte de Champagne avec le Vitryat marnais et le secteur aubois de Montgueux ; ― la Côte des Bar … »`

🔍 **canonical 3 件の `subregion` はいずれも Côte des Blancs 側に置かれており、この点では法令と矛盾しない**（`CDX-192` の型は本生産者では起きていない）。⚠️ **ただし `Sézanne`／`Barbonne-Fayel` は `Côte du Sézannais`、`Pévy` は Montagne de Reims 北西の Massif de Saint-Thierry であり、canonical はこの 2 つをどのレコードにも書いていない。**

---

## Farming

🏛 **有機（Agence Bio opendata・ファセットの実在を既知陽性で先に証明した）**

**手順**: `https://opendata.agencebio.org/api/gouv/operateurs/?siret=<SIRET>`。**陽性対照 `82226934600018`（`ACTORIUS`）→ `nbTotal: 1`。同一パラメータで対象 `78955881400016` → `nbTotal: 1`。**⚠️ `CDX-137`（未知ファセットで全 137,025 件が返る）型ではないことを、対照が 1 件で返ることによって確認している。

| 項目 | 実測値 |
|---|---|
| `raisonSociale` / `denominationcourante` | **`DHONDT-GRELLET`** / **`DHONDT-GRELLET DHONDT Adrien`** |
| `numeroBio` / `gerant` | **`56010`** / **`ADRIEN DHONDT`** |
| `datePremierEngagement` | 🔴 **`2023-08-24`** |
| 認証機関 / EU 番号 | **`Ecocert France`** / **`FR-BIO-01`** |
| `etatCertification` | 🔴🔴 **`ARRETEE`**（`dateArret` **`2025-01-18`**・`dateSuspension` は `null`） |
| `productions` | **`01.21.12 Raisin de cuve`** — `etatProduction` **`C2`** および **`AB`**（`anneeReferenceControle` **2024**） |
| `mixite` | **`Oui`**（有機と非有機の併存経営） |
| `annuaireActivites` | **`Viticulture`** |
| `activites` / `categories` | `Production` / `Vente aux consommateurs` |
| `dateMaj` | `2024-04-10` |

🔴🔴 **本 OBP 行にとって決定的**: **有機への最初の関与は 2023-08-24 であり、2021 年の収穫より後である。**⚠️ **したがって 2021 ヴィンテージのワインを「オーガニック」と呼ぶことは、どの読み方でもできない。**さらに **認証状態は 2025-01-18 付で `ARRETEE`（停止）** であり、**現在進行形でも「有機認証」とは言えない。**`C2`（転換 2 年目）と `AB` が同一年の参照に併存し、`mixite: Oui` であることは、**経営体の一部区画のみが転換過程にあった**ことと整合する。

⚠️🔴 **2 つの公的登記が食い違って見える —— ただし「矛盾」と断ずるのは行き過ぎである。**🏛 `recherche-entreprises` は同一 SIREN について **`complements.est_bio: false`・`liste_id_bio: null`** を返す。一方 🏛 Agence Bio は同一 SIRET で **`nbTotal: 1`** を返す。**`est_bio` が「現に有効な認証」を追跡しているなら、`ARRETEE`（2025-01-18）以後 `false` になるのは整合的である。**🔴 **いずれにせよ実務上の帰結は 1 つ: `est_bio: false` を有機の不在の証拠に使ってはならない。**登記をまたぐ照合が必要である。→ `CDX-232`

📄 **栽培の実務（2016 年・造り手の記述）**
- **`Lieu-dit « Le Bateau »` の区画は「Parcelle recevant des préparations à base de plantes」「Ajout de Compost « maison »」**（植物調製剤の散布・自家製堆肥）。⚠️ **これは実務の記述であって、ビオディナミ認証の主張ではない。**造り手はどこにも `biodynamie` / `Demeter` / `Biodyvin` と書いていない。
- **「Nos raisins, lors de la vendange sont cueillis manuellement et font l'objet d'un tri sélectif rigoureux. Nous ne récoltons que des raisins sains」**（全房手摘み・選果）。
- **平均樹齢**: 🔴 **造り手自身の仏文が「La moyenne d'âge de notre vignoble est de 45 ans」、同頁の英文が「The average age of our vines is 40 years」と食い違う。**⚠️ **造り手の自己記述の内部不一致であり、どちらかを採る根拠が無い。「40〜45 年（2016 年時点）」としか言えない。**
- **区画の立地**: 「principalement situé à mi-coteaux sur des sols calcaires très légers faciles à travailler」「exposition Sud-Est」（中腹・軽い石灰質土壌・南東向き）。

---

## Winemaking

⚠️🔴 **本節の記述はすべて 📄 2016 年時点のものである。本 OBP 行は 2021 年収穫であり、5 年以上の隔たりがある。造り手の現行の醸造記述は取得できていない（【手順 0-b】）。以下を 2021 年のボトルの仕様として語ってはならない。**

📄 **蔵全体の方針（`En cave – In the Cellar`）**
> `« Nous récoltons des raisins à maturité optimale afin de vinifier des jus composés de sucres naturels. Ceux-ci sont ensuite pressés au domaine ou chaque parcelle, cépages ou crus sont vinifiés séparément en barriques et cuves. »`
> `« Lors de la fermentation alcoolique, ce sont les levures indigènes … qui jouent le rôle de messager afin de lire et révéler le terroir. »`
> `« L'ajout de souffre est limité afin de ne pas masquer les arômes et saveurs de nos Champagnes car nous respectons le fruit et offrons des vins vivants. »`

🔍 **要点**: ① **区画・品種・クリュごとに分けて仕込む**（樽とタンクの併用） ② **自生酵母** ③ **亜硫酸は限定的** ④ 圧搾は自社。

📄 **`Lieu-dit « Le Bateau »`（＝ 本 OBP 行に最も近い Cramant Grand Cru の単一区画キュヴェ・2016 年時点）の技術仕様**
- 100% Chardonnay・**Cramant Grand Cru**・単一 lieu-dit・**Vieille Vigne**・**exposition plein sud**・「Sol calcaire sur sous-sol de Craie」
- **`Exclusivement sucres naturels (Pas de chaptalisation)`**（補糖なし）
- **`Fermentation alcoolique naturelle en barriques par les levures indigènes`**（樽・自生酵母）
- **`Fermentation malo-lactique complète en barriques`**（**MLF 完全実施**・樽内）
- **`Elevage sur lies fines pendant 8 mois en barrique`**（澱と 8 か月・樽）
- **`Vieillissement sur latte minimum 3 ans`**
- **`Production: 789 Bottles`** ／ **`Dosage: 3g/L (extra-brut)`**

🏛 **法令との整合（millésimé を名乗る場合）**: CDC V.5° はミレジメの出荷をティラージュから最低 36 か月と定める。**2021 年収穫であれば、通常のティラージュ（2022 年春）から数えて最速でも 2025 年春以降の出荷となる。**🔍 **2026 年 8 月のメニューに 2021 が載ることは、この下限と矛盾しない。**

⚠️ **2021 年の当該ボトルについて公表されている圧搾レジーム・樽比率・MLF の有無・ドザージュ・デゴルジュマン時期・生産本数は、取得できたどの層にも存在しない。**→ `❓` Open Questions

---

## Style

⚠️ **本 OBP 行のキュヴェについて、造り手が書いたテイスティング記述は 1 語も回収できていない。**以下は 📄 2016 年時点の**別キュヴェ**の記述であり、**2021 年の `Cramant` に移してはならない**（`CDX-179` 型の誤りを本書は犯さない）。

📄 **`Lieu-dit « Le Bateau »`（Cramant Grand Cru・単一区画）**:
> `« Sa robe dorée est d'une teinte brillante. Au nez apparaissent des arômes de fruits blancs, fruits jaunes associés à quelques notes florales plus marquées (fleur d'oranger, tilleul). La bouche confirme le positionnement de ce vin haut de gamme que le poids des ans devra assagir et révéler : un vin en devenir. »`
> **合わせ（造り手自身）**: 「Cuvée de la gastronomie : les mets raffinés (**crustacé, huitres chaude et foie gras poêlé**) lui sont hautement recommandés.」

📄 **`Prestige du Moulin`（Cramant ＋ Chouilly の 2 グラン・クリュ）**: 「arômes de fruits secs (agrumes) et de fruits mûrs (compotés) … notes de **brioché et pain grillé**」。
📄 **`Selection`（Cuis 1er cru・100% Ch）**: 「Le nez est frais, élégant, sur des arômes de **fruits exotiques (agrumes)**」。
📄 **`Millésimé 2009`（Cuis 1er cru・100% Ch）**: 「notes de fruits secs voire confits … nuances de **viennoiserie et d'amande**」。

🔍 **蔵全体を通じる語彙は「柑橘 ＋ 白い果実 ／ ヴィエノワズリー・ブリオッシュ ／ 花（オレンジフラワー・菩提樹）」であり、Cramant 由来の区画には「plein sud・vieille vigne・樽・MLF 完全」という構造語が付く。**⚠️ **これは蔵レベルの傾向であって、当該ボトルの香味ではない。**

---

## Important Cuvées

📄 **2016 年時点のラインナップ（造り手のメニュー構造そのまま・全 6 キュヴェ）**

| キュヴェ | 畑 / 格付 | 造り手が公表する仕様 |
|---|---|---|
| **`Lieu-dit « Le Bateau »`** | **Cramant Grand Cru**・単一 lieu-dit・古樹・真南 | 100% Ch／補糖なし／樽・自生酵母／**MLF 完全**／樽で澱と 8 か月／瓶熟最低 3 年／**789 本**／**3 g/L extra-brut** |
| **`Prestige du Moulin`** | **Cramant ＋ Chouilly（2 グラン・クリュ）**・3 区画 **`Le Haut du Bateau`・`Les Longues Verges`・`la Garenne`** | 100% Ch／緩やか圧搾／18°C 緩慢 AF／**MLF 完全**／澱と 8 か月／年産ワイン 70% ＋ **1986 年開始の永久リザーヴ 30%**／瓶熟 3–4 年／**8,000 本**／**7 g/L** |
| **`Millésimé 2009`** | **Cuis Premier Cru**・古樹 | 100% Ch／一番搾りのみ／18°C 緩慢 AF／**MLF 完全**／澱熟 8 か月／瓶熟 4–6 年／**8,000 本**／**6 g/L** |
| **`Selection`** | **Cuis Premier Cru** | 100% Ch／緩やか圧搾／年産 70% ＋ 永久リザーヴ 30%／瓶熟 2–3 年／**7 g/L (Brut)** |
| **`Tradition`** | （村の明示なし） | **Ch 50% / PN 30% / PM 20%**／年産 70% ＋ 永久リザーヴ 30%／瓶熟 2–3 年（英文は 2.5–3.5 年と食い違う）／**7 g/L (Brut)** |
| **`Rosé`** | **Cuis ＋ Avenay-Val-d'Or（ともに 1er cru）** | **Ch 85%（Cuis）／PN 15%（Avenay）**／**Coteaux Champenois 15% ＋ 当年白 85% のアッサンブラージュ**（saignée ではない）／瓶熟 2–3 年 |

🔴🔴 **本 OBP 行（`'Cramant,' Grand Cru Extra Brut` 2021）は、2016 年のこのラインナップに存在しない。**
🔍 **しかし「地名がキュヴェ名の位置に来る」こと自体は、この蔵では 2016 年から実在する形式である**: `Lieu-dit « Le Bateau »` は**区画名をそのままキュヴェ名にしている。**さらに **`Les Longues Verges` と `la Garenne` は、造り手が 2016 年に `Prestige du Moulin` の構成区画として名指しした Cramant/Chouilly の lieux-dits である。**
⚠️ **したがって「メニューが村名でキュヴェ名を代用した」と決めつける根拠は無い。**しかし **「`Cramant` が瓶の表ラベルの名称である」ことを示す一次資料も、本セッションでは 1 点も取得できていない。**
🔴 **本書はこれを裁定しない。→ §Open Questions に物理ラベル課題として起票する。**（brief の指示どおり、読めない以上は推測しない）

⚠️ **米国ラベル承認（TTB COLA）は本セッションでは照会不能。****陽性対照 `BOLLINGER` を含む全クエリが HTTP 200 で 44–47 KB の CAPTCHA チャレンジ本文（`Please enable JavaScript to view the page content.` ＋ `Your support ID is: …` ＋ 画像コード入力欄）を返した。**🔴 **陽性対照が死んでいるため、COLA について「存在しない」とは報告しない**（`CDX-111`）。**CAPTCHA の回避は行っていない。**→ `CDX-234`

📄 **造り手が 2016 年に公表した輸出パートナー（`Nos Partenaires / Our Partners`）**: 🔴 **米国 = `Grand Cru Selections`（5 West 19th Street Suite 3R, New York, NY 10011）。**
🔍 **canonical 3 件すべての `tags` に文字列 `"Grand Cru Selections"` が入っている。**⚠️ **これは格付けタグではなく輸入業者名である。**タグ語彙に商流の固有名が混入している。→ §Canonical Conflict ⑤

---

## Staff Notes

**核 3（この 3 つは言ってよい・すべて一次で裏づけ済み）**
1. 🏛 **「Cramant はシャンパーニュに 17 しかないグラン・クリュ村のひとつです」——法令で確認済み。**AOC Champagne の cahier des charges II b) が `grand cru` を名乗れるコミューンを Marne 県の 17 に限定し、Cramant はその一つ。**メニューの `Grand Cru` 表記は正しい。**
2. 📄 **「造り手はアヴィーズの門口フラヴィニーの propriétaire-récoltant（自家栽培・自家醸造）で、畑は Cramant・Chouilly・Cuis というコート・デ・ブランの銘醸村に分散しています」**——造り手自身の記述。ネゴシアンではない。
3. 🏛 **「現在は Adrien Dhondt の世代です」**——RNE の gérant（Adrien、1991 年生）。屋号は Dhondt 家と Grellet 家（Edith 旧姓 Grellet）の合成。

⚠️ **must-not-say（この生産者は資料が薄い。改変されやすいので厳格に）**

⚠️ ① 🔴🔴 **「オーガニック／ビオ」と言わない。**🏛 Agence Bio の初回関与は **2023-08-24** で、**このボトルの 2021 年収穫より後**。しかも認証は **2025-01-18 付で `ARRETEE`（停止）**。**2021 年のワインを有機と呼べる読み方は存在しない。**言えるのは「一時期 Ecocert で転換過程にあったが現在は停止している」という登記事実のみ。
⚠️ ② 🔴 **「ビオディナミ」と言わない。**📄 2016 年に `Le Bateau` 区画で「植物調製剤」「自家製堆肥」を使うという**実務の記述**はあるが、造り手は `biodynamie` とも `Demeter` とも `Biodyvin` とも書いていない。**実務の記述を認証の主張に格上げしない。**
⚠️ ③ 🔴🔴 **「Special Club」と言わない。**🏢 Club Trésors de Champagne の**現行会員名簿（実測 26 会員・陽性対照 `champagne-a-margaine` は在籍）に Dhondt-Grellet は無い**（`dhondt` の出現 0）。canonical の 1 レコードが Special Club を主張しているが、**クラブ自身の名簿がそれを支持しない。**⚠️ **過去に会員だった可能性は否定していない**（Archive が本セッションで不通のため 2016 年当時の名簿を確認できていない）。**だから「言わない」であって「否定する」でもない。**
⚠️ ④ 🔴 **「創業 2012 年」と言わない。**2012-11-01 は**法人の設立日**。造り手自身は **1986 年開始の永久リザーヴ**を刷る。**法人設立 ≠ 創業。**
⚠️ ⑤ 🔴 **「Flavigny はプルミエ・クリュ」と言わない。**CDC の grand cru 17 コミューンにも premier cru 40 コミューンにも **Flavigny は無い（両 PDF で出現 0）**。**本拠地の村は無格付けで、格付けはあくまで畑のある Cramant（GC）・Chouilly（GC）・Cuis（1er）・Grauves（1er）・Avenay-Val-d'Or（1er）の側にある。**
⚠️ ⑥ 🔴 **`dhondt-grellet.com` を「公式サイト」として案内しない。**🏛 RDAP: **2018-02-04 に日本のレジストラ（GMO/Onamae.com）で登録**、NS は `heteml.jp`、現在は**リースバック業者のコンテンツ**、ライブは全パス 403。**機関ディレクトリがまだ古いリンクを掲示しているが、宛先は造り手ではない。**
⚠️ ⑦ 🔴 **`Richard-Dhondt` と混同しない。**🏛 Comité Champagne の annuaire で `dhondt` を引くと出てくるのは **`Champagne Richard-Dhondt`（Dizy・SIREN `402147284`）**という**別法人**である。同じ Flavigny にも `SCEV DHONDT PERE ET FILS`・`SOC CIVILE DHONDT PITOIS` という別の Dhondt 法人がある。
⚠️ ⑧ 🔴 **2016 年の技術数値を 2021 年のボトルに付けて話さない。**「樽発酵・MLF 完全・ドザージュ 3 g/L・789 本」は 📄 2016 年の **`Lieu-dit « Le Bateau »`** の数値であって、**メニューの `Cramant` 2021 のものではない。**メニューが言う `Extra Brut` はドザージュ 0–6 g/L の**法定区分**であり、**具体値ではない。**
⚠️ ⑨ ⚠️ **キュヴェ名について断定しない。**`Cramant` が瓶の表ラベルの名称なのか、メニューが村名を書いたのかは**未確定**。**この蔵は `Lieu-dit « Le Bateau »` のように区画名をキュヴェ名にする実例を持つ**ので、村名がキュヴェ名である可能性は十分にある。**ゲストに聞かれたら「Cramant 村のグラン・クリュのブラン・ド・ブランです」と土地で答える**（これは section・rank・法令のすべてと整合し、falsifiable な主張を含まない）。
⚠️ ⑩ ⚠️ **面積（ha）を言わない。**造り手が面積を公表した記録は、取得できたどの層にも無い。canonical の「8 ha」「6 ha」は裏づけが取れない。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。優劣の裁定・重複の統合は行わない。**

🔍 **canonical 実測 3 レコード**: `dhondt-grellet-dans-un-premier-temps`（NV）／`dhondt-grellet-cramant`（NV）／`dhondt-grellet-sld-2016`（2016）。**重複 `name` は無く、`CDX-69` 型の畳み込みは起きていない。**

---

**① 🔴🔴 intake の `proposed_canonical_cuvee_id` は canonical の `id` として解決しない —— 297 行中 296 行で（`CDX-231`）**

① **conflicting IDs**: intake 提案 `cuvee:dhondt-grellet-cramant-grand-cru-blanc-de-blancs-extra-brut` ／ 実在レコード `dhondt-grellet-cramant`
② **なぜ問題か**: 提案 ID は `cuvee:` ＋ **`slug(producer + " " + name)`** で生成されており、**レコードの主キー `id` ではない。**
③ **evidence（自分で全 704 行を走査した）**:
- `proposed_canonical_cuvee_id` を持つ行 **297**。うち **`id` として解決するのは 1 行のみ**（`obp-beverage-2026-08:c80473a870` → `cuvee:henri-giraud-esprit-nature`。**偶然 slug と `id` が一致した 1 件**）。**296 行が解決しない。**
- **matcher が「マッチした」と見なす 161 行に限っても、解決するのは同じ 1 行のみ（160 行が解決しない）。**
- `slug(producer + " " + name)` として解決するのは **297 行中 129 行**にとどまる。**つまりこの ID はどちらの規約でも一貫していない。**
- 本行については、この slug 経路で **一意に `['dhondt-grellet-cramant']`** に解決する。
④ **OBP impact**: **昇格パイプラインがこの ID を結合キーとして使うと、実質すべての行が落ちる。**本行は「マッチ先が無い」のではなく「**指し示し方が間違っている**」。
⑤ **推奨（実行しない）**: intake 側に `resolved_canonical_id`（実 `id`）を別フィールドで持たせ、`proposed_*_id` は表示用ラベルとして扱う。
⑥ **confidence**: **High**（704 行 × 928 レコードの全数照合）。

---

**② 🔴🔴 `dhondt-grellet-dans-un-premier-temps` の `description` が実在しない人物名を書いている（`CDX-235`）**

| フィールド | canonical | 🏛 RNE / SIRENE | 判定 |
|---|---|---|---|
| 経営者 | 🔴 **「**フランクとルイーズ**のドンド夫妻が経営し」** / `"managed by Frank and Louise Dhondt"` | **Eric Joseph DHONDT（1959）／Edith Alice Lucienne DHONDT (GRELLET)（1962）／Adrien（1991・gérant）／Alice（1986・gérant）** | 🔴 **`Frank` も `Louise` も登記に存在しない** |
| 拠点 | 🔴 「フラヴィニーと**グロ（Grauves）**に拠点」 | 🏛 siège は **Flavigny のみ**（`nombre_etablissements: 1`）。📄 造り手は畑を **Cramant / Chouilly / Cuis / Sézanne / Avenay-Val-d'Or** と列挙し、**`Grauves` を挙げていない** | 🔴 **裏づけ無し** |
| `subregion` | 🔴 `"Côte des Blancs — Flavigny / Grauves Premier Cru"` | 🏛 CDC II c) に **`Grauves` は在る**が、**`Flavigny` は II b / II c とも 0 件** | ⚠️ **半分正しく半分誤り** |
| 面積 | 🔴 「ビオロジック農法で **8 ヘクタール**を管理」 | 造り手の公表なし。🏛 Agence Bio の初回関与は **2023-08-24**（本レコードは NV） | 🔴 **裏づけ無し** |
| `grapes` | `Chardonnay ~70% / Pinot Meunier ~30%` | 📄 2016 年のブレンド物 `Tradition` は **Ch 50 / PN 30 / PM 20**。**Pinot Meunier 30% のキュヴェは 2016 年に存在しない** | ❓ **照合不能**（キュヴェ自体が 2016 年以降のもの） |

⑤ **推奨（実行しない）**: 人物名 2 件を削除し、`Eric / Edith / Adrien` に置換。`Grauves` と `8 ha` は出典が付くまで除去。**🔒 本書は実行しない。**
⑥ **confidence**: **High**（RNE の dirigeants 実測 4 名）。

---

**③ 🔴 `dhondt-grellet-sld-2016` の「Special Club」主張がクラブ自身の名簿に支持されない（`CDX-237`）**

① **ID**: `dhondt-grellet-sld-2016`
② **なぜ問題か**: `description` / `description_en` / `winemaking` / `tags` の 4 か所で **「スペシャル・クラブ」「Special Club certified」「`Special Club`」**を主張する。**Special Club は Club Trésors de Champagne の会員のみが名乗れる。**
③ **evidence**: 🏢 `clubtresorsdechampagne.com` の `les-vignerons-du-club` を実測（HTTP 200・411,986 B）。**会員 slug 26 件を抽出。`dhondt` / `grellet` の出現は 0。****陽性対照**: 同ページに `champagne-a-margaine` が在ることを確認（本 repo に `a-margaine.md` が存在する既知の会員）。
⚠️ **反証しきれていない点**: **2016 年当時の名簿は確認できていない。**Internet Archive が本セッション後半で全リクエスト `ConnectionRefused` となり、**陽性対照（本セッション前半に成功した URL の再取得）も失敗した**ため、`CDX-111` に従い**アーカイブ由来の不在は報告しない。**
④ **OBP impact**: 本 OBP 行は別レコードに当たるため直接の影響は無いが、**同一生産者の説明として店頭に出れば誤りを言うことになる。**
⑤ **推奨（実行しない）**: Special Club 主張を保留にし、クラブ名簿の年次確認を経てから復活させる。
⑥ **confidence**: **Medium**（現行名簿は High、2016 年時点は未確認）。

**③-b ❓ 同レコードのキュヴェ名 `Sur les Grand Monts` を、許された経路のどこでも確認できなかった。**📄 2016 年のラインナップ 6 キュヴェに無い。⚠️ **ただし 2016 年ヴィンテージは 2016 年のサイトには載りえない**（発売はずっと後）ため、**これは不在の証拠ではない。**🔴 **brief が警告する「canonical が実在しないキュヴェを記述している」型に該当するか否かは、本セッションでは判定できない。**→ `❓`

---

**④ 🔴 3 レコードすべてが「ビオロジック農法 / Biologically farmed」を主張する（`CDX-238`）**

🏛 **Agence Bio の実測**: `datePremierEngagement` **2023-08-24**、`etatCertification` **`ARRETEE`**（`dateArret` 2025-01-18）、`mixite: Oui`。
🔴 **`dhondt-grellet-dans-un-premier-temps`（NV）と `dhondt-grellet-sld-2016`（2016 年収穫）は、いずれも 2023-08-24 より前のワインである。**「ビオロジック農法」を無条件に付すと、**登記が支持しない主張になる。**
⚠️ **`dhondt-grellet-cramant`（NV）の `description` は「ビオロジック」と書かず、代わりに「土壌活性化」と書く。**3 件のうちこの 1 件だけが誤りを免れている。
⑤ **推奨（実行しない）**: 有機の記述に**年次条件**（2023-08-24 以降・2025-01-18 に停止）を付す。⑥ **confidence**: **High**。

---

**⑤ ⚠️ `tags` に輸入業者名が格付けタグとして混入している**

🔍 **3 レコードすべての `tags` 末尾に `"Grand Cru Selections"` がある。**📄 造り手の 2016 年 `Nos Partenaires` 頁により、**これは米国輸入業者 Grand Cru Selections（NY）の社名である。**
⚠️ **`"Grand Cru"` という別タグが同じ配列に併存する**（`dhondt-grellet-cramant` と `-sld-2016`）ため、**タグ語彙の中で「格付け」と「商流」が視覚的に区別できない。**🔒 記録のみ。

---

**⑥ ⚠️ `dhondt-grellet-cramant` の技術値は照合できない（誤りだとは言っていない）**

🔴 **本 OBP 行のマッチ先レコードである。**`name` は evidence の引用文字列と**バイト同一**（実測で確認）。しかし:

| フィールド | canonical | 照合可能な一次記述 | 判定 |
|---|---|---|---|
| `vintage` | `NV` | — | 🔴 **OBP は 2021。canonical にこのヴィンテージのレコードは無い**（matcher の `vintage:unresolved` は正しい挙動） |
| `grapes` | `Chardonnay 100% (樹齢50年)` | 📄 2016 年 `Le Bateau` は「Vieille Vigne」とのみ。**「50 年」という数値は無い** | ⚠️ **照合不能** |
| `aging` | `24+ months sur lie; barrique (25% new oak) fermentation 10 months` | 📄 2016 年 `Le Bateau` は **樽で澱と 8 か月・瓶熟最低 3 年**。**新樽比率の記述は 2016 年のどの頁にも無い** | ⚠️ **数値が一致しない／新樽 25% は裏づけ無し** |
| `dosage` | `Extra Brut — 3 g/L` | 📄 `Le Bateau` の **3 g/L (extra-brut)** と一致する | ⚠️ **一致するが、それは別キュヴェの値である** |
| `description` | 「1986年創立」「アドリアンは**21歳**で引き継ぎ」「現在は**6ha**」「収穫はシャンパーニュで**最も遅い部類**」「**全キュヴェでMLF実施**」「Bulles et Champagne ヴィニュロン・オブ・ザ・イヤー受賞」 | 🏛 法人設立 2012-11-01・Adrien は 1991-05 生（**2012 年に 21 歳。整合**）／📄 1986 年は**永久リザーヴ開始年**として実在／📄 **MLF 完全実施は 2016 年の 3 キュヴェで確認できる**／⚠️ **6 ha・「最も遅い収穫」・受賞は裏づけ無し** | ⚠️ **混在** |
| `points: 96` / `"Wine Advocate"` 引用 | — | ⚠️ **第三者スコアは brief の deferrable 項目であり、本書は検証していない** | ⚠️ |

🔴 **`confidence` は正しさの情報を持たない（6 バッチ連続）が、本件はその逆方向の実例でもある: `confidence 0.0` の行のマッチ先が、実は正しいレコードだった。**低い信頼度も高い信頼度と同じく、正しさについて何も言わない。
⑤ **推奨（実行しない）**: 2021 ヴィンテージのレコードを新設するか、`dhondt-grellet-cramant` を NV 専用として OBP 行を未解決のまま保持するかは、**物理ラベル確認後に判断すべき。**
⑥ **confidence**: **Medium**（2016 年層しか照合材料が無いため）。

---

## Sources

**📄 Internet Archive（`dhondt-grellet.com` の第 1 期＝造り手本人の旧版。真正性は経路 ③ で確認）**
- CDX `matchType=domain`: **224 URL / 2012-01-13 → 2024-04-18**（3 期構造は【手順 0】）
- `…/20161202234510/http://www.dhondt-grellet.com/fr/?page_id=81`（25,693 B）— `Le Domaine`（Flavigny・アヴィーズの門口・propriétaires-récoltants de père en fils）
- `…/20161202233741/…?page_id=83`（26,532 B）— `Notre Terroir`（Cramant / Chouilly / Cuis / Sézanne / Avenay-Val-d'Or・中腹・南東向き・樹齢 45 年 FR ↔ 40 年 EN）
- `…/20161203000734/…?page_id=1393`（25,988 B）— `En cave`（区画別仕込み・自生酵母・亜硫酸限定）
- `…/20160911030835/…?page_id=1435`（30,725 B）— **`Lieu-dit « Le Bateau »`**（Cramant GC・789 本・3 g/L・樽 MLF 完全）
- `…/20161202233844/…?page_id=55`（29,146 B）— `Prestige du Moulin`（Cramant ＋ Chouilly・3 区画 `Le Haut du Bateau` / `Les Longues Verges` / `la Garenne`・8,000 本・7 g/L）
- `…/20160911035914/…?page_id=51`（30,577 B）— `Millésimé 2009`（Cuis 1er・8,000 本・6 g/L）
- `…/20161202233655/…?page_id=64`（28,011 B）— `Selection`（Cuis 1er・7 g/L）
- `…/20160911233851/…?page_id=6`（27,831 B）／`…/20160911043820/…?page_id=67`（28,215 B）— `Tradition`（Ch50/PN30/PM20・7 g/L）
- `…/20161202233556/…?page_id=61`（28,963 B）— `Rosé`（Cuis Ch85 ＋ Avenay PN15・Coteaux Champenois 15% 混和）
- `…/20161202235531/…?page_id=10`（24,907 B）— `Contact`（`Ferme du Moulin 51190 Flavigny`・`+33 (0)3 26 57 97 09`・`dhondt-grellet@wanadoo.fr`）
- `…/20161203000205/…?page_id=1459`（30,822 B）— `Nos Partenaires`（米 `Grand Cru Selections` NY ほか 8 か国）

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search?q=dhondt-grellet` — **1 件**。SIREN `789558814`／SIRET `78955881400016`／`6597`／`01.21Z`／2012-11-01／TVA `FR86789558814`／dirigeants 4 名（**陽性対照 `bollinger` → 263 件**）
- 同 API `?q=dhondt&activite_principale=01.21Z` — **18 法人**（同姓別法人の識別に使用）
- `geo.api.gouv.fr/communes` — `Flavigny` `51251`／`Cramant` `51196`／`Avize` `51029`／`Grauves` `51281`（陽性対照 `Reims` `51454`・`Épernay` `51230`）
- `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（928,728 B・md5 `c0d8200339c7f377e53f7558c2424ee1`）
- `extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（568,833 B・md5 `73501cc16856b42aece0d6e88252a6b1`・homologué 版）
- `opendata.agencebio.org/api/gouv/operateurs/?siret=78955881400016` → `nbTotal: 1`・numéro bio `56010`・Ecocert `FR-BIO-01`・`ARRETEE` 2025-01-18・`datePremierEngagement` 2023-08-24（**陽性対照 `82226934600018` → `nbTotal: 1`**）
- `rdap.verisign.com/com/v1/domain/dhondt-grellet.com` — registration **2018-02-04**・registrar `GMO Internet Group / Onamae.com`・NS `heteml.jp`

**🏢 機関発行者**
- `vignerons-independants-champagne.com/champagne-dhondt-grellet`（39,269 B）— 会員フィシュ。`Ferme du Moulin, Le Vieux Moulin, 51190 Flavigny`・電話・`Région viticole : La Côte des Blancs`・**失効済みドメインへの外部リンク**
- `clubtresorsdechampagne.com/le-club-tresors-de-champagne/les-vignerons-du-club/`（411,986 B）— **現行会員 26 件。`dhondt` 0 件**（陽性対照 `champagne-a-margaine` 在籍）
- `champagne.fr/fr/recherche?q=dhondt`（146,310 B）— annuaire の該当は **`Champagne Richard-Dhondt`（別法人）のみ**

**⚠️ 沈黙・不到達（絶対に「不在」と読み替えない）**
- 🔴 **TTB COLA: 陽性対照 `BOLLINGER` を含む全クエリが CAPTCHA チャレンジ本文（44–47 KB・HTTP 200）。****COLA について不在は報告しない。**CAPTCHA は回避していない。→ `CDX-234`
- 🔴 **Internet Archive: セッション後半に全リクエストが `ConnectionRefused`。**セッション前半に成功した URL による**陽性対照も失敗**。**したがって「アーカイブに無い」という主張は本書に 1 つも含まれない**（【手順 0】の 224 URL は不通化**前**の実測）。
- 🔴 **造り手の現行の署名層（✅）は 1 バイトも取得できていない。**許された 3 経路すべてを試し、① は失効ドメインに、② は ISP アドレスに、③ は日本のレジストラに至った。**ドメイン推測は行っていない。**
- ⚠️ **`dhondt-grellet.com/robots.txt` は HTTP 404（236 B）。**`CDX-45` の辞退判断は発生していない（**辞退 0 本・失われた被覆 0**）。⚠️ **`CDX-156` 型（`robots.txt` が SPA 殻を返す）でもない**——本文は Apache の既定 404 で、`User-agent:` を含まないことを確認した。
- ⚠️ **Decanter・各国輸入業者・小売のプロース（`Les Terres Fines` 等の現行キュヴェを記述する）は検索結果に多数存在するが、`feedback_official_sources_only` に従い本書は 1 語も採用していない。**キュヴェ構成に関する現行情報の不在は、**「調べられなかった」ではなく「一次で裏が取れなかった」**である。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE / RNE（dirigeants 4 名・TVA・SIRET）＋ 📄 ＋ 🏢（3 層で住所一致） | **95%** |
| Overview | 📄 2016 年の自己記述 ＋ 🏛 Agence Bio の活動地 ／ ⚠️ 面積・年産は非公表 | **70%** |
| History | 📄（1986 年永久リザーヴ・père en fils）＋ 🏛（生年・役職で整合）／ ⚠️ 2016 年以降が空白 | **60%** |
| Location | 🏛 CDC II b / II c / IV / X を本文で読了 ＋ 🏛 INSEE（陽性対照つき） | **100%** |
| Farming | 🏛 Agence Bio（期日・主体・状態すべて確定）＋ 📄 実務記述 | **90%** |
| Winemaking | 📄 2016 年は詳細 ／ 🔴 2021 年ボトルについては 0 | **50%** |
| Style | 📄 2016 年の別キュヴェのみ ／ 🔴 当該キュヴェは 0 | **35%** |
| Important Cuvées | 📄 2016 年 6 キュヴェ完全 ／ 🔴 **OBP の当該キュヴェが未特定** | **50%** |
| Staff Notes | ⚠️ must-not-say 10 項目すべてに一次の裏づけ | **95%** |
| Canonical Conflict | 🔍 3 レコード × 全技術フィールド ＋ intake 704 行の全数走査 | **100%** |
| **総合** | | **🔴 74%** |

reached_70: YES

**帯**: **Medium**。**「ソムリエが偽を言わずに本行を語れるか」という基準では YES。**格付け（🏛 法令本文）・産地・生産者の同一性・世代・有機ステータスの 5 点が一次で確定しており、**最も事故が起きやすい 3 点（オーガニック / Special Club / 公式サイト）に、実測に裏打ちされた明示的な禁止が置かれている。**
**天井の理由**: 🔴 **造り手の現行の署名層が構造的に存在しない。**ドメインは 2018 年に第三者へ移り、機関ディレクトリのリンクは失効済み、Comité Champagne の annuaire に登録が無く、直販チャネルも確認できない。**したがって 2021 年の当該ボトルそのものについては、香味も醸造も生産本数も、一次で書けることが 1 つも無い。**これは調査の不足ではなく、**証拠の側の不在として証明済みである**（brief の「sub-bar は proved unavailable なら VALID」に該当）。**Style / Winemaking / Important Cuvées の低い数値は、埋めようとして埋まらなかったのではなく、埋めれば捏造になる領域である。**

---

## Open Questions

1. 🔴🔴 **【物理ラベル課題】`'Cramant,' Grand Cru Extra Brut` 2021 の瓶の表ラベルに、実際に何と印字されているか。**判定すべきは ①`Cramant` がキュヴェ名として印字されているか、②それとも村名の表示であってキュヴェ名は別（例: lieu-dit 名）か、③`Extra Brut` の実ドザージュ、④デゴルジュマン日、⑤`Récoltant-Manipulant` の RM 番号。**この蔵は `Lieu-dit « Le Bateau »` のように区画名をキュヴェ名にする実例を持つため、どちらの可能性も生きている。**🔴 **メニューのデータだけでは分離できないため、推測せず起票する。**
2. ❓ **canonical `dhondt-grellet-sld-2016` の `Sur les Grand Monts` は実在するキュヴェか。**📄 2016 年のラインナップに無いが、2016 年ヴィンテージの発売は同サイト終了後であるため不在の証拠にならない。
3. ❓ **Dhondt-Grellet は Club Trésors de Champagne の会員だった時期があるか。**現行名簿（26 会員）には無い。**Archive 不通のため過去名簿を確認できていない。**
4. ❓ **現行の造り手の公開チャネル（ドメイン・直販）は存在するか。**許された 3 経路では導出できなかった。**次セッションでは Archive 復帰後に `vignerons-independants-champagne.com` のフィシュ旧版を辿り、リンク先が切り替わった時期を特定するのが最短。**
5. ❓ **Agence Bio の認証が 2025-01-18 に `ARRETEE` となった理由**（転換の中止か、認証機関の変更か、単なる更新漏れか）。登記は理由を述べていない。**`Ecocert` の証明書 URL は取得していない。**
6. ❓ **`Pévy`（INSEE `51429`・Massif de Saint-Thierry）の畑はいつ加わったか。**📄 2016 年の `Notre Terroir` に記載が無く、🏛 Agence Bio（2024 年更新）に `Lieux d'activité` として在る。
7. ❓ **経営面積。**造り手の公表記録が取得できず、canonical の「8 ha」「6 ha」はいずれも裏づけが取れない。
8. ❓ **📄 2016 年の自己記述における樹齢の内部不一致**（仏文 45 年 / 英文 40 年）はどちらが意図された値か。
9. ❓ **TTB COLA における本生産者のラベル登録。**陽性対照が CAPTCHA で死んだため未照会。**次セッションで陽性対照が生きていれば、Open Question 1 の一部（表ラベルの fanciful name）は COLA で解ける可能性がある。**
