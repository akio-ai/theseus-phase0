# Domaine Hubert Lamy

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 2 件存在する（`lamy-saint-aubin-2021` / `lamy-concis-du-champs-2021`）。
> 928 レコードの export 全体を機械走査し、レコード全文（JSON 全体）への部分一致でも `lamy` は 2 件、
> `concis` は 1 件、`edouard` は **0 件**、`densit`（`densité`/`densite`）に至っては本生産者では 0 件であることを実測した。OBP は 2 行。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.domainehubertlamy.com` 本体・および Internet Archive が保存した**同ドメインの旧サイト**）
> `📄` **生産者著作だが別配信** —— **本ドシエでは 0 件。蔵は PDF を 1 件も配信していない（後述）**
> `🏛` **公的登録簿／規制一次資料** —— **INAO 公認 cahier des charges（Saint-Aubin / Chassagne-Montrachet）／
>    DGFiP・Etalab 地籍 lieux-dits／`recherche-entreprises.api.gouv.fr`（INSEE/RNE）／Agence Bio 公開 API／
>    TTB Public COLA Registry（🔴 **本バッチで開通した**）／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.domainehubertlamy.com/`**
> 走査元: **`robots.txt` → サイトマップ**不在**（`Sitemap:` 行なし・`sitemap.xml` / `sitemap_index.xml` とも HTTP `404`）
> → 現行サイトは**実質 1 ページ**（`/` ＋ `/mentions/` ＋ `/politique-de-confidentialite/` ＋ `/cookies/`）であることを機械確認した。
> → **不足分は Internet Archive CDX でドメイン全史を列挙**（HTML 485 URL）し、**FR 版のみ**を選別して旧サイト 40 頁を取得した。**
> 🔴 **`robots.txt` は `Disallow: /document/` `/conf/` `/page/404/` を課す。`/document/` は**取得していない**（`D-2026-08-06-12`）。**
> **AI エージェント宛の指示文・ClaudeBot / GPTBot の名指しは 0 件。`Crawl-delay` なし。ToS 頁そのものが存在しないため `CDX-45` は本件では発生しない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— OBP 行 1（$580・`match_state: exact`・`confidence 1.0`）の canonical は、間違っている。**
> 🔴 **canonical `lamy-concis-du-champs-2021` の `subregion` は `Chassagne-Montrachet **Premier Cru**` である。
> 実際には `Le Concis du Champs` は**村名（village）**のワインであり、Premier Cru ではない。**
> **4 経路すべてが一致した：**
>
> | 経路 | 何と言っているか |
> |---|---|
> | ✅ **蔵の現行サイトの品揃え表** | 🔴 **`CHASSAGNE-MONTRACHET` の見出しの下に `Le Concis du Champs`。**別に `CHASSAGNE-MONTRACHET / premier cru` という**独立した見出し**があり、そこには `Les Macherelles` と `Les Chaumées` **だけ**が入る |
> | ✅ 🔴 **蔵自身のフロントラベル（2 ヴィンテージ実読）** | 🔴 **`CHASSAGNE-MONTRACHET` / `Le Concis du Champs` / `Appellation d'Origine Contrôlée`。**🔴 **`1er Cru` の語は**どこにも無い** |
> | 🏛 **INAO cahier des charges（Chassagne-Montrachet）** | 🔴 **1er cru climat 表に `Concis` は **0 件**。陽性対照 `Les Macherelles` `Les Chaumées` `Morgeot` `La Maltroie` はすべて在る** |
> | 🏛 **DGFiP / Etalab 地籍** | ✅ **`LE CONCIS DES CHAMPS` は Chassagne-Montrachet（INSEE 21150）の**実在する lieu-dit**（118 件中）。ただし 1er cru ではない** |
>
> 🔴 **そして OBP のメニュー印字は `'Le Concis du Champs,' Chassagne-Montrachet` ——**メニューは正しい**。
> 誤っているのは canonical だけである。**
> 🔴🔴 **これは Batch 15 Chanterêves と同型である —— `exact` / `confidence 1.0` の行が、
> $580 のボトルを村名ワインではなく Premier Cru として客に提示している。**
> → §Canonical Conflict ①
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— その誤りが**どこから来たか**まで特定できた。輸入元の裏ラベルである。**
> 🏛 ✅ 🔴 **TTB COLA `15041001000094`（承認 2015-02-20）に添付された**米国向け裏ラベル**の実読：**
> **`2013 CHASSAGNE MONTRACHET` / 🔴 **`1ER CRU LE CONCIS DU CHAMP`** / 🔴 **`APPELLATION CHASSAGNE MONTRACHET 1er CRU CONTROLÉE`** /
> `DOMAINE HUBERT LAMY - SAINT AUBIN - COTE D'OR - FRANCE` / `IMPORTED BY: FRUIT OF THE VINES, INC.` / `BECKY WASSERMAN & CO.`**
> 🔴 **同じワインの、蔵自身のフロントラベルには `1er Cru` が無い。裏ラベルにだけ有る。裏ラベルは**輸入元が作る**ものである。**
> → 🔴 **brief 規則 5 が名指しした defect（「輸入元のテキストが canonical の中で勝った」）の、**物理ラベルによる 3 例目の実証**である。**
> ⚠️ 🔴 **本書は裏ラベルの違法性を主張しない。**INAO の 1er cru 表に無い、と述べるにとどめる。
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 行 2（$3,200）の `unresolved` は**欠落ではない。構造的に到達不能**である。**
> ✅ 🔴 **蔵の品揃え表は `SAINT-AUBIN / premier cru` の下に、**別々の項目として**次の 2 つを並べる：**
> **`Derrière chez Edouard` と `Derrière chez Edouard Haute Densité`。**
> ✅ **旧サイトの畑別頁も両者を別エントリとして持ち、**植樹年はどちらも 2000 年**である。さらに赤の
> `Saint-Aubin 1er Cru "Derrière chez Edouard"`（Pinot Noir・0,95 ha・1960 年植樹）が第 3 の同名ワインとして存在する。**
> 🔴 **すなわち同一生産者・同一アペラシオン・同一格付け・同一ヴィンテージで 2 本（白）が併存し、
> 区別の軸は**キュヴェ文字列の内部**にしか無い。Batch 10 Olivier Leflaive `Récolte du Domaine` と**同型**である。**
> → 🔴 **canonical の 2 キュヴェ在庫では表現できない。これは gap ではなく unreachable record である。
> Laurent-Perrier 行 2 と同じく、gap として扱えば重複を作る。** → §Canonical Conflict ③
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— `Haute Densité` は**ラベルに印字されている**。記述語ではない。**
> 🏛 ✅ 🔴 **TTB COLA `26126001000834`（承認 2026-05-07）の**フロントラベル実読**：**
> **`Hubert Lamy` / `Saint-Aubin` / `SAINT-AUBIN 1ER CRU` / `Derrière chez Edouard`（青） /
> `Appellation d'Origine Contrôlée` / 🔴 **`Haute Densité`（青・独立した 1 行）** / `2019` / `Grand Vin de Bourgogne` /
> 🔴 **`1390 FLACONS RÉCOLTÉS`**。**
> 🏛 **COLA の `Fanciful Name` 欄も `DERRIERE CHEZ EDOUARD HAUTE DENSITE` である。**
> → 🔴 **`Haute Densité` は蔵が付す修飾語であると同時に、**ラベル上の製品名の一部**である。**
>
> ⚠️ 🔴 **ただし「30,000 pieds/ha」は蔵が**自分の畑について**言った数字ではない。ここは厳密に扱う。**
> ✅ **蔵の逐語（旧サイト `LES VINS BLANCS` 頁・FR・2024-05-19 保存）：
> 「**En Bourgogne, d'après les écrits du Moyen Âge jusqu'à l'apparition du phylloxéra (19e siècle), la vigne était
> cultivée à haute densité soit **environ 30 000 pieds par hectare**. … Cette cuvée est issue d'un petit vignoble
> **planté à haute densité** dans le climat derriere chez edouard**」**
> 🔴 **30,000 は「フィロキセラ以前のブルゴーニュがそうだった」という**歴史的記述**であり、
> 蔵は自分のパーセルの密度を数値では書いていない。書いているのは「haute densité で植えた」までである。**
> 🔴 **対照：蔵が数値を明記した唯一の例は `SAINT-AUBIN 1er CRU CLOS DU MEIX : Plantation de densité de **14000 pieds/ha**`（別の畑）。**
> → 🔴 **卓上で「3 万本／ha です」と断定してはならない。** → §Staff Notes ③
>
> 🏛 🔴 **そして cahier des charges 側の制約を条文で確認した ——**
> **Saint-Aubin CDC は「**densité minimale à la plantation de 9000 pieds par hectare**、畝間 **≤1,25 m**、
> 同一畝内の株間 **≥0,50 m**」と定める（`en foule` 植えも同条件で可）。**
> 🔴 **すなわち CDC が課すのは**下限**であって上限ではない。高密度化を実際に縛るのは「株間 0,50 m 以上」の側であり、
> 密度は畝を狭めることでしか稼げない。**⚠️ **蔵は自分の畝間・株間を公表していない。**
>
> 🔴 **本ドシエ最大の反転 —— 綴りは、メニューが INAO と一致し、**蔵自身が INAO と食い違う**。**
> 🏛 **INAO Saint-Aubin CDC の 1er cru 30 climat 表の逐語：**🔴 **`« Derrière Chez Edouard »`（`Chez` は**大文字 C**）**
> ✅ **蔵の表記とラベルの印字：**🔴 **`Derrière chez Edouard`（`chez` は**小文字**）**
> 🔍 **OBP メニューの印字：**🔴 **`Derrière Chez Edouard`（大文字 C）＝ **INAO と文字単位で一致**
> → 🔴 **Michel Niellon の先例（5 件中 1 件しか INAO と一致しなかった）の**完全な裏返し**である。
> 本件でメニューは INAO 準拠、蔵は自社流。どちらも「誤り」ではないが、照合キーとしては別物になる。**
> ⚠️ **メニューが足す `-`（`Derrière Chez Edouard-Haute Densité`）はメニュー側の作字である。ラベルでは 2 行に分かれている。**
>
> ⚠️ 🔴 **`CDX-30` の検証結果 —— 本件は **PDF が 1 件も存在しない**という形の clean negative である。**
> 🔴 **Internet Archive CDX をドメイン全史・`mimetype:application/pdf` で走査して **0 件**。現行サイトにも `.pdf` リンクは 0 件。**
> 🔴 **したがって蔵のテクニカルシート由来の隠しレイヤーは**そもそも成立しない**。**
> 🔴 **本ドシエに出てくる PDF は 🏛 INAO の CDC 2 件のみで、両方について `pdftotext -layout` と `pdftoppm` 150 dpi の
> 可視面レンダリングを行い、climat 表・密度条項が**完全一致**することを確認した。別データ層は 0 件である。**
> ⚠️ 🔴 **ただし Chassagne CDC には**メタデータ異常**がある —— `file(1)` は「1 pages」と報告するが、
> `pdfinfo` は 18 頁、`pdftotext` は 60,720 字を返す。内容の齟齬ではなくページ数メタの異常である。記録にとどめる。**
>
> 🔴🔴 **Roumier 型（ボトル写真の年と、それが載る資料の年がずれる）は —— **本件では発火した**。**
> 🏛 🔴 **COLA 3 件で、承認日とラベル実印字ヴィンテージが体系的にずれる：**
> **承認 `2026-05-07` → ラベル `2019` ／ 承認 `2023-08-04` → ラベル `2016` ／ 承認 `2018-10-12` → ラベル `2012`。**
> → 🔴 **COLA の承認日からヴィンテージを推定してはならない。必ず画像を実読する。**
> → 🔴🔴 **そして重要な帰結：**本調査は OBP 2 行の **2021 年**のラベルを **1 枚も取得できていない**。
> したがって 2019 年ラベルの `13% ABV` も `1390 FLACONS RÉCOLTÉS` も、**2021 年のボトルに転用してはならない。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Hubert Lamy`**（2 行とも） |
| **Canonical Name** | 🔍 **`Domaine Hubert Lamy`**（2 レコードの `producer` 欄・`producer:domaine-hubert-lamy`） |
| 🔴 **蔵の正式名称** | ✅ **`Domaine Hubert Lamy`** —— **全頁 `<title>`（`Domaine Hubert Lamy - Vins de Bourgogne (Saint-Aubin, Puligny, Chassagne)`）・著作権表示 `@ 2026 Domaine Hubert Lamy`・`/mentions/` の「Responsable de la publication : Domaine Hubert Lamy」が一致** |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`Hubert Lamy`（筆記体・大）＋ その下に小さく `Saint-Aubin`。**🔴 **`Domaine` の語は**フロントラベルに刷られていない**（2 本・計 4 ヴィンテージを実読）<br>🔴 **側面の帯には `MIS EN BOUTEILLE AU DOMAINE PAR HUBERT LAMY PROPRIÉTAIRE-RÉCOLTANT · SAINT-AUBIN · CÔTE-D'OR · FRANCE · PRODUCT OF FRANCE · CONTAINS SULPHITES`** |
| 🔴 **法人（SIRET 粒度・`CDX-43` 対応）** | 🏛 🔴 **`DOMAINE HUBERT LAMY` ／ SIREN **`419971130`** ／ **siège SIRET `41997113000028`** ／ 20 rue des Lavières, 21190 Saint-Aubin ／ nature juridique **`6597`（SCEA）** ／ NAF **`01.21Z`**（Culture de la vigne） ／ 設立 **`1998-06-01`** ／ établissements 2（開設 1） ／ état `A` ／ effectif tranche `03`（2023）**<br>✅ **蔵自身の `/mentions/` と完全一致：`Société civile d'exploitation agricole au capital social de 1 013 600,00 €` ／ `RCS : 419 971 130 R.C.S. Dijon` ／ `TVA : FR93419971130`**<br>🔴 **登録簿と蔵の自己申告が RCS 番号まで一致した。真正性はこの 1 点で決着している** |
| 🔴 **`CDX-43` テスト（同姓の別法人）** | 🏛 🔴 **`recherche-entreprises` を dept `21` ＋ NAF `01.21Z` で走査：`lamy` を含む法人は **6 件**。<br>**`FLORENCE LAMY`（409857638・31 rte de Santenay, Chassagne-Montrachet）／`PATRICK LAMY`（353596224・Nuits-Saint-Georges）／**`DOMAINE HUBERT LAMY`（419971130・Saint-Aubin）**／`SCEA DOMAINE LAMY PILLOT`（411808611・31 rte de Santenay, Chassagne-Montrachet）／`BERNADETTE PERREAU (LAMY)`（307728105・état `C`）／`MARGUERITE LAMY (GRIVOT)`（403377120・état `C`）**<br>🔴 **とくに `FLORENCE LAMY` と `SCEA DOMAINE LAMY PILLOT` は**同一住所**である。`Lamy` は生産者キーとして機能しない。SIRET でしか分離できない**<br>✅ 🔴 **判定：canonical の `Domaine Hubert Lamy` は**実在し、証拠経路のある名称**である（`CDX-38`/`39`/`40` の再発なし）。ただし本ドシエが確定したのは名称ではなく **SIRET `41997113000028`** である |
| 🔴 **所在** | ✅ 🔴 **本拠 `6 rue du Paradis, 21190 Saint-Aubin` ／ 郵便宛先 `20 rue des Lavières, 21190 Saint-Aubin`**<br>🏛 🔴 **INSEE の siège は `20 rue des Lavières` の側である。**⚠️ **蔵のサイトは `6 rue du Paradis` を先に出す。両方とも蔵の住所であり矛盾ではないが、登録簿と表示が一致しない**<br>✅ **`03 80 21 32 55` ／ ⚠️ 🔴 連絡先メールは **`hubertlamydomaine@gmail.com`**（独自ドメインのメールではない。旧サイトも `Nouvelle adresse Mail :` として同じ gmail を掲げていた） |
| 🔴 **創業** | ✅ 🔴 **2 つの年が併存し、蔵はそれを区別して書いている。**<br>✅ **`Exploitation familiale depuis **1640**`（＝一族がサン=トーバンで葡萄を作り始めた年）**<br>✅ 🔴 **`la création du domaine en **1973** par Hubert LAMY`（＝ドメーヌとしての創設年）**<br>✅ **旧サイト：「**Hubert LAMY, après avoir travaillé de nombreuses années avec son père, crée en 1973 le Domaine Hubert Lamy. Ce Domaine ne comptait à l'époque pas plus de 8 hectares composés principalement d'appellations régionales.**」**<br>⚠️ **INSEE の法人設立は `1998-06-01`。これは SCEA という法人格の設立であって、ドメーヌの創設ではない。3 つの年を混ぜない** |
| 🔴 **現・当主** | ✅ 🔴 **`Olivier Lamy`（栽培・醸造）と `Karine Lamy`（経営・販売・経理）。**✅ **「**le domaine Hubert Lamy est aujourd'hui conduit par Olivier et Karine, son épouse**」**<br>✅ **Olivier は醸造と Viticulture・Commercialisation du Vin を修めて **1995 年**に父 Hubert に合流。「**Hubert LAMY étant le garant des traditions**」**<br>✅ **Karine は **2005 年**に合流（旧サイト）。🔴 `/mentions/` の発行責任者は `Karine LAMY` である** |
| ✅ **前世代** | ✅ **`Hubert Lamy`（1973 年創設）。その父は `Jean Lamy`** |
| 🔴 **規模** | ✅ 🔴 **`18,5 hectares`（現行サイト・旧サイトとも一致）**<br>⚠️ 🔴 **品種比率だけが資料間で揺れる：現行サイト **`chardonnay … 80 % de la production`** ／ 旧サイト `dom_91` **`80% en Chardonnay et 20% en Pinot Noir`** ／ 旧サイト `dom_all` **`85% en Chardonnay et 15% en Pinot Noir`** ／ 旧サイト英語版 `¾ Chardonnay / ¼ Pinot Noir`**<br>⚠️ **いずれの頁にも日付が印字されていない。Batch 17 Cheval Blanc の教訓に従い「基準年不明」として扱う** |
| ⚠️ **生産量・輸出** | ✅ ⚠️ **旧サイトのみ：`20 appellations` ／ `100 000` あるいは `110 000 bouteilles par an`（同じ旧サイト内で 2 通り） ／ `des vins dans 33 pays du monde` ／ 英語版は `18 appellations` `100,000 bottles` `70% exported`**<br>🔴 **現行サイトはこれらの数字を**すべて削除している**。現在値は不明** |
| 🏛 **ドメイン** | 🏛 **`DOMAINEHUBERTLAMY.COM` — Verisign RDAP：登録 `2008-01-28` ／ 満了 `2028-01-28` ／ 最終更新 `2026-04-20`。18 年の継続登録。MX は `spool.mail.gandi.net`（A レコードは Hostinger）**<br>🔴 ⚠️ **`HUBERTLAMY.COM` は **2025-06-20 に第三者が登録**している。ネームサーバーは `NS1.PAVIETNAM.VN` / `NS2.PAVIETNAM.VN`（ベトナムのレジストラ）で、HTTP は無応答（`000`）。**🔴 **蔵のものではない。なりすまし監視対象として記録する**<br>🏛 **`domaine-hubert-lamy.com` / `hubert-lamy.com` / `lamy-hubert.com` / `domainelamy.com` は RDAP `404`（.com に未登録）** |
| 🔍 **canonical id** | 🔍 🔴 **`lamy-saint-aubin-2021`（`"La Princée"`）と `lamy-concis-du-champs-2021`（`"Le Concis du Champs"`）の **2 件**。両方 `vintage: "2021"`（Joseph Phelps 型の `vintage: "—"` ではない）<br>🔴 **蔵は白 15 種・赤 5 種の計 **20 キュヴェ**を掲げる。canonical はそのうち **2 件**しか持たない** |

---

## Overview

✅ **フランス、ブルゴーニュ、コート・ド・ボーヌ。サン=トーバン村（Côte-d'Or 21190）。
ラミィ家は 1640 年からこの村で葡萄を作り、1973 年に Hubert Lamy が自身のドメーヌを創設した。
当時は 8 ヘクタール弱、しかもほとんどが地方名（appellations régionales）だった。
1990 年代に購入・賃借・植栽で一気に拡大し、現在は 18,5 ヘクタール。**

✅ 🔴 **蔵の自己規定（現行サイト `La vigne`）——「**Les vignes de Saint-Aubin et des villages alentours,
Puligny-Montrachet, Chassagne-Montrachet, Santenay, sont le terrain de jeux de prédilection d'Olivier Lamy.**」**
✅ 🔴 **そして品質の方法論を 6 語で列挙する ——「**une sélection massale de qualité, **des densités de plantation plus élevées**,
un travail manuel exigeant, un palissage haut, une taille Poussard non traumatique et un travail des sols adapté**」**
🔴 **「より高い植樹密度」は、装飾ではなく蔵が自ら挙げる 6 本柱の 2 番目である。`Haute Densité` はここから来ている。**

### 🔴 製品体系（✅ 現行サイトの品揃え表を機械列挙。**この表が本ドシエの背骨である**）

| 色 | アペラシオン見出し | キュヴェ |
|---|---|---|
| **白** | **BOURGOGNE** | `Les Chataigners` |
| **白** | **SAINT-AUBIN**（村名） | `La Princée` |
| **白** | 🔴 **SAINT-AUBIN premier cru** | `Clos du Meix` ／ `Les Frionnes` ／ 🔴 **`Derrière chez Edouard`** ／ 🔴 **`Derrière chez Edouard Haute Densité`** ／ `Clos de la Chatenière` ／ `En Remilly` ／ `Les Murgers des Dents de Chien` |
| **白** | **SANTENAY premier cru** | `Clos des Gravières` |
| **白** | **PULIGNY-MONTRACHET** | `Les Tremblots Vieilles Vignes` ／ 🔴 `Les Tremblots Haute Densité` |
| **白** | 🔴 **CHASSAGNE-MONTRACHET**（村名） | 🔴 **`Le Concis du Champs`** |
| **白** | 🔴 **CHASSAGNE-MONTRACHET premier cru** | `Les Macherelles` ／ `Les Chaumées` |
| **白** | **CRIOTS BÂTARD-MONTRACHET** | 🔴 `Grand Cru Haute Densité` |
| **赤** | **SAINT-AUBIN premier cru** | `Derrière chez Edouard Vieilles Vignes` |
| **赤** | **SANTENAY** | `Clos des Hâtes` |
| **赤** | **SANTENAY premier cru** | `Clos des Gravières Vieilles Vignes` |
| **赤** | **CHASSAGNE-MONTRACHET** | `La Goujonne Vieilles Vignes` |

🔴🔴 **この表から 3 つの事実が直接読める。**
🔴 **① `Le Concis du Champs` は `CHASSAGNE-MONTRACHET` の下にある。`CHASSAGNE-MONTRACHET premier cru` は
**別の見出し**として存在し、そこには `Les Macherelles` と `Les Chaumées` しか入らない。→ 行 1 は村名ワインである。**
🔴 **② `Derrière chez Edouard` と `Derrière chez Edouard Haute Densité` は、同じ `SAINT-AUBIN premier cru` の下に
**2 つの独立した項目**として並ぶ。→ 行 2 の `unresolved` は構造的である。**
🔴 **③ `Haute Densité` は 3 つのアペラシオンに適用されている（Saint-Aubin 1er Cru / Puligny Les Tremblots /
Criots-Bâtard-Montrachet Grand Cru）。→ 単発のキュヴェ名ではなく、蔵を横断する**プログラム**である。**

🔍 **THÉSEUS における状態は「20 キュヴェに対して 2 レコード、しかもその 1 件は格付けを誤っている」。**

---

## History

⚠️ **前置き。蔵は年表頁を持たない。以下は現行サイトと旧サイト（Internet Archive 保存・FR 版）の記述だけで構成する。
第三者の記述で空白を埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| **1640** | **ラミィ家がサン=トーバンで葡萄栽培を始める**（「`Exploitation familiale depuis 1640`」「`La famille LAMY travaille la vigne à Saint-Aubin en Bourgogne, depuis 1640`」） | ✅ **現行サイト・旧サイト** |
| 🔴 **1973** | 🔴 **`Hubert Lamy` がドメーヌを創設。**父 `Jean Lamy` と長年働いた後の独立。当時 **8 ha 弱**、主に地方名 | ✅ **旧サイト `Historique`** |
| **1979 → 1981** | **手狭だった村中心部の醸造所に代わり、Hubert がより大きな醸造所の建設を決定（1979）→ 竣工（1981）** | ✅ **旧サイト（英語版）** |
| 🔴 **1990 年代** | 🔴 **拡大期。**購入・賃借：`Saint-Aubin 1er Cru "Clos de la Chatenière"` `"Derrière chez Edouard"` `"Murgers des Dents de Chien"` `"Clos du Meix"`、`Santenay "Clos de Hâtes"`、`Santenay 1er Cru "Clos des Gravières"`、`Chassagne-Montrachet 1er Cru "Les Chaumées"`<br>新規植栽（それまで未植栽の土地）：`Saint-Aubin 1er cru "En Remilly"`<br>🔴 **Pinot Noir → Chardonnay への植え替え：`Saint-Aubin "La Princée"`、`Saint-Aubin 1er Cru "Derrière chez Edouard"`、🔴 `Chassagne-Montrachet Le Concis du Champs`** | ✅ **旧サイト `Historique` / `Le Domaine`** |
| 🔴 **1995** | 🔴 **`Olivier Lamy` が父に合流。**醸造と Viticulture・Commercialisation du Vin を修め、仏国内外で研修。「**Il apporte des idées nouvelles qu'il expérimente tant à la vigne qu'à la cuverie**」 | ✅ **旧サイト** |
| 🔴 **1998-06-01** | 🏛 🔴 **SCEA `DOMAINE HUBERT LAMY` 法人設立（INSEE）。RCS 419 971 130 Dijon** | 🏛 **`recherche-entreprises` / ✅ `/mentions/`** |
| 🔴 **2000** | 🔴 **`Derrière chez Edouard` の Chardonnay 植樹年（1,68 ha）。**🔴 **`Derrière chez Edouard haute densité` の植樹年も **2000 年**である** | ✅ **旧サイト `LES VINS BLANCS`** |
| **2003** | **醸造施設を 600 m² → 1200 m² に拡張。圧搾ユニットを新設し空圧プレス 2 基を設置。白と赤を別々のカーヴで熟成させる体制に。瓶貯蔵も拡張** | ✅ **旧サイト** |
| **2005** | **`Karine` が合流（経営・販売）。**🔴 **同年、`Chassagne-Montrachet Le Concis du Champs`（0,92 ha）が植えられている** | ✅ **旧サイト** |
| 🏛 **2008-01-28** | 🏛 **`DOMAINEHUBERTLAMY.COM` 登録** | 🏛 **Verisign RDAP** |
| 🔴 **2024 → 2025** | 🔴 **サイト全面刷新。**旧 ISAGRI 製の多階層サイト（`Historique` / `Nos Terroirs` / `Viticulture` / `Vinification` / 畑別データ / `La Presse` 1997–2016 / 年別 `Actualité`）が、**実質 1 ページのサイト**に置き換わった。**Internet Archive の最終旧サイト捕捉は `2024-05-19`、`Copyright©2024 ISAGRI (1.32)`** | 🏛 **Internet Archive CDX** ／ ✅ **現行サイト** |

⚠️ 🔴 **蔵が年を書いていないこと：**`Haute Densité` の試みを始めた年、`Les Tremblots` と `Criots` の高密度区画の植樹年、
Hubert Lamy の引退年（存命かどうかも書かれていない）、Criots-Bâtard-Montrachet（0,05 ha・1975 年植樹）の取得年、
サイト刷新の正確な時期。

---

## Location

| | |
|---|---|
| **Country** | **France** |
| **Region** | **Bourgogne**（🔍 canonical も `region: "Burgundy"`） |
| 🔴 **蔵の所在** | ✅ 🏛 **`6 rue du Paradis` / `20 rue des Lavières`, **21190 Saint-Aubin**（Côte-d'Or）**<br>🏛 **INSEE コード：Saint-Aubin = `21541` ／ Chassagne-Montrachet = `21150`** |
| ✅ **展開する 4 村** | ✅ **`Saint-Aubin` / `Puligny-Montrachet` / `Chassagne-Montrachet` / `Santenay`**（＋ Bourgogne 地方名、＋ Criots-Bâtard-Montrachet Grand Cru） |
| 🏛 **Saint-Aubin という産地の規模** | 🏛 **CDC の記述（2009 年時点）：**`Le vignoble couvre, en 2009, une superficie d'environ **170 hectares**, dont **125 hectares classés en « premier cru »**, pour une production moyenne annuelle de 6200 hl de vins blancs et 2000 hl de vins rouges`<br>🔴 **1er cru が全体の 7 割超という、ブルゴーニュでも特異な構成である** |

### 🔴 ✅ 蔵が自分で書く土壌の 3 分類 —— **そして OBP 2 本がそれぞれどれに当たるかまで書いてある**

✅ **現行サイト（`La vigne`）：「**Principalement argilo-calcaires, on distingue trois familles de sols sur le domaine :
des marnes blanches sur le haut des coteaux ; au niveau géologique inférieur, des calcaires plus durs, sur des terroirs
plus solaires et enfin des éboulis calcaires Kimméridgiens décomposés et complexes.**」**

✅ 🔴 **旧サイト `Nos Terroirs` は、この 3 分類に**畑名を割り当てている**。これが本節で最も価値のある資料である：**

| 土壌 | 蔵の説明 | 該当する畑（蔵が挙げる例） |
|---|---|---|
| 🔴 **marnes blanches（白い泥灰土・斜面上部）** | ✅ **「**Ce calcaire est souple et les racines vont puiser les minéraux dans le calcaire**」** | 🔴 **`Derrière chez Edouard`** ／ `Tremblots` |
| **calcaires plus durs（硬い石灰岩・下位層・より日当たりが強い）** | ✅ **「**les racines poussent sur le calcaire dur et entre les failles, ces terroirs sont plus solaires**」** | `Clos du Meix` ／ `Chatenière` ／ `En Remilly` ／ `Murgers des Dents de Chien` ／ `Macherelles` |
| **calcaire décomposé et complexe（さらに数メートル下・古い石灰岩）** | ✅ **「**les racines descendent dans ce calcaire et cela confère une belle minéralité aux vins**」** | `Frionnes` ／ `Criots Bâtard Montrachet` |

🔴 **OBP 行 2 の `Derrière chez Edouard` は、蔵の分類では**斜面上部の白い泥灰土**である。卓上で使える一次情報である。**
⚠️ 🔴 **`Le Concis du Champs`（行 1）はこの 3 分類のどこにも名前が挙がっていない。**蔵は書いていない。**

✅ **土壌の物理条件（旧サイト `Viticulture`）：「**sols argilo-calcaires à dominantes calcaires, légers,
**peu profonds (10 à 30 cm)** et très caillouteux. L'exposition est **sud ou sud-est** selon les appellations.**」**
⚠️ **現行サイトはこの数値（10–30 cm）を削除している。**

### 🔴 ✅ OBP 2 本の畑データ（**旧サイトの畑別頁の逐語。現行サイトには存在しない**）

| | 🔴 **行 1：Le Concis du Champs** | 🔴 **行 2：Derrière chez Edouard Haute Densité** |
|---|---|---|
| ✅ **蔵が書くアペラシオン** | 🔴 **`Chassagne-Montrachet Le Concis du Champs`**（🔴 `1er Cru` の語なし） | 🔴 **`Saint-Aubin 1er Cru "Derrière chez Edouard haute densité"`** |
| ✅ **品種** | **Chardonnay** | **Chardonnay** |
| ✅ **面積** | 🔴 **`0,92 Ha`** | ⚠️ 🔴 **空欄（蔵が書いていない）**<br>参考：標準キュヴェ `Derrière chez Edouard` は **`1,68 Ha`** |
| ✅ **植樹年** | 🔴 **`2005`** | 🔴 **`2000`**（標準キュヴェと同年） |
| ✅ **由来** | 🔴 **Pinot Noir から Chardonnay へ植え替えられた区画の 1 つ** | 🔴 **同じく Pinot Noir から Chardonnay へ植え替えられた区画に挙がる** |
| ✅ **土壌（蔵の分類）** | ⚠️ **記載なし** | 🔴 **marnes blanches（斜面上部の白い泥灰土）** |
| 🏛 **地籍 lieu-dit** | 🏛 🔴 **`LE CONCIS DES CHAMPS`（Chassagne-Montrachet 21150）。**🔴 **`DES`。蔵とラベルとメニューはいずれも `DU`** | 🏛 **`DERRIERE CHEZ EDOUARD`（Saint-Aubin 21541）。**⚠️ **近傍に `LES TRAVERS DE CHEZ EDOUARD` という別 lieu-dit もある** |
| 🏛 **INAO 1er cru 表** | 🔴 **不在**（Chassagne CDC・陽性対照 4 件は在る） | ✅ 🔴 **在る。`« Derrière Chez Edouard »`（Saint-Aubin CDC・30 climat 中の 1 つ）** |

### 🏛 🔴 地籍照合の方法と陽性対照

🏛 **DGFiP / Etalab 公開地籍（`cadastre.data.gouv.fr` の `lieux_dits` GeoJSON）を 2 コミューンについて全件取得した。**
🔴 **Chassagne-Montrachet（21150）：lieu-dit **118 件**。`LE CONCIS DES CHAMPS` が実在する。
陽性対照として `LA MALTROIE` `LES CHAUMEES` `LES MACHERELLES` `MORGEOT` の 4 件がいずれも解決する。**
🔴 **Saint-Aubin（21541）：lieu-dit **116 件**。`DERRIERE CHEZ EDOUARD` が実在する。`Concis` は 0 件。**
→ 🔴 **`Les Godeaux` / `Vauzelle Terme` の先例と同じ手順で、両キュヴェ名が地籍上の実在地名であることを確定した。
同時に `du` / `des` という定冠詞レベルの差も検出した。**

❓ **公式に無い**: `Haute Densité` 区画の面積・畝間・株間・実測密度・台木、`Le Concis du Champs` の土壌と標高、
各畑の収量、`Derrière chez Edouard` の標準キュヴェと Haute Densité キュヴェの区画境界。

---

## Farming

### ✅ 蔵が自分で書いていること

| 項目 | 現行サイト（2026） | 旧サイト（〜2024） |
|---|---|---|
| 🔴 **農薬・防除** | ✅ 🔴 **「**Pour les traitements, le domaine privilégie les produits agréés en **Agriculture Biologique**.**」** | ✅ 🔴 **「**le Domaine Hubert Lamy travaille en **lutte raisonnée ou intégrée** : les produits utilisés respectent la faune existante et ne sont utilisés qu'en cas de nécessité.**」** |
| **施肥** | ⚠️ **記載なし** | ✅ **「**Aucun engrais chimique n'a été utilisé depuis 10 ans dans les vignes du Domaine, mais des amendements à base de **compost organique** sont apportés de façon raisonnée.**」** |
| 🔴 **剪定** | ✅ 🔴 **「**une taille **Poussard** non traumatique**」／「**Après une taille « Guyot Poussard » de novembre à mars**」（白・赤とも同じ） | ✅ 🔴 **「**Les chardonnay ont une taille dite **"Guyot"** alors que les pinots noirs ont une taille dite **"Cordon Royat"**.**」**（🔴 **品種で分けていた**） |
| **耕起** | ✅ **「**les parcelles sont labourées au tracteur ou **au treuil** quand la pente est trop accentuée**」**（急斜面はウインチ牽引） | ✅ **「**Toutes les parcelles où le tracteur peut passer sont labourées.**」** |
| **樹冠管理** | ✅ **`ébourgeonnage`（5 月）→ `palissage`（6 月）。**🔴 **「**Les vignes sont rognées **très haut** ou **tressées**.**」**（＝摘芯を高く残す／枝を編む） | ✅ **同左 ＋ 🔴 **`vendange en verte`（8 月の摘房）**。現行サイトは摘房への言及を削除している** |
| 🔴 **密度・植栽** | ✅ 🔴 **「**une **sélection massale** de qualité, des **densités de plantation plus élevées** … un **palissage haut****」** | ✅ 🔴 **数値の例：`SAINT-AUBIN 1er CRU CLOS DU MEIX : Plantation de densité de **14000 pieds/ha**`** |
| **収穫** | ✅ **「**une quarantaine de personnes pour une **récolte manuelle** en bacs ou en petites caisses**」** | ✅ **同左（`environ 40 vendangeurs`・9 月）** |

🔴 **重要な観察：現行サイトは「lutte raisonnée」を落とし「produits agréés en Agriculture Biologique」に置き換えた。
これは**認証の主張ではなく、資材の選択の主張**である。動詞は `privilégie`（＝優先する）であって `est certifié` ではない。**

### 🏛 🔴 公的名簿による照合（**陽性対照つき**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio 公開 API**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=…` | 🔴 **`SIRET 41997113000028` → `nbTotal 0`。**🔴 **`SIREN 419971130` でも `0`。**<br>🔴 **陽性対照 2 件（同一エンドポイント・同一手順）：**<br>　🏛 **`77824531600014`（SCE **DOMAINE LEFLAIVE**）→ `nbTotal 1`・`Ecocert France` / `ENGAGEE` / **engagement `1998-07-16`****<br>　🏛 **`77826940700020`（**DOMAINE DE LA ROMANÉE-CONTI**）→ `nbTotal 1`・`Ecocert France` / `ENGAGEE` / **engagement `2008-12-17`****<br>→ 🔴 **API は正しく機能している。Domaine Hubert Lamy は**有機事業者として登録されていない**（真の不在であって到達失敗ではない）** |
| 🔴 **Famille Moussé 型の検査（brief 指示）** | 🔴 **適用不能である。**「認証の初回 engagement 日が 2021 年収穫より後か」を問う以前に、**engagement 自体が存在しない**。<br>🔴 **したがって 2021 年のボトルについて、有機に関することは**どちらの方向にも言えない**。「認証がある」も「転換中である」も言わない** |
| ⚠️ **Bruno Clair 型の検査（反例先例）** | ⚠️ 🔴 **本件は Bruno Clair 型では**ない**。Bruno Clair は「なぜ認証を取らないか」を書面で説明していた。<br>🔴 **Hubert Lamy は認証について**一言も説明していない**。肯定も否定も理由も無い。単に「AB 認可資材を優先する」とだけ書く** |
| ⚠️ **ビオディナミ（Demeter / Biodyvin）** | ⚠️ 🔴 **蔵は `biodynamie` / `biodynamique` を現行サイト・旧サイトのいずれにも **1 度も書いていない**。<br>🔴 **主張が無いので照合対象が無い。本書は Demeter / Biodyvin の名簿を引かず、「蔵は主張していない」とだけ記録する** |

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **言ってよい：**
**「防除では有機農業で認可された資材を優先する、と蔵は書いています。剪定はギヨ・プサール、収穫は 40 人ほどで手摘み、
急斜面はトラクターが入らないのでウインチで耕します。枝は高く伸ばして摘芯せず、編み込むこともあります。」**

🔴 **言わない：**
**「オーガニックです」「ビオ認証です」——🏛 **Agence Bio に登録が無い**（陽性対照 2 件で API の動作を確認済）。**
**「ビオディナミです」——蔵は 1 度も書いていない。**
**「無農薬です」——蔵が書くのは資材の**選択**であって不使用ではない。**

❓ **公式に無い**: 被覆作物の有無と草種、堆肥の現在の運用、認証を取らない理由、収量制限、`Haute Densité` 区画の
農作業が他と違うのかどうか。

---

## Winemaking

### 🔴 ✅ 蔵の醸造 —— **旧サイトと現行サイトで、明確に、そして大きく変わっている**

🔴 **これは表記ゆれではない。工程そのものの変更であり、蔵の 2 つの資料が別の造りを記述している。**

| 項目 | 🔴 **現行サイト（2026）** | **旧サイト（〜2024）** |
|---|---|---|
| **白・搾汁** | ✅ **`foulés puis pressés **lentement** dans un pressoir pneumatique, **peu débourbés**`** | ✅ **`pressés **doucement** dans un pressoir pneumatique, peu débourbés`**（`foulage` の記載なし） |
| 🔴 **白・容器** | ✅ 🔴 **`fûts (**350 litres**) ou demi-muids (**600 litres**), **foudre (1800 litres)**, **wineglobe** ou **amphore**`** | ✅ 🔴 **`fûts (**300 litres**) ou demi-muids (600 litres), **agés de 1 à 5 ans**`**（🔴 **foudre / wineglobe / amphore は無い**） |
| **樽齢** | ✅ 🔴 **`Peu ou pas de fûts neufs en fonction des cuvées`** | ✅ **`agés de 1 à 5 ans`**（中間版の旧サイトは **`agés de 3 à 15 ans`**） |
| **白・発酵** | ✅ **`température contrôlée en fûts et une cave froide favorisent une fermentation alcoolique **longue**, avec des **levures naturelles**`** | ✅ **同旨 ＋ 🔴 **`jusqu'à **90 jours**`** という日数、`Les vins sont **peu bâtonnés**`** |
| **白・MLF / 清澄** | ⚠️ **現行サイトは記載を落としている** | ✅ 🔴 **`La fermentation malo-lactique … se fait en fûts` ／ `soutirés au mois d'août`, `**collés à la caséine**`, `filtrés légèrement au **Kieselgur**`, `Les doses de **SO2** sont apportées en fonction des analyses`** |
| 🔴 **白・熟成期間** | ✅ 🔴 **`La mise en bouteilles se fait après **24 mois** d'élevage`** | ✅ 🔴 **`après **12 à 18 mois** d'élevage`** |
| 🔴 **赤・除梗** | ✅ 🔴 **`La proportion de **vendange entière** varie de **50 à 100 %** en fonction du terroir et du millésime`** | ✅ 🔴 **`éraflés à **100 %**`**（＝全房ゼロ） |
| **赤・醸し** | ✅ **`environ **15 jours**, avec des pigeages et des remontages raisonnés`** | ✅ **`environ **20 jours**`** |
| **赤・熟成** | ✅ **`mis en bouteilles après **24 mois** d'élevage`（MLF は樽で）** | ✅ **`fûts de 1 à 3 ans` ／ `soutirés au mois de septembre` ／ `**12 à 18 mois**`** |
| **共通** | ✅ **`chaque parcelle est vinifiée et élevée séparément`**（両版に共通する唯一の芯） | ✅ **同左** |

🔴🔴 **要点：白の熟成は 12–18 か月 → **24 か月**へ、赤の全房は 0% → **50–100%** へ、容器は樽のみ → **フードル・ワイングローブ・アンフォラ**へ。
どれも大きな変更である。**
⚠️ 🔴 **いつ変わったのかを蔵は書いていない。**旧サイトの最終捕捉は 2024-05-19、現行サイトは 2025 年以降である。
🔴 **したがって OBP の **2021 年**産が、旧記述の造りなのか現記述の造りなのかは**確定できない**。**
🔴 **ただし 1 点だけ言える —— 現行サイトが「白は 24 か月熟成の後に瓶詰め」と言い、2021 年産は少なくとも 2023 年以降の
瓶詰めになる。24 か月体制の記述と時期的に矛盾はしない。**⚠️ **これは整合性の観察であって、蔵の言明ではない。**

### 🏛 🔴 Saint-Aubin CDC との照合（**cahier des charges を実取得して確認した**）

| 条項 | 逐語 | 行 2 への当てはめ |
|---|---|---|
| 🏛 **I. 名称** | **`initialement reconnue par le décret du **31 juillet 1937**`** | **AOC Saint-Aubin の起点** |
| 🏛 🔴 **II. 2°/3° ＋ LISTE DES CLIMATS** | 🔴 **30 climat を列挙。**🔴 **`- « **Derrière Chez Edouard** » ;`（左列 2 番目）** | 🔴 🔴 **行 2 の `Saint-Aubin Premier Cru` は**正しい**。climat も公式表に実在する** |
| 🏛 🔴 **VI. a) Densité de plantation** | 🔴 **「**Les vignes présentent une densité **minimale** à la plantation de **9000 pieds par hectare**, avec un écartement, entre les rangs, **inférieur ou égal à 1,25 mètre** et un écartement, entre les pieds sur un même rang, **supérieur ou égal à 0,50 mètre** ; Les vignes peuvent être plantées **en foule** sous réserve de respecter la densité minimale à la plantation et un écartement, entre les pieds, supérieur à 0,50 mètre.**」** | 🔴 🔴 **CDC が課すのは**下限**であって上限ではない。したがって `Haute Densité` は CDC と何ら衝突しない**<br>🔴 **高密度を実際に縛るのは「株間 ≥0,50 m」の側である。畝間の上限は 1,25 m なので、密度は**畝を狭めることで**しか稼げない**<br>⚠️ 🔴 **蔵は自分の畝間・株間を公表していない。したがって実密度は生産者資料から検証できない** |
| 🏛 🔴 **X. 地域との関係** | 🔴 **CDC 自身が地域の慣行として「**notamment des **densités de plantation supérieures à 9000 pieds par hectare**.**」と書く** | 🔴 **高密度は Saint-Aubin の地域慣行として CDC に明記されている。蔵の実践はその延長線上にある** |
| 🏛 **X. 熟成の慣行** | **「**L'usage est d'élever les vins pendant une période d'au moins **9 mois**…**」** | 🔴 **蔵の 24 か月は地域慣行の下限の 2 倍以上である** |

### 🔴 ✅ ラベルから取れた分析値（🏛 TTB COLA 添付画像の実読）

| 項目 | 🔴 **Le Concis du Champs** | 🔴 **Derrière chez Edouard Haute Densité** |
|---|---|---|
| 🔴 **実読したヴィンテージ** | 🔴 **`2012`（COLA `18283001000446`）／ `2016`（COLA `23215001000111`）** | 🔴 **`2019`（COLA `26126001000834`）** |
| **アルコール** | ✅ **`Alc. 13 % vol.`**（2012・2016 とも側面帯） | ✅ **`13% ABV`**（2019・オーバープリント） |
| **容量** | ✅ **`750 ml`** | ✅ **`750ML`** |
| 🔴 **生産本数** | ⚠️ **記載なし** | 🔴 **`**1390 FLACONS RÉCOLTÉS**`（2019 年）** |
| **瓶詰表示** | ✅ **`MIS EN BOUTEILLE AU DOMAINE PAR HUBERT LAMY **PROPRIÉTAIRE-RÉCOLTANT**`** | ⚠️ **フロントラベルには無い（2019 年画像の可読範囲）** |
| **ロット** | ✅ **`L.6OU`（2012）／`L.COMB`（2016）** | ⚠️ **未確認** |
| 🔴 **2021 年** | 🔴 🔴 **未取得** | 🔴 🔴 **未取得** |

⚠️ 🔴 **強い但し書き：上の数値はいずれも **2021 年のものではない**。**
🔴 **`13%` も `1390 本` も、OBP が売っている 2021 年のボトルに転用してはならない。**
🔴 **蔵は per-vintage の技術資料を **1 件も**公表していない（次節で証明する）。**

### 🔴 ✅ 「per-vintage 資料が存在しない」ことの証明（**brief 規則 7：不在を証明して止める**）

🔴 **本節は「見つからなかった」ではなく「無いことを測った」記録である。**

| 経路 | 結果 |
|---|---|
| **① 現行サイトの全ページ** | 🔴 **`/`・`/mentions/`・`/politique-de-confidentialite/`・`/cookies/` の 4 頁で全部である。ヴィンテージ頁・技術資料頁・`.pdf` リンクは **0 件**。ページ内に `2021` という文字列も **0 件**** |
| **② サイトマップ** | 🔴 **`robots.txt` に `Sitemap:` 行なし。`sitemap.xml` / `sitemap_index.xml` / `sitemap.xml.gz` はいずれも HTTP **`404`**。列挙すべき URL 空間が存在しない** |
| 🔴 **③ Internet Archive CDX・ドメイン全史・PDF 限定** | 🔴 **`mimetype:application/pdf` でフィルタして **0 件**。2009〜2026 の全捕捉を通じて、この蔵は PDF を 1 件も配信していない**<br>⚠️ **旧サイトの `QUAND LES BOIRE` 頁に `conseil 2009.pdf` へのリンク文字列は残るが、ファイル自体は 1 度も捕捉されていない** |
| **④ 旧サイトのヴィンテージ系コンテンツ** | 🔴 **`La Presse` は **1997〜2016**、`Actualité/Météo` は **2003・2006・2007・2008** で止まる。2021 年の記述は存在しない**<br>⚠️ **`METEO 2006` `Méteo 2007` のような作柄記事は書かれていた時期があるが、2010 年代半ばで途絶している** |
| 🔴 **⑤ `robots.txt` の `Disallow: /document/`** | 🔴 **`/document/` は**取得していない**（`D-2026-08-06-12`）。**🔴 **ディレクトリ名から見て、蔵が資料を置くならここである可能性が高い。**<br>🔴 🔴 **したがって本書は「蔵は 2021 年の技術資料を持っていない」とは**一切言わない**。「公開されている経路からは取得できない」だけである** |

🔴🔴 **Batch 11 の形の分類 —— 本件はどれにも当てはまらず、**新しい形**である。**

| Batch 11 の形 | 本件 |
|---|---|
| 公開が止まったがアーカイヴで回収可能 | ❌ **違う。サイトは生きており `© 2026` で現行である** |
| サイトが古いヴィンテージで凍結 | ❌ **違う。凍結ではなく更新されている** |
| ドメインは持つが一度も公開せず | ❌ **違う。2008〜2024 は非常に情報量の多いサイトだった** |
| ドメイン未登録 | ❌ **違う** |
| 🔴 **本件＝「刷新による後退」** | 🔴 **蔵は 16 年かけて畑別データ・土壌分類・醸造工程・作柄記事を積み上げたサイトを持っていた。
2024〜2025 年にそれを**実質 1 ページのブローシャー**に置き換え、**畑別面積・植樹年・密度の数値・醸造の詳細・作柄記事のすべてを削除した**。
一次資料は失われてはいないが、**現行サイトからは取れず、Internet Archive にしか無い**** |

→ 🔴 **remedy：本ドシエの畑別データはすべて Internet Archive 由来である。同ドメイン・生産者著作なので `✅` として扱うが、
**基準年は 2024 年以前**である。以後の変更は追跡できない。** → Open Questions 4

### ⚠️ 🔴 2021 年について

🔴 **2021 年はブルゴーニュ白にとって霜害の年として知られるが、**この蔵は 2021 年について一言も書いていない**。**
🔴 **収量についても、霜についても、生産量についても、蔵の資料に記述は 0 件である。**
🔴 **本書は 2021 年について**何も書かない**。一般論で埋めない。** → Open Questions 5

---

## Style

⚠️ 🔴 **重大な制約：蔵は OBP 2 本のいずれについても、公式テイスティングノートを公表していない。**
🔴 **現行サイトの品揃え表は `Terroir / cépage / vendange / cuvée / arômes / millésimes` という
**6 つの見出しだけ**を持ち、その中身は空である（JS で開くアコーディオンだが、HTML に本文が存在しない）。**
🔴 **旧サイトにも 2 本のノートは無い。したがって本節に書けるのは**造りから導かれる構造**だけであり、
第三者の評は 1 件も使わない。**

### ✅ 蔵の資料だけで言える 2 本の対比

| | 🔴 **行 1：Le Concis du Champs** | 🔴 **行 2：Derrière chez Edouard Haute Densité** |
|---|---|---|
| **格付け** | 🔴 **Chassagne-Montrachet **村名**（climat 名つき）** | 🔴 **Saint-Aubin **Premier Cru**** |
| **土壌（蔵の分類）** | ⚠️ **蔵は書いていない** | 🔴 **marnes blanches（斜面上部の白い泥灰土）。蔵は「石灰が柔らかく、根が石灰からミネラルを汲み上げる」と書く** |
| **樹齢（2021 年時点）** | 🔴 **2005 年植樹 ＝ **約 16 年**** | 🔴 **2000 年植樹 ＝ **約 21 年**** |
| **密度** | ⚠️ **不明（標準）** | 🔴 **`haute densité`。**⚠️ **数値は蔵が自分の畑については書いていない** |
| **面積** | 🔴 **0,92 ha** | ⚠️ **不明（同 climat の標準キュヴェは 1,68 ha）** |
| **希少性** | ⚠️ **不明** | 🔴 **2019 年のラベル実読で **1390 本**。**⚠️ **2021 年の本数は不明** |
| 🔍 **OBP 価格** | 🔍 **$580** | 🔍 **$3,200（🔴 **5.5 倍**）** |

🔴 **卓上で言える構造的な違いは 3 つだけであり、それで十分である ——**
🔴 **① 格付けが違う（村名 vs 1er Cru） ② 樹齢が違う（約 16 年 vs 約 21 年） ③ 植栽密度の考え方が違う。**
🔴 **香味の describe は蔵が書いていないので、蔵の言葉としては語れない。**

### ✅ 蔵が全キュヴェに共通して述べる造りの狙い

✅ **「**Au domaine Hubert Lamy, chaque parcelle est vinifiée et élevée séparément.
L'objectif, que **chaque vin conserve le caractère de son terroir**.**」**
✅ **「**Produire des raisins de qualité et vinifier des vins qui ont **le goût du terroir** demande un travail intense
et une réflexion permanente**」**
🔴 **蔵が自分で置く価値の軸は「テロワールの味」であり、樽でも抽出でもない。
`Peu ou pas de fûts neufs` と `levures naturelles` と `cave froide` はすべてその軸に沿っている。**

---

## Important Cuvées

### 🔴🔴 まず論点 ① を決着させる —— `Le Concis du Champs` は Premier Cru か

| 検証 | 結果 |
|---|---|
| ✅ **蔵の品揃え表での位置** | 🔴 **`CHASSAGNE-MONTRACHET` の下。**🔴 **`CHASSAGNE-MONTRACHET premier cru` は別見出しで、`Les Macherelles` `Les Chaumées` のみ** |
| ✅ **蔵の畑別頁の表記** | 🔴 **`Appellation : **Chassagne-Montrachet Le Concis du Champs**`。**🔴 **同じ頁の隣の行は `Chassagne-Montrachet **1er Cru** "Les Chaumées"` と明示的に書く。書き分けている** |
| ✅ 🔴 **蔵自身のフロントラベル（2012・2016 実読）** | 🔴 🔴 **`CHASSAGNE-MONTRACHET` ／ `Le Concis du Champs` ／ `Appellation d'Origine Contrôlée`。**🔴 **`1er Cru` は無い** |
| 🏛 🔴 **INAO Chassagne-Montrachet CDC** | 🔴 **1er cru climat 表に `Concis` **0 件**。陽性対照 `Les Macherelles` `Les Chaumées` `Morgeot` `La Maltroie` は在る**<br>🏛 **CDC §II は「**Le nom de l'appellation d'origine contrôlée peut être complété d'un **nom de climat d'origine** ou de la mention « premier cru » ou de l'un et de l'autre**」と定める**<br>→ 🔴 **`Chassagne-Montrachet Le Concis du Champs` は「村名 ＋ climat d'origine」という**適法かつ 1er cru ではない**表示形式である。ラベルはまさにこれ** |
| 🏛 **DGFiP 地籍** | ✅ **`LE CONCIS DES CHAMPS` は実在の lieu-dit（21150・118 件中）。**🔴 **定冠詞が `des`。蔵・ラベル・メニューは `du`** |
| 🔴 ⚠️ **唯一の反証** | 🏛 ⚠️ 🔴 **米国向け**裏**ラベル（COLA `15041001000094`・2015 承認・輸入元作成）だけが `1ER CRU LE CONCIS DU CHAMP` / `APPELLATION CHASSAGNE MONTRACHET 1er CRU CONTROLÉE` と書く** |
| 🔴 **判定** | 🔴 🔴 **`Le Concis du Champs` は **Chassagne-Montrachet 村名**の、climat 名を伴うワインである。Premier Cru ではない。**<br>🔴 **5 経路が村名で一致し、輸入元の裏ラベル 1 件だけが 1er Cru と書く。**<br>🔴 **canonical の `subregion: "Chassagne-Montrachet Premier Cru"` は**誤り**であり、その出所は輸入元の裏ラベルと同型である** |

### 🔴🔴 論点 ② —— `Haute Densité` は公式キュヴェ名の一部か、蔵が付す記述語か

| 検証 | 結果 |
|---|---|
| ✅ **蔵の品揃え表** | 🔴 **`Derrière chez Edouard` と `Derrière chez Edouard Haute Densité` を**別項目**として並べる。→ 製品を区別する語である** |
| ✅ **蔵の畑別頁** | 🔴 **`Appellation : Saint-Aubin 1er Cru "**Derrière chez Edouard haute densité**"` —— 引用符の**内側**に入れている** |
| 🏛 🔴 **TTB COLA `Fanciful Name` 欄** | 🔴 **`DERRIERE CHEZ EDOUARD HAUTE DENSITE`。**🔴 **`Fanciful Name` は米国法上「ラベルに表示される空想的名称」の欄である** |
| ✅ 🏛 🔴 **物理ラベル実読（2019 年・COLA `26126001000834`）** | 🔴 🔴 **`Haute Densité` は**フロントラベルに独立した 1 行として、climat 名と同じ青の筆記体で印字されている**。<br>🔴 **順序：`SAINT-AUBIN 1ER CRU` → `Derrière chez Edouard` → `Appellation d'Origine Contrôlée` → **`Haute Densité`** → `2019`** |
| ✅ **蔵を横断する適用** | 🔴 **`Les Tremblots Haute Densité`（Puligny）／`Criots Bâtard-Montrachet Grand Cru Haute Densité` にも同じ語を使う。→ 蔵のプログラム名でもある** |
| 🔴 **判定** | 🔴 🔴 **両方である。**`Haute Densité` は蔵が複数のアペラシオンに適用する**プログラムの名**であり、**同時に個々のボトルのラベルに印字される製品名の一部**である。<br>🔴 **したがって `Derrière chez Edouard` と `Derrière chez Edouard Haute Densité` は**別のワイン**であり、キュヴェ次元で区別されねばならない |

### 🔴 論点 ③ —— `Haute Densité` の実際の植栽密度

| 問い | 蔵が言っていること | 判定 |
|---|---|---|
| **密度は何本／ha か** | ✅ 🔴 **「**la vigne était cultivée à haute densité soit **environ 30 000 pieds par hectare****」——ただし主語は「フィロキセラ以前のブルゴーニュ」である** | ⚠️ 🔴 **蔵は自分の区画の密度を**数値で書いていない**。30,000 は歴史的参照値である |
| **なぜ高密度か** | ✅ 🔴 **「**nos ancêtres … avaient constaté une **concurrence bénéfique pour le système racinaire**, la qualité des raisins et du vin**」** | ✅ **蔵自身の説明。使ってよい** |
| **どの区画か** | ✅ **「**Cette cuvée est issue d'un **petit vignoble** planté à haute densité dans le climat derriere chez edouard**」** | ✅ **`Derrière chez Edouard` の中の小区画である |
| **いつ植えたか** | ✅ 🔴 **`Date de plantation : **2000**`** | ✅ **確定。2021 年産なら樹齢約 21 年 |
| **面積は** | ⚠️ **空欄** | ⚠️ **未公表 |
| **比較対象** | ✅ 🔴 **同じ蔵の `Clos du Meix` は `**14000 pieds/ha**`（蔵が数値で明記した唯一の例）** | ✅ **蔵の「標準」がすでに CDC 下限 9,000 の 1.5 倍であることは言える |
| 🏛 **法の枠** | 🏛 🔴 **Saint-Aubin CDC：最低 9,000 本/ha、畝間 ≤1,25 m、株間 ≥0,50 m。上限なし。CDC 自身が「9,000 超の密度」を地域慣行として記す** | ✅ 🏛 **高密度は適法かつ地域慣行の延長である |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 2 行**）

**2 行に共通する事実**
🔍 **`source_section` `FRANCE | WHITE > BURGUNDY`／`source_producer_raw` `Hubert Lamy`／`normalized_producer` `hubert lamy`／
`proposed_canonical_producer` `Domaine Hubert Lamy`（`producer:domaine-hubert-lamy`）／`normalized_vintage` `2021`／
`producer_state` **`exact`**／`_collision_risk` `LOW`／`source_quality_flags` 空。**
🔍 **evidence の第 1 行は 2 行とも「`正規化トークン集合一致: 'Hubert Lamy' ≡ 'Domaine Hubert Lamy'`」。**

#### 🔴🔴 行 1 —— `obp-beverage-2026-08:ec54e27541`（**2021 Le Concis du Champs** / **$580** / `FRANCE | WHITE > BURGUNDY`）

🔍 **`match_state` **`exact`** ／ `producer_state` `exact` ／ `cuvee_state` **`exact`** ／ `vintage_state` **`exact`** ／ `confidence` **`1.0`**
`proposed_canonical_cuvee` `"Le Concis du Champs"`（`cuvee:domaine-hubert-lamy-le-concis-du-champs`）
evidence ③ `canonical に vintage 2021 実在（保有: 2021）`**

| 検証 | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **蔵の品揃え表 ＋ 旧サイト畑別頁（0,92 ha・2005 年植樹）＋ 🏛 TTB COLA 37 件 ＋ 物理ラベル 2 ヴィンテージの 4 経路** |
| 🔴 **格付け** | 🔴 🔴 **`Chassagne-Montrachet` **村名**。Premier Cru ではない（上記 5 経路）** |
| 🔴 **ラベル実読（2012 / 2016）** | ✅ 🔴 **`Hubert Lamy`（筆記体） / `Saint-Aubin` / `CHASSAGNE-MONTRACHET` / `Le Concis du Champs`（青） / `Appellation d'Origine Contrôlée` / `2012`\|`2016` / `Grand Vin de Bourgogne`**<br>🔴 **側面帯：`MIS EN BOUTEILLE AU DOMAINE PAR HUBERT LAMY PROPRIÉTAIRE-RÉCOLTANT · SAINT-AUBIN · CÔTE-D'OR · FRANCE`、`750 ml`、`Alc. 13 % vol.`**<br>🔴 **`1er Cru` は 0 件** |
| 🔴 **メニュー印字は正しいか** | 🔴 🔴 **正しい。**`'Le Concis du Champs,' Chassagne-Montrachet` はラベルの逐語であり、格付けも正しい<br>🔴 **`_parts.appellation = "chassagne montrachet"`、`rank = null` も**正しい** |
| 🔴 🔍 **canonical は正しいか** | 🔴 🔴 **正しくない。**`subregion` が `Chassagne-Montrachet **Premier Cru**`。→ §Canonical Conflict ① |
| 🔍 🔴 **`confidence 1.0` の意味** | 🔴 🔴 **「canonical に一致した」であって「canonical が正しい」ではない。**本行は matcher としては完璧に動作しており、**誤っているのは照合先の値である** |
| ✅ **蔵の per-vintage 資料（2021）** | 🔴 **存在しない**（§Winemaking で証明済） |
| 🔴 **物理ラベル案件か** | 🔴 **2021 年ラベルは**未取得**。ただし 2012 / 2016 の 2 ヴィンテージで表示形式が同一であることを確認しており、格付けの判定に 2021 年ラベルは不要である |

#### 🔴🔴 行 2 —— `obp-beverage-2026-08:6b1b70ec79`（**2021 Derrière Chez Edouard-Haute Densité** / 🔴 **$3,200** / `FRANCE | WHITE > BURGUNDY`）

🔍 **`match_state` **`unresolved`** ／ `producer_state` `exact` ／ `cuvee_state` `unresolved` ／ `vintage_state` `unresolved` ／ `confidence` **`0.0`**
`proposed_canonical_cuvee` `null`
evidence ② `'Domaine Hubert Lamy' の canonical キュヴェ 2 件に一致無し: 'Derrière Chez Edouard-Haute Densité'`**

| 検証 | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **蔵の品揃え表（独立項目）＋ 旧サイト畑別頁（2000 年植樹）＋ 🏛 TTB COLA 3 件 ＋ 物理ラベル 1 ヴィンテージ |
| 🔴 **格付け** | ✅ 🏛 🔴 **`Saint-Aubin Premier Cru` は**正しい**。**🏛 **INAO CDC の 30 climat 表に `« Derrière Chez Edouard »` が在る。ラベルも `SAINT-AUBIN 1ER CRU` と刷る** |
| 🔴 **綴りの文字単位照合** | 🏛 **INAO：`Derrière **C**hez Edouard`**<br>✅ **蔵とラベル：`Derrière **c**hez Edouard`**<br>🔍 **メニュー：`Derrière **C**hez Edouard`** → 🔴 **メニューは INAO と一致し、蔵と 1 文字違う**<br>🔍 ⚠️ **メニューが足す `-`（`Edouard-Haute`）はメニュー側の作字。ラベルでは 2 行に分かれる |
| 🔴 **ラベル実読（2019）** | ✅ 🔴 **`Hubert Lamy` / `Saint-Aubin` / `SAINT-AUBIN 1ER CRU` / `Derrière chez Edouard`（青） / `Appellation d'Origine Contrôlée` / **`Haute Densité`（青）** / `2019` / `Grand Vin de Bourgogne` / 🔴 **`1390 FLACONS RÉCOLTÉS`** / オーバープリント `WHITE WINE 750ML 13% ABV`** |
| 🔴 🔍 **`unresolved` は gap か、到達不能か** | 🔴 🔴 **到達不能である。**canonical の 2 キュヴェ在庫に無いだけでなく、**同一生産者・同一アペラシオン・同一格付け・同一ヴィンテージで `Derrière chez Edouard` と `Derrière chez Edouard Haute Densité` が併存する**ため、キュヴェ文字列の内部にしか区別軸が無い<br>🔴 **Batch 10 Olivier Leflaive `Récolte du Domaine` と同型。gap として単純に 1 件追加すると、標準キュヴェとの区別が失われる |
| 🔴 **同名ワインは何本あるか** | 🔴 **3 本。**① 白 `Derrière chez Edouard`（1,68 ha・2000 年植樹） ② 白 `Derrière chez Edouard Haute Densité`（2000 年植樹） ③ 赤 `Derrière chez Edouard Vieilles Vignes`（Pinot Noir・0,95 ha・1960 年植樹）<br>🔴 **色でも樹齢でも区別が必要になる |
| 🔍 **matcher の挙動** | ✅ 🔴 **evidence は**正確**である。canonical のこの生産者のキュヴェは実測ちょうど **2 件**であり、そのいずれとも一致しない。**`unresolved` / `0.0` は正しい出力である |
| ✅ **蔵の per-vintage 資料（2021）** | 🔴 **存在しない** |
| 🔴 **物理ラベル案件か** | 🔴 🔴 **2021 年ラベルの取得は**価値が高い**。2019 年ラベルには生産本数が刷られており、2021 年も同様なら $3,200 の希少性を一次資料で裏づけられる |

### 🏛 🔴 TTB COLA から測った「この蔵の米国流通の実像」（**参考。事実源ではなく登録簿の記録**）

🏛 **ブランド `HUBERT LAMY` で 2012-01-01〜2026-08-08 に **603 件**の COLA が存在する。**
🔴 **`Le Concis du Champs` 系 37 件、`Derrière Chez Edouard` 系 120 件、`Haute Densité` 系 16 件。**

⚠️ 🔴 **そして登録簿は自分の誤りも一緒に返してくる（brief が警告したハザード b の実測）：**

| 誤りの種類 | 実例 |
|---|---|
| 🔴 **ブランド名の誤記** | **`26172001000048` の `Brand Name` は `**HUBERY LAMY**`（2026-06-25 承認）** |
| 🔴 **キュヴェ名の誤記** | **`23326001000357` の `Fanciful Name` は `**CUVEE HAUT DENSITE**`（`Haute` の `e` が落ちている）** |
| 🔴 **色の誤分類（白を赤として登録）** | **`14062001000138`（Le Concis du Champs）／`25307001000122`（同）／`26172001000048`（Haute Densité）の 3 件が `Class/Type` **`80 TABLE RED WINE`** で登録されている。いずれも Chardonnay の白である** |
| 🔴 **同一ワインの名称ゆれ** | **`LE CONCIS DU CHAMPS` / `LE CONCIS DU CHAMP` / `LE CONCIS DE CHAMP` / `CONCIS DU CHAMPS` の 4 通り** |
| 🔴 **添付ファイル名が中身と一致しない** | **`CONCIS-FRT-291X291.jpg`（＝front と称する）を取得すると**裏ラベル**が返り、`concis back 45 4.jpg`（＝back と称する）を取得すると**表ラベル**が返る** |

🔴 **さらに、キュヴェ名そのものが生産者間で共有されている：**
🏛 **`LE CONCIS DES CHAMPS` / `LE CONCIS DE CHAMPS` / `CONCIS DES CHAMPS` を、**
**`AU PIED DU MONT CHAUVE`・`DOMAINE GILLES BOUTON`・`BENOIT & JEAN-BAPTISTE BACHELET` の 3 生産者も申請している。**
→ 🔴 **`Le Concis du Champs` はこの蔵の固有名ではない。`_collision_risk: LOW` はキュヴェ次元では楽観的である。**

→ 🔴 **本書は COLA を「ラベル画像を得るための経路」および「登録簿の記録」として使い、
**事実の裁定者としては使っていない**。格付けの裁定は INAO と蔵のラベルで行った。**

---

## Staff Notes

⚠️ ① 🔴🔴 **最重要。「シャサーニュ=モンラッシェのプルミエ・クリュです」と言ってはならない。**
🔴 **`Le Concis du Champs` は**村名（ヴィラージュ）**のシャサーニュ=モンラッシェである。**
🔴 **蔵の品揃えでも村名の欄にあり、蔵自身のラベルにも `1er Cru` の語は無く（2012・2016 の実物を確認）、
INAO の 1 級畑リストにも入っていない。**
🔴 **言ってよい：「シャサーニュ=モンラッシェの村名で、ル・コンシ・デュ・シャンという区画名がついたものです。
1 級ではありませんが、区画名を名乗れる畑です。」**
⚠️ **社内の DB がこれを『プルミエ・クリュ』と表示している場合があるが、**その表示は誤り**である。**

⚠️ ② 🔴 **逆に、行 2 の「サン=トーバン プルミエ・クリュ」は**正しい**。自信をもって言ってよい。**
🏛 **`Derrière Chez Edouard` は INAO のサン=トーバン 1 級畑 30 区画の公式リストに載っている。ラベルにも `SAINT-AUBIN 1ER CRU` と刷ってある。**

⚠️ ③ 🔴🔴 **「オート・ダンシテは 1 ヘクタールあたり 3 万本です」と**断定しない**。**
🔴 **蔵が書いているのは「フィロキセラ以前のブルゴーニュは約 3 万本／ha で植えられていた」という**歴史の話**であり、
自分の区画の密度を数字では公表していない。**
🔴 **言ってよい：「オート・ダンシテは『高密度植栽』という意味です。蔵は、フィロキセラ以前のブルゴーニュが
1 ヘクタールあたり 3 万本ほどで植えられていたこと、そして密植が根の間に良い競争を生むと先人が観察していたことを挙げて、
その考え方でこの小区画を植えたと説明しています。実際の本数は公表されていません。」**
🔴 **数字を出したいなら、蔵が唯一明記した別の畑の値を使う：「クロ・デュ・メの区画は 1 万 4000 本／ha と蔵が書いています。
法律上の下限は 9000 本ですから、この蔵は標準でもかなり密です。」**

⚠️ ④ 🔴 **「デリエール・シェ・エドゥアール」は 3 本ある。どれの話かを必ず特定する。**
🔴 **①白の標準（1,68 ha・2000 年植樹） ②白のオート・ダンシテ（2000 年植樹） ③赤のヴィエイユ・ヴィーニュ（ピノ・ノワール・1960 年植樹）。**
🔴 **メニューの $3,200 は②である。「同じ畑の名前で 3 つ造っていて、これは高密度植栽の区画のものです」と言えばよい。**

⚠️ ⑤ 🔴 **「オーガニックです」と言わない。**
🔴 **蔵が書くのは「**防除では有機農業で認可された資材を優先する**」であって、認証の主張ではない。**
🏛 **フランスの有機事業者登録（Agence Bio）にこの蔵の登録は無い（同じ手順でドメーヌ・ルフレーヴとロマネ・コンティは
正しく返ってくることを確認済）。**
🔴 **言ってよい：「認証は取っていませんが、防除に使う資材は有機農業で認可されたものを優先すると蔵が書いています。
剪定はギヨ・プサール、収穫は手摘みです。」**
⚠️ **「ビオディナミ」も言わない。蔵は一度も書いていない。**

⚠️ ⑥ 🔴 **アルコール度数・生産本数を聞かれたときの答え方。**
🔴 **2021 年については**公表されていない**。蔵はヴィンテージごとの技術資料を 1 件も出していない（PDF 配信ゼロを実測）。**
🔴 **参考として言えるのは「**2019 年のオート・ダンシテのラベルには 1390 本と刷ってあります**」まで。
**必ず「2019 年の話です」と付ける。** 2021 年の本数は分からない。**
⚠️ **度数はどちらのワインも実読したラベルで **13%** だが、これも 2012 / 2016 / 2019 年のもので、2021 年ではない。**

⚠️ ⑦ 🔴 **2021 年について聞かれたら「蔵は何も公表していません」と答える。**
🔴 **2021 年のブルゴーニュ白について一般に言われることはあるが、**この蔵は 2021 年について一言も書いていない**。
霜のことも収量のことも書いていない。推測で語らない。**

⚠️ ⑧ 🔴 **造りの話は「今の造り」として話す。年を特定しない。**
🔴 **蔵は現在「白は 24 か月熟成してから瓶詰め」「新樽はほとんど、あるいは全く使わない」「野生酵母」「350L の樽、
600L のドゥミ・ミュイ、1800L のフードル、ワイングローブ、アンフォラ」と書いている。**
⚠️ 🔴 **ただし旧サイトは「12〜18 か月熟成」「300L の樽」と書いており、いつ変わったかを蔵は書いていない。
2021 年産がどちらだったかは**確定できない**。「今はこう造っています」と現在形で言う。**

⚠️ ⑨ **土壌の話はこの蔵の強みである。ここは一次資料が濃い。**
✅ **「蔵は自分の畑の土を 3 種類に分けています。斜面の上は白い泥灰土で石灰が柔らかく、根が石灰からミネラルを汲み上げる。
その下は硬い石灰岩で、日当たりが強い。さらに下は古い石灰岩が分解した複雑な層です。」**
🔴 **「デリエール・シェ・エドゥアールは、いちばん上の白い泥灰土のグループだと蔵が書いています。」**
⚠️ **ル・コンシ・デュ・シャンについては蔵が土壌を書いていない。言わない。**

⚠️ ⑩ **歴史の年号を混同しない。**
✅ **「一族は 1640 年からサン=トーバンで葡萄を作っています。ドメーヌとしての創業は 1973 年、ユベール・ラミィによるものです。
今はオリヴィエとカリーヌの夫妻が継いでいます。オリヴィエが父に合流したのが 1995 年です。」**
🔴 **「1640 年創業」と言わない。「1640 年から一族が」である。**

⚠️ ⑪ 🔴 **価格差を聞かれたら、構造で答える。**
🔴 **$580 と $3,200 は 5.5 倍である。蔵の資料から言える差は 3 つ ——**
**①格付け（村名 vs サン=トーバン 1 級） ②樹齢（2005 年植樹 vs 2000 年植樹） ③密植区画であること、そして本数が極端に少ないこと。**
⚠️ **市場評価や評点には触れない（本書は第三者の評を 1 件も使っていない）。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。他者は書かない・書き換えない -->

---

## Canonical Conflict

### 🔴🔴 ① `confidence 1.0` の行が、格付けを 1 段引き上げている（Chanterêves 型）

🔍 **canonical `lamy-concis-du-champs-2021` の実値：**

```
id:             "lamy-concis-du-champs-2021"
producer:       "Domaine Hubert Lamy"
name:           "\"Le Concis du Champs\""
vintage:        "2021"
country:        "France"        region: "Burgundy"
subregion:      "Chassagne-Montrachet Premier Cru"      ← 🔴
classification: "Chassagne-Montrachet"                  ← 🔴
color:          "Blanc"
```

🔴 **まず、このレコードは**それ自身の中で矛盾している** —— `subregion` は `Premier Cru` を主張し、
`classification` は村名を主張する。同一レコードの 2 欄が食い違う。**

🔴 **次に、外部照合の結果：**

| 欄 | canonical の値 | 生産者資料／INAO／地籍 | 判定 |
|---|---|---|---|
| **`producer`** | `Domaine Hubert Lamy` | 🏛 ✅ **SIREN 419971130 / SIRET 41997113000028 の登記名 `DOMAINE HUBERT LAMY` と一致。蔵の `/mentions/` とも一致** | ✅ **正しい**（`CDX-38`/`39`/`40` の再発なし） |
| 🔴 **`subregion`** | 🔴 **`Chassagne-Montrachet Premier Cru`** | 🔴 **蔵の品揃え表＝村名／蔵のラベル 2 ヴィンテージ＝`1er Cru` の記載なし／🏛 INAO 1er cru climat 表＝不在（陽性対照 4 件は在る）** | 🔴 🔴 **誤り** |
| ⚠️ **`classification`** | `Chassagne-Montrachet` | ✅ **ラベルの逐語と一致** | ✅ **正しい**（🔴 だが `subregion` と矛盾する） |
| **`vintage`** | `2021` | 🔍 **OBP の印字と一致** | ✅ **形式的に正しい**（⚠️ 2021 年ラベルは未取得） |
| **`color`** | `Blanc` | ✅ **Chardonnay。蔵の畑別頁と一致** | ✅ **正しい**（🔴 参考：TTB COLA では同じワインが 2 度 `TABLE RED WINE` として登録されている） |
| 🔴 **`name`** | 🔴 **`"Le Concis du Champs"`（リテラルの二重引用符つき）** | — | 🔴 **`S-2` の実例。下記 ②** |

🔴🔴 **結論：本行は Batch 15 Chanterêves と**同型**である。**
🔴 **`match_state: exact` / `confidence 1.0` は「canonical に一致した」ことだけを意味し、**
**canonical は $580 のボトルを、村名ワインではなく Premier Cru として客に提示している。**
🔴 **そして matcher は正常に動作している。誤っているのは照合先のデータである。**
→ 🔴 **`CDX-新規`（番号は orchestrator 採番）：`confidence 1.0` の行に格付けの誤りが混入する。
`subregion` と `classification` が同一レコード内で矛盾する場合、両者を突き合わせるだけで検出できた可能性がある。
canonical 全体で `subregion` が `… Premier Cru` を含み `classification` が含まない組み合わせを機械検出する価値がある。**
→ 🔒 **記述にとどめる。canonical は読み取りのみ。修正していない。**

### 🔴 ② `S-2` —— リテラルの二重引用符（**1 行で記録し、これ以上調べない**）

🔍 🔴 **`lamy-concis-du-champs-2021` の `name` は `"\"Le Concis du Champs\""`、`lamy-saint-aubin-2021` の `name` は `"\"La Princée\""`。
canonical 928 レコードのうち `name` がリテラルの `"` で始まるものは **110 件**である。既知の `S-2` のさらなる実例として記録する。**
→ 🔒 **`REGISTER.md` には書かない。追加調査もしない（brief 規則 2 / 14）。**

### 🔴🔴 ③ 行 2 は gap ではなく **unreachable record**（Récolte du Domaine 型）

🔍 🔴 **canonical 全 928 レコードを機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Domaine Hubert Lamy`** | 🔍 **2 件** |
| **レコード全文（JSON 全体）への部分一致 `lamy`** | 🔍 **2 件（同一）** |
| **同 `concis`** | 🔍 **1 件** |
| 🔴 **同 `edouard`** | 🔴 **0 件** |
| 🔴 **同 `densité` / `densite`（本生産者）** | 🔴 **0 件** |
| **同 `saint-aubin`** | 🔍 **1 件**（`lamy-saint-aubin-2021` のみ） |
| 🔍 **`producer` の distinct（空白除去・非空）** | 🔍 **383**（⚠️ intake の evidence が言う「384 生産者」ではない。**384 を引用しない**） |

🔴 **単純な「gap」であれば、`Derrière chez Edouard Haute Densité` のレコードを 1 件足せば済む。本件はそうではない。**

| 形 | 内容 | 本件 |
|---|---|---|
| **単純な gap** | キュヴェが canonical に無いだけ | ❌ **不十分** |
| 🔴 **Récolte du Domaine 型（Batch 10）** | 🔴 **同一生産者・同一アペラシオン・同一格付け・同一ヴィンテージで 2 本が併存し、区別軸がキュヴェ文字列の内部にしか無い** | 🔴 **これ** |

🔴 **蔵は `SAINT-AUBIN premier cru` の下に `Derrière chez Edouard` と `Derrière chez Edouard Haute Densité` を
**別項目として**掲げる。さらに赤の `Derrière chez Edouard Vieilles Vignes` もある。**
🔴 **`appellation` `rank` `vintage` `producer` のどれを見ても 3 本は区別できない。区別できるのは
`Haute Densité` / `Vieilles Vignes` / 無印 という**キュヴェ名の接尾辞**だけである。**
🔴 **そして `Haute Densité` はラベルに印字された製品名の一部である（物理ラベル実読・COLA `Fanciful Name` 欄の 2 経路で確認）。**

→ 🔴🔴 **判定：これは **unreachable record** である。gap として扱ってはならない。**
🔴 **Laurent-Perrier 行 2 と同じく、gap とみなして 1 件追加すると、標準キュヴェと高密度キュヴェを取り違える
（あるいは重複させる）。**
→ 🔴 **`CDX-新規`：キュヴェ次元に「同一 climat 内の下位区分（`Haute Densité` / `Vieilles Vignes`）」を表現する軸が無い。
Olivier Leflaive `Récolte du Domaine`（Batch 10）に続く 2 例目であり、ブルゴーニュでは反復する形である。**
→ 🔒 **記述にとどめる。実装には入らない。**

### 🔴 ④ canonical はこの生産者の 20 キュヴェ中 2 件しか持たない

✅ 🔴 **蔵の品揃え表は白 15・赤 5 の計 **20 キュヴェ**。canonical は 2 件。**
🔴 **しかもその 2 件（`La Princée` と `Le Concis du Champs`）は、いずれも**村名クラス**のワインである。
蔵の 1er Cru 8 種と Grand Cru 1 種は canonical に 1 件も無い。**
🔴 **OBP が実際に売っているのは村名 1 本と 1er Cru 1 本であり、後者は canonical に存在しない側に落ちている。**
→ 🔒 **昇格範囲の判断であり本書では決めない。** → Open Questions 3

### ⚠️ ⑤ intake の evidence は **2 行とも正確だった**

🔍 **行 1 の evidence ③「`canonical に vintage 2021 実在（保有: 2021）`」——🔍 **実測：当該レコードの `vintage` は `"2021"`。正確。**
🔍 **行 2 の evidence ②「`'Domaine Hubert Lamy' の canonical キュヴェ 2 件に一致無し`」——🔍 **実測：ちょうど 2 件。正確。**
→ 🔴 **Krug / Dom Pérignon で観測された「evidence が canonical の実保有量を過少に述べる」（inverse-of-`CDX-1`）は本件では**再発していない**。**
→ 🔴 **matcher の挙動そのものは 2 行とも正しい。本ドシエが見つけた欠陥は、**すべて canonical の格納値の側**にある。**

### ⚠️ ⑥ `_collision_risk: LOW` はキュヴェ次元では楽観的である

🔍 **2 行とも `_collision_risk: LOW`。**
🔴 **しかし 🏛 TTB COLA は `Le Concis du/des Champs` を **4 生産者**（Hubert Lamy／Au Pied du Mont Chauve／
Domaine Gilles Bouton／Benoît & Jean-Baptiste Bachelet）が申請していることを示す。**
🔴 **さらに 🏛 `recherche-entreprises` は Côte-d'Or の NAF 01.21Z に `Lamy` を含む法人が **6 件**（うち `SCEA DOMAINE LAMY PILLOT`
と `FLORENCE LAMY` は同一住所）存在することを示す（`CDX-43`）。**
→ 🔴 **生産者次元の衝突は本件では顕在化しなかった（メニューの `Hubert Lamy` は一意に解決する）が、
キュヴェ次元では `Le Concis du Champs` は固有名ではない。`LOW` の根拠が生産者名だけなら過小評価である。**
→ 🔒 **記述にとどめる。**

### ⚠️ ⑦ canonical のスキーマが、この生産者の一次資料を受け止められない

🔍 **本ドシエが確定した一次データのうち、canonical に**格納先の無いもの**：**
**① 区画面積（0,92 ha / 1,68 ha） ② 植樹年（2005 / 2000） ③ 土壌分類と該当畑の対応
④ 植栽密度（`Haute Densité` の別および CDC の 9,000 本下限） ⑤ 熟成月数と容器の種類（フードル/ワイングローブ/アンフォラ）
⑥ 全房比率（50–100%） ⑦ 生産本数（ラベル上の `1390 FLACONS RÉCOLTÉS`） ⑧ 出所 URL と取得日
⑨ 🔴 **同一 climat 内の下位区分（`Haute Densité` / `Vieilles Vignes`）**。**
🔴 **とくに ⑨ は本ドシエの中心的な欠陥であり、⑧ の不在は Batch 15 の `CDX-26` / `CDX-27` が示した
「canonical に来歴フィールドが無い」問題そのものである。**
→ 🔒 **スキーマの判断であり本書では決めない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| 🔴 **(a) 法的運営者の同定** | ✅ 🔴 **`/mentions/` が明示する ——「**Responsable de la publication : Domaine Hubert Lamy / Karine LAMY / Société civile d'exploitation agricole au capital social de 1013600,00€ / RCS : 419 971 130 R.C.S. Dijon / TVA intra communautaire : FR93419971130**」**<br>🏛 🔴 **`recherche-entreprises.api.gouv.fr` が SIREN `419971130` を `DOMAINE HUBERT LAMY`（SCEA・NAF 01.21Z・siège SIRET `41997113000028`・20 rue des Lavières 21190 Saint-Aubin）として返す。**🔴 **RCS 番号が完全一致する。真正性はこの 1 点で決着した** |
| 🔴 **(b) 第 2・第 3 の公的登録簿との一致** | 🏛 🔴 **合格。**① INSEE / RNE（上記） ② 🏛 **TTB COLA** が `HUBERT LAMY` ブランドの 603 件を返し、その添付ラベルに `MIS EN BOUTEILLE AU DOMAINE PAR HUBERT LAMY PROPRIÉTAIRE-RÉCOLTANT · SAINT-AUBIN · CÔTE-D'OR` と刷られている ③ 🏛 **DGFiP 地籍**が両キュヴェ名を Saint-Aubin / Chassagne-Montrachet の実在 lieu-dit として返す |
| **(c) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は無い。全ページ末尾は `@ 2026 Domaine Hubert Lamy`。制作は `Cote à Cote Communication`（Beaune）、開発は `Clerc & Net`、ホスティングは `Hostinger`。**アフィリエイト表示・比較サイトへの誘導は 0 件**<br>🔴 **EC 機能・オンライン販売は**存在しない**。価格表も無い |
| **(d) 商業・法務フッターの整合** | ✅ **合格。**`/mentions/` `/politique-de-confidentialite/` `/cookies/` が実在し、loi Informatique et Libertés（78-17）への言及、`L'abus d'alcool est dangereux pour la santé` の法定文言がある<br>⚠️ 🔴 **ただし連絡先メールが独自ドメインではなく `hubertlamydomaine@gmail.com` である。旧サイトも同じ gmail を使っていた。**⚠️ **これは真正性の否定材料ではない（RCS 一致が優先する）が、記録しておく** |
| 🏛 **(e) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`DOMAINEHUBERTLAMY.COM` 登録 `2008-01-28` / 満了 `2028-01-28` / 最終更新 `2026-04-20`。18 年の継続登録。MX は Gandi（`spool.mail.gandi.net` / `fb.mail.gandi.net`） |
| 🔴 **(f) 1 文字トラップ・類似ドメインの排除** | 🏛 🔴 **`domaine-hubert-lamy.com` / `hubert-lamy.com` / `lamy-hubert.com` / `domainelamy.com` を RDAP で probe し、**4 件とも `404`**（.com に未登録）<br>🔴 🔴 **ただし `HUBERTLAMY.COM` は **2025-06-20 に登録されている**。ネームサーバーは `NS1.PAVIETNAM.VN` / `NS2.PAVIETNAM.VN`（ベトナム）で HTTP 無応答（`000`）。**🔴 **蔵のドメイン（Gandi メール・Hostinger ホスティング）とは登録経路が全く違う。**🔴 **本調査はこのドメインを一切参照していない。なりすまし監視対象として記録する** |
| **(g) 年齢ゲート／bot 検出** | ✅ **年齢ゲートなし。CAPTCHA・チャレンジには一度も遭遇していない。**cookie 同意バナーはあるが静的 HTML は完全に返る<br>⚠️ 🔴 **cookie バナーで「Je refuse」を選ぶ設計になっており、本調査は cookie を受け入れていない（プライバシー優先）** |
| 🔴 **(h) `robots.txt`（`D-2026-08-06-12`）** | 🔴 **合格。全文：**<br>`User-agent: *` / **`Disallow: /document/`** / **`Disallow: /conf/`** / `Disallow: /page/404/` / `Noindex: *` / `User-agent: AdsBot-Google` / `Disallow:` / `User-agent: Googlebot-Image` / `Disallow:`<br>🔴 🔴 **`/document/` と `/conf/` は**取得していない**。`/document/` は名称から見て蔵の配布資料の置き場である可能性が高く、本ドシエの per-vintage 資料の不在はこの制約と切り離せない**<br>🔴 **`Sitemap:` 行は無い。`Crawl-delay` も無い**<br>🔴 **ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件**<br>🔴 **Batch 15 Ultramarine（ClaudeBot 名指し拒否）も Batch 14 Turley（`robots.txt` 内の AI 宛購入指示）も、ここでは再発していない**<br>⚠️ **`Noindex: *` は robots.txt の標準指令ではない（検索エンジンは概ね無視する）。蔵側の意図として記録する** |
| ⚠️ **(i) ToS と `robots.txt` の乖離（`CDX-45`）** | ✅ 🔴 **本件では**発生しない**。蔵のサイトに利用規約（CGU / Terms）頁そのものが存在せず、`/mentions/` にも `/politique-de-confidentialite/` にも data mining / robots を制限する文言は無い。**🔴 **`CDX-45` の判断を要する事案ではない** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイト：**🔴 **`hubertlamy.com`（第三者登録・ベトナム NS）1 件。**
🔴 **`IMPORTER_*` として事実源に使った資料は **0 件**である。**
⚠️ 🔴 **TTB COLA の添付ラベルには輸入元名（Fruit of the Vines / Becky Wasserman & Co. / Latitude Wines ほか）が
印字されているが、本書はそれを**登録簿が保存したラベル画像の内容**として記録しただけであり、
輸入元のウェブサイト・カタログ・解説文は 1 件も開いていない。**
⚠️ 🔴 **旧サイトの `La Presse` 頁には第三者の評点（Parker / Wine Spectator / Bourgogne Aujourd'hui / Guide Hachette /
burgundy-report.com など）が多数あるが、本書は事実源として一切使っていない。理由は内容ではなく**著作者**である。**
⚠️ 🔴 **蔵は Facebook / Instagram（`@domainelamy`）へのリンクを持つが、`D-2026-08-06-13` に従い 1 件も開いていない。**

### ✅ 一次資料（**`www.domainehubertlamy.com` 本体および同ドメインの旧サイト（Internet Archive 保存））**

| 資料 | 取得した情報 |
|---|---|
| ✅ **現行サイト `/`（20,038 B）** | 🔴 **本ドシエの背骨。**🔴 **白 15・赤 5 の品揃え表（アペラシオン見出しつき）＝行 1 が村名・行 2 が 1er Cru であることの決定的証拠**<br>✅ **1640 年 / 1973 年創設 / Olivier ＋ Karine / 18,5 ha / Chardonnay 80% / 土壌 3 分類 / Guyot Poussard / 有機認可資材 / 醸造（350L・600L・1800L foudre・wineglobe・amphore・野生酵母・24 か月）/ 赤の全房 50–100% / 醸し 15 日 / 40 人の手摘み** |
| ✅ **現行サイト `/mentions/`** | 🔴 **法人同定の核。**SCEA / 資本金 1,013,600 € / **RCS 419 971 130 Dijon** / TVA FR93419971130 / 発行責任者 Karine LAMY / 6 rue du Paradis |
| 🔴 ✅ **旧サイト `LES VINS BLANCS`（2024-05-19 保存・FR）** | 🔴 🔴 **本ドシエ最大の単一資料。**`Saint-Aubin 1er Cru "Derrière chez Edouard"`（Chardonnay・**1,68 Ha**・**2000** 年植樹）と `Saint-Aubin 1er Cru "Derrière chez Edouard **haute densité**"`（**2000** 年植樹）を**別項目**として掲げる<br>🔴 **`Haute Densité` の蔵自身の説明文（`environ 30 000 pieds par hectare` の歴史的参照・`concurrence bénéfique pour le système racinaire`・`petit vignoble planté à haute densité`）**<br>🔴 **`Chassagne-Montrachet Le Concis du Champs`（Chardonnay・**0,92 Ha**・**2005** 年植樹）——🔴 **`1er Cru` の語なし**<br>✅ **他 13 キュヴェの面積・植樹年（`Criots-Batard-Montrachet Grand Cru` 0,05 ha / 1975、`Les Frionnes` 2,40 ha / 1935・1960・1985、`Clos de la Chatenière` 1,25 ha / 1964 ほか）** |
| 🔴 ✅ **旧サイト `LES VINS ROUGES`（FR）** | 🔴 **`Saint-Aubin 1er Cru "Derrière chez Edouard"`（**Pinot Noir**・0,95 Ha・**1960** 年植樹）＝第 3 の同名ワイン**<br>✅ **`Chassagne-Montrachet "La Goujonne"`（1,05 ha / 1950）ほか** |
| 🔴 ✅ **旧サイト `Nos Terroirs`（FR）** | 🔴 **土壌 3 分類と畑名の対応。**🔴 **`Derrière chez Edouard` = marnes blanches（斜面上部）**／`Clos du Meix` `Chatenière` `En Remilly` `Murgers des Dents de Chien` `Macherelles` = calcaire dur／`Frionnes` `Criots` = calcaire décomposé |
| 🔴 ✅ **旧サイト `Historique`（FR）** | 🔴 **1973 年創設・8 ha 弱・1990 年代の取得と植栽の全リスト・Pinot → Chardonnay 植え替えの対象畑（`La Princée` `Derrière chez Edouard` **`Le Concis du Champs`**）・Olivier 1995 年合流・Karine 2005 年合流・2003 年の 600→1200 m² 拡張・20 appellations / 100–110 千本 / 33 か国** |
| 🔴 ✅ **旧サイト `Viticulture` / `Vinification`（FR）** | 🔴 **旧体制の造り（300L 樽・樽齢 1–5 年・AF 最長 90 日・peu bâtonné・MLF 樽内・8 月 soutirage・caséine 清澄・Kieselgur 濾過・**12–18 か月**熟成／赤は**100% 除梗**・醸し 20 日）**<br>🔴 **旧体制の栽培（lutte raisonnée ou intégrée・化学肥料 10 年不使用・compost organique・Guyot / Cordon Royat の品種別剪定・vendange en verte・土壌 10–30 cm）** |
| ✅ **旧サイト `METEO 2006` / `Méteo 2007`（FR）** | 🔴 **作柄記事が書かれていた時期の実例。**🔴 **`SAINT-AUBIN 1er CRU CLOS DU MEIX : … Plantation de densité de **14000 pieds/ha**. Elevage, 30% en fûts de 300 litres et 70% en fûts de 600 litres`（🔴 蔵が密度を数値で書いた唯一の例）**<br>⚠️ **2010 年代半ばで途絶している** |
| ✅ **`robots.txt`** | 🔴 **`Disallow: /document/` `/conf/` `/page/404/`・`Noindex: *`・`Sitemap:` なし・`Crawl-delay` なし・AI 宛指示 0 件** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **INAO cahier des charges「Saint-Aubin」**<br>`info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-ebbf3fef-…/telechargement`<br>（170,939 B・**16 頁**・`application/pdf`・本文が真に PDF であることを確認済） | 🔴 🔴 **公認版。**`BO du MAAF n° 49 du 6 décembre 2013` / `décret n° 2011-1764 du 2 décembre 2011, modifié par décret n° 2013-1111`<br>🔴 **1er cru **30 climat** の完全リスト。`- « **Derrière Chez Edouard** » ;`（左列 2 番目）**<br>🔴 **`Concis` は **0 件****<br>🔴 **VI. a) 密度：**最低 **9000 pieds/ha**、畝間 **≤1,25 m**、株間 **≥0,50 m**、`en foule` 可**<br>🔴 **X.：地域慣行として `densités de plantation supérieures à 9000 pieds par hectare`、熟成 `au moins 9 mois`、2009 年に **170 ha（うち 1er cru 125 ha）**・白 6200 hl・赤 2000 hl**<br>🔴 **初認定は `décret du 31 juillet 1937`** |
| ⚠️ 🏛 **INAO cahier des charges「Chassagne-Montrachet」**<br>`extranet.inao.gouv.fr/fichier/PNOCDC-Chassagne-Montrachet.pdf`（500,694 B・**18 頁**） | 🔴 **1er cru climat 表（COMMUNE / NOM DE CLIMAT / LIEUDIT）を全取得。**🔴 **`Concis` **0 件**。陽性対照 `Les Macherelles` `Les Chaumées` `Morgeot` `La Maltroie` はすべて在る**<br>🏛 **§II：`Le nom de l'appellation … peut être complété d'un **nom de climat d'origine** ou de la mention « premier cru » ou de l'un et de l'autre`（→ 村名＋climat 表示は適法）**<br>🏛 **1er cru の区画境界は `comité national` の **1977 年 2 月 9・10 日**の審議で承認されたもの**<br>⚠️ 🔴 **これは **2010 年 9 月 15 日付 v2.2 の国内異議申立手続版**であり、**公認版ではない**。公認版（décret 2011-1753）の BO-AGRI 上の所在は特定できなかった。**🔴 **ただし 1er cru 区画は 1977 年の delimitation に固定されており、本書の結論（`Concis` が 1er cru でない）は版差に左右されない** |
| 🔴 🏛 **DGFiP / Etalab 公開地籍（lieux-dits）**<br>`cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/21/{21150,21541}/` | 🔴 **Chassagne-Montrachet（21150）：lieu-dit **118 件**。**`LE CONCIS DES CHAMPS`** が実在（🔴 `DES`）**<br>🔴 **Saint-Aubin（21541）：lieu-dit **116 件**。**`DERRIERE CHEZ EDOUARD`** が実在。⚠️ 近傍に `LES TRAVERS DE CHEZ EDOUARD`**<br>🔴 **陽性対照：`LA MALTROIE` `LES CHAUMEES` `LES MACHERELLES` `MORGEOT` がすべて解決** |
| 🔴 🏛 **`recherche-entreprises.api.gouv.fr`（INSEE / RNE）** | 🔴 **`DOMAINE HUBERT LAMY` / SIREN `419971130` / **siège SIRET `41997113000028`** / SCEA（`6597`）/ NAF `01.21Z` / 設立 `1998-06-01` / 20 rue des Lavières 21190 Saint-Aubin / état `A` / établissements 2**<br>🔴 **`CDX-43` 走査（dept 21 ＋ NAF 01.21Z ＋ `lamy`）＝ **6 法人**：`FLORENCE LAMY`(409857638) / `PATRICK LAMY`(353596224) / **`DOMAINE HUBERT LAMY`(419971130)** / `SCEA DOMAINE LAMY PILLOT`(411808611) / `BERNADETTE PERREAU (LAMY)`(307728105・état C) / `MARGUERITE LAMY (GRIVOT)`(403377120・état C)**<br>🔴 **前 2 者のうち `FLORENCE LAMY` と `LAMY PILLOT` は同一住所（31 route de Santenay, Chassagne-Montrachet）** |
| 🔴 🏛 **Agence Bio 公開 API**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=…` | 🔴 **`41997113000028` → `nbTotal 0`（SIREN でも 0）**<br>🔴 **陽性対照：`77824531600014`（DOMAINE LEFLAIVE）→ 1 件・`Ecocert France` / `ENGAGEE` / `1998-07-16`；`77826940700020`（DOMAINE DE LA ROMANÉE-CONTI）→ 1 件・`Ecocert France` / `ENGAGEE` / `2008-12-17`**<br>🔴 **API は機能している。真の不在である** |
| 🔴 🏛 **TTB Public COLA Registry**<br>`ttbonline.gov/colasonline/`（🔴 **本バッチで開通した**） | 🔴 🔴 **CAPTCHA には**一度も遭遇しなかった**。要件は ①日付範囲 **15 年以内** ②`?action=search` を付けた POST ③`searchCriteria.productOrFancifulName` ＋ `searchCriteria.productNameSearchType`（`B`/`F`/`E`）④`%` ワイルドカード**<br>🔴 **ブランド `HUBERT LAMY`：2012–2026 で **603 件**。`%CONCIS%` 37 件、`%EDOUARD%` 120 件、`%DENSITE%` 16 件**<br>🔴 **`Fanciful Name` 欄に `DERRIERE CHEZ EDOUARD HAUTE DENSITE` が実在**<br>🔴 **証明書詳細 4 件 ＋ ラベル画像 **9 件**を取得（下記）**<br>⚠️ 🔴 **登録簿自身の誤り 3 種を実測（ブランド誤記 `HUBERY LAMY`／キュヴェ誤記 `CUVEE HAUT DENSITE`／白 3 件を `80 TABLE RED WINE` として登録）** |
| 🔴 🏛 **TTB COLA 添付ラベル画像（9 件・すべて実読）** | 🔴 **`26126001000834`（2026-05-07 承認）→ **Derrière chez Edouard **Haute Densité** フロントラベル・ヴィンテージ `2019`・`1390 FLACONS RÉCOLTÉS`・`13% ABV`**<br>🔴 **`23180001000113`（2023-07-06）→ 同ワインの別ラベル 2 点**<br>🔴 **`18283001000446`（2018-10-12）→ **Le Concis du Champs** 蔵フロントラベル・ヴィンテージ `2012`・🔴 **`1er Cru` の記載なし**・`Alc. 13 % vol.`・`L.6OU`**<br>🔴 **`23215001000111`（2023-08-04）→ 同・ヴィンテージ `2016`・🔴 **同じく `1er Cru` なし**・`L.COMB`**<br>🔴 🔴 **`15041001000094`（2015-02-20）→ **米国向け裏ラベル**・`2013 CHASSAGNE MONTRACHET` / **`1ER CRU LE CONCIS DU CHAMP`** / `APPELLATION CHASSAGNE MONTRACHET 1er CRU CONTROLÉE` / `IMPORTED BY: FRUIT OF THE VINES, INC.` / `BECKY WASSERMAN & CO.` / `ROBERT PANZER SELECTION`** |
| 🏛 **Verisign RDAP** | **`DOMAINEHUBERTLAMY.COM` 2008-01-28 / 2028-01-28 / 2026-04-20 更新**<br>🔴 **`HUBERTLAMY.COM` 2025-06-20 登録・NS `PAVIETNAM.VN`（第三者・蔵ではない）**<br>🔴 **`domaine-hubert-lamy.com` / `hubert-lamy.com` / `lamy-hubert.com` / `domainelamy.com` は `404`** |
| 🏛 **Internet Archive CDX** | 🔴 **ドメイン全史・HTML **485 URL**・2009〜2026。FR 版 40 頁を取得**<br>🔴 **`mimetype:application/pdf` で走査して **0 件**（＝この蔵は PDF を配信していない）** |

### 🔴 `CDX-30` 検証と TTB ハザード検証（**brief 規則 17 ＋ 課題文の警告 (a)(b)**）

| 検証 | 結果 |
|---|---|
| 🔴 **`CDX-30`（PDF の隠しレイヤー）** | 🔴 🔴 **本件は「テスト対象の PDF が生産者側に 1 件も存在しない」という形の clean negative である。**<br>🔴 **Internet Archive CDX をドメイン全史・PDF 限定で走査して 0 件、現行サイトにも `.pdf` リンク 0 件**<br>🔴 **本ドシエ唯一の PDF である 🏛 INAO CDC 2 件について、`pdftotext -layout` 抽出と `pdftoppm -r 150` 可視面レンダリングを**両方**行い、Saint-Aubin CDC の 30 climat 表・密度条項が**完全一致**することを確認した。別ワイン／別データの層は 0 件**<br>⚠️ 🔴 **付随所見：Chassagne CDC は `file(1)` が「1 pages」と報告するのに `pdfinfo` は 18 頁・`pdftotext` は 60,720 字を返す。**ページ数メタデータの異常**であって内容の齟齬ではない。記録にとどめる**<br>→ 🔴 **`CDX-30` は base rate ではない。Batch 18 における 4 例目の反証例として記録する（機序は 3 例と異なり「PDF 不在」）** |
| 🔴 **Roumier 型（ラベルのヴィンテージ vs 資料の年）** | 🔴 🔴 **本件では**発火した**。**<br>🔴 **承認 `2026-05-07` → ラベル `2019` ／ 承認 `2023-08-04` → ラベル `2016` ／ 承認 `2018-10-12` → ラベル `2012`。3 件とも 3〜7 年のずれ**<br>→ 🔴 **COLA の承認日からヴィンテージを推定してはならない。必ず画像を実読する**<br>→ 🔴 🔴 **帰結：OBP 2 行の **2021 年**ラベルは **1 枚も取得できていない**。2019 年ラベルの `13% ABV` と `1390 FLACONS RÉCOLTÉS` を 2021 年に転用してはならない** |
| 🔴 **ハザード (a)：`publicViewAttachment.do` のセッション汚染** | 🔴 **再現しなかった。**🔴 **8 件の添付を、**1 件ごとに独立した cookie jar を作り、検索頁 → 証明書詳細頁 → 添付、の順で辿って**取得した。**8 件の md5 はすべて相異なる**（`5af38d26b718` / `72b6820c4df6` / `7c2a8c7c4e9c` / `ddfd22a8cb17` / `1fda4346b1dd` / `64cf2fc87b8d` / `fa16da316c17` / `44f790a250aa`）。別生産者・別証明書の画像が返る事象は 0 件**<br>🔴 **ただし前提が 1 つある —— 添付リンクは `action=publicDisplaySearchBasic` の詳細頁には**現れず**、`action=publicFormDisplay` にしか現れない。前者だけを見ると「ラベル画像なし」と誤って結論する**<br>⚠️ 🔴 **別の罠を発見した：**TTB の添付**ファイル名は中身を表さない**。`CONCIS-FRT-291X291.jpg`（front を称する）は**裏ラベル**を返し、`concis back 45 4.jpg`（back を称する）は**表ラベル**を返した。ファイル名で表裏を判断してはならない |
| 🔴 **ハザード (b)：COLA の格納値自体の誤り** | 🔴 **本生産者の行の中だけで 3 種・5 件を実測した（上表参照）。**🔴 **とくに白ワイン 3 件が `TABLE RED WINE` として登録されている点は、`class/type` を信頼して色を導出するパイプラインが誤る実例である**<br>→ 🔴 **本書は COLA を**ラベル画像の取得経路**および**登録簿の記録**としてのみ使い、格付け・色・名称の裁定には使っていない** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- 🔴 🔒 **蔵の `/document/` と `/conf/`。**`robots.txt` が `Disallow` しており、**取得していない**（`D-2026-08-06-12`）。
  → 🔴 **蔵の配布資料がここに置かれている可能性が高い。本書の「per-vintage 資料が無い」は
  **公開経路から取得できない**という意味であり、「存在しない」という意味ではない。**
- 🔴 **OBP 2 行の **2021 年**ラベル。**COLA で実読できたのは 2012 / 2016（Le Concis du Champs）と 2019（Haute Densité）のみ。
  → 🔴 **2021 年のアルコール度数・生産本数・ロット番号・裏ラベル表示はいずれも未取得である。**
- 🔴 **2021 年の per-vintage 技術資料そのもの。**蔵は PDF を 1 件も配信しておらず、現行サイトにヴィンテージ頁が無く、
  旧サイトの作柄記事は 2007 年で途絶している（すべて機械確認済）。
- ⚠️ 🔴 **`Haute Densité` 区画の実測密度・面積・畝間・株間・台木。**蔵は「高密度で植えた」までしか書いていない。
- ⚠️ 🔴 **公認版の Chassagne-Montrachet cahier des charges。**取得できたのは 2010 年 9 月 15 日付 v2.2 の
  国内異議申立手続版のみ。公認版（décret 2011-1753）の BO-AGRI 上の所在を特定できなかった。
  ⚠️ **Légifrance（`legifrance.gouv.fr/jorf/id/JORFTEXT000024924115`）は Cloudflare により HTTP `403`。🔒 回避していない。**
  🔴 **ただし 1er cru の区画は 1977 年 2 月 9・10 日の delimitation に固定されており、結論は版差に影響されない。**
- ⚠️ **蔵の醸造工程が旧記述から現記述へ変わった時期。**2024-05〜2025 の間としか言えない。
- ⚠️ **現在の生産本数・輸出比率・appellation 数。**現行サイトがすべて削除しており、旧サイトの値（100–110 千本 / 33 か国 / 20 appellations）は基準年不明。
- ⚠️ **`Le Concis du Champs` の土壌・標高。**蔵の土壌 3 分類のどこにも名前が挙がっていない。
- ⚠️ **Hubert Lamy 本人の現況（引退年・存命かどうか）。**蔵は書いていない。
- ⚠️ **蔵元価格。**蔵は EC を持たず価格を公表していない。

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Domaine Hubert Lamy'` は **2 件**（`lamy-saint-aubin-2021` / `lamy-concis-du-champs-2021`）。
**レコード全文（JSON 全体）への部分一致でも `lamy` は 2 件**、`concis` 1 件、🔴 **`edouard` 0 件**、`saint-aubin` 1 件。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。**⚠️ **intake の evidence が言う「384 生産者」ではない。384 を引用しない。**
🔍 **`name` がリテラルの `"` で始まるレコードは **110 件**（`S-2`）。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 2 行。
`source_row_id` = `obp-beverage-2026-08:ec54e27541`（2021 Le Concis du Champs / $580 / `exact` / `1.0`）／
`:6b1b70ec79`（2021 Derrière Chez Edouard-Haute Densité / $3,200 / `unresolved` / `0.0`）。
2 行とも `producer_state` `exact`・`source_quality_flags = []`・`_collision_risk = LOW`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~84%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 🔴 **法人を **SIRET `41997113000028`** の粒度で確定し、蔵の `/mentions/` の RCS 番号と完全一致させた。`CDX-43` の同姓 6 法人（うち 2 件は同一住所）を列挙して分離も済ませた**<br>🔴 **`CDX-38`/`39`/`40` の検査：canonical の `Domaine Hubert Lamy` は実在し証拠経路がある。再発なし**<br>🔴 **RDAP で 18 年の継続登録を確認し、さらに **2025 年登録の第三者ドメイン `hubertlamy.com`** を検出した**<br>⚠️ **減点：品種比率が資料間で 80% / 85% / ¾ と揺れ、いずれも基準年不明** |
| 🔴 **Overview** | 🔴 **High** | 🔴 **現行サイトの品揃え表（白 15・赤 5）を全列挙し、**アペラシオン見出しの階層**から行 1 の格付けと行 2 の構造的二重性を同時に確定した。本ドシエの主要結論 2 つがこの 1 表から出ている** |
| ⚠️ **History** | ⚠️ **Medium-High** | ✅ **1640 / 1973 / 1995 / 1998（法人）/ 2000（DCE 植樹）/ 2003 / 2005（Karine ＋ Concis 植樹）と、主要な年が取れた。1990 年代の取得・植栽・植え替えの畑名も全リストで取れた**<br>⚠️ **減点：Haute Densité を始めた年が取れていない（本ドシエの中心概念の年が空白）。Hubert Lamy 本人の現況も不明** |
| 🔴 **Location** | 🔴 **High** | 🔴 **蔵の土壌 3 分類と畑名の対応表を旧サイトから復元し、**行 2 が marnes blanches である**ことを一次資料で特定した**<br>🏛 🔴 **DGFiP 地籍で両キュヴェ名を実在 lieu-dit として確認し（陽性対照 4 件）、`du` / `des` の差まで検出した**<br>🏛 **Saint-Aubin CDC から産地規模（170 ha / うち 1er cru 125 ha）も取れた**<br>⚠️ **減点：行 1 の土壌を蔵が書いていない** |
| ⚠️ **Farming** | ⚠️ **Medium-High** | 🔴 **Agence Bio を **SIRET 一致で照会し、陽性対照 2 件（Leflaive / DRC、engagement 日つき）で API の動作を確認したうえで真の不在を確定**した。Famille Moussé 型の検査が適用不能であることも明示した**<br>🔴 **蔵の表現が「lutte raisonnée」→「produits agréés en AB」へ変わったことも実測**<br>⚠️ 🔴 **減点：農法の中身（被覆作物・堆肥の現況・収量）を現行サイトが全削除しており、旧サイトの値は基準年不明** |
| ⚠️ **Winemaking** | ⚠️ **Medium-High** | 🔴 **旧体制と現体制の造りを**逐語で並べて差分を確定**した（熟成 12–18→24 か月、全房 0→50–100%、容器の追加）。これは通常なら取れない情報である**<br>🏛 🔴 **Saint-Aubin CDC の密度条項（9000 下限 / 畝間 ≤1,25 m / 株間 ≥0,50 m）を条文で取得し、`Haute Densité` が CDC の下限規定と衝突しないこと、実際の制約が株間側にあることを特定した**<br>🔴 ⚠️ **減点が集中する：**変更時期が不明で 2021 年産がどちらの造りか確定できない**。per-vintage 資料が 0 件。分析値はラベル由来の 3 ヴィンテージ分のみで 2021 年は無い** |
| ⚠️ **Style** | ⚠️ **Medium** | 🔴 **本ドシエで最も薄い節。**🔴 **蔵は 2 本のいずれについても公式テイスティングノートを公表しておらず、品揃え表の `arômes` 見出しは中身が空である（HTML で確認）**<br>🔴 **したがって構造的な対比（格付け・樹齢・密度・希少性）だけを書き、香味の描写は一切書いていない。第三者の評は 1 件も使っていない**<br>⚠️ **これは調査の不足ではなく資料の不在であるが、節としては薄い** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 🔴 **本ドシエの中心。**①行 1 の格付けを **5 経路**（品揃え表・畑別頁・物理ラベル 2 ヴィンテージ・INAO・地籍）で村名と確定し、canonical の誤りを立証した ②その誤りの出所が輸入元裏ラベルであることを物理ラベルで示した ③行 2 の `Haute Densité` がラベル印字であることを**物理ラベル実読と COLA `Fanciful Name` 欄の 2 経路**で確定した ④行 2 が gap ではなく unreachable record であることを、同一 climat 3 本の併存で示した**<br>🔴 **綴りの文字単位照合（INAO / 蔵 / メニューの三者比較）で Niellon 先例の反転も特定した**<br>⚠️ **減点：2021 年ラベルが未取得** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **canonical レコードが**それ自身の中で矛盾している**（`subregion` = 1er Cru vs `classification` = 村名）ことを実値で示し、外部照合で `subregion` の側が誤りだと確定した**<br>🔴 **`confidence 1.0` が「正しさ」を意味しないことの、Chanterêves に続く 2 例目を、$580 の実売行で実証した**<br>🔴 **行 2 を Récolte du Domaine 型の unreachable record と判定し、gap 扱いの危険（Laurent-Perrier 先例）を明示した**<br>🔴 **`S-2` を 1 行で記録し、`REGISTER.md` に触れていない** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **11 項目。🔴「シャサーニュのプルミエ・クリュです」「3 万本／ha です」「デリエール・シェ・エドゥアール（どれ？）」「オーガニックです」「ビオディナミです」「2021 年は霜で…」「アルコールは 13%」「1390 本です」「1640 年創業」の 9 つの誤りを塞いだ**<br>🔴 **とくに①は $580 のボトルの格付けそのものであり、卓上で最も起きやすい誤りである** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（1640 年からの一族・1973 年創設・SCEA / SIRET 41997113000028・Olivier ＋ Karine・18,5 ha・20 キュヴェ）、OBP 2 本の格付け・区画面積・植樹年・土壌・法的枠組み、`Haute Densité` が何であって何でないか、蔵の造りが旧体制から現体制へどう変わったか、そして**2 本のラベルに何と印字されているか**（4 ヴィンテージを物理ラベルで実読）。**<br>🔴 **言えないこと：2021 年のことは**ほぼ何も**（技術資料 0 件・ラベル未取得・作柄の記述 0 件）、`Haute Densité` の実測密度、造りが変わった時期、現在の生産量、行 1 の土壌。**<br>🔴 **本ドシエの性格：Joseph Phelps が「per-vintage の資料が濃く、法人同定だけが塞がっている」型だったのに対し、本件は**完全な裏返し**である —— **法人同定も格付けも物理ラベルも公的登録簿で決着したが、per-vintage の資料が 1 件も存在しない**。<br>🔴 **そして本ドシエ最大の価値は 3 点にある —— ①`confidence 1.0` の $580 の行が canonical の誤った格付けを客に見せていることを、蔵のラベルと INAO と地籍の 3 経路で立証したこと ②その誤りの出所が**輸入元の裏ラベル**であることを物理ラベルで特定し、brief 規則 5 が名指しした defect を 3 例目として実証したこと ③$3,200 の行の `unresolved` が gap ではなく **unreachable record** であることを、蔵の品揃え表と物理ラベルの両方で決着させ、Batch 10 Récolte du Domaine 型の 2 例目として記録したこと。**<br>🔴 **加えて、本バッチにおいて **TTB COLA が CAPTCHA なしで開通し、9 枚のラベル画像が取得できた**ことは手順上の成果である。要件（15 年以内・`?action=search`・`publicFormDisplay` でしか添付が出ない・ファイル名が表裏を表さない）を測って記録した。** |

---

## Open Questions

1. 🔴🔴 **canonical `lamy-concis-du-champs-2021` の `subregion` の修正。**
   🔴 **現在の値は `Chassagne-Montrachet Premier Cru` であり、蔵のラベル（2012 / 2016 実読）・蔵の品揃え表・
   🏛 INAO の 1er cru climat 表のいずれにも反する。同一レコードの `classification`（`Chassagne-Montrachet`）とも矛盾する。**
   🔴 **これは $580 のボトルの格付けであり、客に見える欄である。**
   🔴 **同時に検討すべき派生：canonical 全体で `subregion` が `Premier Cru` を含みながら `classification` が含まない
   レコードを機械検出すれば、同型の誤りが他にもないか測れる。**
   → 🔒 **本書は canonical を書き換えていない。修正方針は Akio / orchestrator の判断。**

2. 🔴🔴 **行 2（$3,200）を canonical にどう入れるか —— gap ではないので設計判断が要る。**
   🔴 **`Derrière chez Edouard` には ①白の標準 ②白の Haute Densité ③赤の Vieilles Vignes の 3 本がある。
   `producer` `appellation` `rank` `vintage` のどれでも区別できない。**
   **選択肢：(a) キュヴェ名に接尾辞を含めた文字列をそのまま `name` にする（現行スキーマで可能だが照合が脆い）
   (b) キュヴェの下位に「区画区分」次元を新設する (c) `Haute Densité` を別キュヴェとして扱い、climat を共有させる。**
   🔴 **Batch 10 Olivier Leflaive `Récolte du Domaine` と同一の設計課題である。2 例目が出た以上、個別対処ではなく
   一般解を決める価値がある。**
   → 🔒 **スキーマ判断であり本書では決めない。**

3. ⚠️ 🔴 **canonical の収録範囲。**
   🔴 **蔵は 20 キュヴェを持ち、canonical はそのうち 2 件（いずれも村名クラス）しか持たない。
   OBP が売っている 1er Cru は canonical に存在しない側である。**
   **村名 2 件だけを持つ現状は、この生産者の姿を歪めて表現している。全 20 件を入れるのか、OBP に出る分だけ入れるのかを決める必要がある。**

4. 🔴 **サイト刷新で失われた一次資料の扱い（**方針判断**）。**
   🔴 **本ドシエの畑別データ（面積・植樹年・土壌分類・旧醸造工程・`Haute Densité` の説明文）は**すべて
   Internet Archive 由来**である。現行サイトからは 1 件も取れない。**
   🔴 **同ドメイン・生産者著作なので `✅` として扱ったが、**基準年は 2024 年以前**であり、以後の変更は追跡できない。**
   **問い：THÉSEUS は「生産者が過去に公開し、現在は取り下げた記述」をどの重みで扱うか。
   本件は Batch 11 のどの形にも当てはまらない「刷新による後退」という新しい形である。**
   → 🔒 **Akio 裁定案件。**

5. 🔴 **2021 年について蔵に直接照会すべき事項（**造り手照会案件**）。**
   🔴 **蔵は 2021 年について一言も書いていない。確認すべきは
   ① 2021 年の `Le Concis du Champs` と `Derrière chez Edouard Haute Densité` の生産本数
   ② アルコール度数 ③ 熟成期間（12–18 か月体制か 24 か月体制か）④ 2021 年の収量への霜の影響。**
   🔴 **とくに③は、造りの記述が変わった時期が不明である以上、2021 年産の実態を確定する唯一の経路である。**

6. 🔴 **`Haute Densité` の実測密度（**造り手照会案件**）。**
   🔴 **蔵が書いているのは「フィロキセラ以前のブルゴーニュは約 30,000 pieds/ha だった」という歴史的記述と
   「この区画は haute densité で植えた」までである。自分の区画の数値は公表していない。**
   🏛 **Saint-Aubin CDC は下限 9,000 本 / 畝間 ≤1,25 m / 株間 ≥0,50 m を課すので、高密度は畝を狭めることでしか実現できない。**
   **確認すべきは ① 実際の pieds/ha ② 畝間と株間 ③ 区画面積 ④ `Les Tremblots` と `Criots` の高密度区画も同じ密度か。**
   🔴 **$3,200 という価格を説明する唯一の技術的根拠がこの数字であり、現状それを一次資料で言えない。**

7. ⚠️ 🔴 **`/document/` の扱い（**Akio 裁定案件**）。**
   🔴 **蔵の `robots.txt` は `Disallow: /document/` を課しており、本調査は取得していない（`D-2026-08-06-12`）。**
   🔴 **ディレクトリ名から見て、蔵の配布資料（技術資料・価格表・カタログ）がここにある可能性が高い。**
   🔴 **本ドシエの最大の欠落（per-vintage 資料 0 件）は、この 1 つの `Disallow` と不可分である。**
   **問い：生産者が明示的に robots で閉じている資料を、卓上サービスのために別経路（蔵への直接依頼）で求めるのは適切か。**
   → 🔒 **本書は取得していない。判断は Akio。**

8. ⚠️ 🔴 **2021 年ラベルの取得（**物理ラベル案件**）。**
   🔴 **本調査は 4 ヴィンテージ（2012 / 2016 / 2019 と裏ラベルの 2013）を実読したが、**2021 年は 1 枚も無い**。**
   🔴 **とくに `Haute Densité` は 2019 年ラベルに `1390 FLACONS RÉCOLTÉS` と生産本数が刷られているため、
   2021 年ラベルが手に入れば $3,200 の希少性を一次資料で裏づけられる。**
   🔴 **経路は 2 つ ——① 店にある実物のボトルを撮影する（最短） ② TTB COLA を 2022–2024 年承認分で追加走査し、
   2021 年ヴィンテージのラベル画像を探す（本調査では時間の都合で全 603 件の画像確認は行っていない）。**

9. ⚠️ 🔴 **公認版 Chassagne-Montrachet cahier des charges の取得。**
   🔴 **本調査が取得できたのは 2010 年 9 月 15 日付 v2.2 の国内異議申立手続版のみである。
   公認版（décret 2011-1753 du 2 décembre 2011）の BO-AGRI 上の所在を特定できず、Légifrance は Cloudflare `403`。**
   ⚠️ **1er cru の区画は 1977 年 2 月 9・10 日の delimitation に固定されているため本書の結論は変わらないが、
   引用の格として公認版を押さえておく価値がある。Saint-Aubin 側は公認版を取得できている（BO MAAF n°49, 2013-12-06）。**

10. ⚠️ 🔴 **なりすましドメイン `hubertlamy.com` の監視。**
    🏛 🔴 **2025-06-20 に第三者が登録、ネームサーバーは `NS1.PAVIETNAM.VN` / `NS2.PAVIETNAM.VN`、現在 HTTP 無応答。**
    🔴 **蔵の正規ドメインより短く自然な文字列であり、稼働した場合に誤認される可能性が高い。**
    ⚠️ **本調査は一切参照していない。定期的な再 probe を推奨する。**
