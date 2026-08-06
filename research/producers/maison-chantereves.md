# Producer

> **Research Layer / status: `research_in_progress` / published: false**
> 🔴 **本ドシエは bar（70%）に届いていない。`reached_70: NO (~40%)`。**
> 🔴 **理由は 1 つだけである —— この生産者は自分のドメインで何も書いていない。**
> **`chantereves.com` はスプラッシュ 1 枚（HTML 1,929 バイト）であり、`robots.txt` も `sitemap.xml` も存在せず、
> ページは `index.html` 1 本しかない。Internet Archive の CDX で全期間を機械列挙しても、
> このドメインに存在した URL は **8 本**（HTML 1・画像 3・CSS 1・JS 2・favicon 1）だけで、
> **2014 年から今日まで一度も内容ページを持ったことがない。****
> 🔴 **したがって「農法」「醸造」「2020 / 2022 のヴィンテージ」「3 本のキュヴェの由来」を
> 生産者自身の言葉で書ける材料は、本調査の時点で世界に存在しない。捏造せず、短く正直に書いた。**
>
> 🔴 **その代わり、本ドシエは 🏛 公的一次資料で異常に強い。3 行のうち 2 行について、
> メニュー印字・canonical の双方に対する確定的な判定を、推測ではなく登録簿から出した。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`chantereves.com` 本体 —— 実質はスプラッシュ画像 1 枚）
> `🏛` **公的登録簿／規制一次資料** —— **INAO cahier des charges（Chassagne-Montrachet / Nuits-Saint-Georges / Savigny-lès-Beaune）**、
>    **Sirene / recherche-entreprises（INSEE）**、**INSEE 法人カテゴリー・NAF rev.2 ノーメンクラチュール**、
>    **DGFiP 地籍（`cadastre.data.gouv.fr` 21590 lieux-dits）**、**Agence Bio opendata**、**Verisign RDAP**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料**（**本書では 1 件のみ —— 栗山朋子本人の X プロフィール。
>    生産者ドメインから直接リンクされているという authenticity chain がある**）
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-06 ／ 一次資料: **`http://chantereves.com/`**（🔴 **HTTPS は証明書名不一致で成立しない。HTTP のみ**）
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— 行 2 `Les Godeaux` は 1er Cru ではない。メニューが正しく、canonical が間違っている。**
> 🏛 **INAO の Savigny-lès-Beaune cahier des charges の premier cru climat 表（22 climat）を全行機械読み取りした。
> 載っているのは **`Petits Godeaux`** であって `Les Godeaux` ではない。**
> 🏛 **さらに DGFiP 地籍（commune INSEE `21590` = Savigny-lès-Beaune、lieux-dits 144 件）を機械走査したところ、
> **`LES GODEAUX` と `PETIT GODEAUX` は別々の地籍小字として同時に存在する。****
> 🔴 **すなわち `Les Godeaux` は村名クラスの lieu-dit であり、1er Cru の `Petits Godeaux` とは別物である。**
> 🔴 **メニューがこの行にだけランクを印字していないのは正しい。`_parts.rank = null` も正しい。**
> 🔴 **一方 canonical の `chantereves-godeaux-2022` は `subregion = "Savigny-lès-Beaune Premier Cru"` を持つ。これは誤りである。**
> **しかも同レコードの `classification` は `"Savigny-lès-Beaune"`（ランクなし）で、**レコード内部でも矛盾している**。** → §Canonical Conflict ①
>
> 🔴 **本ドシエ最大の収穫 ② —— 行 1 の正式 climat 名は `Morgeot`（単数・冠詞なし）である。**
> 🏛 **INAO の Chassagne-Montrachet CDC の premier cru climat 表で、`NOM DE CLIMAT` 欄の綴りは **`Morgeot`**。
> これは 22 の lieudit（`La Grande Borne`・`La Cardeuse`・`Les Brusonnes`・`Clos Pitois`・`La Boudriotte` ほか）を束ねる
> **傘型の climat** である。INAO の製品登録簿の見出しも `Chassagne-Montrachet premier cru Morgeot blanc`。**
> 🔴 **メニューと canonical の `Les Morgeots` は INAO 登録名と綴りが一致しない。** → §Important Cuvées 行 1 / §Canonical Conflict ②
>
> 🔴 **本ドシエ最大の収穫 ③ —— 「négociant か domaine か」は 🏛 登記で「両方」と確定した。ただし行ごとには決着しない。**
> 🏛 **同一住所（`Chemin de la Grande Chaume, 21420 Savigny-lès-Beaune`）に 2 法人が並立する。**
> 🏛 **`CHANTEREVES` SARL（SIREN `523460509`・設立 `2010-06-18`・NAF **`46.34Z 商業間卸売（飲料）`**・gérant Guillaume Bott）= ネゴシアン側。**
> 🏛 **`DOMAINE CHANTEREVES` SCEA（SIREN `400732111`・NAF **`01.21Z ブドウ栽培`**・gérant Guillaume Bott ＋ Tomoko Kuriyama-Bott、
> かつ上記 SARL が無限責任社員）= ドメーヌ側。**
> 📄 **栗山朋子本人も自分の X プロフィールで「**ブルゴーニュのネゴシアン CHANTERÊVES オーナー兼醸造責任者**」と書いている。**
> ⚠️ 🔴 **しかし「どのキュヴェが買いブドウで、どのキュヴェが自作か」は、house がどこにも書いていない。3 行とも決着しない。** → §Overview / §Important Cuvées
>
> 🔴 **本ドシエ最大の収穫 ④ —— 有機認証は「無い」と証明できた（不在の証明）。**
> 🏛 **Agence Bio opendata を ①2 つの SIRET で直接照会（いずれも `nbTotal 0`）②`departements=21` を `debut` で完全ページング
> （**1,859 件を全件取得**）③氏名 `KURIYAMA` で全国横断照会（`0`）の 3 経路で確認した。**
> 🔴 **対照実験も置いた：既知の有機事業者の SIRET（`48491763800013`）では `nbTotal 1` が返る。**
> **すなわち `siret` パラメータは機能しており、Chanterêves の `0` は真の不在である。**
> 🔴 **→ 2 法人とも AB（有機）事業者として登録されていない。2020 年・2022 年についても当然言えない。**
>
> ⚠️ **調査上の制約 ① —— `chantereves.com` は HTTPS が成立しない。**
> **`https://chantereves.com/` は `SSL: no alternative certificate subject name matches target host name`。
> HTTP では `200` を返す。ホスティングは `NS5/NS6.KASSERVER.COM`（ドイツの共用ホスティング）。**
> ⚠️ **調査上の制約 ② —— Facebook は `400`、Instagram はログイン壁、X の投稿本文（7.9K 件）は JS 依存で機械取得できない。**
> **ルールに従い、ゲートの突破は一切試みていない。⚠️ ゲートは「記録が存在しない」ことの証拠ではない。**
> ⚠️ **調査上の制約 ③ —— 取得できた INAO CDC は 3 本とも「procédure nationale d'opposition」版（v2.2, 2010 年 9 月）である。**
> **climat 名の綴りは明瞭に読めるが、収量等の数値は取り消し線と新値が混在する（例：Chassagne 白 `45 57 hl/ha`）ため、
> 本書は数値を断定的には引用しない。**（`lignier-michelot` で同じ所見が既出）

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Chanterêves`**（3 行とも同一） |
| **Canonical Name** | 🔍 **`Maison Chanterêves`**（canonical 3 レコードの `producer` 値）<br>⚠️ 🔴 **house 自身も登記もこの綴りは使っていない。**house のスプラッシュは `CHANTERÊVES` ＋ `MAISON DE VIN` の 2 行組み、登記は `CHANTEREVES`。**`Maison Chanterêves` は THÉSEUS 側の合成名である** → §Canonical Conflict ③ |
| ✅ **house 自身の表記** | ✅ 🔴 **`CHANTERÊVES` ／ その下に `MAISON DE VIN`**（`chantereves.com` の唯一の内容画像 `img/main.png` を実読）<br>✅ **同画像に `TOMOKO KURIYAMA & GUILLAUME BOTT`、罫線を挟んで `Savigny-lès-Beaune, Côte-d'Or, France`** |
| 🏛 **法人①（ネゴシアン側）** | 🏛 🔴 **`CHANTEREVES` —— SIREN `523460509` / SIRET（siège）`52346050900012`**<br>🏛 **法形態 `5499` = **Société à responsabilité limitée (sans autre indication)**（= SARL）**<br>🏛 **設立 `2010-06-18` ／ NAF `46.34Z` = **Commerce de gros (commerce interentreprises) de boissons**（飲料の商業間卸売）**<br>🏛 **gérant: `BOTT, Guillaume Bertrand`（1972 年 9 月生）**<br>🏛 **本店 `Chemin de la Grande Chaume, 21420 Savigny-lès-Beaune`（commune INSEE `21590`）／状態 `A`（活動中）／事業所 2（うち開設 2）／2023 年の従業員区分 `01`（1–2 名）／カテゴリー `PME`** |
| 🏛 **法人②（ドメーヌ側）** | 🏛 🔴 **`DOMAINE CHANTEREVES` —— SIREN `400732111` / SIRET（siège）`40073211100028`**<br>🏛 **法形態 `6597` = **Société civile d'exploitation agricole**（= SCEA）**<br>🏛 **NAF `01.21Z` = **Culture de la vigne**（ブドウ栽培）**<br>🏛 **gérants: `BOTT, Guillaume Bertrand` ＋ `KURIYAMA-BOTT (KURIYAMA), Tomoko`（1968 年 3 月生）—— **両名とも「Gérant et associé indéfiniment responsable」**／加えて **法人 `CHANTEREVES`（SIREN 523460509）自身が無限責任社員****<br>🏛 **本店住所は法人①と同一。siège の事業所は `2020-07-23` 開設。**<br>⚠️ 🔴 **Sirene 上の「企業の設立日」は `1995-01-01` である。これは 1995 年に別の農業法人として登記された器を引き継いだことを示唆するが、**改称の時期・経緯を示す一次文書（RNE の登記簿抄本）は取得できていない。本書は断定しない**（`data.inpi.fr` は認証必須、`annuaire-entreprises.data.gouv.fr` は JS シェルのみを返す）** → Open Questions 4 |
| 🔴 **創業者・現体制** | ✅ 🔴 **`TOMOKO KURIYAMA & GUILLAUME BOTT` の 2 名。**house 自身がスプラッシュ画像にこの 2 名の名を並べて掲げている（役職の記載はない）<br>🏛 **登記上は Guillaume Bott が両法人の gérant、Tomoko Kuriyama-Bott が SCEA の gérant。**<br>📄 **栗山本人の X プロフィール（`x.com/Tomoko_KURIYAMA`。**表示名は `Chanterêves`**）：「**醸造用葡萄の栽培醸造エンジニア。ガイゼンハイム大卒。……Guillaume Bott とともにブルゴーニュのネゴシアン CHANTERÊVES オーナー兼醸造責任者。2007-2011 アルテンキルヒ醸造所（ドイツ）栽培醸造責任者でした。輸入代理店は、ラックコーポレーション。**」<br>⚠️ **Guillaume Bott の経歴について、house も登記も何も述べていない。第三者が語る前歴は本書では採らない** |
| 🔴 **創業年** | 🏛 🔴 **ネゴシアン法人（SARL CHANTEREVES）の設立は `2010-06-18`。**<br>⚠️ **house 自身は創業年をどこにも書いていない。「2010 年創業」は登記上の事実として述べる** |
| **Aliases** | 🔍 **`Chanterêves`**（OBP 印字）／✅ **`CHANTERÊVES`**（house 表記）／🏛 **`CHANTEREVES`**（SARL 登記名）／🏛 **`DOMAINE CHANTEREVES`**（SCEA 登記名）／🔍 **`Maison Chanterêves`**（canonical） |
| **所在** | ✅ **`Savigny-lès-Beaune, Côte-d'Or, France`**（house 表記）<br>🏛 **`Chemin de la Grande Chaume, 21420 Savigny-lès-Beaune`（2 法人とも）**<br>🏛 ✅ **補足：`GRANDE CHAUME` は DGFiP 地籍上の Savigny-lès-Beaune の lieu-dit 名として実在する（144 件の lieux-dits に含まれる）。住所と地籍が整合している** |
| **連絡先** | ✅ **`idee@chantereves.com`**（house サイト唯一の連絡手段。電話・住所の記載は無い） |
| 🔴 **canonical id** | 🔍 🔴 **`chantereves-morgeots-2020` / `chantereves-godeaux-2022` / `chantereves-aux-chaignots-2022`（**3 件・OBP 3 行と 1:1**）** |
| 🏛 **ドメイン** | 🏛 **`CHANTEREVES.COM` —— Verisign RDAP：登録 `2012-05-23` ／ 満了 `2027-05-23` ／ 最終更新 `2026-05-24` ／ NS `NS5.KASSERVER.COM`, `NS6.KASSERVER.COM`**<br>⚠️ 🔴 **登録は 2012 年で、SARL 設立（2010）より 2 年遅い。**<br>⚠️ **他の綴りのドメインは存在しない**（`chantereves.fr` / `.net` / `.eu` / `.wine` / `.co.jp` / `maison-chantereves.com` はすべて NXDOMAIN） |

---

## Overview

✅ **house が自分について公表している文章は、世界に次の 4 行しかない。**

```
CHANTERÊVES
MAISON DE VIN
TOMOKO KURIYAMA & GUILLAUME BOTT
Savigny-lès-Beaune, Côte-d'Or, France
```

🔴 **これが全部である。**`chantereves.com` は上の画像 1 枚と、メールリンクと、SNS リンク 2 本と、
フランスの法定注意書き（`L'abus d'alcool est dangereux pour la santé, à consommer avec modération.`）で構成される。
**沿革も、畑も、醸造も、キュヴェ一覧も、ヴィンテージも、一行も書かれていない。**

🔴 **したがって本節以降で「house が言っている」と書けることは極端に少ない。本書はそれを埋めない。**

🏛 **house が沈黙している一方で、登記は雄弁である。この事業体は 2 つの法人でできている。**

| | 🏛 **`CHANTEREVES`（SARL）** | 🏛 **`DOMAINE CHANTEREVES`（SCEA）** |
|---|---|---|
| **SIREN** | **`523460509`** | **`400732111`** |
| **法形態** | **SARL**（INSEE 法人カテゴリー `5499`） | **SCEA = 農事有限責任会社**（同 `6597`） |
| **NAF** | 🔴 **`46.34Z` 飲料の商業間卸売** | 🔴 **`01.21Z` ブドウ栽培** |
| **設立** | **`2010-06-18`** | ⚠️ **登記上 `1995-01-01`（器の承継と推定。断定しない）／siège 事業所は `2020-07-23`** |
| **代表** | **Guillaume Bott** | **Guillaume Bott ＋ Tomoko Kuriyama-Bott**（＋ SARL が無限責任社員） |
| **住所** | **Chemin de la Grande Chaume, 21420 Savigny-lès-Beaune** | **同左** |

🔴 **読み方はこうである —— 「買って造る側（46.34Z）」と「植えて穫る側（01.21Z）」の 2 つを、同じ 2 人が同じ住所で持っている。**
🔴 **つまり `négociant か domaine か` の答えは「両方」である。**
📄 **栗山本人が自分の X プロフィールで house を「**ブルゴーニュのネゴシアン**」と呼んでいることは、
少なくとも house の自己認識の重心がネゴス側にあることを示す。**

⚠️ 🔴 **しかし OBP の 3 行それぞれが SARL 由来（買いブドウ）か SCEA 由来（自作）かは、本調査では決着しない。**
**house はキュヴェ単位の帰属を一切公表しておらず、登記は「どちらの活動も存在する」までしか教えない。**
🔴 **→ 卓上では「ネゴシアンとドメーヌの両方の顔を持つ家である」と言い、「この 1 本は買いブドウです／自社畑です」とは言わない。**
→ §Staff Notes ⚠️ ①

🔍 **THÉSEUS における状態は、直近のバッチとは正反対である。canonical は 3 行すべてを既に持っており、
matcher も 3 行とも `exact` / `confidence 1.0` を返している。**
🔴 **ただし「載っている」ことと「正しい」ことは別である。行 2 の階級表示は誤っている。** → §Canonical Conflict

---

## History

⚠️ 🔴 **house は沿革を一行も公表していない。したがって本節は「登記とドメイン登録が刻んだ年」だけで構成する。**
🔴 **第三者媒体（インポーター・小売・ワイン誌）が語る創業譚は、本書では一切採用していない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| ⚠️ **1995-01-01** | ⚠️ **Sirene 上、SIREN `400732111` の企業設立日。**後に `DOMAINE CHANTEREVES` を名乗る器がこの時点で登記されている。**改称の時期・前身名は未取得** | 🏛 **Sirene / recherche-entreprises** |
| **2007 – 2011** | **栗山朋子がドイツ・ラインガウの `Altenkirch` 醸造所で栽培醸造責任者を務めた（本人記述）** | 📄 **本人の X プロフィール** |
| 🔴 **2010-06-18** | 🔴 **`CHANTEREVES` SARL 設立（NAF `46.34Z` 飲料卸売）。gérant Guillaume Bott。**<br>🔴 **これが「Chanterêves という事業体が生まれた日」の 🏛 一次証拠である** | 🏛 **Sirene** |
| **2012-05-23** | **ドメイン `chantereves.com` 登録** | 🏛 **Verisign RDAP** |
| **2014-12-17** | **Internet Archive に残る最古のスナップショット。**⚠️ **この時点で既に現在と同じスプラッシュ 1 枚である** | 🏛 **Internet Archive CDX** |
| 🔴 **2020-07-23** | 🔴 **`DOMAINE CHANTEREVES` SCEA の siège 事業所が Savigny-lès-Beaune の同一住所に開設される。** | 🏛 **Sirene** |
| **2027-05-23** | **ドメイン満了予定日** | 🏛 **Verisign RDAP** |

❓ **公表されていない**: 初ヴィンテージの年、最初に扱ったアペラシオン、自社畑の取得時期、
`Chanterêves`（＝ chante rêves／「夢を歌う」）という名の由来、栗山・Bott 両名の出会いと分業。
**いずれも house が沈黙している。第三者の物語で埋めない。**

---

## Location

| | |
|---|---|
| **Country** | **France**（Bourgogne, Côte-d'Or, Côte de Beaune） |
| ✅ 🏛 **拠点** | ✅ **`Savigny-lès-Beaune, Côte-d'Or, France`**（house 表記）／🏛 **`Chemin de la Grande Chaume, 21420 Savigny-lès-Beaune`（INSEE commune `21590`）** |
| 🔴 **OBP 3 行の産地** | 🔴 **3 つの別々の村にまたがる。**行 1 = **Chassagne-Montrachet**（Côte de Beaune 南端）／行 2 = **Savigny-lès-Beaune**（本拠地の村）／行 3 = **Nuits-Saint-Georges**（Côte de Nuits）<br>🔴 **すなわち本拠地の村の 1 本を除き、2 本は他村のブドウである。これはネゴス活動の存在と整合する** |

### 🏛 行 1 —— `Morgeot`（Chassagne-Montrachet 1er Cru）

| | 🏛 **INAO cahier des charges の記述** |
|---|---|
| 🔴 **正式 climat 名** | 🔴 **`Morgeot`（単数・冠詞なし）。**premier cru climat 表の `NOM DE CLIMAT` 欄の綴り |
| 🔴 **構造** | 🔴 **`Morgeot` は単一区画ではなく、**22 の lieudit を束ねる傘型 climat** である。**<br>**`La Grande Borne` / `La Cardeuse` / `Les Brusonnes` / `Les Boirettes` / `Clos Chareau` / `Francemont` / `Clos Pitois` / `Vigne blanche` / `Ez Crottes` / `La Chapelle (en partie)` / `Guerchère` / `Tête du Clos` / `Les Petits Clos` / `Les Grands Clos` / `Morgeot (en partie)` / `La Boudriotte` / `La Roquemaure` / `Champs Jendreau` / `Les Chaumes` / `Les Fairendes` / `Les Petites Fairendes`**<br>🔴 **さらに `Abbaye de Morgeot` が別立ての climat として存在し、その lieudit は `Morgeot (en partie)` ＋ `La Chapelle (en partie)`。**<br>🔴 **`Vigne Blanche` / `Ez Crottes` / `Guerchère` / `Tête du Clos` / `Les Petits Clos` / `Les Grands Clos` / `La Boudriotte` は、`Morgeot` の傘下であると同時に**それ自体が独立の premier cru climat**としても表に立っている（Morey-Saint-Denis で観察した「en partie」構造と同型）** |
| **登録簿での見え方** | 🏛 **INAO 製品登録簿の見出しは `Chassagne-Montrachet premier cru Morgeot blanc`（fiche `9820`）** |
| 🔴 **メニューとの差** | 🔴 **メニュー印字は `Les Morgeots`（複数形・冠詞つき）。INAO 登録名 `Morgeot` と一致しない。** → §Important Cuvées 行 1 |

### 🏛 行 2 —— `Les Godeaux`（Savigny-lès-Beaune。🔴 **1er Cru ではない**）

| | 結果 |
|---|---|
| 🏛 🔴 **1er cru climat 表に載っているか** | 🔴 **載っていない。**Savigny-lès-Beaune CDC の premier cru climat は **22 件**：<br>**`Les Charnières` / `Les Talmettes` / `Les Vergelesses` / `Bataillère` / `Basses Vergelesses` / `Aux Fourneaux` / `Champ Chevrey` / `Les Lavières` / `Aux Gravains` / 🔴 **`Petits Godeaux`** / `Aux Serpentières` / `Aux Clous` / `Aux Guettes` / `Les Rouvrettes` / `Les Narbantons` / `Les Peuillets` / `Les Marconnets` / `La Dominode` / `Les Jarrons` / `Les Hauts Jarrons` / `Redrescul` / `Les Hauts Marconnets`**<br>🔴 **`Les Godeaux` は 1 件も現れない。あるのは `Petits Godeaux` である** |
| 🏛 🔴 **地籍上は実在するか** | 🔴 **する。**DGFiP 地籍（`cadastre.data.gouv.fr`、commune `21590`、lieux-dits **144 件**）に **`LES GODEAUX` と `PETIT GODEAUX` が別々の小字として並存する。**<br>🔴 **すなわち両者は「同じ場所の表記ゆれ」ではなく、地籍上の別物である** |
| 🏛 🔴 **村名クラスで climat 名を名乗れるか** | 🔴 **名乗れる。**CDC 第 II 章：「**Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine ou de la mention « premier cru » ou de l'un et de l'autre**」<br>🔴 **さらに第 XII 章 2°が両者を明示的に区別する：premier cru 区画の climat 名はアペラシオン名と同じ大きさまで許されるのに対し、「**Pour les vins issus des autres parcelles**（＝それ以外の区画）」の climat 名は「**ne devront pas dépasser la moitié de celles de l'appellation**（アペラシオン名の半分を超えてはならない）」。**<br>🔴 **法令が「1er cru でない climat 名つきの Savigny」を正面から想定している** |
| 🔴 **判定** | 🔴 **`Savigny-lès-Beaune "Les Godeaux"` は**村名クラスの climat / lieu-dit 表示**である。**<br>🔴 **メニューがこの行にだけランクを印字していないのは正しい。これは positive finding である。**<br>🔴 **canonical の `subregion = "Savigny-lès-Beaune Premier Cru"` は誤りである。** → §Canonical Conflict ① |
| 🏛 **アペラシオンの基礎** | 🏛 **`Savigny-lès-Beaune` は `décret du 31 juillet 1937` で初認定。収穫・醸造・熟成はすべて Savigny-lès-Beaune 村内で行う。1er cru の区画境界は **1985 年 2 月 14 日**の全国委員会で承認。赤には `Côte de Beaune` の地理的表示を付すことも可能（本 3 行とは無関係）** |

### 🏛 行 3 —— `Aux Chaignots`（Nuits-Saint-Georges 1er Cru）

| | 結果 |
|---|---|
| 🏛 🔴 **1er cru climat 表に載っているか** | 🔴 **載っている。**Nuits-Saint-Georges CDC の premier cru climat 表に **`Aux Chaignots`**（`NOM DE CLIMAT` 欄・`LIEUDIT` 欄とも同一綴り、`en partie` の注記なし＝区画がそのまま climat）<br>**表内の近隣：`Aux Champs Perdrix (en partie)` / `En la Perrière Noblot (en partie)` / `Les Damodes (en partie)` / `Aux Boudots` / `Aux Cras` / `La Richemone (en partie)` / `Aux Murgers` / `Aux Vignerondes` / 🔴 **`Aux Chaignots`** / `Aux Thorey`（lieudit は `Aux Torey (en partie)`）/ `Aux Argillas` / `Aux Bousselots` …** |
| 🔴 **メニューとの差** | 🔴 **無い。`Aux Chaignots` は INAO 登録名と一字一句一致する。`Premier Cru` の印字も正しい。** |

### 🏛 3 アペラシオン共通の法定条件（CDC より）

| | |
|---|---|
| 🏛 **白の品種** | 🔴 **`chardonnay B` ＋ `pinot blanc B`。**<br>⚠️ 🔴 **「シャルドネ 100%」は法令上の要求ではない。CDC は 2 品種を並記している。**行 1 について house は品種を公表していない → §Staff Notes ⚠️ ② |
| 🏛 **赤の品種** | 🔴 **主要品種 `pinot noir N`／副次品種 `chardonnay B`・`pinot blanc B`・`pinot gris G`。**<br>🔴 **副次品種は「畑の中の混植（mélange de plants dans les vignes）」としてのみ認められ、各区画で合計 15% まで。**<br>⚠️ **「ピノ・ノワール 100%」も法令上の要求ではない** |
| 🏛 **植栽密度** | **1 ha あたり最低 9,000 本、畝間 1.25 m 以下、株間 0.50 m 以上**（Chassagne-Montrachet CDC で実読） |
| ⚠️ **収量** | ⚠️ 🔴 **本書では数値を引用しない。**取得した CDC が PNO 版のため、取り消し線と新値が同一行に潰れて出る（例：Chassagne 白 `45 57 hl/ha`）。**homologué 版で読み直すべき案件** → Open Questions 6 |

---

## Farming

### 🏛 🔴 有機（AB）—— **登録は無い。これは推定ではなく、不在の証明である。**

| 照合経路 | 結果 |
|---|---|
| 🏛 **Agence Bio opendata `?siret=52346050900012`（SARL）** | 🔴 **`nbTotal 0`** |
| 🏛 **同 `?siret=40073211100028`（SCEA）** | 🔴 **`nbTotal 0`** |
| 🏛 **同 `?q=CHANTEREVES` / `?q=DOMAINE CHANTEREVES` / `?q=KURIYAMA`（全国横断）** | 🔴 **いずれも `nbTotal 0`** |
| 🏛 🔴 **同 `?departements=21`（Côte-d'Or 全件）** | 🔴 **`debut` で完全ページングし **1,859 件**（`nbTotal` と一致）を取得。文字列 `CHANTEREV` **0 件**、`KURIYAMA` **0 件**。**<br>**（同郡の Savigny-lès-Beaune 所在事業者は 26 件ヒットし、`DOMAINE SIMON BIZE ET FILS`・`CHANDON DE BRIAILLES`・`DOMAINE JEAN-MICHEL GIBOULOT` 等が含まれる。**登録簿は機能しており、Savigny の蔵は現に載る**）** |
| 🔴 **対照実験（false negative 検出）** | 🔴 **既知の有機事業者 SIRET `48491763800013`（`ABBOTTS & DELAUNAY SAS`）で `nbTotal 1` が返ることを確認。**<br>🔴 **`siret` パラメータは機能している。Chanterêves の `0` は真の不在である**（本バッチで警告された「`nb` を大きくすると黙って減る」罠は、`nb=100` ＋ `debut` ページング ＋ UA 指定で回避した） |

🔴 **判定：`CHANTEREVES` SARL・`DOMAINE CHANTEREVES` SCEA のいずれも、Agence Bio の事業者登録簿に存在しない。**
🔴 **したがって「初回 engagement 日」も存在しない。2020 年・2022 年の収穫が有機認証の射程にあったとは言えない。**
⚠️ 🔴 **なお Sirene 側の `complements.est_bio` も 2 法人とも `false`、`liste_id_bio` も `null` で、独立に整合している。**
→ 🔴 **卓上で「ビオ」「オーガニック」と言わない。** → §Staff Notes ⚠️ ③

⚠️ 🔴 **ネゴシアンには認証問題が二重にかかる点も明記しておく。**
**仮に house 側が認証を持っていても、それは**買いブドウ**の栽培を保証しない。本件はそもそも house 側に登録が無いので、二重に言えない。**

### Biodynamic / Sustainable / その他

🔴 ⚠️ **house は農法について一語も公表していない。**
**取得できた producer-authored 資料（スプラッシュ画像 1 枚＋X プロフィール 1 本）に、
`biodynamie` / `Demeter` / `HVE` / `bio` / `lutte raisonnée` に相当する語は 1 件も現れない。**
🔴 **→ 農法は「不明」である。「不明」と言う。**

❓ **house が沈黙している**: 畑の所有面積、区画、樹齢、台木、耕作方法、被覆作物、除草、防除、収量管理、
自作分と購入分の比率、購入先の栽培者名。**すべて未公表。**

---

## Winemaking

🔴 ⚠️ **本節に書けることは、house 由来では**ゼロ**である。**
**`chantereves.com` に醸造の記述は無い。X プロフィールにあるのは栗山の肩書（「オーナー兼醸造責任者」）と
学歴（ガイゼンハイム大卒）と前職（2007–2011 ドイツ Altenkirch の栽培醸造責任者）だけである。**

🔴 **したがって以下はすべて `❓`（house 未公表）である。推測で埋めない。**

| 項目 | 状態 |
|---|---|
| **除梗率 / 全房比率（whole-cluster %）** | ❓ **未公表** |
| **発酵容器（木・ステンレス・陶器等）** | ❓ **未公表** |
| **樽の産地・新樽比率・容量** | ❓ **未公表** |
| **élevage の期間** | ❓ **未公表** |
| **亜硫酸（SO₂）の方針・添加量** | ❓ **未公表** |
| **清澄・濾過の有無** | ❓ **未公表** |
| **各キュヴェの生産本数** | ❓ **未公表** |
| **仕込み場所（自社セラーか委託か）** | ❓ **未公表**。⚠️ **ただし 🏛 CDC は 3 アペラシオンとも、醸造・熟成を当該村または CDC が列挙する「aire de proximité immédiate」の範囲内で行うことを要求する。Savigny-lès-Beaune の同 aire には `Chassagne-Montrachet` と `Nuits-Saint-Georges` の両方が明示的に含まれており、**本拠地 Savigny で 3 本すべてを仕込むことは法令上可能である**（そうしているかは別問題）** |

🔴 **卓上で醸造を語らない。「造りについては蔵が公表していません」と言い切るのが正しい。** → §Staff Notes ⚠️ ④

---

## Style

🔴 ⚠️ **house はテイスティングノートを 1 本も公表していない。ヴィンテージ評も無い。**
🔴 **2020 年（行 1）・2022 年（行 2・行 3）について、house 自身が語った言葉は存在しない。**

⚠️ **本書は、一般的なブルゴーニュのヴィンテージ評をここに転記しない。**
**それは house の言葉ではなく、しかも卓上で「造り手はこう言っています」と誤って伝わる危険が最も高い箇所である。**

🏛 **代わりに、法令から確実に言えることだけを置く。**

| | |
|---|---|
| 🔴 **行 1（白）** | 🏛 **Chassagne-Montrachet の白は `chardonnay B` ＋ `pinot blanc B` から造られる。**🔍 canonical の `color` も `Blanc`。**白であることは確定。品種構成は house 未公表** |
| 🔴 **行 2・行 3（赤）** | 🏛 **Savigny-lès-Beaune / Nuits-Saint-Georges の赤は主要品種 `pinot noir N`（副次品種は混植で計 15% まで）。**🔍 canonical の `color` も `Rouge`。**赤であることは確定** |
| 🔴 **3 本の階級差** | 🏛 🔴 **行 1 = 1er Cru（`Morgeot`）／行 3 = 1er Cru（`Aux Chaignots`）／行 2 = **村名 ＋ 非 1er cru の climat 名（`Les Godeaux`）**。**<br>🔍 **OBP 価格もこの階級差と整合する：$880（1er cru 白）／$640（1er cru 赤）／$280（村名赤）** |

❓ **house が沈黙している**: 各ワインの香味、熟成ポテンシャル、飲み頃、サービス温度、
デカンタの要否。🔍 **canonical は `serving_temp` と `glassware` を持つが、これは THÉSEUS 側の値であって house の言明ではない。**

---

## Important Cuvées

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `exact`・`confidence 1.0`**）

🔴 **本生産者は直近バッチと逆の型である —— canonical に「無い」のではなく「有る」。**
🔴 **しかし本節の結論は「有るが、1 行は誤っている」である。**

#### 🔴 行 1 —— `obp-beverage-2026-08:49efc5e26a`
**印字 `'Les Morgeots,' Chassagne-Montrachet Premier Cru` / VT 2020 / $880 / `FRANCE | WHITE > BURGUNDY`**

| | 結果 |
|---|---|
| 🏛 **アペラシオンは実在するか** | 🔴 **する。`Chassagne-Montrachet`（AOC）。1er cru の climat が 55 前後、うち `Morgeot` は 22 lieudit を束ねる傘型 climat** |
| 🔴 **`Premier Cru` の印字は正しいか** | 🔴 **正しい。`Morgeot` は premier cru climat 表に載る** |
| 🔴 **climat 名の綴りは正しいか** | 🔴 ⚠️ **一致しない。**INAO の登録綴りは **`Morgeot`**（単数・冠詞なし）。メニューと canonical は **`Les Morgeots`**（複数・冠詞つき）。<br>⚠️ 🔴 **ただしこれを直ちに「誤植」と断じてはならない。**ブルゴーニュでは生産者がラベルに慣用複数形（`Les Morgeots`）を用いる例があり、**本調査は house のラベル現物を 1 枚も取得できていない**。**印字が house のラベルに忠実である可能性は排除できない。**<br>🔴 **本書の立場：**「INAO の登録 climat 名は `Morgeot` である」は 🏛 で言える。「メニューが間違っている」は言えない。** → Open Questions 1 |
| 🏛 **品種** | 🔴 **`chardonnay B` ＋ `pinot blanc B` が法定。**⚠️ **house はこのワインの品種構成を公表していない。「シャルドネ 100%」とは言えない** |
| ⚠️ **négociant か domaine か** | ⚠️ 🔴 **決着しない。**house はキュヴェ単位の帰属を公表していない。**Chassagne-Montrachet は本拠地 Savigny から見て他村であり、🏛 登記上ネゴス法人（46.34Z）が存在するため買いブドウの可能性が高いが、これは推論であって証拠ではない。本書は断定しない** |
| 🔍 **canonical** | 🔍 **`chantereves-morgeots-2020`。`subregion` / `classification` とも `Chassagne-Montrachet Premier Cru`（**階級は正しい**）。`color: Blanc`。`grapes` / `aging` / `description` は**存在しない**（フィールドごと欠落）** |

#### 🔴 行 2 —— `obp-beverage-2026-08:512f8fa55e`（🔴 **本ドシエの中心**）
**印字 `'Les Godeaux,' Savigny-les-Beaune` / VT 2022 / $280 / `FRANCE | RED > BURGUNDY`**

| | 結果 |
|---|---|
| 🏛 🔴 **`Les Godeaux` は 1er Cru か** | 🔴 **違う。**INAO の Savigny-lès-Beaune premier cru climat 表（22 件）に `Les Godeaux` は無い。**あるのは `Petits Godeaux` である** |
| 🏛 🔴 **`Les Godeaux` は実在するか** | 🔴 **する。**DGFiP 地籍（commune `21590`、lieux-dits 144 件）に **`LES GODEAUX`** が実在し、**`PETIT GODEAUX` とは別の小字**として並存する |
| 🏛 🔴 **村名クラスで climat 名を名乗れるか** | 🔴 **名乗れる。**CDC 第 II 章が明文で許し、第 XII 章 2°が「premier cru 以外の区画」の climat 名表示（文字は AOC 名の半分以下）を正面から規定している |
| 🔴 **判定 —— メニューは正しいか** | 🔴 ✅ **正しい。**<br>🔴 **メニューがこの行にだけ `Premier Cru` を印字していないのは、**法令に照らして正確**である。**<br>🔴 **`_parts.rank = null` も正しい。パーサーは正しく振る舞っている。** |
| 🔴 **canonical は正しいか** | 🔴 ⚠️ **誤っている。**`subregion = "Savigny-lès-Beaune Premier Cru"`。<br>🔴 **しかも同レコードの `classification` は `"Savigny-lès-Beaune"`（ランクなし）であり、**1 レコードの中で 2 つのフィールドが矛盾している**。** → §Canonical Conflict ① |
| 🏛 **品種** | 🔴 **主要品種 `pinot noir N`（副次品種は混植で計 15% まで）。**⚠️ **house は未公表** |
| ⚠️ **négociant か domaine か** | ⚠️ 🔴 **決着しない。**ただし 3 行の中で唯一、**本拠地 Savigny-lès-Beaune の村内**のワインである。🏛 SCEA（`01.21Z` ブドウ栽培）の本店も同村にある。**自作である可能性が 3 行の中で最も高い —— が、house は何も言っていない。断定しない** |
| 🔍 **canonical** | 🔍 **`chantereves-godeaux-2022`。`color: Rouge`。`grapes` / `aging` / `description` は欠落** |

#### 🔴 行 3 —— `obp-beverage-2026-08:8a71b5ad48`
**印字 `'Aux Chaignots,' Nuits-Saint-Georges Premier Cru` / VT 2022 / $640 / `FRANCE | RED > BURGUNDY`**

| | 結果 |
|---|---|
| 🏛 🔴 **`Aux Chaignots` は 1er Cru か** | 🔴 **そう。**Nuits-Saint-Georges CDC の premier cru climat 表に `Aux Chaignots` が載る（`NOM DE CLIMAT` 欄・`LIEUDIT` 欄とも同綴り、`en partie` 注記なし） |
| 🔴 **綴りは一致するか** | 🔴 **一字一句一致する。**メニュー・canonical・INAO の 3 者が完全一致 |
| 🔴 **`Premier Cru` の印字は正しいか** | 🔴 **正しい** |
| 🏛 **品種** | 🔴 **主要品種 `pinot noir N`。**⚠️ **house は未公表** |
| ⚠️ **négociant か domaine か** | ⚠️ 🔴 **決着しない。**Nuits-Saint-Georges は Côte de Nuits であり本拠地から離れる。買いブドウの可能性が高いが証拠は無い |
| 🔍 **canonical** | 🔍 **`chantereves-aux-chaignots-2022`。`subregion` / `classification` とも `Nuits-Saint-Georges Premier Cru`（**正しい**）。`color: Rouge`。`grapes` / `aging` / `description` は欠落** |

### 🔴 3 行の総括表

| | 行 1 `Morgeot` | 行 2 `Les Godeaux` | 行 3 `Aux Chaignots` |
|---|---|---|---|
| **色** | 🏛 **白**（chardonnay B / pinot blanc B） | 🏛 **赤**（pinot noir N） | 🏛 **赤**（pinot noir N） |
| **村** | **Chassagne-Montrachet** | 🔴 **Savigny-lès-Beaune（本拠地）** | **Nuits-Saint-Georges** |
| 🏛 **階級** | **1er Cru** | 🔴 **村名（1er Cru ではない）** | **1er Cru** |
| **メニュー印字の階級** | `Premier Cru` ✅ | 🔴 **なし ✅（正しい）** | `Premier Cru` ✅ |
| 🔴 **climat 名の INAO 一致** | ⚠️ **不一致（`Morgeot` vs `Les Morgeots`）** | 🔴 **1er cru 表には無い（地籍には有る）** | 🔴 **完全一致** |
| **canonical の階級** | ✅ **正しい** | 🔴 ⚠️ **誤り（`Premier Cru` を付与）** | ✅ **正しい** |
| **négociant / domaine** | ⚠️ **未決着** | ⚠️ **未決着** | ⚠️ **未決着** |
| 🔍 **OBP 価格** | **$880** | **$280** | **$640** |

---

## Staff Notes

⚠️ 🔴 **① 「これはネゴシアンですか、ドメーヌですか」と聞かれたら —— 「両方の顔を持つ家です」。**
🏛 **同じ 2 人が同じ住所で、卸売（NAF 46.34Z）の SARL と、ブドウ栽培（NAF 01.21Z）の SCEA を並立させている。**
🔴 **ただし「この 1 本は買いブドウ／自社畑」とは**絶対に言わない**。蔵がキュヴェ単位の帰属を一切公表していないためである。**

⚠️ 🔴 **② 「シャルドネ 100% です」「ピノ 100% です」と言わない。**
🏛 **法令上、Chassagne-Montrachet の白は chardonnay ＋ pinot blanc、赤は pinot noir ＋ 副次品種 15% までが許される。
そして蔵はセパージュを公表していない。「白はシャルドネ主体です」までが安全圏である。**

⚠️ 🔴 **③ 「ビオです」「自然派です」と言わない。**
🏛 **Agence Bio の登録簿に 2 法人とも存在しない（Côte-d'Or 全 1,859 事業者を機械走査して 0 件、対照実験つき）。
そして蔵は農法について一語も公表していない。**

⚠️ 🔴 **④ 造りを語らない。全房も、樽も、熟成期間も、蔵が公表していない。**
**「造りについては蔵が公表していません」と言い切ってよい。これは弱さではなく、正確さである。**

⚠️ 🔴 **⑤ 2020 年・2022 年について「造り手はこう言っています」と言わない。蔵はヴィンテージについて何も書いていない。**

🔴 ✅ **⑥ Savigny の `Les Godeaux` に `Premier Cru` を付けない。これはメニューが正しい。**
🏛 **Savigny-lès-Beaune の 1er cru は 22 climat で、そこにあるのは `Petits Godeaux`。`Les Godeaux` は別の地籍小字である。**
🔴 **もしゲストに「Savigny の 1 級ですか？」と聞かれたら「村名クラスです。ただし畑名（climat）まで名乗っている 1 本です」が正しい答えである。**

⚠️ 🔴 **⑦ `Morgeot` は単一の畑ではない。22 の小字を束ねた大きな 1 級畑である。**
🔴 **「Chassagne でいちばん広い 1 級のひとつ」と言ってよい。「小さな区画」とは言わない。**
⚠️ **綴りについては、INAO の登録名は `Morgeot`（単数）。メニューの `Les Morgeots` は慣用形の可能性があり、蔵のラベル現物を見るまで「誤り」とは言わない。**

⚠️ 🔴 **⑧ 3 本は 3 つの別の村である。**行 2 だけが蔵の地元（Savigny-lès-Beaune）で、行 1 は Côte de Beaune 南端、行 3 は Côte de Nuits。
**「3 本並べると、この家がブルゴーニュを横断して選んでいることが分かる」は言える。**

⚠️ 🔴 **⑨ 創業者の名は蔵自身が掲げている。ここは安心して言える。**
✅ **`TOMOKO KURIYAMA & GUILLAUME BOTT` —— 蔵のサイトにこの 2 名が並記されている。**
📄 **栗山朋子はガイゼンハイム大（独）卒で、2007–2011 年にドイツ・ラインガウの Altenkirch で栽培醸造責任者を務めた（本人記述）。**
⚠️ 🔴 **一方 Guillaume Bott の前歴について、蔵も登記も何も述べていない。第三者が語る前職を卓上で言わない。**

⚠️ 🔴 **⑩ 「公式サイトを見てください」と言わない。**
**`chantereves.com` は画像 1 枚のスプラッシュで、ワインの情報は一切無い。HTTPS も成立しない。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **canonical・`REGISTER.md`・intake のいずれも編集していない。以下は観察の記録である。**

### 🔴 ① `chantereves-godeaux-2022` の `subregion` が誤っている（**実害あり・レコード内部でも矛盾**）

| | |
|---|---|
| **現在値** | `subregion` = **`"Savigny-lès-Beaune Premier Cru"`** |
| **同レコードの別フィールド** | `classification` = **`"Savigny-lès-Beaune"`**（ランクなし）<br>🔴 **1 レコードの中で 2 つのフィールドが矛盾している** |
| **OBP 印字** | `'Les Godeaux,' Savigny-les-Beaune`（**ランク印字なし**）／`_parts.rank = null` |
| 🏛 **一次資料** | **INAO Savigny-lès-Beaune CDC の premier cru climat 表（22 件）に `Les Godeaux` は無い（あるのは `Petits Godeaux`）。DGFiP 地籍は `LES GODEAUX` と `PETIT GODEAUX` を別の小字として持つ** |
| 🔴 **判定** | 🔴 **`subregion` の `Premier Cru` は誤り。`classification` 側（ランクなし）が正しい。**<br>🔴 **これは表示上の実害である。$280 の村名ワインが 1 級として卓上に出る。** |
| 🔒 **本書の措置** | 🔒 **記録のみ。修正は行わない（Research Layer は canonical を書き換えない）** |

### 🔴 ② `Les Morgeots` と INAO 登録名 `Morgeot` の不一致

| | |
|---|---|
| **canonical `name`** | `"Les Morgeots"`（`chantereves-morgeots-2020`）／**id も `chantereves-morgeots-2020`** |
| **OBP 印字** | `'Les Morgeots,'` |
| 🏛 **INAO 登録名** | **`Morgeot`**（単数・冠詞なし。INAO 製品登録簿の見出しも `Chassagne-Montrachet premier cru Morgeot blanc`） |
| ⚠️ **判定** | ⚠️ 🔴 **不一致は事実。ただし「どちらを canonical の正とすべきか」は設計判断である。**<br>**蔵のラベル現物が未取得のため、`Les Morgeots` が蔵の表記である可能性を排除できない。**<br>🔒 **本書は決めない** → Open Questions 1 |

### ⚠️ ③ `producer` 値 `Maison Chanterêves` は誰の名でもない

| | |
|---|---|
| 🔍 **canonical** | `producer` = **`Maison Chanterêves`**（3 レコードとも）／intake の `proposed_canonical_producer` も同じ |
| ✅ **house 表記** | **`CHANTERÊVES`**（＋別行に `MAISON DE VIN`） |
| 🏛 **登記名** | **`CHANTEREVES`**（SARL）／**`DOMAINE CHANTEREVES`**（SCEA） |
| ⚠️ **判定** | ⚠️ **`Maison Chanterêves` はどの一次資料にも現れない合成名である。**<br>**house の `MAISON DE VIN` を `Maison` に畳んだ結果と見えるが、由来を示す資料は無い。**<br>🔒 **改名の可否は設計判断。本書は決めない** |

### 🔍 ④ 3 レコードとも中身が空である（gap の別形）

🔍 **3 レコードとも `grapes` / `aging` / `description` / `description_en` / `food_pairings` / `drinking_window` / `obp_note` の各フィールドを**そもそも持たない**。**
🔍 **持っているのは `id` / `producer` / `name` / `vintage` / `country` / `region` / `subregion` / `type` / `color` / `classification` / `glassware` / `indicator` / `obp_format` / `serving_temp` / `tags` のみ。**
🔴 **すなわち「canonical に載っている」は「情報がある」を意味しない。**
🔍 ⚠️ **`tags` に `"Grand Cru Selections"` が入っている。これは米国インポーター名であり、ワインの属性ではない。**
🔒 **記録のみ。**

### 🔴 ⑤ 工学上の観察（**記録のみ。追跡調査は行わない**）

🔴 **matcher は 3 行とも `exact` / `confidence 1.0` を返しているが、それは「canonical に同じ文字列がある」ことの確認にすぎず、
`subregion` の階級が法令と合っているかは検証していない。**
🔴 **行 2 は `confidence 1.0` のまま誤った階級を canonical から受け取る。**
🔴 **すなわち `confidence 1.0` は「canonical が正しい」を意味しない。canonical 側の値の正しさを検証する層が存在しない。**
🔒 **これは設計上の所見であり、本書はここで打ち切る（`CDX-1` の追跡は行わない。Shape C にも着手しない）。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY**）

| 検証項目 | 結果 |
|---|---|
| **(a) 法的表示に実在の運営者名** | ⚠️ 🔴 **不合格（存在しない）。**`chantereves.com` に `mentions légales` も `CGV` も無い。そもそもページが `index.html` 1 本しか無い |
| **(b) 非関連の免責表示が無い** | ✅ **合格。**「非公式」「ファンサイト」の類の表示は無い。フランスの法定注意書き（`L'abus d'alcool est dangereux pour la santé…`）のみ |
| 🔴 **(c) 公的資料と一致する所在** | ✅ 🏛 🔴 **合格。**サイト画像の `Savigny-lès-Beaune, Côte-d'Or, France` が 🏛 Sirene の 2 法人の本店所在地（`21420 Savigny-lès-Beaune`）と一致する。<br>🔴 **さらにサイトが掲げる 2 名 `TOMOKO KURIYAMA & GUILLAUME BOTT` が、🏛 SCEA `DOMAINE CHANTEREVES` の gérant 2 名（`BOTT Guillaume Bertrand` / `KURIYAMA-BOTT Tomoko`）と一致する。**<br>🔴 **これが本サイトを producer-authored と判定した決定的根拠である** |
| **(d) 商業・法務フッターの整合** | ⚠️ 🔴 **該当なし。**EC も会員登録も問い合わせフォームも存在しない。連絡先は `mailto:idee@chantereves.com` の 1 本のみ<br>🔴 **本バッチで警告された 2 つの罠（①生産者サブドメインの小売業者運営 ②CMS デモ商品）は、**どちらも成立しようがない**。サブドメインが存在せず、CMS も商品リストも存在しないためである** |
| 🏛 **ドメイン登録** | 🏛 **Verisign RDAP：`CHANTEREVES.COM` 登録 `2012-05-23` / 満了 `2027-05-23` / 最終更新 `2026-05-24` / NS `NS5-6.KASSERVER.COM`。14 年の継続登録であり、なりすまし用の新規ドメインではない** |
| ⚠️ **TLS** | ⚠️ 🔴 **`https://chantereves.com/` および `https://www.chantereves.com/` は証明書のホスト名不一致（`no alternative certificate subject name matches`）で失敗する。HTTP のみ `200`。**<br>**共用ホスティング（All-Inkl / KASSERVER）の既定証明書が当たっていると見られる。**本書の取得はすべて HTTP 経由である** |
| 🔴 **📄 の 1 件の認定根拠** | 🔴 **`x.com/Tomoko_KURIYAMA` を producer-authored として採る根拠は authenticity chain である：**<br>**① `chantereves.com` の HTML が `https://twitter.com/Tomoko_KURIYAMA` を自ら直接リンクしている（生産者ドメインからの明示的な指名）**<br>**② 当該アカウントの表示名が `Chanterêves` である**<br>**③ プロフィール本文が「Guillaume Bott とともに…オーナー兼醸造責任者」と述べ、🏛 登記の共同 gérant 構成と一致する**<br>⚠️ **本書はこのアカウントから**プロフィール本文のみ**を採り、投稿本文（7.9K 件）は取得できていない（JS 依存）** |
| **bot 検出 / ゲート** | ⚠️ **Facebook（`facebook.com/tomokokuriyama.guillaumebott`）は `400`。Instagram（`instagram.com/chantereves`）はログイン壁でプロフィール本文を返さない。`annuaire-entreprises.data.gouv.fr` の企業ページは JS シェル（212 バイト）のみ。**<br>🔴 **突破は一切試みていない。⚠️ ゲートは「記録が存在しない」ことの証拠ではない** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは無い（そもそも候補が 1 つしかない）。**
🔴 **インポーター・小売・オークション・評論家・Wikipedia は 1 件も事実の典拠に使っていない。**
**（WebSearch はドメインと INAO の fiche 番号の**所在特定**にのみ用い、事実の典拠には一切用いていない。）**

### ✅ 一次資料（生産者著作）

| 資料 | 取得した情報 |
|---|---|
| ✅ 🔴 **`http://chantereves.com/`（`index.html`, 1,929 バイト）** | **`<title>CHANTEREVES – MAISON DE VIN`／`<meta keywords>` に `tomoko kuriyama, guillaume bott, chantereves, maison de vin`／`mailto:idee@chantereves.com`／Facebook・Twitter リンク／法定注意書き**<br>🔴 **ワインの情報は 1 件も無い** |
| ✅ 🔴 **`http://chantereves.com/img/main.png`（唯一の内容画像・実読）** | 🔴 **`CHANTERÊVES` / `MAISON DE VIN` / `TOMOKO KURIYAMA & GUILLAUME BOTT` / `Savigny-lès-Beaune, Côte-d'Or, France`** |
| ✅ **`support/css/default.css`・`support/js/default.js`・`support/img/hands.png`** | **サイトの全構成要素。`hands.png` は黄と赤の円に手のモチーフを載せた装飾画像で、テキスト情報を含まない。JS は 3.5 秒ごとの画像フェード切替のみ** |
| ✅ **`robots.txt` / `sitemap.xml` / `contact.html` / `vins.html` / `mentions-legales.html` / `en/` / `fr/` / `jp/`** | 🔴 **すべて `404`。サイトに存在するのは `index.html` だけである** |
| 📄 🔴 **`https://x.com/Tomoko_KURIYAMA`（プロフィール meta のみ）** | 🔴 **表示名 `Chanterêves`／本人記述「醸造用葡萄の栽培醸造エンジニア。ガイゼンハイム大卒。……Guillaume Bott とともにブルゴーニュの**ネゴシアン** CHANTERÊVES オーナー兼醸造責任者。**2007-2011 アルテンキルヒ醸造所（ドイツ）栽培醸造責任者**でした。輸入代理店は、ラックコーポレーション。」／アカウント開設 `January 2011`／投稿 `7.9K`** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🏛 🔴 **INAO CDC `PNOCDC-Chassagne-Montrachet.pdf`**（`https://extranet.inao.gouv.fr/fichier/PNOCDC-Chassagne-Montrachet.pdf`、PNO 版 v2.2 du 15/09/2010、18 頁） | 🔴 **premier cru climat 表 —— `Morgeot`（傘型・22 lieudit）、`Abbaye de Morgeot`、`Vigne Blanche`、`Ez Crottes`、`Guerchère`、`Tête du Clos`、`Les Petits Clos`、`Les Grands Clos`、`La Boudriotte`、`La Chapelle`、`Bois de Chassagne`、`Les Embazées`、`La Romanée` ほか**<br>🔴 **encépagement（白 = chardonnay B ＋ pinot blanc B／赤 = pinot noir N 主 ＋ 副次 15%）／植栽密度 9,000 本/ha・畝間 ≤1.25 m・株間 ≥0.50 m** |
| 🏛 🔴 **INAO CDC `PNOCDCNuitsSaintGeorges.pdf`**（同 extranet、PNO 版 v2.2 du 20/09/2010、15 頁） | 🔴 **premier cru climat 表に **`Aux Chaignots`**（`NOM DE CLIMAT` / `LIEUDIT` とも同綴り、`en partie` なし）／encépagement** |
| 🏛 🔴 **INAO CDC `PNOCDCSavigny-les-Beaune.pdf`**（同 extranet、PNO 版 v2.2 du 21/09/2010、15 頁） | 🔴 **premier cru climat 表 **22 件**（`Petits Godeaux` を含む。**`Les Godeaux` は無い**）／第 II 章「climat 名 or premier cru or 両方」／第 XII 章 2°「premier cru 以外の区画の climat 名は AOC 名の半分以下」／初認定 `décret du 31 juillet 1937`／1er cru 区画境界の承認 `1985-02-14`／aire de proximité immédiate に `Chassagne-Montrachet` と `Nuits-Saint-Georges` を含む** |
| 🏛 **INAO 製品登録簿 fiche `9820`** | **見出し `Chassagne-Montrachet premier cru Morgeot blanc`（登録名が単数形であることの独立確認）** |
| 🏛 **INAO 製品登録簿 fiche `7729`（`savigny-les-beaune-blanc`）** | **CDC PDF の所在特定（`PNOCDCSavigny-les-Beaune.pdf`）と AOC の公式区分図 `AOC_SavignylesBeaune_G_200812.pdf` の存在確認** |
| 🏛 🔴 **Sirene / `recherche-entreprises.api.gouv.fr`** | 🔴 **`CHANTEREVES` SIREN `523460509`（SARL・2010-06-18・NAF 46.34Z・gérant Bott・PME・従業員区分 01）／`DOMAINE CHANTEREVES` SIREN `400732111`（SCEA・NAF 01.21Z・gérants Bott ＋ Kuriyama-Bott ＋ 法人 523460509・siège 事業所 2020-07-23 開設）／両者とも `est_bio: false`・`liste_id_bio: null`** |
| 🏛 **INSEE 法人カテゴリー ノーメンクラチュール（`cj_septembre_2022.xls`）** | 🔴 **`5499` = `Société à responsabilité limitée (sans autre indication)`／`6597` = `Société civile d'exploitation agricole`**（コードを推測せず一次表で確定） |
| 🏛 **INSEE NAF rev.2** | 🔴 **`01.21Z` = `Culture de la vigne`／`46.34Z` = `Commerce de gros (commerce interentreprises) de boissons`** |
| 🏛 🔴 **DGFiP 地籍（`cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/21/21590/cadastre-21590-lieux_dits.json.gz`）** | 🔴 **Savigny-lès-Beaune の lieux-dits **144 件**を全件取得。**`LES GODEAUX` と `PETIT GODEAUX` が別の小字として並存**することを機械確認。**`GRANDE CHAUME`（蔵の住所）も実在** |
| 🏛 🔴 **Agence Bio opendata（`opendata.agencebio.org/api/gouv/operateurs/`）** | 🔴 **`siret=52346050900012` → `0`／`siret=40073211100028` → `0`／`q=CHANTEREVES` → `0`／`q=DOMAINE CHANTEREVES` → `0`／`q=KURIYAMA` → `0`／`departements=21` を `debut` で完全ページング → **1,859 件**（`nbTotal` 一致）中 `CHANTEREV` 0 件・`KURIYAMA` 0 件**<br>🔴 **対照実験：`siret=48491763800013` → `1`（`ABBOTTS & DELAUNAY SAS`）。パラメータが機能していることを確認済み** |
| 🏛 **Verisign RDAP（`rdap.verisign.com/com/v1/domain/CHANTEREVES.COM`）** | **登録 2012-05-23 / 満了 2027-05-23 / 最終更新 2026-05-24 / NS `NS5-6.KASSERVER.COM`** |
| 🏛 **Internet Archive CDX（`web.archive.org/cdx/search/cdx?url=chantereves.com*`）** | 🔴 **全期間で URL **8 本**のみ（HTML 1・画像 3・CSS 1・JS 2・favicon 1）。最古 `2014-12-17`。`robots.txt` は当時から `404`。**<br>🔴 **「このサイトは一度も内容ページを持ったことがない」ことの機械的証明** |
| 🏛 **DNS（`chantereves.fr` / `.net` / `.eu` / `.wine` / `.co.jp` / `maison-chantereves.com`）** | **すべて NXDOMAIN。生産者ドメインは `chantereves.com` の 1 本だけである** |

### 取得できなかったもの / 読めなかったもの

- 🔴 **蔵のラベル現物（表・裏）を 1 枚も取得できていない。**
  **`Morgeot` / `Les Morgeots` の実際の印字、embouteilleur 表示、`Mis en bouteille par` の主体（SARL か SCEA か）、
  セパージュ・アルコール度数・亜硫酸表示・生産本数がすべて未確認。**
  🔴 **`Mis en bouteille` の主体さえ読めれば、行ごとの négociant / domaine 判定が一気に進む。** → Open Questions 2
- 🔴 **蔵によるテクニカルシート・ヴィンテージノート・キュヴェ一覧が存在しない。**
  **本ドシエで最大の欠落であり、かつ本調査で埋める手段が無い。**
- ⚠️ **Facebook（`400`）・Instagram（ログイン壁）・X の投稿本文（JS 依存）が読めない。**
  🔴 **X には 7.9K 件の投稿があり、蔵の造りについての一次記述がここに散在している可能性が高い。**
  **⚠️ ゲートは「記録が存在しない」ことの証拠ではない。**
- ⚠️ **🏛 RNE（`data.inpi.fr`）の登記簿抄本を取得できていない（認証必須）。**
  **`DOMAINE CHANTEREVES` の `1995-01-01` 設立と改称の経緯、両法人の資本関係の詳細が未確認。**
- ⚠️ **`annuaire-entreprises.data.gouv.fr` の企業ページは JS シェル（212 バイト）のみを返す。**
  **法人カテゴリーと NAF のラベルは INSEE のノーメンクラチュール一次表から独立に確定した。**
- ⚠️ **INAO CDC は 3 本とも PNO 版（2010）である。homologué 版の所在を特定できていない**
  （`info.agriculture.gouv.fr` の BO-AGRI で 1 文書を試行したが別 AOC = Chablis だった）。
  **収量等の数値が取り消し線混在で読めないのはこのためである。**
- ⚠️ **Agence Bio の `dateEngagement` フィールドは、本エンドポイントでは取得した 1,859 件すべてで `null` であった。**
  **仮に登録があっても、この経路では初回 engagement 日は得られない。**（本件は登録自体が無いため実害はない）

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `migration/out/export/db_wine_canonical.json`（**928 レコード**）を機械走査。
アクセント除去正規化で文字列 `chanterev` を含むレコードは **3 件**。`producer` 値は 3 件とも **`Maison Chanterêves`** の 1 種のみ。**

| id | name | vintage | subregion | classification | color |
|---|---|---|---|---|---|
| `chantereves-morgeots-2020` | `"Les Morgeots"` | `2020` | `Chassagne-Montrachet Premier Cru` | `Chassagne-Montrachet Premier Cru` | `Blanc` |
| 🔴 `chantereves-godeaux-2022` | `"Les Godeaux"` | `2022` | 🔴 ⚠️ **`Savigny-lès-Beaune Premier Cru`** | 🔴 **`Savigny-lès-Beaune`** | `Rouge` |
| `chantereves-aux-chaignots-2022` | `"Aux Chaignots"` | `2022` | `Nuits-Saint-Georges Premier Cru` | `Nuits-Saint-Georges Premier Cru` | `Rouge` |

🔍 **3 件とも共通で `country: France` / `region: Burgundy` / `type: Wine` / `obp_format: By the bottle` /
`indicator: #c9a84c` / `tags: ["Vintage", "Grand Cru Selections"]`。**
🔍 🔴 **3 件とも `grapes` / `aging` / `description` / `description_en` / `food_pairings` / `drinking_window` / `obp_note` の各フィールドを持たない。**
🔍 **`Chanterêves` 以外の生産者で `Morgeot` / `Godeaux` / `Chaignot` を含むレコードは、それぞれ 0 / 0 / 1 件（後者は本生産者以外の Nuits の 1 級）。取り違えリスクは低い。**

🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（**704 行**）に 3 行。
`source_row_id` = `obp-beverage-2026-08:49efc5e26a` / `:512f8fa55e` / `:8a71b5ad48`。
**3 行すべて `match_state` / `producer_state` / `cuvee_state` / `vintage_state` が `exact`・`confidence 1.0`・
`source_quality_flags = []`・`_collision_risk = LOW`。**
`proposed_canonical_producer` = `Maison Chanterêves`（3 行とも）、`proposed_canonical_producer_id` = `producer:maison-chantereves`。**
🔍 **`evidence` は 3 行とも「正規化トークン集合一致」＋「canonical に vintage 実在」の 2 系統のみ。**
🔴 **`subregion` の階級が法令と合致するかは、`evidence` のどこでも検証されていない。**

🔒 **canonical・`REGISTER.md`・intake のいずれも編集していない。**

---

## Confidence

```
reached_70: NO (~40%)
confidence: Low
```

| 節 | Confidence | 理由 |
|---|---|---|
| **Identity** | 🔴 **High** | 🏛 **2 法人の SIREN・法形態・NAF・設立日・gérant・住所がすべて Sirene で確定。法人カテゴリーと NAF のラベルも INSEE 一次表から確定。**✅ **蔵自身が掲げる 2 名の氏名が登記の gérant 2 名と一致する**<br>⚠️ **`DOMAINE CHANTEREVES` の `1995-01-01` の意味（承継か改称か）だけが未解決** |
| ⚠️ **Overview** | ⚠️ **Medium** | 🏛 🔴 **「ネゴシアンとドメーヌの両方である」を登記で確定でき、📄 本人の自己記述（「ネゴシアン」）とも整合した**<br>⚠️ 🔴 **しかしキュヴェ単位の帰属が未決着であり、ブリーフの第 1 優先事項は半分しか答えられていない** |
| 🔴 **History** | 🔴 **Low** | 🔴 **蔵が沿革を一行も公表していない。**登記とドメイン登録の年しか書けない。**初ヴィンテージも、名の由来も、2 人の出会いも不明** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **3 つの climat すべてを INAO CDC で決着させた。**🔴 **`Les Godeaux` が 1er cru でないことを 1er cru 表（22 件）と DGFiP 地籍（144 lieux-dits）の 2 経路で確定。**`Morgeot` の傘型構造（22 lieudit）も実読<br>⚠️ **蔵の畑そのもの（所有区画・面積）は完全に不明** |
| 🔴 **Farming** | 🔴 **Medium**（*内容は空だが、空であることの証明が強い*） | 🏛 🔴 **有機登録の不在を 3 経路 ＋ 対照実験で証明した。Côte-d'Or 全 1,859 事業者の全件走査を含む**<br>🔴 ⚠️ **一方、蔵は農法について一語も公表していない。積極的に書ける内容はゼロである** |
| 🔴 **Winemaking** | 🔴 **Low** | 🔴 **蔵由来の情報が完全にゼロ。全房・容器・樽・熟成・SO₂・生産本数のすべてが未公表。**🏛 **CDC から「Savigny で 3 本とも仕込むことは法令上可能」が言えるだけ** |
| 🔴 **Style** | 🔴 **Low** | 🔴 **蔵のテイスティングノートもヴィンテージ評も存在しない。**🏛 **法定品種と階級差しか書けない**<br>✅ **ただし他所のノートで埋める誘惑を退けたことは、本ドシエの品質としては正である** |
| 🔴 **Important Cuvées** | 🔴 **Medium-High** | 🏛 🔴 **3 行すべてについて、アペラシオン・階級・climat 名の綴り・法定品種を一次法令で決着させた。**🔴 **行 2 では「メニューが正しく canonical が誤り」という反転した結論まで出せた**<br>⚠️ 🔴 **しかし各キュヴェの中身（セパージュ・造り・生産量・négociant/domaine 別）は 3 行とも空である** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 レコードの機械走査で 3 件を確定。行 2 の階級誤りを 🏛 一次資料で立証し、同レコード内のフィールド矛盾も実測した** |
| **Staff Notes** | **Medium-High** | ⚠️ **10 項目。**🔴 **「ビオです」「シャルドネ 100% です」「Savigny の 1 級です」「造りはこうです」「2020 年はこういう年でした」の 5 つの嘘の経路を塞いだ。**⚠️ **一方、卓上で積極的に語れる素材が少なすぎる** |
| 🔴 **総合** | 🔴 **Low —— `reached_70: NO (~40%)`。bar 未達。** | 🔴 **未達の理由は 1 つ：この生産者は自分のドメインで何も書いていない。**<br>**`chantereves.com` は 14 年間スプラッシュ 1 枚であり、Internet Archive の全期間で URL 8 本しか存在しない。テクニカルシートも、ヴィンテージノートも、キュヴェ一覧も、世界のどこにも producer-authored の形では存在しない。**<br>🔴 **その欠落を、インポーターや評論家の文章で埋めることは意図的にしなかった。**<br>🔴 **代わりに本ドシエは 🏛 側で異常に強い。3 行の法的身分は完全に決着し、行 2 では canonical の誤りを一次法令で立証した。$280 のワインが 1 級として卓上に出る事故を、このドシエは止められる。**<br>**すなわち「ソムリエが知りたいことの 70%」には届かないが、「ソムリエが間違えると困ることの 100%」には届いている。** |

---

## Open Questions

1. 🔴 **`Morgeot` か `Les Morgeots` か —— 蔵のラベル現物で決着する案件。**
   🏛 **INAO の登録 climat 名は `Morgeot`（単数）である。**メニューと canonical は `Les Morgeots`。
   **ブルゴーニュでは慣用複数形をラベルに用いる例があるため、蔵のラベルを見るまで「誤り」とは断定できない。**
   → **実ボトル案件。表ラベルの climat 表記を 1 枚撮れば終わる。**

2. 🔴 **3 行それぞれの négociant / domaine 別（本ブリーフ第 1 優先事項の未解決部分）。**
   🏛 **登記は「SARL（46.34Z 卸売）と SCEA（01.21Z 栽培）の両方が存在する」までしか教えない。蔵はキュヴェ単位の帰属を公表していない。**
   🔴 **最短経路は裏ラベルの `Mis en bouteille par` の主体である。**
   **`Mis en bouteille par SARL CHANTEREVES` なら négoce、`… par la SCEA DOMAINE CHANTEREVES` あるいは
   `Mis en bouteille au domaine` なら自作を強く示唆する。**
   → **実ボトル案件（裏ラベル）。または蔵への直接照会。**

3. 🔴 **`chantereves-godeaux-2022` の `subregion` の修正可否。**
   🔴 **`"Savigny-lès-Beaune Premier Cru"` は 🏛 INAO に照らして誤りである。正しくは `"Savigny-lès-Beaune"`。**
   **同レコードの `classification` は既に正しい値を持っており、2 フィールドが矛盾している。**
   → 🔒 **canonical の書き換えは Research Layer の権限外。Akio 判断案件。**

4. ⚠️ **`DOMAINE CHANTEREVES`（SIREN `400732111`）の `1995-01-01` は何か。**
   **1995 年登記の農業法人を承継して改称したのか、Sirene の慣例的な既定日なのかを、RNE の登記簿抄本で確認したい。**
   **`data.inpi.fr` は認証必須、`annuaire-entreprises` は JS シェル。**
   → **RNE への認証アクセスが取れた時点で再試行する案件。**

5. 🔴 **蔵の X アカウント（7.9K 投稿）の一次記述。**
   **`x.com/Tomoko_KURIYAMA` は生産者ドメインから直接リンクされた producer-authored 面であり、
   造り・畑・ヴィンテージについての本人記述がここに散在している可能性が高い。**
   **本調査ではプロフィール meta しか機械取得できなかった（投稿本文は JS 依存）。**
   → 🔴 **本ドシエを 40% から引き上げる最短経路はここである。**

6. ⚠️ **3 アペラシオンの homologué 版 cahier des charges。**
   **本調査が取得できたのは PNO 版（2010 年 9 月）のみで、収量等の数値が取り消し線と新値の混在で読めない。**
   **`info.agriculture.gouv.fr` の BO-AGRI 側に homologué 版があるはずだが、文書 ID を特定できていない。**
   → **climat 名の結論は PNO 版でも揺るがないが、数値を書くには homologué 版が要る。**

7. ⚠️ **`Maison Chanterêves` という canonical 名の出所。**
   **house 表記（`CHANTERÊVES` ＋ `MAISON DE VIN`）にも登記名（`CHANTEREVES` / `DOMAINE CHANTEREVES`）にも
   この綴りは現れない。THÉSEUS 側で合成された名である可能性が高いが、由来を示す資料が無い。**
   → 🔒 **命名規則の設計判断。本書では決めない。**

8. ⚠️ **`tags` の `"Grand Cru Selections"`。**
   **これは米国インポーター名であり、ワインの属性ではない。canonical の `tags` にインポーター名が混入する設計が
   意図的なものかどうかを確認したい。**
   → 🔒 **スキーマ設計の判断。本書では決めない。**
