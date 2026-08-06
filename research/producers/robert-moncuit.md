# Producer

> **Research Layer / status: `research_in_progress` / published: false / canonical 昇格済（既存 3 レコード）**
> 🔴 **canonical はこの生産者を 3 レコード保持している。OBP 3 行と 1:1 で対応する。**
> **928 レコードの export を機械走査し、`producer == 'Robert Moncuit'` が **3 件**（`moncuit-grands-blancs` / `moncuit-chetillons-2016` / `moncuit-chetillons-2015`）であることを実測した。
> 文字列 `moncuit` の部分一致は 4 件で、4 件目は**別生産者 `Élise Bougy` のレコード本文**（`obp_note` が「ピエール・ペテールやモンキュイと同じル・メニルの白亜」と書いている）である。生産者としての Moncuit は 1 つだけ。**
> 🔒 **canonical・`REGISTER.md`・intake のいずれも一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で、生産者が現に管理するドメインから配信されているもの** —— 🔴 **本書では 0 件。理由は下記。**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料** —— 🔴 **本書の主柱。旧公式サイト `champagnerobertmoncuit.com`（2003–2020 頃）の Internet Archive 保存版 8 点。
>    ドメインは現在この生産者の管理下にないため `✅` ではなく `📄` として扱う**
> `🏛` **公的登録簿／規制一次資料** —— **INAO / BO-AGRI 版 AOC Champagne 現行 cahier des charges（2024-01-25 homologué）**、
>    **DGFiP 由来の Etalab 版 cadastre（commune 51367 の lieux-dits）**、**geo.api.gouv.fr（INSEE コード）**、
>    **Sirene / RNE（`recherche-entreprises.api.gouv.fr`）**、**Agence Bio opendata（`opendata.agencebio.org`）**、
>    **Ecocert 認証書ディレクトリ**、**Commission Delegated Regulation (EU) 2019/33 Annex III（EUR-Lex）**、**Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-06
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— この生産者は現在ウェブサイトを持っていない。旧公式ドメインは他人の手に渡り、コンテンツファームになっている。**
> 🏛 **`champagnerobertmoncuit.com` の Verisign RDAP は `registration 2021-01-22` / NS `*.NS.CLOUDFLARE.COM`。
> しかし Internet Archive の CDX は同ドメインを **2003 年 3 月**から保存している。すなわち一度失効し、2021 年に第三者が再取得したドメインである。**
> 🔴 **現在の同ドメインの内容は、`SodaStream`・`ヨーグルトメーカー SEB`・`Nintendo Switch の料理ゲーム`・`2025 年フランス人が選ぶピザ` といった
> フランス語の料理／キッチン家電アフィリエイト記事である。HTML 全文に `Moncuit` は **0 回**、`Mesnil` は **0 回**しか出現しない。**
> 🔴 **⚠️ Falstaff など複数の第三者媒体が、いまだにこのドメインを「Robert Moncuit の公式サイト」として掲載している。生産者情報として使ってはならない。**
> → **本調査は Bank したトラップ ①（サブドメイン／ドメインが生産者著作とは限らない）が、`e-shop.` のような接頭辞なしに、
> ドメインそのものの所有権移転という形で起きた事例である。** → §Sources・§Canonical Conflict ⑥
>
> 🔴 **本ドシエ最大の収穫 ② —— `Champagne Robert Moncuit` は同じマルヌ県に 2 つ実在する。同名の別生産者である。**
> 🏛 **① `CHAMPAGNE ROBERT MONCUIT (SCEV)` —— SIREN `437740350`、`2 place de la Gare, 51190 Le Mesnil-sur-Oger`、gérant `Pierre AMILLET`。**← **OBP 3 行の生産者**
> 🏛 **② `EARL DU PETIT ORME` —— SIREN `400594313`、`26 rue du Petit Orme, 51130 Bergères-lès-Vertus`。
> `champagne-robert-moncuit.com` を運営し、mentions légales に「Ce site est édité par : earl du petit orme … SIREN : 400 594 313」と明記。
> 「bouteilles personnalisées（名入れボトル）」を主商材とする別の家族経営体である。**
> 🔴 🏛 **決定的な識別子：Bergères-lès-Vertus は CDC 上 **premier cru のみ**の commune であり、grand cru を名乗れない。
> Le Mesnil-sur-Oger は grand cru commune である。**
> → 🔴 **`champagne-robert-moncuit.com` を Le Mesnil の蔵の資料として使ってはならない。** → §Sources
>
> 🔴 **本ドシエ最大の収穫 ③ —— 有機認証は「無い」のではなく「あった」。輸入元の記述は 🏛 登録簿と食い違う。**
> ⚠️ **米国輸入元 Grand Cru Selections は「aligns with organic principles, **even though the estate is not formally certified**」と書いている。**
> 🏛 🔴 **しかし Agence Bio の opendata は、SIRET `43774035000016` に対し `nbTotal: 1` を返す。
> `numeroBio 6858` ／ 認証機関 `Ecocert France`（`FR-BIO-01`）／ **`datePremierEngagement: 2011-06-13`** ／
> 生産物 `Raisin de cuve` の 2024 年基準年 état に `C2` `C3` `AB` ／ 
> 🔴 **`etatCertification: "ARRETEE"`・`dateArret: 2025-03-02`**。**
> 🔴 **つまり「2011 年 6 月に有機に初エンゲージし、2025 年 3 月 2 日に認証が停止した」。輸入元の「未認証」は現在形としては結果的に正しいが、**沿革としては誤り**である。**
> 🔴 **そして 2015・2016 ヴィンテージは `datePremierEngagement` より後である。** → §Farming で射程を厳密に切り分ける。
>
> 🔴 **本ドシエ最大の収穫 ④ —— canonical の 3 レコードの本文は、生産者ではなく**米国輸入元の英文**から書かれている。**
> 🔴 **canonical の `winemaking` / `terroir` / `tags` に現れる「350L オーク樽」「完全マロラクティック」「無濾過」「80% Le Mesnil / 20% Oger」
> 「5 区画・2ha・1951–1987 年植栽」「Organic-leaning」は、**すべて Grand Cru Selections の生産者頁の英文と逐語レベルで対応する**。**
> 🔴 **一方、生産者自身が書いた（旧公式サイトの）記述は「**cuves inox thermo-régulées**（ステンレス恒温タンク）」であり、樽の記載は一切無い。**
> → 🔴 **canonical は「生産者が言ったこと」ではなく「輸入元が言ったこと」を格納している。**両者は矛盾こそしないが、**層が違う**。→ §Canonical Conflict ①②
>
> ⚠️ **調査上の制約 —— 現行キュヴェ（`Les Grands Blancs` / `Les Chétillons`）の生産者著作資料を 1 点も取得できていない。**
> 🔴 **旧公式サイトのラインナップは `Cuvée Réserve Brut` / `Cuvée Réserve Extra Brut` / `Grande Cuvée` / `Millésime` / `Étiquettes personnalisées` であり、
> `Les Grands Blancs` も `Les Chétillons` も**一度も現れない**。両名は蔵の web 撤退後（Pierre Amillet 体制の再編後）の名称である。**
> 🏛 **蔵が 2020-11-12 に取得した `robertmoncuit.com`（OVH、Google Workspace の MX あり）は、443 番ポートが `Connection refused` で
> ウェブサイトを提供していない。Internet Archive にも OVH の初期パーキング頁しか残っていない。メール専用ドメインである。**
> → 🔴 **したがって `Les Grands Blancs` / `Les Chétillons` の dosage・デゴルジュマン日・base vintage・生産本数は、生産者著作資料としては存在しない。**
> → **本書はこれらを輸入元記述として `⚠️` で記録し、事実として断定しない。**

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Robert Moncuit`** |
| **Canonical Name** | 🔍 **`Robert Moncuit`**（canonical 3 レコードの `producer` 値。完全一致） |
| 🔴 **法人名** | 🏛 🔴 **`CHAMPAGNE ROBERT MONCUIT`（SCEV）**<br>🏛 **SIREN `437740350` ／ 本社 SIRET `43774035000016` ／ 所在 `2 PLACE DE LA GARE, 51190 LE MESNIL-SUR-OGER`**<br>🏛 **法形態コード `6597`（société civile d'exploitation agricole 系）／ NAF `01.21Z`（Culture de la vigne）／ 設立 `2001-04-01` ／ 現況 `A`（活動中）** |
| 🔴 **経営者（登録簿）** | 🏛 🔴 **`AMILLET, PIERRE` —— Gérant et associé indéfiniment responsable**<br>🏛 **`AMILLET (MONCUIT), FRANCOISE THERESE ANDREE` —— Associé indéfiniment responsable**<br>📄 **蔵自身の記述とも一致：「Aujourd'hui son petit-fils **Pierre Amillet** travaille et commercialise la totalité de la récolte en tant que **Récoltant Manipulant**」** |
| ⚠️ **Maud Amillet** | ⚠️ **輸入元は「alongside his wife, Maud」と書くが、🏛 登録簿の dirigeants には現れない。本書は「登録上の役員ではない」とだけ記録する** |
| 🏛 **旧・個人事業体** | 🏛 **`ROBERT MONCUIT`（個人）SIREN `302869284`、同一住所 `2 PLACE DE LA GARE`、現況 `C`（廃止）。<br>`INDIVISION MONCUIT THERESE` SIREN `345247688`、`2 PL DE LA GARE`、現況 `C`。<br>`FRANCOISE AMILLET (MONCUIT)` SIREN `383966199`、`PLACE DE LA GARE`、NAF `01.21Z`、1991-11-25 設立、現況 `A`**<br>🔴 **世代交代が登録簿上でも追える稀な例である** |
| 🔴 ⚠️ **同名の別生産者** | 🔴 🏛 **`EARL DU PETIT ORME` —— SIREN `400594313`、`26 RUE DU PETIT ORME, 51130 BERGERES-LES-VERTUS`、NAF `01.21Z`、1995-04-01 設立。<br>ブランド名として `Champagne Robert Moncuit` を用い、`champagne-robert-moncuit.com` を運営している。**<br>🔴 **別法人・別 commune・別 cru 格（Bergères-lès-Vertus は 🏛 CDC 上 premier cru のみ）。混同禁止** |
| 🔴 ⚠️ **同姓の別生産者（Le Mesnil 内）** | 🔴 🏛 **`CHAMPAGNE PIERRE MONCUIT`（SAS）SIREN `324417922`、`11 rue Persault-Maheu, 51190 Le Mesnil-sur-Oger`、DG `Nicole Moncuit` / `Valérie Charpentier`。<br>関連会社に `SARL PIERRE MONCUIT FILLES ET FILS`・`GFA DU MONT NOTRE DAME`・`MC PARTICIPATIONS`・`SCI LE HAUT BUISSON`。**<br>🔴 **さらに 🏛 `SCI LES CHETILLONS`（SIREN `321102584`、同 11 rue Persault-Maheu、associé に `CHAMPAGNE PIERRE MONCUIT`）と<br>🏛 `LES LONGUES ROIES`（SIREN `494041791`、同上）という、**Le Mesnil の lieu-dit 名を冠した土地保有会社が Pierre Moncuit 側に存在する**。**<br>🔴 ⚠️ **`SCI LES CHETILLONS` は Pierre Moncuit の関係会社であって Robert Moncuit のものではない。**<br>**「Chétillons という名の会社があるからその区画は誰それのもの」という推論は成立しない。lieu-dit は複数の所有者に分割されている** → §Important Cuvées |
| 🏛 **有機オペレーター番号** | 🏛 **`numeroBio 6858`（Agence Bio）。登録名 `CHAMPAGNE ROBERT MONCUIT AMILLET Pierre`、gérant `Pierre AMILLET`、`dateMaj 2025-02-03`** |
| 🔴 **連絡先** | 📄 **旧公式サイト：`Champagne Robert MONCUIT, 2 place de la gare, 51190 Le Mesnil-Sur-Oger / Tél 03.26.57.52.71 / Fax 03.26.57.74.14`**<br>🏛 **Agence Bio 登録：`0685203120` ／ `info@robertmoncuit.com`**<br>🏛 **`robertmoncuit.com` は 2020-11-12 登録（OVH）。A レコード `213.186.33.5`、MX は Google Workspace。443 は `Connection refused` ＝ **ウェブサイトは存在しない。メール専用**** |
| 🔴 **ウェブサイト** | 🔴 **無し（2026-08-06 時点）。**旧 `champagnerobertmoncuit.com` は第三者に渡りコンテンツファーム化。`champagne-robert-moncuit.com` は**別法人**。`robertmoncuit.com` は非公開 |
| **Aliases** | 🔍 `Robert Moncuit`（OBP・canonical）／🏛 `CHAMPAGNE ROBERT MONCUIT`（Sirene・Agence Bio）／📄 `Champagne Robert MONCUIT`（旧公式）<br>⚠️ 🔴 **`Robert Moncuit` 単独は Bergères-lès-Vertus の別法人とも衝突する。commune を添えずに一意にならない** |
| 🔴 **canonical id** | 🔍 **`moncuit-grands-blancs` / `moncuit-chetillons-2016` / `moncuit-chetillons-2015`（3 件）** |

---

## Overview

📄 🔴 **フランス、シャンパーニュ地方コート・デ・ブラン、グラン・クリュ村ル・メニル＝シュル＝オジェ。シャルドネ単一品種の Blanc de Blancs だけを造る小規模な récoltant-manipulant（自作自醸の生産者）である。**

📄 **蔵自身の言葉（旧公式サイト・歴史頁）：**
「**C'est en 1889 que le grand-père de Robert Moncuit constitue le vignoble. En 1928 Robert Moncuit, la troisième génération déjà passionnée de vin, réalise sa première cuvée issue uniquement de chardonnay du Mesnil-sur-Oger Grand Cru. Aujourd'hui son petit-fils Pierre Amillet travaille et commercialise la totalité de la récolte en tant que Récoltant Manipulant dans le monde entier.**」

📄 **蔵自身のトップ頁（2018 年保存版）：**
「**C'est au Mesnil sur Oger, l'un des plus prestigieux Grand Crus de champagne, que notre vignoble est ancré depuis 1889. Récoltant Manipulant depuis toujours…**」

📄 🔴 **規模の自己申告：「**Maison familiale, située au Mesnil sur Oger dans la Marne (51), au cœur de la Côte des Blancs, qui exploite **8 hectares de vignes en mono cépage Chardonnay Blanc de Blancs classé grand cru 100%**.**」（2012 年保存版トップ頁）**
⚠️ 🔴 **輸入元は「8 ha in Le Mesnil-sur-Oger and 2 ha in Oger」＝計 10 ha と書く。**
**蔵自身の記述は「8 ha」であり Oger に言及しない。**⚠️ **どちらも grand cru commune なので「100% grand cru」という主張は両立するが、面積と村構成は確定していない。** → §Location

🔍 **THÉSEUS における状態は「3 行に対して 3 レコード」。gap でも欠落でもない。問題は**中身の出所**である。** → §Canonical Conflict

---

## History

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1889** | 🔴 **Robert Moncuit の祖父が Le Mesnil-sur-Oger に畑を構える（vignoble を constituer）。** | 📄 **旧公式サイト「Historique」**<br>⚠️ **輸入元は創業者を `Alex Moncuit` と名指しするが、蔵自身は「le grand-père de Robert Moncuit」としか書いていない。**本書は名を断定しない |
| 🔴 **1928** | 🔴 **3 代目 Robert Moncuit が、Le Mesnil-sur-Oger Grand Cru のシャルドネのみによる最初のキュヴェを造る。**（＝自家元詰めの起点） | 📄 **同上** |
| **1987** | ⚠️ **娘 Françoise に継承（輸入元の記述）。** | ⚠️ **輸入元 Grand Cru Selections。蔵自身の資料には無い**<br>🏛 **傍証：`FRANCOISE AMILLET (MONCUIT)`（SIREN `383966199`, NAF `01.21Z`）の登録は **1991-11-25** である。年が一致しない** |
| 🔴 **2000** | 🔴 **孫の `Pierre Amillet` が継承。** | ⚠️ **輸入元。**🏛 **傍証：現行法人 `CHAMPAGNE ROBERT MONCUIT (SCEV)` の Sirene 上の設立日は **2001-04-01** である。**<br>→ ⚠️ **「2000 年に継承／2001 年に SCEV を設立」と読めば矛盾しないが、本書は 2000 年を断定しない** |
| 🔴 **2008** | 🔴 **`Les Chétillons` の初ヴィンテージ。**⚠️ **「2008 年以降毎年生産（ただし 2009–2011 を除く）」** | ⚠️ **輸入元のみ。生産者著作の裏づけ無し** |
| 🔴 🏛 **2011-06-13** | 🔴 🏛 **有機（AB）への **premier engagement**。** | 🏛 **Agence Bio opendata `datePremierEngagement`** |
| ⚠️ **2019** | ⚠️ **`Les Grands Blancs`・`Réserve Perpétuelle`・`Les Chétillons` が「2019 base 以降ゼロ・ドザージュ」になったとされる。** | ⚠️ **輸入元のみ。**🔴 **これは OBP の 2015・2016 に対して決定的な意味を持つ** → §Important Cuvées |
| 🏛 **2020-11-12** | 🏛 **`robertmoncuit.com` を登録（OVH）。** | 🏛 **Verisign RDAP** |
| 🔴 **〜2020 頃** | 🔴 **旧公式サイト `champagnerobertmoncuit.com` の更新が止まる。** | 📄 🏛 **Internet Archive CDX（生産者コンテンツの最終期は 2018–2020、2021-04 の保存版は既に無関係な「classements/」等）** |
| 🔴 **2021-01-22** | 🔴 **`champagnerobertmoncuit.com` が第三者に再登録され、料理・キッチン家電のアフィリエイトサイトに変わる。** | 🏛 **Verisign RDAP `registration 2021-01-22` ＋ 現サイト実測** |
| 🔴 🏛 **2025-03-02** | 🔴 🏛 **Ecocert 認証が `ARRETEE`（停止）。** | 🏛 **Agence Bio `certificats[0].dateArret`。同 `url` の Ecocert 証書頁は現在 `404`（＝失効と整合）** |

---

## Location

| | |
|---|---|
| **Country / Region** | **France / Champagne（Marne, 51）** |
| 🔴 **Commune** | 🏛 🔴 **`Le Mesnil-sur-Oger` —— INSEE `51367`（geo.api.gouv.fr で機械確認）** |
| 🔴 🏛 **`Grand Cru` の法的根拠** | 🔴 🏛 **AOC Champagne cahier des charges（**arrêté du 25 janvier 2024**、JORF 2024-01-28 公示、BO MASA 2024-02-22）Chapitre Ier, II-b：**<br>「**En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions “ grand cru “ et “ premier cru “ pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.**」<br>🔴 **すなわち Champagne の `grand cru` は ①**commune 単位**であり ②**「appellation 名を補完する mention」**であって ③根拠は**「usages locaux, loyaux et constants（地方の恒常的慣行）」**である。**<br>🔴 **ブルゴーニュのような区画（climat）単位の格付けではない。畑ではなく村に付く。**<br>🔴 **`Le Mesnil-sur-Oger` は 17 の grand cru commune の 1 つとして明記されている。`Oger` も同じ 17 に含まれる。**<br>→ 🔴 **canonical の `Grand Cru` 表記および OBP 印字の `Grand Cru` は **法的に正しい**。** |
| 🔴 🏛 **`Grand Cru` をラベルに書く条件** | 🔴 🏛 **同 CDC Chapitre Ier, IX（Étiquetage）b：**「**L'étiquetage … peut préciser le nom des seules unités géographiques plus petites suivantes … - un lieu-dit cadastré ; - une commune. … Tous les raisins mis en œuvre pour l'élaboration des vins de base sont des raisins provenant de la commune ou du lieu-dit considéré. Le nom de la commune peut être associé à « Premier Cru » et « Grand Cru » dans les conditions fixées au Chapitre Ier, II…**」<br>🔴 **重要：`Grand Cru` は**commune 名に随伴する**mention である。「Grand Cru」を単独で名乗る場合も、根拠は commune である** |
| 🔴 🏛 **`Bergères-lès-Vertus`（同名の別蔵）** | 🔴 🏛 **同 CDC II-c の **premier cru のみ**の commune 一覧に含まれる。grand cru 一覧には無い。**<br>→ 🔴 **2 つの `Champagne Robert Moncuit` を法的に切り分ける最も硬い指標である** |
| 🔴 **畑の規模** | ⚠️ 🔴 **確定していない。**<br>📄 **蔵自身（2012）：「8 hectares de vignes en mono cépage Chardonnay Blanc de Blancs classé grand cru 100%」**<br>⚠️ **輸入元：「8 ha in Le Mesnil-sur-Oger and 2 ha in Oger」（計 10 ha）**<br>🔴 **本書は「少なくとも 8 ha、Le Mesnil を中核とする。Oger 分は未確認」と言う** |
| 📄 **畑の集中度** | 📄 🔴 **「**le pressurage est effectué le plus proche possible du lieu de cueillette (**toutes nos vignes se situent à moins de 5 km**)**」——全区画が圧搾所から 5 km 以内。**Le Mesnil / Oger は隣接村であり、この記述と矛盾しない** |

### 🏛 🔴 Le Mesnil-sur-Oger の lieux-dits（**DGFiP 由来 Etalab 版 cadastre を機械列挙。commune 51367、79 件**）

🔴 **輸入元が挙げる Moncuit の区画名は、すべて cadastre 上に実在した。**

| 輸入元の呼称 | 🏛 cadastre 上の名称 | 判定 |
|---|---|---|
| 🔴 **`Les Chétillons`** | 🔴 🏛 **`CHÉTILLON` と `CHETILLON DE HAUT` の 2 件**（**いずれも単数形**） | 🔴 **実在する。ただし cadastre の綴りは単数 `CHÉTILLON`。商業上の複数形 `Les Chétillons` と一致しない** |
| **`Les Coullemets`** | 🏛 **`LES COULLEMETS DU MIDI` / `LES COULLEMETS DU NORD` / `L'EMETS LES COULLEMETS`** | **実在する** |
| **`Les Louvières`** | 🏛 **`LES LOUVIÈRES`** | **完全一致** |
| **`Aillerand`** | 🏛 **`AILLERAND`**（他に `AU-DESSUS D'AILLERAND AU MIDI` / `AU-DESSUS D'AILLERAND AU NORD`） | **完全一致** |

🔴 **同 79 件には `LES LONGUES ROIES` も含まれる —— 🏛 Pierre Moncuit 側の土地保有会社 `LES LONGUES ROIES`（SIREN `494041791`）の社名と一致する。**
🔴 **すなわち Le Mesnil では「lieu-dit 名を冠した SCI / 保有会社」が複数の家によって作られている。会社名から区画の帰属を推論してはならない。**

❓ **未取得**: 区画ごとの面積・所有関係を示す 🏛 一次文書（cadastre の parcelle 単位の所有者情報は公開 API では提供されない）。
土壌分析値、標高、向き（輸入元は「southeast slopes」と書くが生産者著作の裏づけ無し）。

---

## Farming

### 🔴 📄 生産者自身の記述（旧公式サイト「Historique」・逐語）

📄 🔴 「**Suivant les pas de son grand-père, Pierre prend alors soin à son tour de préserver ce terroir pour lui donner une vraie identité. **Désherbant exclu totalement au profit d'un labour** qui favorise l'enracinement et la vie microbienne des sols. Au fur et à mesure des années, le vignoble est passé en **viticulture propre et durable**, de moins en moins d'intrants chimiques sont utilisés, **sans d'insecticides**, un retour aux sources afin d'avoir un sol vivant. **Les vendanges sont manuelles**, nous récoltons des raisins naturellement mûrs et sains **pour éviter de chaptaliser** (ajout de sucre). **Chaque parcelle est pressurée séparément** pour orienter un futur assemblage pour nos différentes cuvées.**」

📄 **要点（蔵自身の言葉として言ってよいこと）:**
- **除草剤は完全排除（`désherbant exclu totalement`）、代わりに耕起（labour）**
- **殺虫剤なし（`sans d'insecticides`）**、化学的投入資材は漸減
- **収穫は手摘み**（🏛 CDC もシャンパーニュでは機械収穫を禁じている）
- **補糖（chaptalisation）を避けるために、自然に熟した健全な果実を穫る**
- **区画ごとに別々に圧搾**

⚠️ 🔴 **ただしこれは 2012–2018 年頃の記述である。現在の栽培の記述を生産者著作で持っていない。**

### 🔴 🏛 有機認証 —— **登録簿で決着した。輸入元の記述は誤り**

⚠️ **輸入元 Grand Cru Selections（2026 年時点）:「aligns with organic principles, **even though the estate is not formally certified**」**

🏛 🔴 **Agence Bio opendata（`opendata.agencebio.org/api/gouv/operateurs/`、`?siret=43774035000016&nb=100&debut=0`、ブラウザ UA 付き）の実測値:**

| 項目 | 値 |
|---|---|
| **`nbTotal`** | 🔴 **`1`** |
| **`raisonSociale`** | **`CHAMPAGNE ROBERT MONCUIT`** |
| **`denominationcourante`** | **`CHAMPAGNE ROBERT MONCUIT AMILLET Pierre`** |
| **`numeroBio`** | 🔴 **`6858`** |
| **`gerant`** | **`Pierre AMILLET`** |
| **`codeNAF`** | **`01.21Z`** |
| **住所** | **`2 PL DE LA GARE, 51190 LE MESNIL-SUR-OGER`（`codeCommune 51367`）** |
| **`productions`** | **`Raisin de cuve`（code `01.21.12`）／ `anneeReferenceControle 2024` の état に `C2`・`C3`・`AB` の 3 つ** |
| **`activites`** | **`Production`** |
| 🔴 **`certificats[0]`** | 🔴 **`numeroControleEu: FR-BIO-01` ／ `organisme: Ecocert France` ／ **`etatCertification: ARRETEE`** ／ **`dateArret: 2025-03-02`** ／ `dateEngagement: 2022-01-17` ／ `dateNotification: 2020-01-17`** |
| 🔴 **`datePremierEngagement`** | 🔴 **`2011-06-13`** |
| **`dateMaj`** | **`2025-02-03`** |

🏛 **クエリ健全性の確認（positive control）:**
- 🔴 **対象クエリ自体が `nbTotal: 1` を返している（＝陽性）。「0 が返ったので未認証」という偽陰性の危険は本件では発生していない。**
- 🏛 **さらに `?departements=51&nb=100&debut=0` を実行し、`nbTotal: 1334`・`items` 100 件・`datePremierEngagement` が各件に実値で入ることを確認した（例：`2020-10-15` / `2008-05-08` / `2017-08-28`）。エンドポイントは正常に稼働している。**
- 🏛 **`nb=100` と `debut` のページング、およびブラウザ UA の付与という既知の 3 条件をすべて満たして実行している。**
- 🏛 **`dateEngagement` が `null` になる既知の癖は本件では発生せず（`2022-01-17` が入っている）、`datePremierEngagement` も別に取得できた。**

🏛 **証書本体の照合:** **Agence Bio が返す Ecocert 証書 URL（`certificat.ecocert.com/entreprise/ED6323CF-…`）は `404`「La page que vous recherchez n'existe pas」を返す。**
🔴 **これは `etatCertification: ARRETEE` と整合する（失効した証書は公開ディレクトリから消える）。ゲートではなく、失効の裏づけである。**

### 🔴 2015・2016 ヴィンテージへの射程 —— **ここを厳密に切る**

🔴 **言ってよいこと：**
- 🏛 **「この蔵は 2011 年 6 月 13 日に有機（AB）に初エンゲージしている」**
- 🏛 **「2024 年基準年の時点で、ブドウ（raisin de cuve）に `AB` の état が付与されている」**
- 🏛 **「Ecocert（FR-BIO-01）による認証は 2025 年 3 月 2 日に停止した」**
- 📄 **「蔵自身は除草剤ゼロ・殺虫剤なし・耕起・手摘みを 2012 年時点で公言している」**

⚠️ 🔴 **言ってはいけないこと：**
- ⚠️ 🔴 **「2015 年・2016 年収穫のブドウは有機認証だった」。**
  **`datePremierEngagement` 2011-06-13 は 2015/2016 に**先行する**が、Agence Bio のこのエンドポイントが返す état de production は `anneeReferenceControle 2024` のものだけである。
  2015/2016 の収穫年に `AB` だったか `C2/C3`（転換中）だったかを示す一次文書を本調査は持たない。**
- ⚠️ 🔴 **「現在も有機認証である」。** **2025-03-02 に停止している。**
- ⚠️ **「未認証の蔵である」（輸入元の記述）。** **沿革として誤り。**

🔴 **ヴィンテージ別に製品を列挙する EU 2018/848 証書（Ecocert / TRACES-NT 経路）の取得を試みたが、
Agence Bio が指す Ecocert 証書 URL が失効により `404` であり、この経路は本件では閉じている。**
🔴 **すなわち Gonon で成功した「証書が製品をヴィンテージ単位で列挙する」ルートは、本生産者では**認証停止のために使えない**。** → Open Questions 3

### Biodynamic

🔴 **生産者著作・🏛 登録簿・輸入元のいずれにも `biodynamie` / `Demeter` / `biodynamic` の語は 1 件も現れなかった。**
→ **ビオディナミは主張しない。**

---

## Winemaking

### 🔴 📄 生産者自身の記述（旧公式サイト「L'élaboration」・逐語要点）

📄 **収穫・圧搾**
- 「**La vendange champenoise a généralement lieu fin septembre, début octobre. Suivant les années, l'INAO fixe le nombre de kilos de raisin à l'hectare ayant droit à l'appellation. En Champagne les vendanges sont obligatoirement manuelles car la machine est interdite.**」
- 「**Une fois le raisin coupé, il est acheminé directement vers le pressoir dans de petites caisses (maximum 45 kilos)…**」
- 🔴 「**Le pressurage est effectué le plus proche possible du lieu de cueillette (toutes nos vignes se situent à moins de 5 km) … le raisin arrive à la pesée où nous allons regrouper **4000 kilos** de raisin pour les pressurer et en extraire : **2050 litres de jus de cuvée, 500 litres de jus de taille**.**」

📄 **一次発酵**
- 「**Le jus est réceptionné en cuve de débourbage (décantation) … Cette opération dure **12 heures**.**」
- 🔴 「**nous lançons la première fermentation, la fermentation alcoolique. Ce procédé qui a pour durée **6 jours**, consiste à transformer les sucres en alcool grâce à l'action de levures ainsi qu'un suivi des **températures de 18 à 20°c** (nous sommes muni de **cuve thermo-régulée**).**」

📄 🔴 **アッサンブラージュの思想（本蔵の核心）**
🔴 「**Dans la plupart des maisons de champagne, l'assemblage a lieu entre les 3 différents cépages champenois (pinot noir, pinot meunier, chardonnay). **Dans notre propriété, l'assemblage a lieu entre différentes années et non différents cépages**, car le vignoble de la Côte des Blancs ne possède que du chardonnay…**」
→ 🔴 **「品種を混ぜないので、代わりに年を混ぜる」。これは卓上でそのまま使える、蔵自身の言葉である。**

### 🔴 📄 旧ラインナップの技術仕様（**蔵自身が公表していた数値**）

| キュヴェ（旧名） | 📄 蔵自身の記述 |
|---|---|
| 🔴 **`Cuvée Réserve Brut`** | **「Élaborée exclusivement à partir de Grand Cru 100% Chardonnay du Mesnil sur Oger, ce breuvage est un **assemblage de deux années de réserve**, avec un **dosage de 12 g/l**, vinifiée en **cuves inox thermo-régulées**. … atteint sa maturité dans nos caves pendant **2 à 3 années minimum, sur lies**.」**<br>**ハーフ／マグナム／ジェロボアム、および demi-sec 版あり** |
| 🔴 **`Cuvée Réserve Extra Brut`** | 🔴 **「… cette cuvée moins sucrée que la Cuvée Réserve Brut, avec un **dosage de 4 g/l**, est un **assemblage de deux années de réserve plus anciennes** que la Cuvée Réserve Brut. Vinifié en **cuves inox thermo-régulées**, notre Extra-Brut atteint sa maturité dans nos caves pendant **3 à 4 années minimum, sur lies**.」**<br>**マグナムあり。テイスティング：「notes florales légèrement marquées, marie finesse et nervosité」** |
| 🔴 **`Grande Cuvée`** | 🔴 **「Fruit d'une sélection de **vieilles vignes (de plus de 40 ans)** issues du terroir Grand Cru 100% Chardonnay du Mesnil sur Oger. Vinifié en **cuves inox thermo-régulées**, notre millésime atteint sa maturité dans nos caves pendant **4 à 5 années minimum, sur lies**. Un **dosage de 8 g/l** est apporté…」** |

🔴 ⚠️ **決定的な観察：蔵自身の資料には「樽（fût / barrique / 350 litres）」の語が 1 度も現れない。すべて `cuves inox thermo-régulées` である。**
⚠️ **一方、輸入元と canonical は「350L オーク樽で発酵」を全キュヴェの前提として書いている。**
🔴 **本書はこれを「矛盾」ではなく「**時期が違う**」と扱う。旧サイトはステンレス期、輸入元の記述は現行（Pierre Amillet の再編後）の記述である可能性が高い。
だが、**その移行を記録した生産者著作の資料を本調査は 1 点も持たない**。** → §Canonical Conflict ①・Open Questions 4

### ⚠️ 現行キュヴェの仕込み（**輸入元のみ。生産者著作なし**）

⚠️ **Grand Cru Selections の記述（第三者）:「Almost all of the wines are fermented and raised in a combination of tank and oak, the goal being contact with the lees … **The malos happen naturally and they don't filter or chaptalize.**」**
⚠️ **`Les Grands Blancs`：350L オーク樽で一次発酵、完全マロラクティック、`without racking, fining, or filtration`、細かい澱の上で 10 か月、瓶内最低 36 か月、2 ヴィンテージ構成（base 80% / reserve 20%）、**2019 base 以降ゼロ・ドザージュ**。**
⚠️ **`Les Chétillons`：野生酵母・350L オーク樽、完全マロラクティック、**収穫翌年の夏に瓶詰**、補糖・濾過なし、リリース前最低 5 年熟成、**2008 年から毎年（2009–2011 を除く）**、**2019 base 以降ゼロ・ドザージュ**。**
🔴 **本書はこれらを事実として断定しない。ただし「2019 base 以降ゼロ・ドザージュ」という一文は、OBP の 2015・2016 に対して強い含意を持つ。** → §Important Cuvées

---

## Style

### 📄 蔵自身のテイスティング記述（旧ラインナップ・逐語）

| キュヴェ | 📄 蔵の言葉 |
|---|---|
| **`Cuvée Réserve Brut`** | 「**Nos vignes ancrées sur un terroir calcaire nous dévoilent toute la finesse et une impressionnante minéralité avec des notes d'agrumes et d'amande en parfaite harmonie.**」／**「très apprécié à l'apéritif et s'accorde à merveille avec des fruits de mer ou du saumon fumé」** |
| 🔴 **`Cuvée Réserve Extra Brut`** | 🔴 「**Naturel parce que peu dosé en sucre, cette cuvée de réserve est d'une grande pureté dont l'acidité s'est fondue avec l'âge. Il révèle des notes florales légèrement marquées, marie finesse et nervosité. Un champagne de connaisseurs qui sera apprécié tant à l'apéritif que sur des crustacés, caviar ou sushi.**」 |
| **`Grande Cuvée`** | 「**Sa robe d'un or intense s'illumine avec beaucoup de rayonnement aux senteurs d'amande, de noisette, de miel et de pain grillé. La finale est dotée d'espiègles effluves de fruits confits, dignes des plus Grand Blanc de Blancs.**」／**「entre amis à l'apéritif et accompagnera admirablement un duo de foie gras」** |

🔴 **スタイルの骨格（蔵自身の語彙で言えること）:**
- 🔴 **`terroir calcaire`（白亜質）に根ざした `minéralité` と `finesse` —— 蔵自身が最初に挙げる 2 語である。**
- 🔴 **`agrumes`（柑橘）と `amande`（アーモンド）が若いキュヴェの核。熟成すると `noisette` `miel` `pain grillé` `fruits confits` に移る。**
- 🔴 **低ドザージュを「naturel（自然）」「pureté（純度）」「acidité fondue avec l'âge（年月で融けた酸）」という言葉で説明している。**
- 🔴 **合わせ方も蔵自身が書いている：Extra Brut は `crustacés, caviar ou sushi`。**🔴 **蔵が自分で寿司を挙げている点は卓上で強い。**

⚠️ 🔴 **2015・2016 のヴィンテージ・キャラクター（年の性格）についての生産者著作の記述は 1 件も存在しない。**
→ **「2015 は温暖で豊潤、2016 は精密」といった年評は、canonical にはあるが**出所が生産者ではない**。卓上で「造り手はこう言っています」とは言えない。** → §Staff Notes

---

## Important Cuvées

### 🔴 論点 A —— `Grand Cru` / `Extra Brut` は法定用語か、キュヴェ名か

| 語 | 判定 |
|---|---|
| 🔴 **`Grand Cru`** | 🔴 🏛 **法定の mention（commune 単位）。AOC Champagne CDC Chap. Ier II-b。`Le Mesnil-sur-Oger` は 17 grand cru commune の 1 つ。**<br>🔴 **キュヴェ名ではない。**OBP の `_parts` が `rank: Grand Cru` として分離しているのは**正しい** |
| 🔴 **`Extra Brut`** | 🔴 🏛 **法定の糖分カテゴリー。**Commission Delegated Regulation (EU) 2019/33 **Annex III Part A**：<br>**「`extra brut`, extra herb, ekstra briutas … — **If its sugar content is between 0 and 6 grams per litre.**」**<br>**（比較：`brut nature`／`pas dosé`／`dosage zéro` = **3 g/L 未満、かつ二次発酵後に糖を一切添加していないもの**に限る。`brut` = 12 g/L 未満）**<br>🔴 **キュヴェ名ではない。**OBP が `printed_rest: Grand Cru Extra Brut` として分離しているのは**正しい**<br>🔴 **`Dom Pérignon` の教訓（カテゴリー語をキュヴェ名にしない）は、本 3 行では**メニュー側が既に正しく処理している** |
| 🔴 **`Les Grands Blancs` / `Les Chétillons`** | 🔴 **これがキュヴェ名（`label`）である。OBP の `_parts.label` の割り当ては 3 行とも正しい** |

🔴 **結論：OBP メニューの構造解析（`label` / `printed_rest` / `rank` / `style`）は 3 行とも正しい。ここに欠陥は無い。**

### 🔴 論点 B —— `Les Chétillons` とは何か

| 検証 | 結果 |
|---|---|
| 🔴 🏛 **CDC は lieu-dit をラベルに認めるか** | 🔴 **認める。**CDC Chap. Ier IX-b：「**L'étiquetage … peut préciser le nom des seules unités géographiques plus petites suivantes … **- un lieu-dit cadastré ; - une commune**.**」<br>🔴 **条件：①**cadastre に登録された lieu-dit** であること ②**déclaration de récolte に当該 lieu-dit を記載**すること ③**ベースワインに用いる全ブドウが当該 lieu-dit 産**であること ④**文字サイズが AOC 名の文字サイズを超えない**こと |
| 🔴 🏛 **`Les Chétillons` は cadastre に実在するか** | 🔴 **実在する。ただし綴りが違う。**<br>🏛 **commune 51367 の lieux-dits 79 件を機械列挙し、`CHÉTILLON`（単数）と `CHETILLON DE HAUT` の 2 件を確認した。**<br>⚠️ 🔴 **複数形 `Les Chétillons` そのものは cadastre に無い。**<br>🔴 **これは矛盾とは限らない：`CHÉTILLON` と `CHETILLON DE HAUT` という複数の cadastral 単位にまたがるからこそ商業上は複数形で呼ぶ、という読み方が自然である。輸入元も「**five parcels totaling 2 hectares**」と書く。**<br>⚠️ **だが本書はこの読みを**断定しない**。ラベル実物と déclaration de récolte を見ていない |
| 🔴 **Robert Moncuit 自身の holding か** | ⚠️ 🔴 **生産者著作の裏づけは無い。**輸入元は「**a parcel that has been in Pierre's family for over 70 years**」「**five parcels totaling 2 hectares on the southeast slopes**」「**planted between 1951 and 1987**」と書く<br>🔴 🏛 **重要な反証チェック：`SCI LES CHETILLONS`（SIREN `321102584`）は **Pierre Moncuit** 側の土地保有会社である（associé に `CHAMPAGNE PIERRE MONCUIT`、gérant `Nicole Moncuit` / `Valérie Charpentier`、所在 `11 rue Persault-Maheu`）。**<br>🔴 **したがって「Chétillons ＝ Robert Moncuit の単独所有」ではありえない。lieu-dit は複数の家に分割されている** |
| 🔴 ⚠️ **他生産者の `Chétillons`** | 🔴 **少なくとも 3 者が Le Mesnil の Chétillons からボトリングしている：**<br>🔴 **① `Pierre Péters`（`Cuvée Spéciale Les Chétillons`。輸入元は Pierre Amillet を「**only the second winemaker to bottle a wine solely from Les Chétillons**」と書いており、これは Péters が先行者であることを含意する）**<br>🔴 **② `Pierre Moncuit`（🏛 `SCI LES CHETILLONS` を持つ。🔍 別の小売サイトも `Pierre Moncuit, 'Les Chetillons'` を扱う）**<br>🔴 **③ `Robert Moncuit`（本件）**<br>🔍 **④ さらに THÉSEUS canonical 自身が、別生産者 `Élise Bougy` の `Le Chétillon de Haut Blanc de Blancs Grand Cru Brut Nature` を持っている —— 🏛 cadastre の `CHETILLON DE HAUT` と完全一致する**<br>→ 🔴 **`Chétillons` は生産者名を外して語ってはならない語である。canonical 内ですら 2 生産者が競合している** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state: alias` / `producer_state: exact` / `cuvee_state: alias` / `vintage_state: exact` / `confidence 0.9` / `source_quality_flags: []` / `_collision_risk: LOW`**）

#### 🔴 行 1 —— `obp-beverage-2026-08:07b5941de2`
**印字 `'Les Grands Blancs,' Grand Cru Extra Brut` / VT NV（`source_vintage_raw: null`）/ $255 / `FRANCE | SPARKLING > CHAMPAGNE | BLANC DE BLANCS`**

| | 結果 |
|---|---|
| **canonical 対応** | 🔍 **`moncuit-grands-blancs`（`name: "Les Grands Blancs Grand Cru Extra Brut"`, `vintage: "NV"`）。`proposed_canonical_cuvee` と完全一致** |
| 🔴 **`Les Grands Blancs` はキュヴェ名か記述句か** | 🔴 **キュヴェ名である。**⚠️ **ただし根拠は輸入元のみ（「Les Grands Blancs NV」という見出しで独立した製品として記述されている）。**<br>🔴 ⚠️ **生産者著作の裏づけは 0 件。旧公式サイトの全ラインナップに `Les Grands Blancs` は現れない**（当時は `Cuvée Réserve Brut` / `Cuvée Réserve Extra Brut` / `Grande Cuvée`）<br>⚠️ **`grands blancs` は「偉大な白（＝Blanc de Blancs）」を意味しうる記述句でもある。両義性は残る** → Open Questions 2 |
| 🔴 **本当に NV か** | 🔴 **「非ヴィンテージ」だが「単一年でない」わけではない。**<br>⚠️ **輸入元：「the cuvée is produced from **two consecutive vintages (80% base wine, 20% reserve wine)**」**<br>📄 **蔵自身も旧キュヴェについて「**assemblage de deux années de réserve**」と書いており、**2 年構成という設計は蔵の一貫した思想である**（→ §Winemaking の「年を混ぜる」）**<br>🔴 **卓上：「単一年ではなく、2 つの連続する年の組み立てです」と言える。「何年ベースか」は言えない** |
| 🔴 🏛 **`Extra Brut` の表示は適法か** | 🔴 **表示自体は 0–6 g/L の範囲を主張するもので、🏛 EU 2019/33 Annex III に定義がある。**<br>⚠️ 🔴 **実 dosage の g/L を蔵は公表していない。**輸入元は「**zero dosage since the 2019 base**」と書く。<br>🔴 ⚠️ **もし本当にゼロなら、蔵は `brut nature` を名乗ることもできた（3 g/L 未満かつ無添加）。`extra brut` を選んでいる以上、ゼロと断定する根拠にはならない** → §Staff Notes |
| 🔍 **canonical の `dosage` 値** | ⚠️ **`"Extra Brut — 0–3 g/L (varies by release)"`。**⚠️ **この 0–3 という幅は 🏛 の `extra brut`（0–6）でも `brut nature`（<3）でもない、独自の数字である。出所不明** → §Canonical Conflict ③ |
| 🔍 **OBP 価格** | 🔍 **$255** |

#### 🔴 行 2 —— `obp-beverage-2026-08:51f5d29a8a`
**印字 `'Les Chétillons,' Grand Cru Extra Brut` / VT 2016 / $500**

| | 結果 |
|---|---|
| **canonical 対応** | 🔍 **`moncuit-chetillons-2016`。`name` 完全一致、`vintage: "2016"`** |
| 🔴 **キュヴェの身分** | 🔴 🏛 **単一 lieu-dit（`CHÉTILLON` / `CHETILLON DE HAUT`）のシングル・パーセル・ミレジム。CDC が明示的に認める表示形態である**（→ 論点 B） |
| 🔴 **`Extra Brut` と 2016 年** | 🔴 ⚠️ **ここが本行で最も重要。**輸入元は「**zero dosage since the 2019 base**」と書く。**2016 は 2019 より前である。**<br>🔴 **すなわち 2016 はゼロ・ドザージュではない可能性が高い。実 dosage は未公表**<br>🔴 ⚠️ **canonical は `dosage: "Brut Nature — 0 g/L"` と書いている。これは ① `name` 自身の `Extra Brut` と矛盾し ② 輸入元の「2019 以降ゼロ」とも矛盾する** → §Canonical Conflict ③ |
| ⚠️ **熟成・デゴルジュマン** | ⚠️ **canonical は「Tirage 2017, disgorged 2023」「6+ years sur lie」と書くが、生産者著作・輸入元のいずれにも 2016 年に固有のこの記述は無い。**<br>⚠️ **輸入元の一般記述は「bottled the summer following harvest」「aged for a minimum of five years before release」であり、canonical の「2017 年瓶詰」はこの一般則からの**演繹**である。ヴィンテージ固有の一次情報ではない** → §Canonical Conflict ④ |
| 🔍 **OBP 価格** | 🔍 **$500** |

#### 🔴 行 3 —— `obp-beverage-2026-08:9b091c5946`
**印字 `'Les Chétillons,' Grand Cru Extra Brut` / VT 2015 / $500**

| | 結果 |
|---|---|
| **canonical 対応** | 🔍 **`moncuit-chetillons-2015`** |
| 🔴 **2016 との違い** | 🔴 ⚠️ **生産者著作の資料では**何も言えない**。**<br>⚠️ **canonical は「2015 は温暖・豊潤、2016 は精密」という対比を軸に長文を書いているが、この対比の出所は生産者ではない**（輸入元の頁にもヴィンテージ別記述は無い）<br>🔴 **卓上で「造り手はこう言っています」と言ってはならない** → §Staff Notes |
| 🔴 **`Extra Brut` と 2015 年** | 🔴 **行 2 と同じ。2015 も「2019 base 以降ゼロ」より前である。**⚠️ **canonical の `Brut Nature — 0 g/L` は同様に支持されない** |
| ⚠️ **樹齢** | ⚠️ **canonical は「1956 年植栽を含む」と書き、輸入元は「planted between 1951 and 1987」と書く。**⚠️ **1956 という具体年の出所を本調査は特定できていない** |
| 🔍 **OBP 価格** | 🔍 **$500** |

---

## Staff Notes

⚠️ ① 🔴 **「公式サイトを見ました」と言わない。この蔵に現行サイトは無い。**
**`champagnerobertmoncuit.com` は 2021 年に第三者が取得した料理・キッチン家電のアフィリエイトサイトであり、蔵とは無関係である。**

⚠️ ② 🔴 **`Robert Moncuit` は commune を添えないと一意にならない。**
**マルヌ県には Bergères-lès-Vertus（premier cru 村）の `Champagne Robert Moncuit`（EARL du Petit Orme）が別に実在する。
本リストの 3 本は `Le Mesnil-sur-Oger` の Robert Moncuit である。**

⚠️ ③ 🔴 **`Moncuit` は Le Mesnil の一般的な姓である。`Pierre Moncuit` は別の蔵。**
**Pierre Moncuit は同じ村の `11 rue Persault-Maheu` にあり、`SCI LES CHETILLONS` という土地保有会社まで持っている。取り違えは致命的である。**

⚠️ ④ 🔴 **`Les Chétillons` を生産者名なしで語らない。**
**Pierre Péters・Pierre Moncuit・Robert Moncuit がそれぞれ Chétillons を瓶詰めしている。
THÉSEUS の canonical 自身が、別生産者 `Élise Bougy` の `Le Chétillon de Haut` も持っている。**

⚠️ ⑤ 🔴 **「ゼロ・ドザージュです」と 2015・2016 について言わない。**
**輸入元でさえ「2019 base 以降ゼロ」と書いている。2015 / 2016 の実 dosage は未公表である。
ラベルは `Extra Brut` ＝ 🏛 **0–6 g/L** の範囲を主張しているだけであり、0 とは限らない。**

⚠️ ⑥ 🔴 **「Champagne の Grand Cru は畑の格付け」と言わない。**
🏛 **AOC Champagne の `grand cru` は **commune 単位の mention** であり、根拠は「usages locaux, loyaux et constants」である。
ブルゴーニュの climat 単位の格付けとは制度が違う。Le Mesnil-sur-Oger は 17 の grand cru commune の 1 つ。**

⚠️ ⑦ 🔴 **「有機認証の蔵です」と現在形で言わない。逆に「未認証です」とも言わない。**
🏛 **Agence Bio：2011-06-13 に初エンゲージ、Ecocert（FR-BIO-01）、**2025-03-02 に認証停止（ARRETEE）**。
言えるのは「2011 年から有機に取り組み、2025 年 3 月に認証が終了しています」まで。
🔴 **輸入元の「never formally certified」は誤りである。**

⚠️ ⑧ 🔴 **「350 リットルのオーク樽で発酵しています」を蔵の言葉として言わない。**
📄 **蔵自身の資料はすべて `cuves inox thermo-régulées`（ステンレス恒温タンク）と書いている。
樽の記述は輸入元由来である。「輸入元の資料によれば」と断るか、言わない。**

⚠️ ⑨ 🔴 **「2015 は豊潤、2016 は精密」という年の対比を、造り手の言葉として言わない。**
**canonical にはあるが、生産者著作にも輸入元にもヴィンテージ別記述は存在しない。**

⚠️ ⑩ **「10 ヘクタール」と言い切らない。**
📄 **蔵自身は「8 ha」と書き、Oger に触れていない。10 ha（Mesnil 8 + Oger 2）は輸入元の数字である。**

✅ ⑪ 🔴 **逆に、自信をもって言えること —— 「品種を混ぜないので、代わりに年を混ぜる」。**
📄 **蔵自身の言葉：「Dans notre propriété, l'assemblage a lieu entre différentes années et non différents cépages, car le vignoble de la Côte des Blancs ne possède que du chardonnay.」
これは Blanc de Blancs の grower という存在そのものの説明になっている。**

✅ ⑫ 🔴 **蔵自身が Extra Brut の合わせ方に「寿司」を挙げている。**
📄 **「Un champagne de connaisseurs qui sera apprécié tant à l'apéritif que sur des crustacés, **caviar ou sushi**.」——日本の卓で使える、造り手由来の一言である。**

✅ ⑬ **除草剤ゼロ・殺虫剤なし・耕起・手摘み・補糖回避は、蔵自身が書いている。**
📄 **「Désherbant exclu totalement au profit d'un labour」「sans d'insecticides」「Les vendanges sont manuelles」「pour éviter de chaptaliser」。
🔴 ただしこれは 2012–2018 年頃の記述である。**

⚠️ ⑭ **`Les Grands Blancs` を「エントリー・キュヴェ」と断言しない。**
**canonical はそう書くが、蔵も輸入元もそうは書いていない。OBP 上の価格差（$255 対 $500）は事実として言える。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **canonical・`REGISTER.md`・intake のいずれも編集していない。以下はすべて読み取り結果の報告である。**

### ① 🔴 **canonical の本文は、生産者ではなく米国輸入元の記述から書かれている（provenance の問題）**

🔍 **canonical 3 レコードの `winemaking` / `terroir` / `description` に現れる特徴的な数値と表現：**
「350L オーク樽」「完全マロラクティック」「無清澄・無濾過・無補糖」「細かいリーの上で 10 か月」「最低 36 か月」
「ル・メニル 80% / オジェ 20%」「5 区画・合計 2 ha」「1951〜1987 年植栽」「南東向き斜面」「Grand Cru Selections」（`tags`）。
🔴 **これらは Grand Cru Selections の生産者頁の英文と逐語レベルで対応する。**
📄 🔴 **一方、生産者自身の資料（旧公式サイト）は「cuves inox thermo-régulées」であり、樽・野生酵母・区画数・植栽年のいずれにも触れていない。**
→ 🔴 **canonical は「輸入元が語った蔵」を格納している。誤りとは限らないが、**証拠のレイヤーが `⚠️` である**ことが記録されていない。**

### ② 🔴 **`Grand Cru` と `subregion` は法的に正しい —— これは Chanterêves 型の欠陥ではない**

🔴 🏛 **canonical の `subregion` 値：**
- `moncuit-grands-blancs`：`"Côte des Blancs — Le Mesnil-sur-Oger / Oger Grand Cru"`
- `moncuit-chetillons-2015/2016`：`"Côte des Blancs — Le Mesnil-sur-Oger Grand Cru"`

🔴 🏛 **AOC Champagne CDC（arrêté du 25 janvier 2024）Chap. Ier II-b が列挙する 17 の grand cru commune に、`Le Mesnil-sur-Oger` と `Oger` の**両方**が含まれる。**
→ 🔴 **`Grand Cru` の主張は法的に正しい。** 🔴 **Chanterêves（`Les Godeaux` を premier cru と誤記）のような**法令違反は本生産者では発生していない**。**
⚠️ **ただし `classification` フィールドは 3 レコードとも `null`（キー自体が存在しない）である。
`Grand Cru` は `name` と `subregion` の文字列の中にしか無く、typed field には入っていない。**
🔴 **参考：同じ canonical の別レコード `bougy-chetillon-de-haut-nv2022` は `classification: "Grand Cru Brut Nature"` を持つ。同一スキーマ内で扱いが割れている。**

### ③ 🔴 **`dosage` フィールドが 🏛 EU 規則のカテゴリー定義と衝突している（3 レコード中 2 件）**

| レコード | `name` が主張するカテゴリー | `dosage` フィールドの値 | 判定 |
|---|---|---|---|
| `moncuit-chetillons-2016` | **`Extra Brut`** | 🔴 **`"Brut Nature — 0 g/L"`** | 🔴 **衝突**。🏛 EU 2019/33 Annex III で `brut nature` と `extra brut` は**別の法定カテゴリー**である（前者は <3 g/L かつ二次発酵後の糖添加ゼロ、後者は 0–6 g/L）。ラベルが `Extra Brut` を名乗る以上、`Brut Nature` と記録するのは誤りである |
| `moncuit-chetillons-2015` | **`Extra Brut`** | 🔴 **`"Brut Nature — 0 g/L"`** | 🔴 **同上** |
| `moncuit-grands-blancs` | **`Extra Brut`** | ⚠️ **`"Extra Brut — 0–3 g/L (varies by release)"`** | ⚠️ **カテゴリーは整合するが、`0–3` という幅は 🏛 の `extra brut`（0–6）とも `brut nature`（<3）とも一致しない独自の数字。出所不明** |

🔴 **さらに 2015・2016 については、輸入元自身が「zero dosage **since the 2019 base**」と書いている。
すなわち canonical の `0 g/L` は、**その canonical が依拠したはずの輸入元の記述にすら反している**。**

### ④ ⚠️ **ヴィンテージ固有の事実に見えるものが、一般則からの演繹である**

⚠️ **`moncuit-chetillons-2016` の `aging`：`"6+ years sur lie. Tirage 2017, disgorged 2023."`**
⚠️ **`moncuit-chetillons-2015` の `aging`：`"5+ years sur lie. … bottled after next harvest (July 2016)."`**
🔴 **輸入元の記述は「bottled the summer following harvest」「aged for a minimum of five years」という**一般則**のみである。
「2017 年瓶詰」「2023 年デゴルジュマン」「2016 年 7 月瓶詰」という**具体的な年月は、一次資料に存在しない**。**
→ ⚠️ **一般則をヴィンテージに当てはめた結果が、ヴィンテージ固有の事実として格納されている。**

### ⑤ ⚠️ **`points`（93 / 95 / 95）の出所が無い**

⚠️ **3 レコードとも `points` を持つが、生産者著作にも 🏛 にも根拠は無い。第三者媒体の点数と推定される。本調査は採用していない。**

### ⑥ 🔴 **エンジニアリング所見（1 行ずつ。ここに記録して調査に戻る）**

- 🔴 **matcher は本 3 行で正しく振る舞った。**`producer_state: exact` / `cuvee_state: alias` / `vintage_state: exact` / `confidence 0.9` は、canonical の実体（`producer` 完全一致・`name` 完全一致・`vintage` 完全一致）と整合する。**Batch 12 型の過剰提案も Batch 14 型の過少提案も発生していない。**
- 🔴 **`confidence 0.9` は「canonical に正しく突き当たった」ことしか意味しない。本件では `Grand Cru` は法的に正しかったが、`dosage` は誤っていた。**match の正しさとレコード内容の正しさは独立である**（Chanterêves と同じ教訓が、逆向きの結論で再現した）。
- ⚠️ **canonical に `provenance` / `source_layer` に相当するフィールドが無いため、「輸入元の英文から書かれた本文」と「生産者が書いた本文」が同じ重みで格納されている。** → Open Questions 6（設計判断であり本書では決めない）
- ⚠️ **`classification` フィールドが同一スキーマ内で使われたり使われなかったりする（Moncuit 3 件は `null`、`bougy-chetillon-de-haut-nv2022` は値あり）。** → 同上

---

## Sources

### 📄 生産者著作（**旧公式ドメイン `champagnerobertmoncuit.com` の Internet Archive 保存版。全 8 点**）

| 資料 | 取得した情報 |
|---|---|
| 📄 **トップ頁（保存 2012-01-01）** | **`Champagne Robert MONCUIT / 2 place de la gare / 51190 Le Mesnil-Sur-Oger / Tél 03.26.57.52.71 / Fax 03.26.57.74.14`**、🔴 **「exploite **8 hectares** de vignes en mono cépage Chardonnay Blanc de Blancs classé **grand cru 100%**」**、ナビゲーション＝当時の全ラインナップ |
| 📄 **トップ頁（保存 2018-01-01）** | 🔴 **「C'est au Mesnil sur Oger, l'un des plus prestigieux Grand Crus de champagne, que notre vignoble est ancré **depuis 1889**. **Récoltant Manipulant depuis toujours**…」** |
| 📄 🔴 **`historique-champagne-moncuit.php`（保存 2012-04-03）** | 🔴 **1889 / 1928 / Pierre Amillet（Récoltant Manipulant）の系譜、および §Farming の栽培記述の全文** |
| 📄 🔴 **`elaboration.php`（保存 2004-06-10）** | 🔴 **収穫時期・手摘み義務・45 kg 籠・5 km 圏・4000 kg → 2050 L cuvée + 500 L taille・débourbage 12 h・アルコール発酵 6 日 18–20 °C・**thermo-régulée**・🔴「年を混ぜる」アッサンブラージュ思想** |
| 📄 **`vigne.php`（保存 2004-06-08）** | **栽培暦（taille / liage / ébourgeonnage / relevage / palissage / rognage / traitements）。一般的な champenois の作業記述** |
| 📄 🔴 **`cuvee,reservee,brut.php`（保存 2009-06-26）** | 🔴 **`Cuvée Réserve Brut`：**dosage 12 g/l**・2 年のリザーヴのアッサンブラージュ・**cuves inox thermo-régulées**・sur lies 2–3 年以上・テイスティング記述・容量展開** |
| 📄 🔴 **`cuvee,reservee,extra.php`（保存 2009-07-04）** | 🔴 **`Cuvée Réserve Extra Brut`：**dosage 4 g/l**・より古い 2 年のリザーヴ・**cuves inox thermo-régulées**・sur lies 3–4 年以上・🔴**「crustacés, caviar ou sushi」**** |
| 📄 🔴 **`grande-cuvee.php`（保存 2009-07-04）** | 🔴 **`Grande Cuvée`：**40 年超の vieilles vignes**・**dosage 8 g/l**・**cuves inox thermo-régulées**・sur lies 4–5 年以上・テイスティング記述** |
| 🏛 **Internet Archive CDX（`champagnerobertmoncuit.com*`、HTML のみ 400 件上限で機械列挙）** | 🔴 **旧ラインナップの網羅：`cuvee,reservee,brut` / `cuvee,reservee,extra` / `grande-cuvee` / `millesime.php` / `prestige.php` / `demisec.php` / `etiquettes-personnalisees.php` / `references.php` / `plan-acces.php`。**<br>🔴 **`Les Grands Blancs` / `Les Chétillons` / `Réserve Perpétuelle` / `Les Vozémieux` は**一度も現れない**。**<br>🔴 **2021-04 以降の保存版は既に別内容（`classements/` `histoire/` `savoir-faire/` `recettes/`）である** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **AOC Champagne cahier des charges（BO-AGRI／`info.agriculture.gouv.fr/boagri/document_administratif-16eefac7-…/telechargement`、PDF 28 頁）** | 🔴 **homologué par l'arrêté du **25 janvier 2024**、JORF **2024-01-28**、BO MASA **2024-02-22**。**<br>🔴 **Chap. Ier II-b：`grand cru` / `premier cru` を名乗れる 17 commune の完全な列挙（`Le Mesnil-sur-Oger` `Oger` を含む）。根拠は「usages locaux, loyaux et constants」**<br>🔴 **Chap. Ier II-c：`premier cru` のみの commune 一覧（`Bergères-lès-Vertus` を含む）**<br>🔴 **Chap. Ier IX-b：ラベルに書ける「より小さな地理的単位」は **lieu-dit cadastré** と **commune** のみ。déclaration de récolte への記載義務、100% 由来義務、文字サイズ上限** |
| 🔴 🏛 **Etalab / DGFiP 版 cadastre（`cadastre.data.gouv.fr/.../51/51367/cadastre-51367-lieux_dits.json.gz`）** | 🔴 **commune 51367（Le Mesnil-sur-Oger）の lieux-dits **79 件**を機械列挙。**<br>🔴 **`CHÉTILLON` と `CHETILLON DE HAUT` を確認（**単数形**）。`LES COULLEMETS DU MIDI/NORD`・`LES LOUVIÈRES`・`AILLERAND`・`LES LONGUES ROIES` も確認** |
| 🏛 **`geo.api.gouv.fr/communes`** | **`Le Mesnil-sur-Oger` = INSEE `51367`, département `51`（cadastre 取得の前提を推測でなく確定した）** |
| 🔴 🏛 **Sirene / RNE（`recherche-entreprises.api.gouv.fr/search?q=Moncuit&code_postal=51190`、19 件）** | 🔴 **`CHAMPAGNE ROBERT MONCUIT (SCEV)` SIREN `437740350` / SIRET `43774035000016` / NAF `01.21Z` / 法形態 `6597` / 2001-04-01 / 現況 `A` / gérant `AMILLET, PIERRE`**<br>🔴 **`CHAMPAGNE PIERRE MONCUIT`（SIREN `324417922`）ほか Pierre Moncuit 系 6 社、🔴 **`SCI LES CHETILLONS`（SIREN `321102584`）**、`LES LONGUES ROIES`（`494041791`）**<br>**旧個人事業体 `ROBERT MONCUIT`（`302869284`、現況 `C`）、`FRANCOISE AMILLET (MONCUIT)`（`383966199`）** |
| 🔴 🏛 **Sirene（`?q=petit orme&code_postal=51130`）** | 🔴 **`EARL DU PETIT ORME` SIREN `400594313`、`26 RUE DU PETIT ORME, 51130 BERGERES-LES-VERTUS`、NAF `01.21Z`、1995-04-01、現況 `A` —— 同名の別 `Champagne Robert Moncuit` の法人特定** |
| 🔴 🏛 **Agence Bio opendata（`?siret=43774035000016&nb=100&debut=0`、ブラウザ UA 付き）** | 🔴 **`nbTotal: 1`。`numeroBio 6858` / Ecocert France `FR-BIO-01` / **`datePremierEngagement 2011-06-13`** / `dateEngagement 2022-01-17` / `dateNotification 2020-01-17` / 🔴 **`etatCertification ARRETEE`・`dateArret 2025-03-02`** / `Raisin de cuve` の 2024 基準年 état `C2` `C3` `AB` / `dateMaj 2025-02-03`** |
| 🏛 **Agence Bio opendata（`?departements=51&nb=100&debut=0`）—— positive control** | 🏛 **`nbTotal: 1334`、`items` 100 件、`datePremierEngagement` に実値。エンドポイントの健全性を確認（偽陰性でないことの担保）** |
| 🏛 **Ecocert 認証書ディレクトリ（`certificat.ecocert.com/entreprise/ED6323CF-DF4B-4936-9386-8783C61DE3C8`）** | 🔴 **`404`「La page que vous recherchez n'existe pas」。**`etatCertification: ARRETEE` と整合。**ゲートではなく失効である** |
| 🔴 🏛 **Commission Delegated Regulation (EU) 2019/33、Annex III Part A（EUR-Lex CELEX:32019R0033）** | 🔴 **`extra brut` = **sugar content between 0 and 6 g/L**。`brut nature` / `pas dosé` / `dosage zéro` = **< 3 g/L かつ二次発酵後の糖添加なし**。`brut` = < 12 g/L。逐語で取得** |
| 🏛 **Verisign RDAP** | **`CHAMPAGNEROBERTMONCUIT.COM`：registration `2021-01-22`、expiration `2027-01-22`、NS `*.NS.CLOUDFLARE.COM`**<br>**`ROBERTMONCUIT.COM`：registration `2020-11-12`、NS `DNS113/NS113.OVH.NET`** |
| 🏛 **DNS / TCP 実測** | **`robertmoncuit.com` A = `213.186.33.5`（OVH）、MX = Google Workspace。443 は `Connection refused` ＝ ウェブサイト非提供** |

### ⚠️ 第三者（**本書では事実の典拠として採用していない。記録のみ**）

| 資料 | 扱い |
|---|---|
| ⚠️ **`grandcruselections.com/champagne-robert-moncuit-new`（米国輸入元）** | ⚠️ 🔴 **canonical 3 レコードの本文の実質的な出所。`Les Grands Blancs` / `Réserve Perpétuelle` / `Millésime` / `Les Vozémieux` / `Les Chétillons` の現行ラインナップを記述する唯一の到達可能な資料である。**<br>🔴 **本書はこれを `⚠️` として扱い、事実として断定しない。**<br>🔴 **同頁の「not formally certified」は 🏛 Agence Bio により**反証済み**である** |

### 🔴 `NOT_THE_PRODUCER_*` としてキャッシュしたもの

| 資料 | 判定根拠 |
|---|---|
| 🔴 **`NOT_THE_PRODUCER_contentfarm_champagnerobertmoncuit-com_home.html`** | 🔴 **`<title>` = 「Idées de recettes, savoir-faire, histoire du champagne」。HTML 全文に `Moncuit` **0 件**、`Mesnil` **0 件**、`Chétillon` **0 件**、`Amillet` **0 件**、`Chardonnay` **0 件**。**<br>🔴 **記事一覧＝`SodaStream` / `yaourtière SEB` / `machine à pain` / `Nintendo Switch の料理ゲーム` / `2025 年フランス人が選ぶピザ`。**<br>🏛 **RDAP `registration 2021-01-22`（Internet Archive は 2003 年から保存＝ドメイン失効後の再取得）** |
| 🔴 **`NOT_THE_PRODUCER_bergeres_home.html` / `NOT_THE_PRODUCER_bergeres_mentions-legales.html`** | 🔴 **`<title>` = 「EARL du petit orme – producteur Champagne Robert Moncuit … 51130 Bergères les Vertus」。**<br>🔴 **mentions légales：「Ce site est édité par : **earl du petit orme** … dont le siège social est sis 26 rue du petit orme à 51130 Bergères-les-Vertus. **SIREN : 400 594 313**」**<br>🔴 **HTML 全文に `Mesnil` **0 件**、`Chétillon` **0 件**、`Chardonnay` **0 件**。主商材は「bouteilles personnalisées」**<br>🔴 🏛 **Bergères-lès-Vertus は CDC 上 **premier cru のみ**** |
| ⚠️ **`moncuit_fr.html`** | ⚠️ **`moncuit.fr` は `<title>` = 「Dovendi - Domain for sale」。売却中のドメインであり生産者と無関係** |

### 取得できなかったもの / 読めなかったもの

- 🔴 **`Les Grands Blancs` と `Les Chétillons` の生産者著作資料が 1 点も存在しない。**
  **蔵は現行サイトを持たず、両キュヴェは旧サイトの時代には存在しなかった。**
- 🔴 **2015・2016 の per-vintage 技術資料（dosage g/L、デゴルジュマン日、base vintage、瓶詰日、生産本数）が皆無。**
- 🔴 **フロントラベル／裏ラベルの画像を 1 枚も取得できていない。**
  **したがって「`Les Chétillons`（複数形）がラベルに印字されているか」「`Grand Cru` の書き方」「`Extra Brut` の表示位置」がすべて未確認である。**
- 🔴 **有機認証の 2015 / 2016 収穫年への射程を示す文書。**
  **Ecocert 証書 URL が失効（`404`）のため、Gonon で成功した「証書が製品をヴィンテージ単位で列挙する」経路が使えない。**
- ⚠️ **`Les Chétillons` の区画所有を示す 🏛 一次文書。**
  **cadastre の公開 API は lieu-dit のジオメトリと名称のみを返し、parcelle 単位の所有者情報は提供しない。**
- ⚠️ **`SCI LES CHETILLONS` と Robert Moncuit の関係の有無。**
  **🏛 登録簿上の associé は Pierre Moncuit 側のみであるが、「Robert Moncuit が Chétillons に区画を持たない」ことの証拠ではない。**
- ⚠️ **蔵の SNS（Instagram 等）の生産者著作コンテンツ。**
  **輸入元頁が「Follow on Instagram」とリンクを掲げているが、本調査では取得していない。** → Open Questions 5

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Robert Moncuit'` は **3 件**（`moncuit-grands-blancs` / `moncuit-chetillons-2016` / `moncuit-chetillons-2015`）。
文字列 `moncuit` の部分一致は 4 件で、4 件目は別生産者 `Élise Bougy` のレコード本文中の言及である。
`producer` 値として `Moncuit` を含むのは `Robert Moncuit` の 1 種のみ（`Pierre Moncuit` は canonical に存在しない）。
canonical の Champagne レコードは全 284 件。**
🔍 **3 レコードとも `classification` キーを持たない（`null`）。`Grand Cru` は `name` と `subregion` の文字列にのみ存在する。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 3 行。
`source_row_id` = `obp-beverage-2026-08:07b5941de2` / `:51f5d29a8a` / `:9b091c5946`。
3 行とも `match_state: alias`・`producer_state: exact`・`cuvee_state: alias`・`vintage_state: exact`・
`confidence: 0.9`・`source_quality_flags: []`・`_collision_risk: LOW`・
`proposed_canonical_producer: "Robert Moncuit"`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake のいずれも編集していない。**

---

## Confidence

```
reached_70: NO (~55%)
confidence: Medium
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 **法人・SIREN・SIRET・法形態・NAF・設立日・gérant がすべて Sirene で確定。有機オペレーター番号も一致。**<br>🔴 **同名の別生産者（Bergères-lès-Vertus）と同姓の別生産者（Pierre Moncuit）を、いずれも登録簿レベルで分離した。本節が本ドシエで最も硬い** |
| **Overview** | **Medium-High** | 📄 **蔵自身の自己規定（1889 / 1928 / Récoltant Manipulant / mono-cépage Chardonnay / grand cru 100%）が逐語で取れた**<br>⚠️ **ただし出典はすべて 2012–2018 年の保存版であり、現在の自己規定ではない** |
| ⚠️ **History** | ⚠️ **Medium** | 📄 **1889・1928・Pierre Amillet への継承は蔵自身の言葉。**🏛 **2011-06-13（有機初エンゲージ）・2025-03-02（認証停止）・ドメイン年表は登録簿で確定**<br>⚠️ **1987（Françoise）・2000（Pierre）・2008（Chétillons 初年）は輸入元のみで、登録簿の日付（1991-11-25 / 2001-04-01）と一致しない** |
| 🔴 **Location** | 🔴 **High** | 🔴 🏛 **`Grand Cru` の法的根拠を CDC の逐語で確定し、`Le Mesnil-sur-Oger` が 17 commune に含まれることを確認した。**<br>🔴 🏛 **lieu-dit のラベル表示を CDC が認めることも逐語で確定。**🔴 🏛 **cadastre 79 lieux-dits を機械列挙し `CHÉTILLON` の実在（と単数形であること）を確定した**<br>⚠️ **畑の面積（8 ha か 10 ha か）と Oger 分は未確定** |
| ⚠️ **Farming** | 🔴 **Medium-High** | 🔴 🏛 **有機の状態を Agence Bio で完全に測り切った（`nbTotal 1` / `numeroBio 6858` / `datePremierEngagement 2011-06-13` / `ARRETEE 2025-03-02`）。positive control も実施。輸入元の誤りを反証した**<br>📄 **蔵自身の栽培記述（除草剤ゼロ・殺虫剤なし・手摘み）も逐語で取れた**<br>⚠️ 🔴 **しかし 2015 / 2016 収穫年の認証状態（AB か C2/C3 か）を示す文書が無く、Ecocert 証書は失効により `404`** |
| ⚠️ **Winemaking** | ⚠️ **Medium** | 📄 🔴 **旧ラインナップ 3 本の dosage（12 / 4 / 8 g/L）・容器（inox thermo-régulé）・熟成年数・圧搾歩留まり・発酵条件が蔵自身の数値で確定した。「年を混ぜる」思想も逐語**<br>🔴 ⚠️ **だが OBP の 3 本はいずれもこの旧ラインナップではない。現行キュヴェの仕込みは輸入元記述のみで、蔵の資料と容器が食い違う（inox 対 350L オーク）** |
| ⚠️ **Style** | ⚠️ **Medium-Low** | 📄 **旧 3 キュヴェの蔵自身のテイスティングノートが逐語で取れ、`minéralité` `finesse` `agrumes` `amande` というスタイル語彙が確定した。「crustacés, caviar ou sushi」も蔵の言葉**<br>🔴 ⚠️ **OBP の 3 本そのもののノートは存在しない。2015 / 2016 のヴィンテージ・キャラクターは一次資料ゼロ** |
| ⚠️ **Important Cuvées** | ⚠️ **Medium** | 🔴 🏛 **`Grand Cru` と `Extra Brut` が法定用語でありキュヴェ名ではないことを、CDC と EU 2019/33 の逐語で決着させた。OBP の `_parts` 分解が 3 行とも正しいことを確認した。**🔴 🏛 **`Les Chétillons` が cadastre 上の lieu-dit として実在し、CDC がその表示を認めることも確定**<br>🔴 ⚠️ **だが 3 本の dosage・デゴルジュマン・base vintage・生産本数はすべて未取得。ラベル実物も未取得。`Les Grands Blancs` がキュヴェ名か記述句かも生産者資料では決着していない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **3 レコードの実測、`Grand Cru` の法的正当性の検証、`dosage` と 🏛 EU 規則の衝突、輸入元由来という provenance の特定、いずれも機械的・逐語的に確定した** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **14 項目。🔴「公式サイトを見た」「Robert Moncuit は一意」「Pierre Moncuit と同じ」「Chétillons は Moncuit のもの」「ゼロ・ドザージュ」「Grand Cru は畑の格付け」「有機認証です／未認証です」「350L オーク樽」「2015 は豊潤・2016 は精密」「10 ha」の 10 の誤りを塞ぎ、蔵自身の言葉で言える 3 点を確保した** |
| 🔴 **総合** | ⚠️ 🔴 **Medium —— bar 未達（~55%）。ただし欠落は「証明された不在」である。** | 🔴 **達成できたこと：法人同定・同名/同姓の分離（本件最大の危険）・`Grand Cru` の法的決着・`Extra Brut` の法的決着・`Les Chétillons` の cadastral 実在確認・有機の完全測定・蔵自身の栽培/醸造哲学と旧キュヴェの実数値。**<br>🔴 **達成できなかったこと：OBP の 3 本そのものについて、造り手の言葉が 1 語も無い。**<br>🔴 **原因は明白かつ証明済みである —— **この蔵は現在ウェブサイトを持たず、旧ドメインは他人の手に渡り、現行キュヴェは旧サイトの時代に存在しなかった**。**<br>🔴 **したがって不足はリサーチの手抜きではなく、生産者資料の実在的な不在である。Gonon（~55%）・Chanterêves（~40%）と同じ型として bar 未達を明示する。**<br>**卓上での安全性は確保されている：言えることと言えないことが Staff Notes で分離されており、嘘をつく経路は塞いである。** |

---

## Open Questions

1. 🔴 **OBP 3 本の現物ラベル（実ボトル案件）。本ドシエで最も費用対効果が高い。**
   **確認すべき点：① `Les Chétillons` は複数形で印字されているか（🏛 cadastre は単数 `CHÉTILLON`）② `Grand Cru` の表記位置と、commune 名（`Le Mesnil-sur-Oger`）が併記されているか
   ③ `Extra Brut` の表示 ④ 裏ラベルの dosage 表示・デゴルジュマン日・`RM`（récoltant-manipulant）番号 ⑤ `Les Grands Blancs` の書式（キュヴェ名なのか説明句なのか）。**
   🔴 **特に ④ の RM 番号は、Bergères-lès-Vertus の同名蔵と決定的に区別できる識別子である。**

2. 🔴 **`Les Grands Blancs` はキュヴェ名か、記述句か。**
   **旧公式サイトには存在しない名である。輸入元は独立した製品として扱っているが、生産者著作の裏づけが 0 件である。**
   **`grands blancs` は「偉大な白」＝ Blanc de Blancs の言い換えでもありうる。**

3. 🔴 **2015 / 2016 収穫の有機認証状態（AB か転換中 C2/C3 か）。**
   🏛 **`datePremierEngagement 2011-06-13` は両年に先行するが、Agence Bio の当該エンドポイントは 2024 基準年の état しか返さない。**
   🔴 **Ecocert 証書 URL は認証停止（2025-03-02）により `404`。Gonon で使えた「証書が製品をヴィンテージ単位で列挙する」経路が本件では閉じている。**
   → **蔵への直接照会、または当時の証書の提供依頼が最短。**

4. 🔴 **ステンレスから 350L オーク樽への移行はいつ、どのキュヴェで起きたか。**
   📄 **蔵自身の資料（〜2018）はすべて `cuves inox thermo-régulées`。**⚠️ **輸入元（現行）はすべて 350L オーク。**
   🔴 **2015 / 2016 の Chétillons がどちらで仕込まれたかは、この移行時期が分からない限り決まらない。**

5. ⚠️ **蔵の SNS 上の生産者著作コンテンツ。**
   **輸入元頁が「Follow on Instagram」を掲げている。SNS 投稿は生産者著作（`📄`）として扱えるため、
   現行キュヴェの唯一の生産者著作資料である可能性がある。本調査では未取得。**

6. ⚠️ **canonical に provenance（証拠レイヤー）を持たせるか。**
   🔴 **本件は「輸入元の英文から書かれた canonical レコード」の明確な実例である。
   内容が誤りとは限らないが、`✅`（生産者）と `⚠️`（第三者）が同じフィールドに同じ重みで格納されている。**
   → 🔒 **設計判断であり本書では決めない。**

7. ⚠️ **`classification` フィールドの扱い。**
   **Moncuit 3 件は `classification` キー自体を持たず、`Grand Cru` は `name` と `subregion` の文字列にしか無い。
   一方 `bougy-chetillon-de-haut-nv2022` は `classification: "Grand Cru Brut Nature"` を持つ（しかもこれは cru 格と糖分カテゴリーを 1 フィールドに混ぜている）。**
   → 🔒 **スキーマ設計の判断であり本書では決めない。**

8. ⚠️ **`Les Chétillons` の区画所有関係。**
   🏛 **`SCI LES CHETILLONS`（SIREN `321102584`）は Pierre Moncuit 側の保有会社である。
   Robert Moncuit の Chétillons 区画（輸入元いわく「5 区画・2 ha・70 年以上家族が保有」）を示す 🏛 文書は取得できていない。
   cadastre の公開 API は parcelle の所有者を返さない。**
