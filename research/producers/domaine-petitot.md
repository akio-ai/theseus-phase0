# Domaine Petitot

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Domaine Petitot` を `producer` に持つレコードは実測 2 件**（`petitot-nsg-2022` / `petitot-nsg-2020`）。OBP 2 行はいずれも `exact` **1.0** で解決済み。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake が刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE/RNE・INAO cahier des charges・Agence Bio opendata・HVE annuaire・RDAP・TTB COLA） ／ `🏢` **機関発行者**（BIVB） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | 表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|
> | `obp-beverage-2026-08:fbe737f3e7` | `Petitot` / `Nuits-Saint-Georges` | 2022 | $180 | `exact` **1.0** |
> | `obp-beverage-2026-08:f213630434` | `Petitot` / `Nuits-Saint-Georges` | 2020 | $180 | `exact` **1.0** |
>
> ---
>
> 🔴🔴 **本書の結論を先に置く —— matcher の 1.0 は正しい。だが 1.0 が載っているレコードの中身が誤っている（`CDX-146` の型の再現）。**
> 🔴 **生産者の同定・キュヴェの同定・両ヴィンテージの実在は、造り手の一次発信と 🏛 登記の双方で確認できた。`exact` 1.0 は妥当である。**
> 🔴 **しかし `petitot-nsg-2022` の `description` / `description_en` は 2020 年ヴィンテージについての文である。2022 のレコードが 2020 の散文を積んでいる。**
> 🔴 **さらに `aging: "14 months barrel (20% new oak)"` は造り手の記述（`élevage en fûts de chêne (10-15% de fûts neufs) pendant 12 mois`）と月数・新樽比率の**両方**が食い違う。**
> 🔴 **canonical の「ニュイ・サン・ジョルジュに拠点を置く」は 🏛 登記と矛盾する。本拠は Côte de Nuits 南端の **Corgoloin**（21700）である。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-13` / `-14`）**
>
> | 項目 | 実測 |
> |---|---|
> | ドメイン | `domaine-petitot.com`（🔴 **推測していない**。🏢 **BIVB の生産者フィシュ本文の outbound link** が `https://www.domaine-petitot.com` を掲げている。⚠️ **`CDX-134` の「フィシュ本文のメールアドレスのドメイン」ルートは本件では効かない —— 造り手のメールは `domaine.petitot@wanadoo.fr` で、サイトのドメインと一致しない。BIVB の outbound link ルートでしか到達できなかった。**） |
> | 📄 CDX ユニーク URL 数（`collapse=urlkey`・`matchType=domain`） | **194**（HTTP 200: **168** ／ 404: 25 ／ 301: 1） |
> | 📄 トップ頁のみの捕捉数（`matchType=exact`） | **51** |
> | 日付幅 | **2010-06-03 19:52:23 → 2025-03-15 03:41:26** |
> | PDF 数 | **1**（`admin/.../1284381109_tarifs_2010.pdf`。**捕捉時点で既に 404**。実質 0） |
> | キュヴェ頁の有無 | 🔴 **有。独立 URL として 11 本**（`/fr/wines/1` … `/fr/wines/11` ＋ `/en/` 対応版）。`/fr/wines/7/nuits-saint-georges` が本件のキュヴェ |
> | 🔴 **OBP のヴィンテージ（2020・2022）を挟むか** | 🔴 **挟む。ただし挟むのは 📄 ではなく ✅ ライブである。** 📄 2021-12-02 の保存表は **2020 年欄が空白**（未リリース）。✅ **2026-08-08 のライブ保存表は 2005–2023 を網羅し、`NUITS-SAINT-GEORGES "Les Poisets"` の 2020 = `Conserver`、2022 = `Conserver`。両ヴィンテージが造り手自身の表に実在する。** |
> | 現況（**count でなく body を読んだ**・`CDX-126`） | 🔴🔴 **ルート `/` は HTTP 500。だがサイトは生きている。**§Sources の「新しい罠」を参照 |
>
> 🔴🔴 **新しい罠 —— 造り手のサイトはルートだけが 3 年間 500 を返し、1 階層下は全部生きている。**
>
> | URL | 2026-08-08 実測 |
> |---|---|
> | `https://www.domaine-petitot.com/` | 🔴 **HTTP 500 ／ 1,458 B ／ md5 `39e39bf53ee39d57649ffced31c59524`。本文は Laravel の既定エラー画面 `Whoops, looks like something went wrong.`** |
> | `https://domaine-petitot.com/`（no-www） | 同じく 500・同一 md5（www へ 301 後） |
> | `https://www.domaine-petitot.com/fr` | ✅ **HTTP 200 ／ 41,592 B** |
> | `https://www.domaine-petitot.com/en` | ✅ **HTTP 200 ／ 37,651 B** |
> | `https://www.domaine-petitot.com/fr/domaine` | ✅ **HTTP 200 ／ 35,644 B** |
> | `https://www.domaine-petitot.com/zzz-nonexistent-xyz123`（陰性対照） | **HTTP 404 ／ 1,482 B** |
>
> 🔴 **500 と 404 は body が別物である（1,458 B vs 1,482 B）。つまりルートの 500 はルーティング不在ではなくアプリケーション例外である。**
> 🔴 **📄 で発生時期を挟み込んだ: `20230726215949` の root capture が `statuscode 500` / `length 1458` / digest `KZTFFWBLMORI5P5ZDXMEZAMSHXCOC3FG`。`20250315034102` の capture も**同一 digest**。ライブ 2026-08-08 も 1,458 B。**すなわちトップ頁は少なくとも 2023-07-26 から 3 年以上壊れたままで、その間ずっと下位パスは正常に配信されている。**
> 🔴🔴 **`/` だけを叩くプローブは「サイトは死んでいる」と結論する。Batch 23 のパーキング `.com` 誤測（生きている `.fr` を見落とした）の**鏡像**である。今回は死んでいる URL が正しいドメインの正しいトップ頁だった。** → §Sources「新規欠陥」
> 🔴 **しかも 🏢 BIVB のフィシュが掲げている outbound link は、まさにこの壊れたルート `https://www.domaine-petitot.com` である。機関のリンクを踏んだだけの調査は 500 を見て終わる。**
>
> ---
>
> 🔴 **① メニューの `Nuits-Saint-Georges`（ランク表記なし）は正しい。1er cru ではない。🏛 法令本文で確認した。**
> 🏛 **AOC「NUITS-SAINT-GEORGES」cahier des charges（2024-12-24 arrêté で homologué、JORF 2025-01-03、BO MASA 2025-02-27 掲載）を BO-Agri バンドルで取得し、`pdftotext -layout` で本文を読んだ。**
> 🔴 **抽出が生きていることを in-document control で証明した**（正規化後の出現数: `CAHIER DES CHARGES` 7 ／ `NUITS-SAINT-GEORGES` 25 ／ `PREMIER CRU` 16 ／ `PINOT NOIR` 3）。**`\s*-\s*` のハイフン正規化とダイアクリティカル正規化を照合前に実施済み**（`D-2026-08-08-15`）。
> 🏛 **第 II 章「LISTE DES CLIMATS」に列挙された premier cru climat は 41 件。`Les Poisets` は列挙されていない（正規化後の `POISET` 出現数 = **0**）。**
> 🔴 **版を跨いで確認した: 🏛 INAO extranet の旧版（`PNOCDCNuitsSaintGeorges.pdf`・Version n°2.2 du 20/09/2010・PNO 版）でも `POISET` 出現数 = **0**、control `NUITS-SAINT-GEORGES` = 28 で抽出は生きている。2 版とも `Les Poisets` を premier cru に含めない。**
> 🏛 **`Les Poisets` は「unité géographique plus petite（lieu-dit cadastré）」として、AOC 名の文字高・文字幅の**半分以下**で刷ることが許される（第 XII 章 2° b）。造り手のラベル表記はこの規定に沿う。**
> 🔴 **したがって: メニューの `Nuits-Saint-Georges`（無印）＝ **村名 AOC**。canonical の `"Nuits-Saint-Georges Village"` は**内容としては正しいが法令上の名称ではない**（AOC の名称は単に « Nuits-Saint-Georges »）。もう一方の `"Nuits-Saint-Georges"` は法令名称と一致する。**⚠️ **2 レコードは実質同じことを別表記で言っている。事実の衝突ではなく表記の不統一である。** → §Canonical Conflict 2
>
> 🔴 **② 2020 年収穫と 2022 年収穫を行った法人は同一で、現在も活動中（`CDX-129` はクリア）。**
> 🏛 **`EARL DOMAINE PETITOT JEAN ET FILS` / SIREN `397929498` / SIRET(siège・唯一の établissement) `39792949800012` / 設立 `1994-04-01` / 活動開始 `2008-01-01` / `date_fermeture` **なし** / `etat_administratif: A` / NAF `01.21Z`（Culture de la vigne） / nature juridique `6598`（EARL） / TVA `FR00397929498` / 住所 `26 PLACE DE LA MAIRIE 21700 CORGOLOIN`（INSEE commune `21194`・座標 `47.083430779, 4.9158058271`）。**
> 🏛 **役員（唯一）: `PETITOT HERVE ANDRE LOUIS`（生 1967-09、Gérant）。**
> 🔴 **`CDX-141` を再現した: 一覧 API は `JEAN PETITOT`(SIREN 319103453) を `date_cessation: None` で返すが、個別レコードは `date_fermeture: 2015-05-24` を持つ。**✅ **造り手のサイトが `Jean PETITOT (1936-2015)` と書いており、両者は独立に一致する。**
>
> 🔴 **③ 有機・HVE いずれの登録にも存在しない。両方とも陽性対照を生かしたうえでの不在である。**
> 🏛 **Agence Bio opendata `?siret=39792949800012` → `nbTotal: 0`（24 B）。`?siret=397929498` → `nbTotal: 0`。**🔴 **陽性対照はクエリ自身のパラメータで取った: 同 API の `?siret=48996079900018`（Suenen-Person）が `nbTotal: 1` を返す（`CDX-137` / `D-2026-08-08-15` 対応）。**⚠️ **`nombre_etablissements: 1` なので「siège だけ引いた」問題は本件では発生しない（établissement は siège のみ）。**
> 🏛 **HVE annuaire（`annuaire-des-exploitations-hve-juin-2025.csv`・3,240,226 B・md5 `19eb9c2c48978f71f08eee0b1898e5ae`・**CSV パーサで 25,329 行を読んだ。`grep` していない**・`CDX-98` / `CDX-78`）に `PETITOT` は 1 件のみヒットし、それは `MONSIEUR PASCAL PETITOT / 54210 FERRIERES`（Meurthe-et-Moselle、無関係）。**🔴 **陽性対照 `SAS T.P.A.`（BEAUNE・certification 2024-03-29）は生きている**（`LEFLAIVE` は使っていない）。**Corgoloin の HVE 保有は 2 件（`SCEA DOMAINE PANSIOT`・`SARL DOMAINE DE LA JUVINIÈRE`）で、Petitot はそこに無い。**
> 🔴 **`CDX-138`（institution × period × scope × legal entity）: 本件は**どの機関にも**登録が無いため、2020/2022 ボトルに貼れる認証は存在しない。**「日付が届かない」以前に「認証そのものが無い」。**

## Identity

- **Canonical Name（本書の推奨）**: `Domaine Petitot`（🔍 canonical 既存表記と一致・✅ 造り手のサイト題字も `Domaine Petitot`）
- 🏛 **法人名**: `EARL DOMAINE PETITOT JEAN ET FILS`（EARL・nature juridique `6598`）／ SIREN **397929498** ／ SIRET **39792949800012**
- 🏢 **BIVB 表記**: `Domaine Petitot Jean et Fils`（Viticulteur）
- ✅ **自称**: `Domaine Petitot`（サイト題字・フッター `2018 © domaine PETITOT`）／ 署名 `Hervé et Nathalie PETITOT`
- **Aliases**: `Petitot`（メニュー表記）, `Domaine Petitot Jean et Fils`, `EARL Domaine Petitot Jean et Fils`, `Petitot Jean et Fils`
- 🔴 **⚠️ 同姓の別生産者は「ブルゴーニュには存在しない」ことを 🏛 登記で全数確認した。** NAF `01.21Z`（Culture de la vigne）で `PETITOT` を**全国**検索した結果は **3 件**のみ: 本件 ／ `NICOLAS PETITOT`（SAINT-ESTÈPHE・ボルドー） ／ `EARL DE PETITO`（ESCLOTTES・Lot-et-Garonne）。**ブルゴーニュのブドウ栽培法人は本件 1 件だけである。** NAF `11.02A/11.02B/46.34Z` の `PETITOT` は **0 件**。🏢 BIVB の生産者ディレクトリにも `Petitot` のフィシュは 1 件しかない。
- ⚠️ **ただし Corgoloin には同姓の別法人が 4 件ある（下表）。いずれも NAF `68.20B`（不動産賃貸）であり、**ワインを造る法人ではない**。**🔴 **本書はこれらと EARL との**家族関係を主張しない**。登記が述べているのは姓・住所・役員名までである。**

| 法人 | SIREN | NAF | 住所 | 状態 |
|---|---|---|---|---|
| 🔴 **採用** `EARL DOMAINE PETITOT JEAN ET FILS` | 397929498 | **01.21Z** | 26 place de la Mairie, Corgoloin | **活動中**・gérant Hervé Petitot |
| `JEAN PETITOT` | 319103453 | 68.20B | place de la Mairie, Corgoloin | **閉鎖 `date_fermeture: 2015-05-24`** |
| `HERVE PETITOT` | 417623824 | 68.20B | place de la Mairie, Corgoloin | 活動中 |
| `PIERRE ETIENNE PETITOT` | 488779380 | 68.20B | 16 rue de la Combe, Corgoloin | 活動中 |
| `PETITOT MICHELE, HERVE, PIERRE-ETIENNE`（indivision） | 838261444 | 68.20B | 32 Grande Rue, Corgoloin | 活動中（2018-02-26 設立） |

- ❓ **`Pierre-Étienne Petitot` と EARL の関係は登記からは読み取れない。**同姓・同コミューン・不動産賃貸業という以上のことを書かない。
- ❓ **生産者区分（récoltant / négociant）は未確定。**🏢 BIVB のフィシュは職業を `Viticulteur` の 1 語で示すのみで、`Négociant` の併記は無い（同じ Corgoloin の `Domaine Jeanniard Laurent` には `Négociant Viticulteur` と併記されているので、**この欄は識別力を持つ**）。🏛 TTB COLA は challenge で落ちた（§Sources）。

## Overview

Côte de Nuits の**南端**、Corgoloin に本拠を置く家族ドメーヌ。✅ **造り手自身の記述で 5 世代・19 世紀半ばから農業者**、ワイン生産としての本格化は 1970 年代半ば、当主 **Hervé Petitot（1967 年生）** が 1989 年から vigneron。✅ **現在の耕作面積 8.60 ha**、Côte de Nuits と Côte de Beaune に分散し、**白 10% / 赤 90%**。主力は **Côte de Nuits-Villages 赤（3 キュヴェ）** で、これだけで作付の半分強を占める。ラインナップは 11 キュヴェで、頂点は **Aloxe-Corton 1er Cru「La Coutière」**。**Nuits-Saint-Georges「Les Poisets」は 0.97 ha の単一 climat 由来で、レンジ中で唯一の Nuits-Saint-Georges である。**
🔴 **農法は認証を持たない `lutte raisonnée`。有機でもビオディナミでも HVE でもない**（🏛 3 登記すべてで陰性・陽性対照つき）。

## History

（✅ すべてライブ `/fr/domaine`。📄 2021-12-02 の同頁とテキスト長・内容ともに**完全一致**＝この頁は少なくとも 5 年凍結している。⚠️ 後述の `CDX-140` 的注意を参照）

- ✅ **`Cinq générations se sont succédées depuis le milieu du 19e siècle en tant qu'agriculteurs.`**（19 世紀半ば以来 5 世代、**農業者として**）
- ✅ **Alphonse PETITOT（1846-1927）** — `maire de Corgoloin pendant la 1ère guerre mondiale`（第一次大戦中の Corgoloin 村長）
- ✅ **Auguste PETITOT（1875-1939）** → ✅ **Louis PETITOT（1908-1977）** → ✅ **Jean PETITOT（1936-2015）**
  🔴 🏛 **`JEAN PETITOT`(SIREN 319103453) の `date_fermeture` は `2015-05-24` で、造り手の記す没年 2015 と独立に一致する。**
- ✅ **Jean と妻 Michèle が Corgoloin の斜面に最初の区画を買い、植えた。AOC は Côte de Nuits-Villages、climat は「Les Monts de Boncourt」。**✅ **`Ils débuteront la vente en bouteilles à la propriété en 1976`**（**1976 年に蔵元での瓶売りを開始**）
- ✅ **1980 年代**に新規植樹・購入・借地で拡大。🏢 **BIVB も `it was JEAN and MICHELE who developed the wine business in the 1980s` と書き、独立に一致する。**
- ✅ **Hervé PETITOT（1967 年生）が Lycée Viticole de Beaune 修了後に参画。`1989 marquera le début de sa carrière de vigneron !`**
- ✅ **2004 年初頭に 2 つの appellation を追加: Pommard「Le Poisot」と Aloxe-Corton 1er Cru「La Coutière」。**
- ✅ **2008 年に Savigny-lès-Beaune「Les Pimentiers」赤を追加。**
- ⚠️ **`Nuits-Saint-Georges「Les Poisets」を取得した年は、造り手のどの層にも書かれていない。**✅ **保存表には 2001 年から連続して載っているので、少なくとも 2001 年収穫から造っている。** → §Open Questions
- ⚠️ **EARL の 🏛 登記 `date_creation` は 1994-04-01。上の家族史とは 20 年ずれる。**登記は「法人の設立」、造り手の記述は「事業の実態」を語っており、**矛盾ではない**。ただし **`date_debut_activite: 2008-01-01` の意味は不明**（INSEE 側の更新に由来する可能性）。**「1994 年創業」と書かない。**

## Location

- 🏛 **本社（唯一の établissement）**: **26 place de la Mairie, 21700 CORGOLOIN**（Côte-d'Or）。INSEE commune `21194`。座標 `47.083430779, 4.9158058271`。
  ✅ 🏢 **造り手のフッター・BIVB フィシュとも同一表記**（`26 place de la mairie 21700 CORGOLOIN` ／ `26, place de la Mairie 21700 CORGOLOIN`）。
- 🔴🔴 **canonical の「ニュイ・サン・ジョルジュに拠点を置く小規模家族経営ドメーヌ」は誤り。本拠は Corgoloin である。**Corgoloin は Côte de Nuits の**最南端**のコミューンで、Nuits-Saint-Georges とは別の村。**Nuits-Saint-Georges には畑があるだけ。** → §Canonical Conflict 4
- ✅ **建物**: `Notre habitation, le point d'accueil du domaine, est une ancienne ferme du 14e siècle.`（受付は **14 世紀の旧農家**）／ `Le chai est situé au 7 rue de la gare, dans un bâtiment d'une belle architecture datant de la fin du 18e siècle, avec une cave voûtée typiquement bourguignonne`（**醸造所は 7 rue de la Gare、18 世紀末の建物、ブルゴーニュ様式のヴォールト地下蔵**）。⚠️ **登記 siège（place de la Mairie）と chai（rue de la Gare）は別番地。「26 place de la Mairie が唯一の拠点」と書かない。**
- ✅ **総面積 8.60 ha**、Côte de Nuits ＋ Côte de Beaune に分散、**白 10% / 赤 90%**。
  ⚠️ 🏢 **BIVB は `the 9 ha estate` と書く。造り手は `8,60 ha`。0.4 ha の差がある。**🔴 **どちらも更新時点が不明で、どちらが新しいかは決められない。「約 8.6–9 ha」と言うのが安全。**
- ✅ **Nuits-Saint-Georges「Les Poisets」の区画**: **0.97 ha**、`sud de la commune de Nuits-Saint-Georges`（**Nuits-Saint-Georges 村の南部**）、土壌 `marno-calcaire, terre profonde`（**泥灰質石灰岩・深い土**）、植密度 **10,000 pieds/ha**、樹齢 **55 年**（📄 2022-01-23 の同頁は `50 ans`、📄 2024-07-12 は `55 ans` ＝ **この数値だけは更新されている**）。
  🏛 **CDC の最低植密度は 9,000 pieds/ha。造り手の 10,000 はこれを上回る。**
  🏛 **AOC の aire géographique は Nuits-Saint-Georges と Premeaux-Prissey の 2 コミューンのみ。造り手の記述と整合する。**
- ✅ **その他の畑（キュヴェ名から）**: Côte de Nuits-Villages「Terres Burgondes」「Les Monts de Boncourt」「Les Vignottes」（📄 造り手のニュースで `Les Vignottes` は `climat situé sur Premeaux-Prissey` と説明）、Ladoix、Savigny-lès-Beaune「Les Pimentiers」、Pommard「Le Poisot」、Aloxe-Corton 1er Cru「La Coutière」、Bourgogne rouge「Vieille vigne」、Bourgogne Aligoté、Côte de Nuits-Villages blanc「Secrets de Chardonnay」。
- ⚠️ **区画ごとの ha は「Les Poisets」の 0.97 ha と「Les Vignottes」の 57 ares 以外は公開されていない。**

## Farming

🔴 **本節は「認証が無いことを、対照を生かして測った」節である。造り手の一次記述以外に農法の証拠は存在しない。**

- ✅ **`le domaine est conduit en lutte raisonnée depuis plus de 15 ans, dans un souci constant de préserver le milieu naturel et l'équilibre des sols et de la plante.`** ＝ **15 年以上「lutte raisonnée」（減農薬・適時防除）。認証ラベルではない。**
- ✅ **`A partir d'un suivi parcellaire rigoureux, nous mettons à l'honneur les pratiques culturales (travaux en vert) et le travail mécanique du sol (griffages et labours).`** ＝ **区画単位の追跡、緑の作業（除葉・摘芯等）、機械的な土壌作業（griffage ＝ 表層の掻き起こし、labour ＝ 耕起）。**
- ✅ **`Notre rôle est celui de l'observation, notre responsabilité de répondre aux besoins de la plante.`**
- ✅ **標語: `« La vigne décide, le vigneron l'accompagne »`**（ブドウが決め、造り手が寄り添う）。頁内で 2 度繰り返される。
- 🏢 **BIVB フィシュ: `For more than 20 years, the estate has been managed using the "lutte raisonnée" method. The control of yields, respect for the terroir and well thought-out oenological practices enable the wines to be produced.`**
  ⚠️🔴 **造り手は「15 年以上」、BIVB は「20 年以上」と書く。**✅ **造り手の `/fr/domaine` は 📄 2021-12-02 の版とテキストが 1 字も違わない（両方 4,004 字）。フッターの著作権表示は `2018 ©`。**🔴 **つまり「15 年以上」は少なくとも 2021 年、おそらく 2018 年の文であり、2026 年時点では実質「20 年以上」になっている。矛盾ではなく**文が凍結しているだけ**である（`CDX-140` の型）。** → §Staff Notes
- 🔴 🏛 **Agence Bio: `?siret=39792949800012` → `nbTotal: 0`。陽性対照（同 API・同パラメータ `?siret=48996079900018`）は `nbTotal: 1` で生きている。`?nom=PETITOT` は 3 件返すが、いずれも Jura / Meurthe-et-Moselle 等の無関係な操作者。**🔴 **有機登録なし。**
- 🔴 🏛 **INSEE/RNE の `complements.est_bio` は `false`、`liste_id_bio` は `null`（第 2 の独立経路）。**
- 🔴 🏛 **HVE annuaire（2025-06-01 時点・25,329 行を CSV パーサで読了）に不在。陽性対照 `SAS T.P.A.`（BEAUNE・2024-03-29）は在。**
- 🔴 **結論: 2020 年収穫にも 2022 年収穫にも、貼れる環境認証は存在しない。**`CDX-138` の 4 軸（機関 × 期間 × 範囲 × 法人）のうち、**「機関」の軸で落ちる。**
- ❓ **Demeter / Biodyvin は未確認。**造り手が自ら `lutte raisonnée` と書いている以上、opt-in 名簿の不在に signal は無い（`CDX-123`）。**「ビオディナミではない」と断定はしない —— 造り手が有機を名乗っていないので、実務上は問題にならない。**

## Winemaking

（✅ ライブ `/fr/wine/description`（レンジ共通）＋ `/fr/wines/7/nuits-saint-georges`（本件キュヴェ固有）。📄 2022-01-23 の同キュヴェ頁と**醸造記述は 1 字も違わない**）

**レンジ共通（`/fr/wine/description`）**

- ✅ **`Après un strict contrôle des rendements, la récolte est entièrement manuelle, précautionneuse, avec un tri des raisins, si nécessaire.`** ＝ **収量管理のうえ全量手摘み、必要に応じて選果。**
- ✅ **`Peu interventionnistes, nous privilégions l'expression du fruit plutôt qu'une extraction trop poussée.`** ＝ **強い抽出より果実の表現を優先。**
- ✅ **`Nous pratiquons une cuvaison de 15 jours environ pour nos vins rouges, suivi d'un pressurage pneumatique.`** ＝ **赤は約 15 日の醸し、その後ニューマチックプレス。**
- ✅ **`Un élevage en fûts de chêne de 12 mois achèvera la maturation de ces vins.`** ＝ **オーク樽 12 か月。**

**Nuits-Saint-Georges「Les Poisets」固有（造り手の `Elaboration` 全文）**

> ✅ `Vendanges manuelles et tri ; égrappage à 100% ; encuvage en douceur ; macération à froide pendant 3-4 jours ; pigeages quotidiens au début de la fermentation alcoolique puis remontages en fin de fermentation ; décuvage et pressurage au bout de 15 jours ; décantation en cuves puis entonnage par gravité ; élevage en fûts de chêne (10-15% de fûts neufs) pendant 12 mois ; soutirage et mise en bouteilles au terme de cet élevage.`

- ✅ **手摘み＋選果 ／ 100% 除梗 ／ 静かな仕込み ／ 3–4 日の低温マセラシオン ／ 発酵前半はピジャージュ、後半はルモンタージュ ／ 15 日で搾り出し・圧搾 ／ タンクでデブルバージュ後、重力で樽詰め ／ オーク樽 **12 か月**、**新樽 10–15%** ／ 澱引きして瓶詰め。**
- 🔴🔴 **canonical の `aging: "14 months barrel (20% new oak)"` は、月数（12 vs 14）も新樽比率（10–15% vs 20%）も造り手の記述と食い違う。**📄 2022-01-23 の捕捉でも同一文なので、**「昔は 14 か月だった」という逃げ道も無い。** → §Canonical Conflict 3
- ❓ **MLF・SO2・清澄・濾過・酵母についての記述はどの層にも無い。**🔴 **「野生酵母」「無濾過」「無亜硫酸」と説明してはいけない。造り手が何も言っていない。**

## Style

- ✅ **造り手自身の官能記述（`Caractéristiques organoleptiques`、Les Poisets）**:
  > `Robe rouge rubis profond, au nez délicat avec des arômes de cerise, de framboise dans sa jeunesse et des notes plus animales (cuir, gibier) en vieillissant : une bouche pleine de finesse et de complexité, avec des tanins soyeux toujours présents se fondant avec le temps.`
  ＝ **深いルビー。若いうちはチェリー、フランボワーズの繊細な香り。熟成すると獣的なノート（革、ジビエ）。口中は finesse と複雑さに満ち、絹のようなタンニンが常にあって時とともに溶ける。**
- ✅ **`Accords mets-vins : Viandes rouges grillées ou viandes en sauce, volailles rôties et gibier.`** ＝ **焼いた赤身肉、煮込み、ロースト家禽、ジビエ。**
- ✅ **`T° de service : 16° C`**。🔴 **canonical の `serving_temp: "14–16°C"` は上限が一致するが、造り手のピンポイント指定は **16°C** である。**
- ✅ **`Quand le boire ? 4-5 ans après la mise en bouteilles, avec un potentiel de garde de plus de 10 ans.`** ＝ **瓶詰めの 4–5 年後から。熟成ポテンシャルは 10 年超。**
- ✅ **レンジ全体の自己規定: `Alliant structure et finesse, concentration et charme, leurs personnalités reflètent l'authenticité de chaque terroir dont ils sont issus.`**
- ⚠️ **第三者の点数は本書の根拠に採らない。**🔍 canonical の `points: 89` は出所不明であり、本書は**追認も否認もしない**。
  ⚠️ 造り手自身が自サイトのニュース欄で第三者評価を掲示している（Revue des Vins de France 2022 年 7/8 月号での 2019 年ものの点数、Bourgogne Aujourd'hui n°146 など）が、**いずれも OBP の 2020 / 2022 とは別ヴィンテージであり、本書は転記しない。**

## Important Cuvées

🔴 **OBP 2 行はどちらも同一キュヴェの別ヴィンテージである。ドメーヌが造る Nuits-Saint-Georges は 1 本しかない。**

| 項目 | 実測 |
|---|---|
| ✅ **正式なキュヴェ名** | **`NUITS-SAINT-GEORGES "Les Poisets"`**（🔴 **canonical にも OBP にも lieu-dit `Les Poisets` が無い**） |
| 🏛 **AOC 上のランク** | **村名 AOC「Nuits-Saint-Georges」。premier cru ではない**（CDC の 41 climat に `Les Poisets` は不在・2 版で確認） |
| 🏛 **lieu-dit の刷り方** | AOC 名の文字寸法の**半分以下**（CDC 第 XII 章 2° b） |
| ✅ **面積** | **0.97 ha** |
| ✅ **場所** | `sud de la commune de Nuits-Saint-Georges, climat « Les Poisets »` |
| ✅ **品種** | **Pinot noir**（🏛 CDC の赤の主要品種と一致。副品種 15% までの混植は認められるが、造り手は `Pinot noir` とだけ書く） |
| ✅ **植密度 / 樹齢** | **10,000 pieds/ha ／ 55 年**（📄 2022-01 時点は 50 年） |
| ✅ **土壌** | `marno-calcaire, terre profonde` |
| ✅ **熟成** | **オーク樽 12 か月・新樽 10–15%** |
| ✅ **飲み頃** | 瓶詰め 4–5 年後から、ポテンシャル 10 年超 |
| ✅ **提供温度** | **16°C** |

**OBP 行との紐付け（✅ 造り手自身の保存表 `/fr/wine/vintages`、2026-08-08 実測）**

| OBP 行 | vintage | ✅ 造り手の保存表の判定 | 追加の一次証拠 |
|---|---|---|---|
| `f213630434`（$180） | **2020** | 🔴 **`Conserver`**（まだ寝かせる） | 🔴✅ **造り手のニュース `Concours Général Agricole 2023`: `Médaille d'Or : Nuits-Saint-Georges "Les Poisets" 2020`** |
| `fbe737f3e7`（$180） | **2022** | 🔴 **`Conserver`** | ⚠️ **造り手の一次発信で 2022 に言及があるのは保存表のみ。ニュース欄は 2023 年で更新が止まっている** |

- 🔴 **2020 は造り手自身が国のコンクール（Concours Général Agricole、農業省主催）の金メダルを公表しているヴィンテージである。**⚠️ **🏛 公式 palmarès 側での裏取りは失敗した（`palmares.concours-general-agricole.fr` は本文が空の Nuxt SPA・HTTP 200 / 2,544 B）。したがってこれは ✅ **造り手の自己申告**であり、🏛 で確証していない。**「金賞受賞」と言うなら「ドメーヌ自身が公表している」と添える。**
- 🔴 **保存表の判定が両ヴィンテージとも `Conserver` であることは、$180 の 2 本をグラス売り的に「今が飲み頃」と説明することと衝突する。** → §Staff Notes ／ §Canonical Conflict 5
- ⚠️ **2023 ヴィンテージは保存表で空欄（未リリース）。2022 が造り手にとって最新の Nuits-Saint-Georges である。**

**その他のキュヴェ（✅ `/fr/wines`、全 11 本）**

- **白 2 本**: `BOURGOGNE ALIGOTÉ` ／ `CÔTE DE NUITS-VILLAGES「Secrets de Chardonnay」`
- **赤 9 本**: `BOURGOGNE「Vieille vigne」` ／ **`CÔTE DE NUITS-VILLAGES「Terres Burgondes」`・`「Les Monts de Boncourt」`・`「Les Vignottes」Vieille Vigne`（🔴 主力 3 本、作付の半分強）** ／ `NUITS-SAINT-GEORGES「Les Poisets」` ／ `SAVIGNY-LES-BEAUNE「Les Pimentiers」Vieille Vigne` ／ `LADOIX Vieille Vigne` ／ `POMMARD「Le Poisot」` ／ **`ALOXE-CORTON 1er CRU「La Coutière」`（レンジ唯一の 1er cru）**
- 🔴 **`Les Poisets`(Nuits-Saint-Georges) と `Le Poisot`(Pommard) は綴りが 1 字違いの別キュヴェ・別コミューンである。取り違えに注意。**
- 🔴 **米国輸入元は造り手が公表している: ✅ `BONHOMIE WINE IMPORTS – SOUTH ORANGE, NJ 07079 – USA`**（`/fr/wine/sellers`）。⚠️ **日本は `VINTNERS Inc.` と `AZUMA CO. Ltd`（ともに東京）。**

## Staff Notes

**芯 3 点**

1. 🔴 **これは「ニュイ・サン・ジョルジュのドメーヌ」ではない。Côte de Nuits 最南端の Corgoloin のドメーヌで、Nuits-Saint-Georges には 0.97 ha の畑を 1 区画持っているだけ。**主力は Côte de Nuits-Villages 赤 3 本。ボトルの正式名は **`Nuits-Saint-Georges「Les Poisets」`** で、Nuits-Saint-Georges 村の**南部**の climat。
2. 🔴 **村名 AOC である。1er cru ではない。**🏛 cahier des charges の premier cru climat 41 件に `Les Poisets` は入っていない（2 版で確認済み）。メニューがランクを刷っていないのは**正しい**。`Les Poisets` はラベル上、AOC 名の半分以下の文字で刷られる lieu-dit。
3. 🔴 **造り手は 2020 も 2022 も「まだ寝かせる（`Conserver`）」と自分の保存表に書いている。**キュヴェ・フィシュも `4-5 ans après la mise en bouteilles`。12 か月樽熟なので 2020 は 2021–22 年瓶詰め ＝ **2026 年はようやく入口**、2022 は**さらに早い**。⚠️ **「ちょうど飲み頃」ではなく「開き始め・デカンタや時間があると良い」と説明するのが造り手の意図に沿う。** 提供温度は造り手指定で **16°C**。

⚠️ **言ってはいけないことリスト**

- ⚠️🔴 **「ニュイ・サン・ジョルジュの造り手」と言ってはいけない。** 🏛 登記の siège は **`26 place de la Mairie, 21700 CORGOLOIN`**（commune `21194`）、醸造所も Corgoloin（7 rue de la Gare）。**canonical の記述が誤っている。**
- ⚠️🔴 **「プルミエ・クリュ」と言ってはいけない。** 🏛 法令で確認済み。1er cru を名乗れるのはこのドメーヌでは **Aloxe-Corton「La Coutière」だけ**。
- ⚠️🔴 **「オーガニック」「ビオ」「ビオディナミ」「HVE」と言ってはいけない。** 🏛 Agence Bio・INSEE `est_bio`・HVE annuaire の**3 経路すべてで不在**（陽性対照つき）。言えるのは造り手の言葉どおり **`lutte raisonnée`（減農薬）と、機械的な土壌作業（griffage / labour）と緑の作業** まで。
- ⚠️🔴 **「新樽 20%・14 か月熟成」と言ってはいけない。** 造り手は **`(10-15% de fûts neufs) pendant 12 mois`**。canonical の数字は根拠を持たない。
- ⚠️ **「野生酵母」「無濾過」「無清澄」「亜硫酸無添加」と言ってはいけない。** 造り手はこれらについて**何も書いていない**。沈黙を主張に変えない。
- ⚠️ **「今が飲み頃・2030 年まで」と断定しない。** 造り手の保存表は 2020・2022 とも `Conserver`、フィシュは `potentiel de garde de plus de 10 ans`。canonical の `Now–2030` は**上限を短く見積もっている可能性が高い**。
- ⚠️ **点数（89 点など）を Petitot の公式評価として引かない。** 出所を確認していない。
- ⚠️ **「金賞受賞ワイン」と言うなら「ドメーヌ自身が公表している」と添える。** Concours Général Agricole 2023 の金メダル（2020 年もの）は ✅ 造り手のニュース欄が出所で、🏛 公式 palmarès では確認できていない（SPA で本文が取れなかった）。
- ⚠️ **「9 ヘクタール」と断定しない。** 造り手は `8,60 ha`、🏢 BIVB は `9 ha`。**「約 8.6–9 ha」**と言う。
- ⚠️ **Pommard の「Le Poisot」と混同しない。** 名前が 1 字違いの別キュヴェ。
- ⚠️ **「公式サイトを見てください」と客に言わない。** **トップページは 3 年以上 HTTP 500 で壊れている。**開くなら `domaine-petitot.com/fr` を直接。

## Akio's Insight

## Canonical Conflict

**衝突 1 — `petitot-nsg-2022` の散文が 2020 年ヴィンテージについて書かれている（`CDX-146` の再現）**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-01` |
| 対象 canonical ID | `petitot-nsg-2022`（および文面を共有する `petitot-nsg-2020`） |
| なぜ衝突に見えるか | `vintage: "2022"` のレコードの `description` が **「2020年はブルゴーニュ全体で優れた年——温暖で凝縮感があり、バランスの取れたヴィンテージ。」**、`description_en` が **`2020 was an excellent Burgundy vintage — warm and concentrated with good balance.`**。**2022 のレコードが 2020 のヴィンテージ評を積んでいる。**2 レコードの `description` / `description_en` は完全に同一文字列であり、**2020 用の散文が 2022 にコピーされたと読むのが最も整合的。** |
| evidence | 🔍 canonical 実測（2 レコードの `description` は byte 一致）。✅ 造り手の保存表は 2020 と 2022 を**別の行として別々に**扱う（両方 `Conserver`）。✅ 造り手はヴィンテージ評を一切公表していないため、**この 2020 評は THÉSEUS 外部由来であり、2022 に転用してよい根拠がどこにもない。** |
| OBP への影響 | 🔴 **`fbe737f3e7`（2022 / $180）の説明文が、客に対して「2020 年は良い年でした」と言う。**matcher は `exact` 1.0 で通しているので、**この誤りは検知されないまま提示される。** |
| 推奨解決策（**実行しない**） | `petitot-nsg-2022` の `description` / `description_en` からヴィンテージ評の 1 文を削除する。2022 年のブルゴーニュ評を書き足す場合は、**造り手の一次発信に無い以上、出所タグ必須**。 |
| confidence | **high**（レコード内部の自己矛盾であり、外部証拠を要しない） |

**衝突 2 — 同一ワインの `classification` が 2 レコードで割れている**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-02` |
| 対象 canonical ID | `petitot-nsg-2022`（`"Nuits-Saint-Georges"`） / `petitot-nsg-2020`（`"Nuits-Saint-Georges Village"`） |
| なぜ衝突に見えるか | 同一生産者・同一 `name`・同一 `subregion` の 2 レコードが、`classification` だけ別の文字列を持つ。 |
| evidence | 🏛 **CDC 本文で確認: AOC の法令上の名称は « Nuits-Saint-Georges » のみ。`Village` は法令用語ではない**（`premier cru` は法令用語）。🏛 `Les Poisets` は 41 の premier cru climat に不在（2024 年版・2010 年 PNO 版の 2 版で `POISET` 出現数 0、in-document control 陽性）。🔴 **したがって**どちらの表記も実質は同じ「村名 AOC」を指しており、事実の衝突ではなく**表記の不統一**である。** |
| OBP への影響 | 直接の誤りは生じない。⚠️ **ただし `CDX-135` の型（`classification` を読む matcher／section 型メニュー）が導入された瞬間、同一ワインの 2 ヴィンテージが別キュヴェに分裂する。** |
| 推奨解決策（**実行しない**） | 両レコードの `classification` を法令名称 `Nuits-Saint-Georges` に統一し、村名であることは別フィールドで表す。**同時に `name` を `Nuits-Saint-Georges "Les Poisets"` に改めるべき**（下の衝突 4 と併せて）。 |
| confidence | **high** |

**衝突 3 — `aging` が造り手の記述と月数・新樽比率の両方で食い違う**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-03` |
| 対象 canonical ID | `petitot-nsg-2020`（`aging: "14 months barrel (20% new oak)"`、`winemaking: "…14ヶ月樽熟成（新樽20%）。"`、`winemaking_en` も同じ） |
| なぜ衝突に見えるか | ✅ 造り手のキュヴェ・フィシュは **`élevage en fûts de chêne (10-15% de fûts neufs) pendant 12 mois`**。レンジ共通ページも **`Un élevage en fûts de chêne de 12 mois`**。 |
| evidence | ✅ ライブ `/fr/wines/7/nuits-saint-georges`（2026-08-08、md5 `8dfd75c505e5e1768f743b929a7b70e4`）／ ✅ ライブ `/fr/wine/description`（md5 `b9f05aded99540445ca10d1ad9a94785`）／ 📄 **2022-01-23 の同キュヴェ頁（md5 `caf8d0682735fcffddbad1954e9c96d3`）でも `12 mois` / `10-15%` で同一。**🔴 **「以前は 14 か月だった」という説明は成り立たない。** |
| OBP への影響 | 🔴 **`f213630434`（2020 / $180）について、ソムリエが樽熟の数字を**2 つとも間違えて**説明する。**`aging` は 2020 レコードにしか無いため、2022 側では欠落として現れる。 |
| 推奨解決策（**実行しない**） | `aging` を `12 months oak barrel (10–15% new)` に、`winemaking` / `winemaking_en` の該当句を同様に改める。**出所は造り手のキュヴェ・フィシュ。** |
| confidence | **high**（造り手の一次発信・4 年間不変） |

**衝突 4 — 生産者の所在とキュヴェ名**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-04` |
| 対象 canonical ID | `petitot-nsg-2022` / `petitot-nsg-2020`（`description`「ニュイ・サン・ジョルジュに拠点を置く小規模家族経営ドメーヌ」／ `description_en` `based in Nuits-Saint-Georges` ／ `name: "Nuits-Saint-Georges"`） |
| なぜ衝突に見えるか | 🏛 **INSEE/RNE の siège は `26 PLACE DE LA MAIRIE 21700 CORGOLOIN`（commune `21194`）で、Nuits-Saint-Georges ではない。**✅ 造り手も 🏢 BIVB も同じ Corgoloin 住所を掲げる。また ✅ **正式なキュヴェ名は `Nuits-Saint-Georges "Les Poisets"` であり、canonical の `name` に lieu-dit が無い。** |
| evidence | 🏛 SIREN `397929498` の全記録 ／ ✅ サイトフッターと `/fr/contacts` ／ 🏢 BIVB フィシュ `26, place de la Mairie 21700 CORGOLOIN` ／ ✅ `/fr/wines/7` の `Localisation : sud de la commune de Nuits-Saint-Georges, climat « Les Poisets »`（**畑が Nuits-Saint-Georges にある**とは書くが、**拠点が Nuits-Saint-Georges にある**とは書かない）。 |
| OBP への影響 | ⚠️ 中程度。ワインの産地としては誤りではないが、**生産者プロフィールとしては誤り**であり、同じ生産者に Côte de Nuits-Villages / Pommard / Aloxe-Corton 1er Cru を紐づけた瞬間に破綻する（それらは Nuits-Saint-Georges の畑ではない）。 |
| 推奨解決策（**実行しない**） | 生産者レベルの所在を `Corgoloin — Côte de Nuits` に改める。`subregion: "Nuits-Saint-Georges"` はキュヴェ単位の値として維持してよい。`name` を `Nuits-Saint-Georges "Les Poisets"` に改める。 |
| confidence | **high** |

**衝突 5 — `drinking_window` が造り手の助言と逆向き**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-05` |
| 対象 canonical ID | `petitot-nsg-2020`（`drinking_window: "Now–2030"`） |
| なぜ衝突に見えるか | ✅ **造り手の保存表（2026-08-08 実測）は 2020 を `Conserver`（寝かせる）と判定しており、`Boire`（飲む）でも `Conserver / Boire` でもない。**✅ フィシュは `4-5 ans après la mise en bouteilles, avec un potentiel de garde de plus de 10 ans`。12 か月樽熟から瓶詰めは 2021–22 年と推定され、飲み始めは 2026–27 年、ポテンシャル上限は 2032 年以降になる。 |
| evidence | ✅ `/fr/wine/vintages`（md5 `524a460fef35acd9ef77942649f0cbc4`。HTML の `title` 属性で `Conserver` / `Boire` / `Conserver / Boire` を機械的に判定）／ ✅ `/fr/wines/7`。📄 2021-12-02 の同表では 2020 欄が**空白**（未リリース）で、その後埋まったことも確認済み。 |
| OBP への影響 | 🔴 **下限（`Now`）はかろうじて成立するが、上限 2030 は造り手の見立てより 2 年以上短い。**「2030 までに飲んでください」は造り手の意図と食い違う。 |
| 推奨解決策（**実行しない**） | `drinking_window` を造り手基準（`2026–2032+`）に改めるか、**出所タグを付けて保持**。⚠️ **`petitot-nsg-2022` には `drinking_window` が無いので、2022 側は欠落として扱う。** |
| confidence | **medium-high**（瓶詰め年が造り手の層に無いため推定を 1 段含む） |

**衝突 6 — 2 レコードのフィールド充足が極端に非対称で、2022 側が事実上スタブ**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-PETITOT-06` |
| 対象 canonical ID | `petitot-nsg-2022` / `petitot-nsg-2020` |
| なぜ衝突に見えるか | 🔍 実測: `petitot-nsg-2020` にあって `petitot-nsg-2022` に無いフィールドは **`aging` / `dosage` / `drinking_window` / `obp_note` / `obp_note_en` / `points` / `tasting` / `tasting_en` / `winemaking` / `winemaking_en`**。`tags` も 2020 が 4 個、2022 が 1 個。`indicator` は 2020 が `#8b1a1a`、2022 が `#c9a84c` で**別色**。 |
| evidence | 🔍 canonical 実測。🔴 **両 OBP 行は同一価格 $180 の同一キュヴェであり、片方だけが obp_note・tasting・winemaking を持つ理由は存在しない。**✅ 造り手のキュヴェ・フィシュは**ヴィンテージ非依存**（同一 URL・同一本文が 2022 / 2024 / 2026 で不変）であり、**2020 に書けることは 2022 にも書ける。** |
| OBP への影響 | 🔴 **同じワインの 2 ヴィンテージが、フロアで**まったく違う情報量**で提示される。**`fbe737f3e7`（2022）は tasting も winemaking も持たない。⚠️ **さらに `indicator` 色が違うため、UI 上で別カテゴリのワインに見える可能性がある。** |
| 推奨解決策（**実行しない**） | 2022 レコードに、造り手のヴィンテージ非依存フィシュ由来の `winemaking` / `tasting` / `aging` / `serving_temp` を出所タグ付きで補い、`indicator` を統一する。🔴 **ただし `points`（89）は出所不明なので複製しない。** |
| confidence | **high**（内部実測のみで完結） |

**matcher 判定の評価（衝突ではないが記録）**

- 🔍 **両行の `exact` 1.0 は妥当である。** 🏛 登記でブルゴーニュの `Petitot` 名のブドウ栽培法人が**全国で 1 件しかない**ことを確認し（NAF `01.21Z` 全国検索 3 件のうちブルゴーニュは本件のみ）、🏢 BIVB の生産者ディレクトリにも `Petitot` のフィシュが 1 件しか無い。**`CDX-87`（曖昧一致に `exact` を刻む欠陥）の型には該当しない。**
- 🔍 **キュヴェ一致も妥当。** ドメーヌが造る Nuits-Saint-Georges は `Les Poisets` の 1 本のみで、メニューの `Nuits-Saint-Georges` が指すものに曖昧さは無い。
- 🔴🔴 **したがって本件は `CDX-146` の型の純粋な再現である —— 一致は正しく、confidence も正しく、その下にあるレコードの内容が誤っている。**`exact` 1.0 は「このレコードの中身が正しい」ことを一切保証しない。**matcher の信頼度は**同定**の信頼度であって**内容**の信頼度ではない。**

## Sources

**取得日: すべて 2026-08-08（JST 判定は `date` コマンドで実時刻取得）。キャッシュ: `research/producers/_sources/domaine-petitot/`**

| 層 | 経路 | 実測 | 対照 |
|---|---|---|---|
| 🏛 | **INSEE/RNE** `recherche-entreprises.api.gouv.fr/search?q=PETITOT&departement=21` | HTTP 200、`total_results: 99`（4 頁を全取得）。`rne_petitot_p1..p4.json` | **陽性**: 同 API `?q=397929498` が `EARL DOMAINE PETITOT JEAN ET FILS` を 1 件返す（`rne_397929498.json`、3,146 B）。**陰性**: NAF `11.02A`/`11.02B`/`46.34Z` × `PETITOT` は `total_results: 0` を返す仕様 |
| 🏛 | **INSEE/RNE（全国・ブドウ栽培）** `?q=PETITOT&activite_principale=01.21Z` | HTTP 200、`total_results: **3**`（本件・Saint-Estèphe・Esclottes）。**ブルゴーニュは 1 件のみ** | 上と相互対照 |
| 🏛 | **INSEE/RNE（`CDX-141` の再現）** `?q=319103453` | 一覧は `date_cessation: None`、個別レコードは **`date_fermeture: 2015-05-24`** | ✅ 造り手の `Jean PETITOT (1936-2015)` と独立一致 |
| 🏛 | **Agence Bio opendata** `opendata.agencebio.org/api/gouv/operateurs/?siret=39792949800012` | HTTP 200、**24 B**、`{"nbTotal":0,"items":[]}` | 🔴 **陽性対照はクエリ自身のパラメータで取った**: `?siret=48996079900018` → `nbTotal: 1`（`SUENEN PERSON`）。`CDX-137` / `D-2026-08-08-15` 準拠。⚠️ 本件は `nombre_etablissements: 1` なので siège/établissement 分岐は発生しない |
| 🏛 | **HVE annuaire（data.gouv.fr）** `annuaire-des-exploitations-hve-juin-2025.csv` | HTTP 200、**3,240,226 B**、md5 `19eb9c2c48978f71f08eee0b1898e5ae`。**Python で latin-1 明示 decode ＋ `csv.DictReader(delimiter=';')` で 25,329 行**（`CDX-98`。**`grep` していない**＝`CDX-78` 回避）。`PETITOT` は 1 件（`MONSIEUR PASCAL PETITOT / 54210 FERRIERES`・無関係）。Corgoloin は 2 件で Petitot 無し | 🔴 **陽性対照 `SAS T.P.A.`（BEAUNE・`Date de certification: 29/03/2024`・`Site internet: www.lOUIsjadot.com`）は在。`LEFLAIVE` は使っていない** |
| 🏛 | **INAO 製品ページ** `www.inao.gouv.fr/produit/nuits-saint-georges-rouge-22276` | HTTP 200、422,625 B。本文に `L'AOP Nuits-Saint-Georges englobe 41 lieux-dits … classés en premiers crus` | 🔴 **`CDX-145` を再現した**: `https://www.inao.gouv.fr/Espace-professionnel-et-outils/Rechercher-un-produit?text=…` は **HTTP 301 → 404 を 49,849 B の HTML で返す**。相対リンクの 404 が「重い正常頁」に見える |
| 🏛 | **INAO CDC（BO-Agri バンドル・製品ページ経由の live route）** `info.agriculture.gouv.fr/boagri/document_administratif-b1623bde-…/telechargement` | HTTP 200、**324,493 B**、`application/pdf`、16 頁、md5 `cafa9af8c3d87a3e99477c67b437e0ca`。**本文冒頭で `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « NUITS-SAINT-GEORGES »` と `homologué par l'arrêté du 24 décembre 2024` を確認**（`D-2026-08-08-03`） | 🔴 **in-document control（正規化後の出現数）**: `CAHIER DES CHARGES` 7 / `NUITS-SAINT-GEORGES` 25 / `PREMIER CRU` 16 / `PINOT NOIR` 3 → **抽出は生きている**。`POISET` = **0** |
| 🏛 | **INAO CDC（旧版・PNO 2010-09-20 版）** `extranet.inao.gouv.fr/fichier/PNOCDCNuitsSaintGeorges.pdf` | HTTP 200、**450,251 B**、`application/pdf`、md5 `83a37fb5c6dfe82b9b56fb64ab94e610`。`Version n°2.2 du 20/09/2010` | 🔴 **control `NUITS-SAINT-GEORGES` = 28（生きている）／ `POISET` = 0。2 版で結論一致** |
| 🏛 | **RDAP（Verisign）** `rdap.verisign.com/com/v1/domain/domaine-petitot.com` | HTTP 200、2,715 B。**registration `2009-04-13T09:27:30Z`**、expiration `2027-04-13`、last changed `2026-04-14`、registrar **IONOS SE** | ⚠️ **`.com` は GDPR で registrant が秘匿されており、`CDX-125`（registrant 住所と siège の一致）ルートは使えない。**登録が 17 年前で「最近すぎる」に該当しないことのみ確認 |
| 🏛 | **TTB COLA** `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（`PETITOT` / `DOMAINE PETITOT`） | 🔴 **2 クエリとも challenge。`PETITOT` 44,598 B / md5 `c5b0d61ddf6eb2804a8d4b54d38ab4d2`、`DOMAINE PETITOT` 46,156 B / md5 `f0ec4996e310b8254a977e69f16fa2ea`。**判別子で確認: **`Your support ID is:` = True**、`Please enter at least one search criterion.` = False、**結果テーブル `<tr>` = 0 本**。🔴 **「未取得」であって「未登録」ではない。**label 画像は取得していない（対象 0 件・`CDX-86` の 1 session 1 枚枠は未消費） | 🔴 **陽性対照: `https://www.ttb.gov/` → HTTP 200 / 118,519 B / md5 `10096c52947bbb06a1f638a222e68369`（ネットワーク・DNS は健全）** |
| 🏢 | **BIVB 生産者フィシュ** `bourgogne-wines.com/…/petitot-jean-et-fils-corgoloin-21700,2507,9363.html?args=…` | HTTP 200、**90,124 B**、md5 `85d349c80a71025288b522082e2cb1fb`。🔴 **本ドシエで最も重要な機関層 —— サイトのドメインはここからしか出てこない。** 住所 `26, place de la Mairie 21700 CORGOLOIN` ／ 連絡先 `Petitot Nathalie et Hervé` ／ 電話 `03 80 62 98 21` ／ **outbound `https://www.domaine-petitot.com`** ／ 生産 appellation 9 種（`NUITS-SAINT-GEORGES (wine red)` は**無印**、`ALOXE-CORTON 1ER CRU - La Coutière` のみ 1er cru 表記） ／ `9 ha` ／ `"lutte raisonnée"` | ⚠️ **フィシュ本文に `An automatic translator is used for this page` と明記。英文は機械翻訳であり、文言の細部を引用しない。**`robots.txt` は `/search/` 等を Disallow するが**このパスは許可**されている |
| ✅ | **ライブサイト** `www.domaine-petitot.com`（`robots.txt`: HTTP 200 / **24 B** / `User-agent: *` ＋ `Disallow:`（空）＝ **全面許可**） | 🔴 **`/` は HTTP 500（1,458 B・md5 `39e39bf53ee39d57649ffced31c59524`・Laravel の `Whoops, looks like something went wrong.`）。`/fr` 200 / 41,592 B、`/en` 200 / 37,651 B、`/fr/domaine` 200 / 35,644 B、`/fr/wines` 200 / 29,022 B、`/fr/wines/7/nuits-saint-georges` 200 / 27,138 B、`/fr/wine/vintages` 200 / 71,538 B、`/fr/wine/description` 200 / 23,774 B、`/fr/wine/sellers` 200 / 25,817 B、`/fr/news` 200 / 31,700 B、`/fr/contacts` 200 / 24,383 B、`/fr/terms` 200 / 25,177 B** | 🔴 **陰性対照: `/zzz-nonexistent-xyz123` → HTTP 404 / 1,482 B。500(1,458 B) と 404(1,482 B) は別 body ＝ ルートの 500 はアプリ例外であってルーティング不在ではない** |
| ✅ | **mentions légales** `/fr/terms` | `Le directeur de la publication est Monsieur Hervé PETITOT.` ／ 制作 `Société Gaetan Delbart`（Lille） ／ ホスティング `1&1 Internet SARL`（Sarreguemines）。⚠️ **SIRET の記載は無い** | — |
| 📄 | **Internet Archive CDX** `web.archive.org/cdx/search/cdx?url=domaine-petitot.com&matchType=domain&collapse=urlkey&limit=2000` | HTTP 200、22,629 B、**194 ユニーク URL**（200: 168 / 404: 25 / 301: 1）。root のみ（`matchType=exact`）は **51 捕捉**、`2010-06-03` → `2025-03-15` | 🔴 **陰性対照兼罠の証拠: root の `20230726215949` capture が `statuscode 500` / `length 1458` / digest `KZTFFWBLMORI5P5ZDXMEZAMSHXCOC3FG`、`20250315034102` も**同一 digest**。ライブと同じ壊れ方が 3 年続いている** |
| 📄 | **Archive 本文（キュヴェ頁・変化の測定）** `web.archive.org/web/20220123213847id_/…/fr/wines/7/nuits-saint-georges` | HTTP 200、26,790 B、md5 `caf8d0682735fcffddbad1954e9c96d3`。**醸造記述はライブと 1 字も違わない。**変わったのは `Age de la vigne` のみ（`50 ans` → `55 ans`）。⚠️ フッターのメールが `domaine-petitot@wanadoo.fr`（現行は `domaine.petitot@wanadoo.fr`） | **対照**: `/en/wines/7/…` の 2024-07-12 版（26,418 B）は `Age de la vigne: 55 ans`。**3 点（2022 / 2024 / 2026）で挟み込み済み** |
| 📄 | **Archive 本文（保存表・リリース時期の挟み込み）** `…/20211202094243id_/…/fr/wine/vintages` | HTTP 200、73,585 B。**2021-12-02 時点で `Les Poisets` の 2020 欄は空白**（当時は 2001–2020 の 20 列） | ✅ **ライブ（2005–2023 の 19 列）では 2020 = `Conserver`、2022 = `Conserver`。両ヴィンテージのリリースを時系列で挟んだ** |
| 📄 | **Archive 本文（`/fr/domaine` の凍結の証明）** `…/20211202095507id_/…/fr/domaine` | HTTP 200、35,644 B、md5 `95952cd9468eaafa3ff78b5dbfff8b07`。**抽出テキストはライブと完全一致（両方 4,004 字）** | 🔴 **`lutte raisonnée depuis plus de 15 ans` / `8,60 ha` / 家族史はすべてこの凍結した頁の文。`CDX-140` の型** |
| 🏛 | **Concours Général Agricole 公式 palmarès** `palmares.concours-general-agricole.fr/vins?q=petitot` | ⚠️ **本文が取れない。HTTP 200 / 2,544 B の空 Nuxt SPA（`<div id="__cgamain">` に loading スピナーのみ）。`PETITOT` 出現 0。**🔴 **`/robots.txt` すら同じ SPA HTML を 200 で返す（robots.txt が robots.txt でない）** | 🔴 **したがって金メダルの 🏛 裏取りは失敗。`CDX-106` の型（200 は空 SPA も返す）。造り手の自己申告に留める** |

**辞退した URL: 0 本。失われたものも 0。**
`domaine-petitot.com` の `robots.txt` は `Disallow:` が空（全面許可・24 B）。`/fr/terms`（mentions légales）は制作・出版責任者・ホスティングを記すのみで、**自動取得も引用も禁じていない**。`bourgogne-wines.com` の `robots.txt` は `/search/`・`/gallery_files/…`・`/espace-prive/` 等を Disallow するが、**取得した生産者フィシュのパスは対象外**であり、検索経由で到達した。`web.archive.org`・`info.agriculture.gouv.fr`・`extranet.inao.gouv.fr`・`opendata.agencebio.org`・`recherche-entreprises.api.gouv.fr`・`static.data.gouv.fr` はいずれも制限に抵触しない。
🔴 **`CDX-45` の判断が必要になる場面は本件では発生しなかった。ToS が造り手の声を奪った量はゼロである。**

**🔴 サイト真正性ゲート（`D-2026-08-05-09`・最低 2 つ必要）— 3 つ通過**

- ✅ **通過①（機関の指名）**: 🏢 **BIVB の生産者フィシュ本文が `https://www.domaine-petitot.com` を outbound link として掲げている。**ドメインは推測ではなく機関発行者から与えられた。
- ✅ **通過②（住所一致）**: サイトのフッターと `/fr/contacts` の `26 place de la mairie 21700 CORGOLOIN` が 🏛 INSEE/RNE の siège `26 PLACE DE LA MAIRIE 21700 CORGOLOIN` と**文字列一致**。⚠️ **SIRET はサイトに無いため 14 桁一致という厳密形は取れていない。**
- ✅ **通過③（人物一致）**: mentions légales の `directeur de la publication` = **`Monsieur Hervé PETITOT`** が 🏛 登記の唯一の gérant `PETITOT HERVE ANDRE LOUIS`（生 1967-09）と一致。✅ サイトの家族史が記す `Hervé PETITOT (1967)` とも一致。
- 🔴 **`CDX-93` の偽サイト痕跡は無し**: RDAP 登録は 2009-04-13（17 年前）、`lovable-uploads/` 無し、AI 生成に典型的な均質テンプレート無し、📄 Archive に 2010 年からの連続捕捉があり、旧 PHP サイト（`domaine-viticole-21-corgoloin.html` 等）からの実際の移行が追える。

## Confidence

- `reached_70`: **true**
- `estimated_completeness`: **87%**
- `confidence`: **high**

| 節 | 完成度 | 根拠の厚み |
|---|---|---|
| Identity | 92% | 🏛 登記（全国の同名ブドウ栽培法人を全数確認）＋🏢 BIVB ＋✅ 自称の 3 系統一致。❓ 生産者区分のみ欠落 |
| Overview | 90% | ✅ 造り手の一次発信＋🏢 BIVB |
| History | 88% | ✅ 5 世代の年代記。🔴 `Jean PETITOT (1936-2015)` が 🏛 `date_fermeture 2015-05-24` と独立一致。⚠️ 頁が凍結している点を明記 |
| Location | 88% | 🏛 座標・commune コードまで確定。区画は `Les Poisets` の 0.97 ha が実測。⚠️ 面積が造り手 8.60 ha / BIVB 9 ha で割れる |
| **Farming** | **80%** | ✅ 造り手の明言（`lutte raisonnée`・griffage/labour）＋🏛 **3 登記すべてで陰性、うち 2 つは陽性対照つき**。❓ 認証が無いため「機関による裏づけ」は原理的に存在しない。⚠️ 文言が 2018 年で凍結 |
| Winemaking | 88% | ✅ キュヴェ固有の élaboration 全文（除梗率・マセラシオン日数・ピジャージュ／ルモンタージュの切替・搾り出し日・重力樽詰め・樽月数・新樽比率）。❓ MLF・SO2・濾過は完全に沈黙 |
| Style | 72% | ✅ 造り手自身の官能記述・提供温度・飲み頃。第三者評価は不採用 |
| **Important Cuvées（OBP 紐付け）** | **92%** | 🔴 **両 OBP 行が造り手の保存表に直接対応（両方 `Conserver`）。2020 は造り手公表の CGA 金メダル年。**🏛 法令で村名 AOC を確定。❓ 瓶詰め年・生産本数は非公開 |
| Staff Notes | 90% | 芯 3 点＋⚠️ 10 項目、すべて一次根拠付き |
| Canonical Conflict | 95% | 6 件を 6 項目で escalate。**解決していない** |

## Open Questions

1. 🔴 **2022 年ヴィンテージについて、造り手の一次発信は保存表の 1 マス（`Conserver`）しかない。** ニュース欄は Concours Général Agricole 2023（2020 年もの）で更新が止まり、📄 Archive の最終捕捉も 2024-12-08。**2022 の収穫状況・瓶詰め時期・生産量について造り手が語った記録はどの層にも無い。**OBP に $180 で載っている以上リリース済みだが、**それ以上は言えない。**
2. 🔴 **トップページが 3 年以上 500 を返し続けている理由は不明。** 下位パスが全て健全なので DNS・ホスティング・証明書の問題ではなく、ルートのルート（言語判定リダイレクト）だけが例外を投げていると推測されるが、**外部からは確定できない。**⚠️ **これは「サイトが放置されている」証拠ではない —— 樹齢の数値は 2022→2024 で更新されている。**
3. ❓ **`Nuits-Saint-Georges「Les Poisets」` を取得・植樹した年が不明。** 家族史の年表は 2004 年（Pommard・Aloxe-Corton）と 2008 年（Savigny）を明記するが、Nuits-Saint-Georges には触れない。✅ 保存表は 2001 年から連続しているので**少なくとも 2001 年収穫以降**とだけ言える。樹齢 55 年（2026 年時点）＝ 1971 年前後の植樹だが、**植樹年と取得年は別の話。**
4. ❓ **耕作面積が 8.60 ha（✅ 造り手）か 9 ha（🏢 BIVB）か。** どちらの記述も更新日を持たない。造り手の頁は 2021 年以降凍結、BIVB フィシュも更新日不明。**決着しない。**
5. ❓ **生産者区分（récoltant / négociant）と CIVB 相当の職業番号。** 🏢 BIVB は `Viticulteur` の 1 語のみ（同じ Corgoloin の他生産者には `Négociant Viticulteur` と併記されるので、この欄には識別力がある）。🏛 TTB COLA は challenge で落ちた。**次バッチで COLA を再試行する価値がある**（session-scoped）。
6. ❓ **Concours Général Agricole 2023 の金メダルを 🏛 公式 palmarès で確認できていない。** `palmares.concours-general-agricole.fr` は本文が空の Nuxt SPA で、`robots.txt` すら SPA を返す。**造り手の自己申告のまま据え置く。**
7. ❓ **`Pierre-Étienne Petitot`(SIREN 488779380) と indivision `PETITOT MICHÈLE, HERVÉ, PIERRE-ETIENNE`(SIREN 838261444) が EARL とどう関係するか。** 姓・コミューン・NAF 68.20B（不動産賃貸）までは 🏛 で確定するが、**畑の所有・賃貸関係を述べる一次資料に到達していない。**✅ 家族史は Hervé の兄弟に言及しない。**推測しない。**
8. ❓ **キュヴェ頁に埋め込まれた `wine-contests` の `contest-year: 2024` が何のコンクールを指すか。** ロゴが既定のプレースホルダ画像（`default_imgAppellation.JPG`）で、コンクール名が入っていない。**「2024 年に何かに入賞した」とは言えない。**
