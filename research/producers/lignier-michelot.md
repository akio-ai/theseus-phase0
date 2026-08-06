# Lignier-Michelot

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**
> **928 レコードの export（`migration/out/export/db_wine_canonical.json`）を機械走査し、
> `producer` 完全一致（`Lignier-Michelot`）**0 件**、レコード全体を JSON 化した上での
> 文字列 `Lignier` / `lignier`（大小無視）の部分一致も **0 件**であることを実測した。OBP は 3 行。
> すなわち 3 行すべてが canonical の「欠落（gap）」である。**
> 🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical も `REGISTER.md` も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— 本書では **`domainevirgileligniermichelot.fr` 本体の 4 ページのみ**
> `🏛` **公的登録簿／規制一次資料** —— **INAO cahier des charges（Clos de la Roche / Morey-Saint-Denis）**、
>    **BO-AGRI（農業省官報）**、**Agence Bio opendata**、**Sirene / RNE（recherche-entreprises.api.gouv.fr）**、**AFNIC RDAP**
> `📄` **生産者著作だが生産者ドメイン外で配信** —— 本書では **0 件**（下記 ⚠️ ① を参照）
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-06 ／ 一次資料: **`https://domainevirgileligniermichelot.fr/`**（WordPress。公開ページは **4 枚のみ**）
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— OBP 3 行は「村名・1er Cru・Grand Cru」の 3 階層で、3 本とも蔵の実在する持ち分である。**
> ✅ **蔵の `Nos appellations` 頁が 3 本すべてについて、区画名・樹齢・除梗率・年産本数まで自分で書いている。**
> **`Morey-Saint-Denis Vieilles vignes` = Chenevery / Cognées / Très Girard の 3 climat・1.2 ha・樹齢 60〜70 年・全房 80%・約 6,000 本。**
> **`Morey-Saint-Denis 1er cru Les Faconnières` = 蔵で最も古い樹（一部 65 年超）・全房 80%・3,500 本超。**
> **`Clos de la Roche grand cru` = Genavrières と Monts Luisants の 2 climat・約 70 アール・樹齢 45 年・全房 80%。**
>
> 🔴 **本ドシエ最大の収穫 ② —— `Vieilles Vignes` は「カテゴリー語」ではない。この蔵ではフロントラベルに実際に印字されている。**
> **2023 年ボトルの表ラベルは上から `GRAND VIN DE BOURGOGNE` ／ `2023` ／ **`MOREY-SAINT-DENIS`** ／ **`VIEILLES VIGNES`** ／
> `LIGNIER - MICHELOT` ／ `Morey-Saint-Denis - 21220 - Côte d'Or`。**
> ⚠️ 🔴 **ただしこのラベル画像は蔵のドメインではなく小売業者（Grands Bourgognes）配信であり、CGV が
> 「les photographies … ne sont pas contractuels」と明記している。→ 証拠力は `⚠️` である。**
> 🔴 **`CDX-15`（メニューがカテゴリー語をキュヴェ名として印字する型）は本行では成立しない。
> ただし成立しない理由は「この蔵の資料と現物ラベル」であって、Ridge / Chappellet で同じ結論が出たからではない（`3f-10`）。**
>
> 🔴 **本ドシエ最大の収穫 ③ —— `Clos de la Roche` は AOC であって、キュヴェ名ではない。法令で確定した。**
> 🏛 **`Cahier des charges de l'appellation d'origine contrôlée « CLOS DE LA ROCHE »`（**décret n° 2011-1451 du 4 novembre 2011, JORF du 8 novembre 2011**）：
> 「Seuls peuvent prétendre à l'appellation d'origine contrôlée « Clos de la Roche » **initialement reconnue par le décret du 8 décembre 1936**…」
> 「Le nom de l'appellation d'origine contrôlée peut être suivi de la mention **« grand cru »**.」**
> 🔴 **メニューの `Clos-de-la-Roche Grand Cru` は、AOC 名＋法定の補足表示であって、蔵が付けた名前ではない。
> intake の `_parts.label = null` はこの行に関しては「正しい」。**（→ §Canonical Conflict ③。これ以上は追わない）
>
> 🔴 **本ドシエ最大の収穫 ④ —— `Les Faconnières` の綴りは INAO の climat 名と一字一句一致する。**
> 🏛 **Morey-Saint-Denis の premier cru climat 表に **`Les Faconnières`**（`è` あり・セディーユ無し）。**
> 🔴 **現物ラベルも `PREMIER CRU - LES FACONNIÈRES`。メニューの `'Les Faconnières,'` も同じ。3 経路が一致する。**
> ⚠️ **ただし蔵自身のサイト内では `Les Faconnieres`（アクセント無し）とも書かれ、EC の URL も `faconnieres` である。表記ゆれは蔵の側にある。**
>
> ⚠️ 🔴 **調査上の最大の制約 ① —— 「生産者ドメイン上の EC」は生産者のものではなかった。**
> 🔴 **`e-shop.domainevirgileligniermichelot.fr` は蔵のサブドメインだが、CGV に
> 「l'ensemble des ventes conclues entre la société **LIT DE VINS**, nom commercial : **« GRANDS BOURGOGNES »**, SARL …
> **RCS de DIJON … 421 428 566**（ci-après le « **Vendeur** »）…」「**GRANDS BOURGOGNES est un détaillant**」と明記されている。
> 商品画像も `www.grandsbourgognes.com` から配信されている。**
> 🔴 **すなわちこれは小売業者のホワイトラベル店舗であって、生産者著作資料ではない。本書はここ由来の情報を `⚠️` として扱い、
> 事実の骨格（区画・樹齢・全房・本数）は一切ここから取っていない。** → §Sources・§Canonical Conflict ④
>
> ⚠️ **調査上の制約 ② —— 蔵はヴィンテージについて何も書いていない。**
> 🔴 **公開 4 ページに `2020` / `2021` / `2023` の語は 1 度も現れない。2021 年の霜害についても蔵は沈黙している。
> 本書は一般的なヴィンテージ評を蔵の言葉として持ち込まない。** → §Staff Notes ⚠️ ⑤
>
> ⚠️ **調査上の制約 ③ —— 蔵は創業年を公表していない。**「3 générations」「20 ans」以上の年号が公式資料に無い。

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Lignier-Michelot`**（`FRANCE \| RED > BURGUNDY`・3 行） |
| **Canonical Name** | ✅ **`Lignier-Michelot`** —— 蔵自身がサイト表題・本文で `Domaine Lignier-Michelot` と表記。**ラベル最下段も `LIGNIER - MICHELOT`** |
| 🔴 **ラベル上のブランド名** | ⚠️ 🔴 **`LIGNIER - MICHELOT`（ハイフン前後にスペース）＋その下に小さく `Morey-Saint-Denis - 21220 - Côte d'Or`。**3 本のボトル画像すべてで同一（証拠力 `⚠️`：小売配信画像） |
| 🔴 **法人（登記）** | 🏛 🔴 **`LIGNIER MICHELOT` ／ SIREN **`409069689`** ／ SIRET **`40906968900019`** ／ 法人形態コード **`6597`**（société civile d'exploitation agricole）／ NAF **`01.21Z`（culture de la vigne）** ／ 設立 **1995-09-01** ／ 状態 `A`（活動中）／ 事業所 1（本店のみ）**<br>🏛 **登記上の本店所在地：**`11 RUE HAUTE 21220 MOREY-SAINT-DENIS`**（Sirene / RNE、INSEE 更新 2025-12-05）** |
| 🔴 **経営者** | 🏛 🔴 **`Virgile LIGNIER`（1970 年 10 月生）—— `Gérant et associé indéfiniment responsable`。**<br>🏛 **もう 1 名の無限責任社員は法人 `LAVI BELLE`（SIREN 838891786）**<br>✅ **蔵の自己記述は一貫して「`Laure et Virgile Lignier`」の 2 名体制。**「Laure et Virgile Lignier sont à la tête du domaine depuis 20 ans」<br>⚠️ **Laure Lignier の法的立場（共同経営か否か）は登記に現れない** |
| **関連法人** | 🏛 **`SCI LIGNIER MICHELOT`（SIREN 401807748・NAF 68.20B・1995-06-29 設立・同じ 11 rue Haute）。**不動産管理会社であり、ワイン生産主体ではない |
| ⚠️ **住所の食い違い** | ⚠️ 🔴 **蔵のサイトが指す所在は `39 Rue des Jardins, 21220 Morey-Saint-Denis`（サイト内 Google Maps リンク）／電話 `03 80 34 31 13`。
🏛 登記上の本店は `11 rue Haute`。**本書はどちらが訪問先かを断定しない → Open Questions 2 |
| **Aliases** | 🔍 **`Lignier-Michelot`**（OBP）／✅ **`Domaine Lignier-Michelot`**（サイト本文）／✅ **`Domaine Virgile Lignier-Michelot`**（ドメイン名・サイト表題）／⚠️ **`LIGNIER - MICHELOT`**（ラベル）／🏛 **`LIGNIER MICHELOT`**（登記） |
| 🔴 **同名リスク** | 🔴 **Morey-Saint-Denis には `Lignier` 姓の別の蔵が複数実在する。**🏛 **Agence Bio の Côte-d'Or（21 県）全 1,859 事業者を機械列挙したところ、`DOMAINE HUBERT ET LAURENT LIGNIER`（SIRET 53800801200014・21220）と `DOMAINE LAURENT LIGNIER`（SIRET 52493025200019・21220）が登録されている。**<br>🔴 **`Lignier` だけで語らない。本蔵は `Lignier-Michelot` である。** → §Staff Notes ⚠️ ⑥ |
| 🔴 **canonical id** | 🔍 🔴 **無し（0 件）。**`producer` 完全一致 0・全フィールド部分一致 0（928 レコード実測） |
| 🏛 **ドメイン** | 🏛 **`domainevirgileligniermichelot.fr` —— AFNIC RDAP：登録 **2021-02-24** ／ 満了 2027-02-24 ／ 最終更新 2026-03-31 ／ registrar OVH。**<br>⚠️ 🔴 **registrant は蔵ではなく `BWA`（Dijon, 13 rue Marguerite Yourcenar）。**EC のテーマ名も `themes/bwa`。**制作・運用は代理店である** → §Sources |
| **規模** | ⚠️ 🔴 **蔵自身の 2 つのページで食い違う。**トップ頁「**exploite 10 hectares de vignes**」／`Le domaine` 頁「**le vignoble s'étend sur 12 hectares morcelés en une soixantaine de parcelles**」。**本書は数字を 1 つに決めない** |
| **年産** | ✅ **約 **60,000 本**。**「Virgile bichonne les 60000 bouteilles produites annuellement」 |

---

## Overview

✅ **ブルゴーニュ、コート・ド・ニュイの Morey-Saint-Denis。村に 3 代続く家族経営の小さなドメーヌである。**
公式：「**Situé à Morey-Saint-Denis, au cœur de la Côte de Nuits, le Domaine Lignier-Michelot est une exploitation
familiale installée dans le village depuis 3 générations.**」

✅ **畑は Fixin から Nuits-Saint-Georges までの範囲に収まり、村をまたいでも遠くへは行かない。**
「**Le Domaine Lignier-Michelot exploite des vignes sur un périmètre ne s'éloignant jamais très loin de ses villages
de prédilection : Gevrey-Chambertin, Morey-Saint-Denis, Chambolle-Musigny ou encore Nuits-Saint-Georges.
Il est constitué au total d'une vingtaine d'appellations de la Côte de Nuits, dont **trois Grands Crus classés**
en Bourgogne : **Clos Saint-Denis, Clos de la Roche et Charmes-Chambertin**.**」
⚠️ **同じサイト内で「une vingtaine d'appellations」（トップ頁）と「Les 18 appellations」（`Nos appellations` 頁）が食い違う。**

✅ **蔵の自己規定は 3 語に集約できる —— `petites parcelles`（小さな区画）、`petits rendements`（低収量）、
`vendanges entières`（全房）。**
「**Ce domaine typiquement bourguignon élabore des vins de grande qualité, à partir de raisins issus de petites
parcelles avec de petits rendements.**」
🔴 **そして醸造の中心思想が 1 文で書かれている：「L'ensemble des cuvées sont vinifiées avec une **grande proportion
de vendanges non égrappée**.」** → §Winemaking

🔍 **THÉSEUS における状態は「3 行に対して 0 レコード」。canonical はこの蔵をまったく知らない。**
🔍 **canonical には `Clos de la Roche` を名乗るレコードが 9 件（Rousseau / Dujac / Ponsot ほか）あるが、
本蔵のものは 1 件も無い。** → §Canonical Conflict ②

---

## History

⚠️ 🔴 **本節は本ドシエで最も薄い。蔵は年号をほとんど公表していない。**

| 時点 | 出来事 | 典拠 |
|---|---|---|
| ⚠️ **不明** | **「3 世代前に Morey-Saint-Denis で始まった家族の物語」。**「Le Domaine Lignier-Michelot est une histoire de famille qui a démarré **il y a 3 générations**, dans le village de Morey-Saint-Denis.」<br>🔴 **創業年は公表されていない。世代の名前も公表されていない** | ✅ **公式 `Le domaine`** |
| 🏛 **1995-09-01** | 🏛 **法人 `LIGNIER MICHELOT` の設立日（Sirene）。**⚠️ **これは登記の日付であって「創業年」ではない。蔵の 3 世代の歴史はこれより前に始まっている** | 🏛 **Sirene / RNE** |
| 🏛 **2008-01-01** | 🏛 **本店事業所の `date_debut_activite`。**⚠️ **意味づけは登記側の技術的事項であり、蔵の出来事とは限らない** | 🏛 **同上** |
| ✅ **約 20 年前** | ✅ **`Laure et Virgile Lignier` が蔵を率いる。**「Laure et Virgile Lignier sont à la tête du domaine **depuis 20 ans**」<br>⚠️ **サイトに更新日が無いため「20 年前」が何年を指すかは確定できない。年で言わない** | ✅ **公式トップ頁** |
| ✅ **2019** | ✅ 🔴 **`Morey-Saint-Denis 1er cru Genavrieres` の生産開始。**「Genavrieres est un petit climat **produit depuis 2019** en petite quantité : seulement 600 bouteilles.」<br>🔴 **公式資料に現れる唯一の具体的な年号である** | ✅ **公式 `Nos appellations`** |
| ✅ **年代不詳** | ✅ **3 人の子の名を冠したキュヴェが 3 つある —— `cuvée Jules`（長子・Chambolle-Musigny 1er Cru）、`cuvée Axelle`（娘・Coteaux Bourguignons Blanc）、`cuvée Bertin`（末子・Gevrey-Chambertin）。**「Bertin est le plus jeune de nos enfants」「cette cuvée, au nom de notre plus grand enfant」「nous lui avons donné le prénom de notre fille」 | ✅ **公式 `Nos appellations`** |

❓ **公式に無い**: 創業年、初代・二代目の名、`Michelot` 家との縁組の経緯、Virgile の就任年、`Laure` の役割の開始年、
畑の取得・拡張の履歴、旧ラベルの変遷。

---

## Location

| | |
|---|---|
| **Country / Region** | **France ／ Bourgogne, Côte de Nuits, Côte-d'Or (21)** |
| **本拠** | ✅ **Morey-Saint-Denis（郵便番号 21220）。**🏛 **登記上の本店 `11 rue Haute`／サイトが示す位置 `39 rue des Jardins`（→ §Identity の食い違い）** |
| ✅ **蔵自身による村の説明** | 「**Le village de Morey-Saint-Denis est idéalement situé sur la Route des Grands Crus, entre Chambolle-Musigny, au sud, et Gevrey-Chambertin, au nord. L'appellation s'étend sur près de **150 hectares** et possède **5 Grands Crus** dont les illustres **Clos Saint-Denis et Clos de la Roche**.**」<br>⚠️ **「150 ha」「5 Grands Crus」は蔵の記述である。本書は INAO で独立照合していない** |
| 🏛 **`Clos de la Roche` の法的身分** | 🏛 🔴 **単独の AOC（grand cru）である。**<br>**「Seuls peuvent prétendre à l'appellation d'origine contrôlée « Clos de la Roche » **initialement reconnue par le décret du 8 décembre 1936**…」／「Le nom … peut être suivi de la mention « grand cru ».」**<br>🏛 **収穫・醸造・熟成はすべて Morey-Saint-Denis 村内で行われる（`Aire géographique`）。区画境界は **1965 年 7 月 24 日**の全国委員会で承認**<br>🏛 **主要品種 `pinot noir N`（副次品種 chardonnay B / pinot blanc B / pinot gris G）／植栽密度 **9,000 本/ha 以上**／糖度 **198 g/L 以上**／自然アルコール度数 **11.5% 以上**／収量 **42 hl/ha**（butoir **49 hl/ha**）**<br>**出典：`décret n° 2011-1451 du 4 novembre 2011`（BO-AGRI 掲載の homologué 版）** |
| 🏛 **`Les Faconnières` の法的身分** | 🏛 🔴 **Morey-Saint-Denis の premier cru climat の 1 つ。**INAO の Morey-Saint-Denis cahier des charges の premier cru climat 表に **`Les Faconnières`**（NOM DE CLIMAT／LIEUDIT とも同綴り）として掲載<br>⚠️ 🔴 **本書が取得できた同 CDC は「procédure nationale d'opposition」版（version 2.2 du 14/09/2010）であり、homologué 版そのものではない。climat 名の綴りは明瞭に読めるが、収量等の数値は取り消し線混在のため本書では引用しない** |
| 🏛 🔴 **Clos de la Roche と climat の関係（統計的にきれいな交差検証）** | 🏛 🔴 **同 CDC の premier cru 表は `Les Genavrières` と `Monts Luisants` を「**（en partie）**」と注記している —— これらの lieudit の一部は 1er Cru ではなく Clos de la Roche 側に属するからである。**<br>✅ 🔴 **そして蔵は「Nos parcelles … se situent dans les climats **des Genavrieres et des Monts Luisants**」と書く。**<br>🔴 **蔵の自己申告と法令の地籍構造が独立に整合した。** |

### ✅ OBP 3 行の畑（**すべて蔵自身の記述**）

| ワイン | 区画 | 面積 | 樹齢 |
|---|---|---|---|
| ✅ **Morey-Saint-Denis `Vieilles vignes`** | **`Chenevery` / `Cognées` / `Très Girard` の 3 climat の assemblage** | **1.2 ha** | **60〜70 年** |
| ✅ **Morey-Saint-Denis 1er Cru `Les Faconnières`** | **単一 climat（Les Faconnières）** | ⚠️ **公表されていない** | 🔴 **蔵で最も古い樹。一部は 65 年超**（「Ce sont **les plus vieilles vignes du domaine** : certaines d'entre elles ont plus de 65 ans」） |
| ✅ **`Clos de la Roche` Grand Cru** | **`Les Genavrières` と `Monts Luisants` の 2 climat 内** | **約 70 アール（0.70 ha）** | **45 年** |

✅ **参考（隣接区画の理解に効く）**：`Chenevery` 1er Cru は 37 アールで「**Cette parcelle … se trouve en-dessous des Faconnières. Une partie se trouve en appellation village et une autre en Premier Cru.**」
→ 🔴 **すなわち村名 `Vieilles Vignes` と 1er Cru `Les Faconnières` は地面の上で縦に隣り合っている。**

❓ **公式に無い**: 標高、傾斜、土壌の学術名（蔵は `calcaire`・`argile` の語しか使わない）、台木、植栽年、区画ごとの収量。

---

## Farming

### 🔴 有機・ビオディナミ —— **認証は無い。それを登録簿で確認した**

🏛 🔴 **Agence Bio（公的な有機事業者登録簿）の opendata API から Côte-d'Or（département 21）の全 **1,859 事業者**を
ページングで機械列挙し、全レコードを JSON 化して検索した。**

| 検索語 | 結果 |
|---|---|
| **`LIGNIER-MICHELOT`（全国検索 `q=`）** | 🏛 🔴 **`nbTotal = 0`** |
| **`LIGNIER`（21 県 1,859 件内）** | 🏛 **5 件。うち Morey-Saint-Denis（21220）の蔵は `DOMAINE HUBERT ET LAURENT LIGNIER` と `DOMAINE LAURENT LIGNIER` の 2 件。**🔴 **`Lignier-Michelot` は無い** |
| **`MICHELOT`（同）** | 🏛 **3 件。いずれも Meursault（21190）の別家（`MICHELOT` / `DOMAINE CHANTAL MICHELOT` / `MESTRE-MICHELOT`）。本蔵とは別** |
| 🏛 **Sirene / RNE の `est_bio` フラグ** | 🏛 🔴 **`false`** |

🔴 **したがって本書の立場：**
🔴 **「有機認証を受けている」とは言えない。登録簿に無い。**
🔴 **「第一約束日（date d'engagement）」も当然存在しない。2020 / 2021 / 2023 のいずれについても有機は主張できない。**
🔴 **同時に「農薬まみれだ」とも言わない。認証の不在は農法の証拠ではない。**
⚠️ **蔵自身も `bio` / `biologique` / `biodynamie` / `Demeter` / `HVE` の語を 1 度も使っていない**（公開 4 ページ全文を機械検索して 0 件）。

### ✅ 蔵が実際に言っていること（これが全部である）

✅ 「**ils ont toujours cultivé leurs vignes dans le plus grand respect des terroirs bourguignons et de la biodiversité.**」
✅ 「**Laure et Virgile apportent le plus grand soin dans le travail des sols afin de respecter la biodiversité et la
typicité des grands terroirs de Bourgogne. En effet, ils sont très attentifs au travail effectué dans les vignes.**」
✅ 「**récolter des raisins de grande qualité, la première exigence pour produire de grands vins**」
✅ 🔴 **低収量と小区画：「raisins issus de petites parcelles avec de petits rendements」**
✅ 🔴 **`Vieilles vignes` の房の性質まで書いている：「Il y a beaucoup de **millerands** sur ces parcelles : il s'agit de
petits raisins très concentrés qui donnent des vins profonds et complexes.**」（ミルランダージュ＝結実不良による小粒果）

❓ **公式に無い**: 耕起の方法、被覆作物、防除の内容、剪定方式、収穫の手段（手摘みかどうかすら書かれていない）、
選果台の有無、収量の実数値。

---

## Winemaking

### ✅ 蔵の原則（`Vinification` 頁の逐語）

✅ 🔴 **全房主体：「L'ensemble des cuvées sont vinifiées avec une **grande proportion de vendanges non égrappée**.」**
✅ 🔴 **樽熟成：「Chaque millésime est élevé **10 à 13 mois en fûts** ; chaque cuvée est ensuite assemblée
en **cuve inox pendant 4 mois**.」**
⚠️ 🔴 **ただし `Nos appellations` 頁は「élevée pendant **12 mois** en fûts de chêne … et **4 mois** en cuves inox」と書く。
**熟成月数は蔵の 2 ページで食い違う（10〜13 か月 vs 12 か月）。単一の数字を言わない。****
✅ 🔴 **新樽比率：「La proportion de **bois neuf ne dépasse pas les 30%** et la plus grande importance est accordée
au choix de nos tonneliers ainsi qu'au **séchage de ces bois**.」**
✅ **介入の最小化：「Méticuleux dans la culture, Virgile Lignier **minimise les interventions en cave** afin de garantir
la pureté et la gourmandise de ses vins.」**
✅ **狙い：「Ils recherchent avant tout **la fraîcheur et la suavité**」**
✅ **全房の意味づけ：「**La vendange entière garantit la typicité des grands terroirs.**」**

### 🔴 ✅ OBP 3 本の仕様（**蔵の `Nos appellations` 頁の実測。ヴィンテージ非依存の平常値である**）

| 項目 | **Morey-Saint-Denis `Vieilles vignes`**<br>（OBP 行 1・VT 2023） | **Morey-Saint-Denis 1er Cru `Les Faconnières`**<br>（OBP 行 2・VT 2020） | **`Clos de la Roche` Grand Cru**<br>（OBP 行 3・VT 2021） |
|---|---|---|---|
| ✅ **蔵の呼称** | **`Morey-Saint-Denis Vieilles vignes`** | **`Morey-Saint-Denis premier cru Les Faconnières`** | **`Clos de la Roche grand cru`** |
| ✅ **区画** | **Chenevery / Cognées / Très Girard（3 climat の assemblage・1.2 ha）** | **Les Faconnières 単一** | **Les Genavrières ＋ Monts Luisants（計 約 70 a）** |
| ✅ **樹齢** | **60〜70 年** | 🔴 **蔵で最古。一部 65 年超** | **45 年** |
| ✅ 🔴 **全房率** | 🔴 **80%** | 🔴 **80%** | 🔴 **80%** |
| ✅ **年産** | **約 6,000 本** | **3,500 本超** | ⚠️ **公表されていない** |
| ✅ **蔵の位置づけ** | 「**C'est un Morey-Saint-Denis comme on les apprécie, avec une belle longueur.**」 | 🔴 「**une des cuvées emblématiques du domaine**」 | 「**Nous recommandons de le laisser vieillir**」 |
| ⚠️ **ヴィンテージ別の情報** | ⚠️ 🔴 **無い。蔵は 2020・2021・2023 について一言も書いていない** | ⚠️ 🔴 **同左** | ⚠️ 🔴 **同左** |
| ⚠️ **蔵元価格（小売店舗の表示・75cl）** | ⚠️ **2023 = €60** | ⚠️ **2021 = €107 ／ 2022 = €112（**2020 は掲載無し**）** | ⚠️ **2021 = €275（Magnum 150cl = €590）／ 2022 = €303** |
| 🔍 **OBP 価格** | 🔍 **$280** | 🔍 **$400** | 🔍 **$1,270** |

⚠️ 🔴 **価格行は `⚠️` である。**上記は蔵の EC ではなく **小売業者 GRANDS BOURGOGNES（SARL LIT DE VINS）** が
蔵のサブドメイン上で運営する店舗の表示価格であり、蔵出し価格ではない。**卓上で「蔵元価格の◯倍」と言わない。**

❓ **公式に無い**: 発酵容器、酵母、ピジャージュ／ルモンタージュ、発酵温度・期間、SO2 の量（`cuvée Axelle` の白のみ
「utilisation modérée du soufre」と書かれるが、赤については沈黙）、清澄・濾過の有無、瓶詰時期、アルコール度数。

---

## Style

### ✅ 蔵自身のスタイル記述（`Vinification` 頁の逐語）

✅ 「**À la dégustation, les vins sont souples et profonds.** … Avec le temps, **les tanins s'assouplissent pour révéler
l'élégance et la palette aromatique du pinot noir**. Les vins du domaine présentent **un bel équilibre et beaucoup de
fraîcheur**. Ils révèlent la finesse des grands climats que ce soit sur les Grands Crus, les Premiers Crus ou encore
les appellations villages de Fixin, Gevrey-Chambertin, Morey-Saint-Denis, Chambolle-Musigny et Nuits-Saint-Georges.**」
🔴 **キーワードは 4 つ —— `souple`（しなやか）／`profond`（深い）／`fraîcheur`（フレッシュさ）／`suavité`（甘やかさ）。**

### ✅ OBP 3 本の官能記述（**蔵の逐語。第三者の評は 1 件も使っていない**）

| ワイン | 蔵の言葉 |
|---|---|
| ✅ **Morey-Saint-Denis `Vieilles vignes`** | 「**Il y a beaucoup de millerands sur ces parcelles : il s'agit de petits raisins très concentrés qui donnent des vins **profonds et complexes**. C'est un Morey-Saint-Denis comme on les apprécie, avec **une belle longueur**.**」 |
| ✅ **1er Cru `Les Faconnières`** | 🔴 「**Quel que soit le millésime, c'est un vin qui révèle **un très grand terroir** avec **une palette aromatique remarquable**. Un Morey-Saint-Denis **complet et séducteur**.**」<br>🔴 **「Quel que soit le millésime（どの年であれ）」は、蔵がヴィンテージ差を語らないという本ドシエの所見そのものである** |
| ✅ **`Clos de la Roche` Grand Cru** | 「**Il présente à la dégustation **une belle structure, tout en puissance et en minéralité**. Nous recommandons de le laisser vieillir avant de profiter de **sa finesse et de sa rondeur**.**」 |

🔴 **蔵の中での序列は明快である —— `Clos Saint-Denis` を「le Grand Cru **le plus fin et le plus subtil** de
Morey-Saint-Denis」と呼ぶ一方、`Clos de la Roche` は「**puissance et minéralité**」。同じ村の 2 つの Grand Cru を
蔵自身が「繊細 vs 力強さ」で対比している。**

❓ **公式に無い**: 飲み頃の年数（`Clos de la Roche` は「laisser vieillir」、`Aux Cheseaux` は「patienter un peu」と
書くだけで年数が無い）、料理との合わせ、サービス温度。

---

## Important Cuvées

### 🔴 まず本節の 3 つの論点を決着させる

#### 🔴 論点 A —— `Vieilles Vignes` はカテゴリー語か、この蔵のキュヴェ名か

| 検証 | 結果 |
|---|---|
| ✅ **蔵の公式ラインナップに独立した項目として存在するか** | 🔴 **する。**`Nos appellations` 頁に **`Morey-Saint-Denis Vieilles vignes`** という独立の節があり、区画（Chenevery / Cognées / Très Girard）・面積（1.2 ha）・樹齢（60〜70 年）・全房率（80%）・年産（6,000 本）まで書かれている |
| ✅ **同じ村の別キュヴェと区別されているか** | 🔴 **されている。**同頁には別に `Morey-Saint-Denis En la rue de Vergy`（1.8 ha・樹齢 50 年・7,500 本）がある。**村名 Morey-Saint-Denis に 2 つの別キュヴェが並ぶ構造である** |
| ⚠️ **フロントラベルに印字されているか** | ⚠️ 🔴 **印字されている。**2023 年ボトル画像で `MOREY-SAINT-DENIS` の直下に **`VIEILLES VIGNES`**。<br>⚠️ **ただし画像は小売業者配信であり、同社 CGV が「les photographies … ne sont pas contractuels」と明記している。証拠力は `⚠️`** |
| **判定** | 🔴 **カテゴリー語ではない。この蔵の実在するキュヴェ名である。**<br>🔴 **メニューの `'Vieilles Vignes,' Morey-Saint-Denis` は正確である。**<br>🔴 **`CDX-15` は本行では成立しない。**⚠️ **ただし判定根拠はこの蔵の資料と現物ラベルのみであり、他生産者での前例は根拠にしていない（`3f-10`）** |

⚠️ 🔴 **`Vieilles Vignes` が「この蔵に固有の語」だという意味ではない。**
🔍 **canonical 928 レコード中 `vieilles vignes` を含むレコードは **27 件**、15 生産者に散らばる（Ponsot 7・Bollinger 4 ほか）。**
✅ **本蔵自身も `Chambolle-Musigny vieilles vignes` という別のキュヴェを持つ。**
🔴 **`Vieilles Vignes` は必ず「生産者＋村」とセットで語る。**

#### 🔴 論点 B —— `Clos de la Roche` は AOC か、キュヴェ名か

| 検証 | 結果 |
|---|---|
| 🏛 **AOC として法令に存在するか** | 🔴 **する。**`Cahier des charges de l'AOC « CLOS DE LA ROCHE »`、`décret n° 2011-1451 du 4 novembre 2011`（JORF 2011-11-08）。**初認定は 1936 年 12 月 8 日の décret** |
| 🏛 **`Grand Cru` は法定の表示か** | 🔴 **そう。**「Le nom de l'appellation d'origine contrôlée peut être suivi de la mention « **grand cru** ».」**蔵が付けた形容ではない** |
| ⚠️ **ラベルの印字** | ⚠️ **`CLOS DE LA ROCHE` ／ その下に `GRAND CRU`。キュヴェ名にあたる語は無い**（2021 年ボトル画像・証拠力 `⚠️`） |
| 🔴 **蔵は Clos de la Roche を何本出しているか** | 🔴 **1 本だけである。**✅ 蔵の `Nos appellations` 頁の `Clos de la Roche grand cru` は 1 節のみ。**`Vieilles Vignes` 付きなどの第 2 のキュヴェは公式資料に存在しない。**<br>⚠️ **小売店舗の在庫も 2021 / 2022 の各年につき 75cl と Magnum の 2 SKU のみで、キュヴェの分岐は無い**<br>🔴 **対比：canonical には `Domaine Ponsot` の `Clos de la Roche Vieilles Vignes` が 3 件ある。「Clos de la Roche に VV がある蔵」は実在するが、本蔵はそれではない** |
| **判定** | 🔴 **`Clos-de-la-Roche` は AOC 名である。キュヴェ名ではない。**<br>🔴 **intake の `_parts.label = null` はこの行については正しい挙動である。**（→ §Canonical Conflict ③。これ以上追わない） |

#### 🔴 論点 C —— `Faconnières` の綴り

| 経路 | 表記 |
|---|---|
| 🏛 **INAO（Morey-Saint-Denis CDC の premier cru climat 表）** | 🔴 **`Les Faconnières`**（NOM DE CLIMAT 欄・LIEUDIT 欄とも同一） |
| ⚠️ **現物ラベル（2021 年ボトル画像）** | 🔴 **`PREMIER CRU - LES FACONNIÈRES`** |
| 🔍 **OBP メニュー印字** | 🔴 **`'Les Faconnières,' Morey-Saint-Denis Premier Cru`** |
| ✅ **蔵のサイト（`Nos appellations` 本文）** | **`Morey-Saint-Denis premier cru Les Faconnières`** |
| ⚠️ **蔵のサイト（トップ頁のリスト）／EC の URL** | ⚠️ **`Les Faconnieres`（アクセント無し）** |
| **判定** | 🔴 **正式な climat 名は `Les Faconnières`。`è` を落とさない。セディーユ（`ç`）は付けない —— `Façonnières` は誤りである。**<br>🔴 **メニューの印字は INAO と完全一致している。表記ゆれは蔵の側の内部事情である** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `unresolved`・`confidence 0.0`・`proposed_canonical_producer: null`**）

#### 🔴 行 1 —— `obp-beverage-2026-08:dbb257eafa`
**印字 `'Vieilles Vignes,' Morey-Saint-Denis` / VT 2023 / $280 / `FRANCE | RED > BURGUNDY`**

| | 結果 |
|---|---|
| ✅ **実在するか** | 🔴 **する。**蔵の公式ラインナップ `Morey-Saint-Denis Vieilles vignes`。**Chenevery / Cognées / Très Girard の 3 climat・1.2 ha・樹齢 60〜70 年・全房 80%・年産 約 6,000 本** |
| ✅ **階層** | **村名（village）。1er Cru でも Grand Cru でもない。**`_parts.rank = null` は正しい |
| ⚠️ **2023 年の実在** | ⚠️ **小売店舗に `Morey-Saint-Denis 'Vieilles Vignes' 2023`（75cl・€60）が掲載され、ボトル画像のラベルも `2023`。**🔴 **ただし 2023 年について蔵自身は何も書いていない** |
| ⚠️ **ラベル実読** | ⚠️ **`GRAND VIN DE BOURGOGNE` ／ `2023` ／ `MOREY-SAINT-DENIS` ／ `VIEILLES VIGNES` ／ `LIGNIER - MICHELOT` ／ `Morey-Saint-Denis - 21220 - Côte d'Or`**（小売配信画像・非契約画像） |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

#### 🔴 行 2 —— `obp-beverage-2026-08:7a919935dc`
**印字 `'Les Faconnières,' Morey-Saint-Denis Premier Cru` / VT 2020 / $400**

| | 結果 |
|---|---|
| ✅ **実在するか** | 🔴 **する。**蔵の `Morey-Saint-Denis premier cru Les Faconnières`。**蔵で最も古い樹（一部 65 年超）・全房 80%・年産 3,500 本超。蔵自身が「une des cuvées emblématiques du domaine」と呼ぶ** |
| 🏛 **climat 名の正当性** | 🔴 **INAO の premier cru climat 表と完全一致（`Les Faconnières`）** |
| ⚠️ 🔴 **2020 年の実在は確認できていない** | ⚠️ 🔴 **蔵は 2020 年について沈黙。小売店舗の在庫も **2021（€107）と 2022（€112）のみ**で 2020 年は無い。**<br>🔴 **すなわち「2020 年産が存在した」ことを本調査は一次資料で確認していない。**⚠️ **同時に「存在しない」証拠でもない（古い年は単に売り切れている）** → Open Questions 3 |
| ⚠️ **ラベル実読** | ⚠️ **`GRAND VIN DE BOURGOGNE` ／ `2021` ／ `MOREY-SAINT-DENIS` ／ `PREMIER CRU - LES FACONNIÈRES` ／ `LIGNIER - MICHELOT`**<br>🔴 **画像は 2021 年産のものである。2020 年現物のラベルではない** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）。**🔍 **canonical に `Faconnières` / `Faconnieres` を含むレコードは全 928 件中 **0 件**（別生産者にも無い）** |

#### 🔴 行 3 —— `obp-beverage-2026-08:083dd48020`
**印字 `Clos-de-la-Roche Grand Cru` / VT 2021 / $1,270 ／ `_parts.label = null`**

| | 結果 |
|---|---|
| ✅ **実在するか** | 🔴 **する。**蔵の `Clos de la Roche grand cru`。**Les Genavrières と Monts Luisants の 2 climat 内に約 70 アール・樹齢 45 年・全房 80%** |
| 🏛 **`Grand Cru` の表示は適法か** | 🔴 **適法。**AOC 名に `grand cru` を続ける表示は cahier des charges が明文で認めている |
| 🔴 **キュヴェ名か** | 🔴 **違う。AOC 名である。**（→ 論点 B） |
| 🔴 **蔵は Clos de la Roche を 1 本しか出していない** | 🔴 **公式資料上 1 本のみ。**⚠️ **したがって「どの Clos de la Roche か」を問う必要はない。**（Ponsot 型の VV 分岐は無い） |
| ⚠️ **2021 年の実在** | ⚠️ **小売店舗に `Clos de la Roche 2021`（75cl €275 / Magnum €590）が掲載され、ボトル画像のラベルも `2021`。**🔴 **2021 年の性格について蔵は何も書いていない** |
| ⚠️ **ラベル実読** | ⚠️ **`GRAND VIN DE BOURGOGNE` ／ `2021` ／ `CLOS DE LA ROCHE` ／ `GRAND CRU` ／ `LIGNIER - MICHELOT` ／ `Morey-Saint-Denis - 21220 - Côte d'Or`** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）。**🔍 **canonical の `Clos de la Roche` 9 件はすべて別生産者（Rousseau 1 / Dujac 1 / Ponsot 3 ほか）** |

### ✅ OBP に無いが卓上で効く蔵の他のキュヴェ（**すべて公式**）

- ✅ **`Clos Saint-Denis grand cru`** —— **lieu-dit `Maison Brûlée`、Clos des Lambrays の向かい。わずか 7.32 アール、年産 300 本、全房 100%。**「le Grand Cru le plus fin et le plus subtil de Morey-Saint-Denis」
- ✅ **`Charmes-Chambertin grand cru`** —— **lieu-dit `Mazoyères` の区画。900 本、全房 100%。**
- ✅ **`Morey-Saint-Denis En la rue de Vergy`** —— **Clos de Tart の上、3 段の段丘、1.8 ha、樹齢 50 年、7,500 本。**「un Morey-Saint-Denis solaire et minéral **qui égale un Premier Cru**」
- ✅ **`Nuits-Saint-Georges 1er cru Richemones`** —— **1 ouvrée のみ、1 樽（pièce）だけ、全房 100%、年産 **290 本**。蔵で最も小さい。**
- ✅ **`Coteaux Bourguignons blanc « cuvée Axelle »`** —— **蔵で唯一の白（シャルドネ）。2,000 本超、新樽 30%・12 か月。**

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① Morey-Saint-Denis の村に 3 代続く、12 ヘクタール弱の家族ドメーヌ。全房醸造の蔵である。**
「**コート・ド・ニュイの Morey-Saint-Denis に 3 世代続く家族の蔵です。**畑は Fixin から Nuits-Saint-Georges までの
狭い範囲に、**60 ほどの小さな区画**として散らばっています。**年産はぜんぶ合わせても 6 万本ほど。**
いま率いているのは **Laure と Virgile Lignier** の夫妻です。
**造りの特徴は一つ、全房です。**造り手自身の言葉で『**すべてのキュヴェを、大きな比率の除梗しないブドウで醸す**』。
**新樽は 30% を超えません。樽で 1 年前後、そのあとステンレスタンクで 4 か月合わせてから瓶詰めします。**」

**② 3 本は村名・1er Cru・グラン・クリュの 3 段。造り手は 3 本とも区画名まで公表している。**
「🔴 **`Vieilles Vignes`（2023・村名）は Chenevery、Cognées、Très Girard という 3 つの区画の合わせで、
合計 1.2 ヘクタール、樹齢 60〜70 年。全房 80%、年に約 6,000 本だけ。
造り手は『この区画にはミルランダージュ（小粒果）が多く、それが深さと複雑さを生む』と書いています。**
🔴 **`Les Faconnières`（2020・プルミエ・クリュ）は**蔵で最も古い樹**で、一部は 65 年を超えます。全房 80%、3,500 本ほど。
造り手が『**ドメーヌを象徴するキュヴェのひとつ**』と呼ぶ 1 本です。**
🔴 **`Clos de la Roche`（2021・グラン・クリュ）は Genavrières と Monts Luisants という 2 つの climat の中に
**わずか 70 アール**。樹齢 45 年、全房 80%。造り手は『**力強さとミネラル**。**熟成させてから**』と言っています。**」

**③ `Clos de la Roche` は畑の名前（AOC）であって、この蔵が付けた名前ではない。**
「**Clos de la Roche は Morey-Saint-Denis にある 5 つのグラン・クリュのひとつで、**1936 年 12 月 8 日**に認められた
独立した AOC です。ラベルの `Grand Cru` も法令で認められた表示です。**
**この蔵の Clos de la Roche は 1 種類だけ。『どちらの Clos de la Roche か』という問いは起きません。**」

### 追加で使える一手（**すべて公式一次資料**）

- 🔴 **地面の話**：「**`Vieilles Vignes` に入る Chenevery という区画は、プルミエ・クリュ Les Faconnières の**すぐ真下**にあります。
  造り手自身が『Chenevery は Faconnières の下にあり、一部が村名、一部がプルミエ・クリュ』と書いている。
  つまり今夜の 2 本は、**同じ斜面の上下**なんです。**」
- 🔴 **法令の裏づけ**：「**Clos de la Roche の畑の境界は **1965 年 7 月 24 日**に承認されたものです。
  植栽密度は 1 ヘクタールあたり **9,000 本以上**、収量の上限は **42 hl/ha**（上限値 49）。
  ブルゴーニュのグラン・クリュの中でも厳しい部類です。**」
- 🔴 **なぜ Genavrières と Monts Luisants という名前が出るのか**：「**この 2 つは Morey-Saint-Denis の
  プルミエ・クリュの climat 名でもあります。INAO の climat 表を見ると、この 2 つだけ『**（en partie）＝一部**』と
  注記されている。残りの部分が Clos de la Roche なんです。造り手の説明と法令が、独立にぴったり合います。**」
- 🔴 **蔵の中の対比**：「**同じ村の 2 つのグラン・クリュを造り手自身が対比しています。
  Clos Saint-Denis は『**最も繊細で最も微妙**』、Clos de la Roche は『**力強さとミネラル**』。**」
- ✅ **小ささの実感**：「**Clos Saint-Denis はわずか 7.32 アールで年産 300 本。
  Nuits-Saint-Georges の Richemones に至っては樽 1 つ分、**290 本**です。**」
- ✅ **子どもの名前**：「**`cuvée Jules`（長子）、`cuvée Bertin`（末子）、`cuvée Axelle`（娘）—— 3 人の子の名を
  それぞれのキュヴェに付けています。**」

### ⚠️ 言ってはいけないこと（**公式に根拠が無い／出典が沈黙している／第三者の主張にすぎない**）

1. 🔴 ⚠️ **『ビオ（有機）です』『ビオディナミです』と言わない。**
   🏛 **Agence Bio の Côte-d'Or 全 1,859 事業者を機械列挙して照合した結果、この蔵は登録されていない。
   全国検索でも `LIGNIER-MICHELOT` は 0 件。Sirene の `est_bio` も `false`。
   蔵自身も `bio` / `biologique` / `biodynamie` の語を 1 度も使っていない。**
   **言ってよいのは造り手の言葉どおり『**土壌の作業とビオディバーシティを大切にしている**』まで。**
   ⚠️ **逆に『有機ではない＝化学的だ』とも言わない。認証の不在は農法の証拠ではない。**
2. 🔴 ⚠️ **『2021 年は霜の年で…』と造り手の説明のように言わない。**
   **蔵は 2020・2021・2023 のどの年についても一言も書いていない（公開 4 ページに年号自体が現れない）。
   むしろ Faconnières について『**Quel que soit le millésime（どの年であれ）**』という書き方をしている。
   一般論としてのヴィンテージ評は、造り手の言葉として引かない。**
3. 🔴 ⚠️ **熟成期間を「◯か月」と断定しない。**
   **蔵の 2 ページが食い違っている（`Vinification` 頁「10 à 13 mois」／`Nos appellations` 頁「12 mois」）。
   『樽で 1 年前後、そのあとステンレスで 4 か月』と幅で言う。**
4. 🔴 ⚠️ **畑の面積を断定しない。**
   **トップ頁「10 hectares」／`Le domaine` 頁「12 hectares」。蔵の中で割れている。
   『10 ヘクタールあまり』『12 ヘクタール弱』のように幅で言うか、区画数（60 ほど）で言う。**
   ⚠️ **appellation の数も「une vingtaine」と「18」で割れている。**
5. 🔴 ⚠️ **『2020 年の Faconnières は…』と中身を語らない。**
   **本調査は 2020 年産の一次資料を 1 件も持っていない。造り手の区画・樹齢・全房率の記述は
   ヴィンテージ非依存の平常値であり、2020 年の実測値ではない。**
6. 🔴 ⚠️ **『Lignier』だけで呼ばない。**
   🏛 **Morey-Saint-Denis には `Domaine Hubert et Laurent Lignier`、`Domaine Laurent Lignier` が
   別法人として実在する（Agence Bio に登録あり）。必ず `Lignier-Michelot` とフルで言う。**
7. 🔴 ⚠️ **『Clos de la Roche はこの蔵のキュヴェ名です』と言わない。**
   🏛 **1936 年認定の独立した AOC である。`Grand Cru` も法定表示である。**
8. 🔴 ⚠️ **『Vieilles Vignes は "古樹" という一般的な呼び方です』で済ませない。**
   **この蔵では区画（Chenevery / Cognées / Très Girard）・面積・樹齢・本数が特定された固有のキュヴェであり、
   ラベルにも印字されている。同時に、他の蔵の Vieilles Vignes と同じものでもない。**
   **必ず『Lignier-Michelot の Morey-Saint-Denis Vieilles Vignes』と生産者＋村をセットで言う。**
9. 🔴 ⚠️ **`Façonnières`（セディーユ付き）と書かない。**
   🏛 **INAO の climat 名も現物ラベルも `Faconnières` である。`è` は落とさない。**
10. ⚠️ **『蔵元価格は €◯◯です』と言わない。**
    🔴 **本書が見た価格は蔵の EC ではなく、蔵のサブドメイン上で **小売業者 GRANDS BOURGOGNES（SARL LIT DE VINS）** が
    運営する店舗の表示である。蔵出し価格ではない。倍率も言わない。**
11. ⚠️ **創業年を言わない。**
    **蔵は「3 世代」としか書いていない。登記上の 1995 年は法人設立の年であって創業年ではない。**
12. ⚠️ **手摘み・選果台・野生酵母などを補って語らない。**
    **蔵は収穫方法にも酵母にも清澄・濾過にも一切触れていない。沈黙は沈黙のままにする。**

---

## Akio's Insight

🖋 （この節は Akio 専用。未記入。他の情報源からの記述で埋めない。）

---

## Canonical Conflict

🔒 **canonical（`migration/`）も `research/canonical_conflicts/REGISTER.md` も一切変更していない。**
🔒 **以下はすべて escalate であり、実行はしていない。新しい番号も開いていない。**

---

### 🔴 ① **gap —— 3 行に対して canonical レコードは 0 件（`CDX-23`・Abreu 先例）**

1. **衝突する canonical ID**: 🔴 **無い（これは衝突ではなく不在である）。**
2. **証拠（機械実測）**: 🔍 **`migration/out/export/db_wine_canonical.json` = 928 レコード・383 producer 値。**
   - **`producer` 完全一致（`lignier-michelot`、大小無視・trim）: **0 件****
   - **レコード全体を JSON 文字列化して `lignier` を含むもの（大小無視）: **0 件****
   - **`michelot` を producer 値に含むもの: **0 件****
   - **`faconnières` / `faconnieres`: **0 件****
   - **参考：`clos de la roche` を含むレコードは **9 件**（すべて別生産者：Rousseau・Dujac・Ponsot 3・ほか）、
     `vieilles vignes` を含むレコードは **27 件**（15 生産者）**
3. **intake 側の記録は正しい**: 🔍 **3 行とも `producer_state: unresolved`、evidence は
   `canonical 384 生産者に一致・別名・近似いずれも無し: 'Lignier-Michelot'`。**
   🔴 **matcher は正しく「無い」と言っている。ここに defect は無い。**
4. **OBP への影響**: 🔴 **$280 ＋ $400 ＋ $1,270 ＝ **$1,950** 分の 3 行が canonical から完全に見えない。**
5. **推奨する解決（実行しない）**: 🔒 **`CDX-23` の扱いに従う純粋な gap。生産者側に公式ラインナップ頁があり、
   区画・樹齢・全房率・年産まで取れているため `unreachable` ではない。**
6. **Confidence**: 🔴 **High**（機械走査＋公式一次資料の両方向で確定）

---

### ⚠️ ② **`Clos de la Roche` の階層表現が canonical 内で一貫していない（波及の予告）**

1. **該当 canonical ID**: 🔍 **`rousseau-clos-de-la-roche-2007`（`name` = `Clos de la Roche`, `subregion` = `Morey-Saint-Denis`）、
   `dujac-clos-de-la-roche`、`ponsot-clos-de-la-roche-vv` ほか計 9 件**
2. **問題**: 🏛 🔴 **`Clos de la Roche` は独立した AOC（grand cru）であって Morey-Saint-Denis の下位区分ではない。
   しかし canonical は `name = 'Clos de la Roche'` ／ `subregion = 'Morey-Saint-Denis'` という形で保持している。**
   ⚠️ **`subregion` が「村＝地理的まとまり」を表す設計であれば誤りではない。設計意図は本書からは判別できない。**
3. **本生産者への波及**: 🔴 **本蔵を canonical に昇格させるとき、行 3 の `Clos-de-la-Roche` を `name`（＝ AOC 名）に置くのか
   `appellation` に置くのかで、既存 9 件との整合が問われる。**
   🔴 **行 1・行 2 と違い、行 3 には「蔵が付けた名前」が存在しない。この 3 行は同一生産者でありながら
   name の意味論が 3 通り（キュヴェ名／climat 名／AOC 名）になる。**
4. **族**: ⚠️ **`CDX-16`（属性の意味づけ）と同型。新番号は開かない。**
5. **Confidence**: 🔴 **High**（canonical の実値と 🏛 CDC の双方を実測）

---

### 🔴 ③ **`_parts.label = null`（行 3）—— 本件では matcher は正しい。1 行で記録し、追わない**

- 🔍 **行 3 の `_parts.label` は `null` である。**🔴 **そして本調査の結論は「この行にキュヴェ名は存在しない」である
  （`Clos de la Roche` は AOC 名、`Grand Cru` は法定表示）。すなわち `null` は正しい。**
- 🔒 **`CDX-1` の追跡は本ドシエの範囲外である（ブリーフの明示指示）。これ以上は調べていない。**

---

### 🔴 ④ **新規観察（方法論。各 1 行。深追いしない）**

- 🔴 **観察 A —— 「生産者ドメイン上にある」ことは「生産者著作である」ことを意味しない。**
  **`e-shop.domainevirgileligniermichelot.fr` は生産者のサブドメインだが、CGV は売主を
  `SARL LIT DE VINS`（商号 `GRANDS BOURGOGNES`、RCS Dijon 421 428 566）と明記し、自らを `détaillant`（小売業者）と書く。
  画像も `grandsbourgognes.com` から配信され、CGV が「非契約的」と断っている。**
  🔴 **`D-2026-08-05-09` のサイト真正性判定は「ドメイン一致」では足りない。運営主体の法的表示まで読む必要がある。**
- 🔴 **観察 B —— 小規模ブルゴーニュ蔵では、ヴィンテージ情報の一次資料が構造的に存在しない。**
  **本蔵の公開ページは 4 枚のみで、年号は `2019`（Genavrières の生産開始年）1 か所しかない。
  per-vintage の事実を要求する pipeline は、この階層の生産者に対して原理的に埋まらない。**
- 🔴 **観察 C —— Agence Bio の opendata API は `nb` を大きくしても返却が縮む（`nb=2000` で 20 件）。
  `debut` によるページングが必須である。**⚠️ **`urllib` の既定 UA は `403`。ブラウザ UA が必要。**
  **これは「登録が無い」と誤判定しうる取得側の罠であり、記録しておく。**
- ⚠️ **観察 D —— INAO の `extranet.inao.gouv.fr/fichier/PNOCDC-*.pdf` は「procédure nationale d'opposition」版であり、
  取り消し線・追記が混在した**提案文書**である。homologué 版は BO-AGRI（`info.agriculture.gouv.fr`）側にある。
  数値（収量等）を PNO 版から引いてはならない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

🔴 **ブリーフは候補ドメインを名指ししていない。以下は本調査が自力で特定し、検証した結果である。**

| 検証項目 | 結果 |
|---|---|
| **(a) 法的表示に実在の運営者名** | ⚠️ 🔴 **不合格に近い部分合格。**`domainevirgileligniermichelot.fr` に **mentions légales が存在しない**（`/mentions-legales/`・`/mentions_legales/`・`/contact/` はいずれも `404`。公開ページは WP REST API で列挙して **4 枚のみ**）。<br>🔴 **代わりに 🏛 Sirene / RNE で法人を独立同定した：`LIGNIER MICHELOT` / SIREN `409069689` / gérant `Virgile LIGNIER`（1970 年生）/ NAF `01.21Z` / Morey-Saint-Denis。サイト本文の「Virgile Lignier」と登記の代表者が一致する** |
| **(b) 非関連の免責表示が無い** | ✅ **合格。**「非公式」「ファンサイト」の類は無い。本文は一人称（`nos enfants`・`notre fille`・`Nous vinifions`）で書かれ、子の名（Jules / Axelle / Bertin）まで出す。**アフィリエイト・比較サイト特有のマーカーは無い** |
| **(c) 公的資料と一致する所在** | ⚠️ **部分合格。**サイトの地図リンクは `39 Rue des Jardins, 21220 Morey-Saint-Denis`、🏛 登記本店は `11 RUE HAUTE 21220 MOREY-SAINT-DENIS`。**村・郵便番号は一致するが番地が異なる** → Open Questions 2 |
| **(d) 商業・法務フッターの整合** | ⚠️ 🔴 **ここで最大の所見が出た。**本体サイトには法務ページが 1 枚も無い。**EC は別サブドメインで、その CGV の売主は蔵ではなく `SARL LIT DE VINS`（`GRANDS BOURGOGNES`、RCS Dijon 421 428 566、ZA le Saule 21220 Brochon）である。**→ §Canonical Conflict ④ 観察 A |
| 🏛 **ドメイン登録（RDAP）** | 🏛 **AFNIC RDAP `rdap.nic.fr`：`domainevirgileligniermichelot.fr` / 登録 **2021-02-24** / 満了 2027-02-24 / registrar OVH。**⚠️ 🔴 **registrant は蔵名義ではなく `BWA`（Dijon）。制作代理店名義である。**⚠️ **登録が 2021 年と新しく、5 年強の履歴しかない** |
| **年齢ゲート・bot 検出** | ✅ **無し。**`robots.txt` は `User-agent: * / Disallow:`（全許可。`SemrushBot` のみ遮断）。CAPTCHA・チャレンジには一度も遭遇していない |
| 🔴 **総合判定** | 🔴 **本体サイト（4 ページ）は生産者著作として採用する。**根拠は ①一人称・家族固有名詞の内容、②登記代表者との一致、③蔵のラインナップが INAO の climat 構造と独立に整合すること。<br>🔴 **EC サブドメインは生産者著作として採用しない（小売業者運営）。** |

🔴 **`NOT_THE_PRODUCER_*` として退けたサイト**: **本調査はいずれの第三者サイトも典拠として開いていない。**
**検索結果に現れた `grandsbourgognes.com`（小売）、`beckywasserman.com`（輸入元）、`burgundy-report.com`（評論）、
`pleasurewine.com`・`vintageandvine.com`（小売）はいずれも本文を取得していない。**
🚫 **Wikipedia は使用していない（全面禁止）。**

### 使用した一次資料

| 種別 | URL / 文書 | 用途 |
|---|---|---|
| ✅ **生産者本体** | `https://domainevirgileligniermichelot.fr/`（トップ）／`/le-domaine/`／`/vinification/`／`/nos-appellations/`<br>**WP REST（`/wp-json/wp/v2/pages?per_page=100`）で全 4 ページを機械列挙。これがサイトの全量である** | 蔵の全事実（区画・樹齢・全房・本数・熟成・新樽） |
| 🏛 **INAO / BO-AGRI** | `Cahier des charges de l'AOC « CLOS DE LA ROCHE »`（**décret n° 2011-1451 du 4 novembre 2011**, JORF 2011-11-08）<br>`https://info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-79ea026e-4653-4237-b6d3-7d5ce4572023/telechargement` | Clos de la Roche の AOC 性・品種・密度・収量・区画承認日 |
| 🏛 **INAO extranet** | `https://extranet.inao.gouv.fr/fichier/PNOCDC-MoreySaintDenis.pdf`（**PNO 版 v2.2 du 14/09/2010**） | Morey-Saint-Denis の premier cru climat 表（`Les Faconnières` の綴り、`Les Genavrières`／`Monts Luisants` の「en partie」） |
| 🏛 **Agence Bio opendata** | `https://opendata.agencebio.org/api/gouv/operateurs/`（`q=LIGNIER-MICHELOT` → 0 件／`departements=21` を `debut` で全ページ取得 = **1,859 件**） | 有機認証の不在の証明 |
| 🏛 **Sirene / RNE** | `https://recherche-entreprises.api.gouv.fr/search?q=409069689` | 法人名・SIREN・代表者・設立・NAF・`est_bio: false` |
| 🏛 **AFNIC RDAP** | `https://rdap.nic.fr/domain/domainevirgileligniermichelot.fr` | ドメイン登録日・registrant |
| ⚠️ **小売（生産者サブドメイン上）** | `https://e-shop.domainevirgileligniermichelot.fr/fr/...`（商品 8 頁・CGV 1 頁）／画像は `www.grandsbourgognes.com` | **ヴィンテージの現存とラベル写真のみ。事実の骨格には使っていない** |

### キャッシュ

**`/Users/akiomatsumoto/Theseus_Phase0/research/producers/_sources/lignier-michelot/`**
`home.html`・`wp_pages.json`・`pages_text.txt`（蔵の全文）・`robots.txt`・`rdap_fr.json`・
`inao_cdc_clos_de_la_roche.pdf` / `.txt`・`inao_cdc_clos_saint_denis.pdf` / `.txt`・
`inao_PNOCDC-MoreySaintDenis.pdf`・`inao_msd.txt`・
`agencebio_dep21_all.json`（1,859 件）・`agencebio_lignier.json`・`agencebio_michelot.json`・`agencebio_morey.json`・
`siren_409069689.json`・`siren_search2.json`・
`prod_*.html`（8 頁）・`cgv.html`・`eshop_home.html`・
`label_vv.jpg`・`label_fac.jpg`・`label_cdlr.jpg`

---

## Confidence

```
reached_70: YES (~72%)
confidence: Medium-High
```

| セクション | Confidence | 根拠 |
|---|---|---|
| **Identity** | **High** | 🏛 Sirene / RNE で法人・代表者・SIREN・NAF を一次確定。RDAP でドメイン確認。⚠️ 住所の番地だけ未決 |
| **Overview** | **High** | ✅ 蔵の自己記述の逐語。⚠️ ha 数と appellation 数は蔵の中で割れており、幅で記録 |
| **History** | 🔴 **Low** | ⚠️ **蔵が創業年も世代の名も公表していない。公式資料に現れる年号は `2019` の 1 か所のみ。本ドシエ最大の欠落** |
| **Location** | **High** | 🏛 Clos de la Roche の CDC（homologué 版）＋ Morey-Saint-Denis の climat 表。✅ 蔵の区画記述が法令の地籍構造と独立に整合 |
| **Farming** | **Medium** | 🏛 有機の不在は 1,859 件の登録簿列挙で確定（High）。⚠️ **実際の農法は蔵がほぼ何も語らないため空白（Low）。合わせて Medium** |
| **Winemaking** | **Medium-High** | ✅ 全房率・新樽比率・熟成の枠組みは蔵の逐語。⚠️ 熟成月数が 2 ページで矛盾。発酵・酵母・清澄は完全に沈黙 |
| **Style** | **Medium** | ✅ 蔵の官能記述はあるが短い。第三者評は 1 件も使っていない |
| **Important Cuvées** | 🔴 **High** | ✅ OBP 3 本すべてについて区画・樹齢・全房率が蔵の一次資料で取れた。🏛 AOC / climat 名を法令で照合。⚠️ ラベル画像のみ小売配信（`⚠️`） |
| **Staff Notes** | **High** | 上記の範囲内でのみ構成。推測ゼロ |
| **Canonical Conflict** | **High** | 928 レコードを機械走査。intake 3 行を逐語確認 |

🔴 **`reached_70` を YES とした理由**: **ソムリエが卓上で必要とする核（3 本が実在するか／どの区画か／樹齢／造り／階層の法的身分／
呼び方と綴り／言ってはいけないこと）はすべて生産者著作と公的一次資料で埋まった。**
🔴 **YES としつつ 72% に留めた理由**: **①歴史がほぼ空白 ②ヴィンテージ別の事実がゼロ ③農法の実体が不明 ④2020 年産の実在未確認。**

---

## Open Questions

1. ❓ 🔴 **2020 年産 `Les Faconnières` の一次資料。**
   **蔵は年号を書かず、小売在庫も 2021・2022 のみ。OBP の 2020 年が実在したことを裏づける生産者資料を本調査は持たない。**
   → **実ボトル案件（店の在庫のラベル／裏ラベルの実読で 1 分で解決する）。**
2. ❓ **住所の二重性。**🏛 登記本店 `11 rue Haute` とサイトが指す `39 rue des Jardins` のどちらが醸造所／訪問先か。
   **`SCI LIGNIER MICHELOT` の存在からして、不動産が複数あることは自然である。**
3. ❓ **`Laure Lignier` の法的・実務的な役割。**蔵は常に「Laure et Virgile」と書くが、登記の代表者は Virgile 単独。
4. ❓ 🔴 **創業年と 3 世代の名前。**`Michelot` 家との縁組がいつ、どちらの側から入ったのか。公式資料に無い。
5. ❓ **農法の実体。**耕起・防除・被覆作物・収穫方法。蔵は「travail des sols」「respect de la biodiversité」以上を語らない。
   🏛 **有機認証が無いことは確定しているので、認証の有無を再調査する必要は無い。**
6. ❓ **`Clos de la Roche` の年産本数。**他のほぼ全キュヴェで本数を公表しているのに、この 1 本だけ書かれていない。
7. ❓ **Morey-Saint-Denis AOC の homologué 版 cahier des charges。**
   **本調査が取得できたのは PNO 版（2010）のみ。BO-AGRI 側の homologué 版の所在を特定できていない（4 文書を試行、いずれも別 AOC）。**
   **climat 名の綴りはラベルと一致しているため実害は無いが、収量等の数値を使う必要が出た時点で再取得が必要。**
