# Domaine Marc Roy

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Marc Roy"` を持つレコードは実測 1 件**（`marc-roy-la-justice-2022`）。**全文字列走査（レコード全体を JSON 化して `marc roy` を検索）でも同じ 1 件**であり、他生産者への分散は無い。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔴 **本書の中心は `exact` / `1.0` 行の 2 軸監査である。結論を先に置く —— JOIN は正しい。CONTENT は正しくない。**接合先レコードは実質 15 フィールドの骨組みで `grapes` も `description` も持たず、**かつ唯一の実質的な地理主張 `subregion: "Gevrey-Chambertin Premier Cru"` が AOC の cahier des charges に反証される。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** —— 🔴 **本書では空である**（後述 手順 0-b） ／ `📄` Archive 復元版 —— 🔴 **同じく空** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・INAO cahier des charges・INAO produit ページ本文・Agence Bio opendata・HVE annuaire (data.gouv)・TTB COLA） ／ `🏢` **機関発行者**（Demeter France・Biodyvin） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:d38b8559f6` | `FRANCE \| RED > BURGUNDY` | `'La Justice,' Gevrey-Chambertin` | 2022 | $430 | `exact` 1.0（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔍 intake の `proposed_canonical_producer` は **`"Domaine Marc Roy"` が実際に入っている**（本バッチ 26 件中 11 件で `null` という既知欠陥の側ではない）。`_parts.label` は `"La Justice"`、`_parts.appellation` は `"gevrey chambertin"`、`_parts.rank` は **`null`**。
> 🔴 `proposed_canonical_cuvee_id`（`cuvee:domaine-marc-roy-la-justice`）は **join key に使っていない**。レコードは自分で走査して解決した。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`prefix` + `/*` は使わない）**
>
> 🔴 **本生産者には採用できるドメインが 1 つも無い。**以下は**推測ドメインを「プローブとして」当てた記録であり、いずれも採用していない**（`CDX-93`・ドメイン推測は 0/40）。プローブは仕事を順序づけるためのものであって、仕事を拒否するためのものではない（`D-2026-08-08-14`/`-18`）。
>
> | 候補ドメイン | CDX ユニーク URL（`collapse=urlkey`・`limit=50000`） | RDAP | DNS NS |
> |---|---|---|---|
> | `domainemarcroy.com` | **0** | **404** | 無し（NXDOMAIN） |
> | `domainemarcroy.fr` | **0** | **404**（`NOT_FOUND_DOMAIN_NAME_WITH_NAME`） | 無し |
> | `marcroy.fr` | **0** | **404** | 無し |
> | `domaine-marc-roy.fr` | **0** | **404** | 無し |
> | `domaine-marc-roy.com` | **0** | **404** | 無し |
> | 🏛 **CDX 陽性対照** `inao.gouv.fr` | 行が返る（最古 `20031130112734`） | — | — |
> | 🏛 **RDAP 陽性対照** `rdap.org/domain/inao.gouv.fr` | — | **200** | — |
>
> ✅ **陽性対照が両系統とも生きた状態で、5 候補すべてが 3 系統（CDX 0 行・RDAP 404・NXDOMAIN）で同時に否定された。**⚠️ これは「Domaine Marc Roy に web サイトが無い」証明**ではない**。証明しているのは**この 5 文字列が該当しない**ことだけである。
> 🔴 **`limit` 切り詰め（`CDX-176` 系）の判定**: 返り値 0 は `limit=50000` と一致しないため、切り詰めではない。
> 辞退した URL（`CDX-45`）: **0 本。**取得を辞退した対象そのものが存在しないため、**`CDX-45` の実測コストは本行では $0**（ただしこれは「制限が無かった」ではなく「対象が無かった」ことによる $0 であり、`CDX-45` の裁定材料としては情報量が無い）。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 🔴🔴 許された 3 経路が 1 つも閉じなかった**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 **機関の外部リンク** | Demeter France 会員 sitemap（993 件）・Biodyvin 会員一覧・HVE annuaire（25,329 行、`Site internet` 列あり）・INAO produit ページ —— **いずれにも本経営体の項目が無く、したがって外部リンクも無い。**INAO は事業者を列挙しない。 | ❌ 閉じない |
> | ② 📄 **公式フィシュ本文のメールドメイン** | 上記のとおり公式フィシュ自体が存在しない。 | ❌ 閉じない |
> | ③ 🏛 **RDAP registrant / 印字 SIRET・TVA との一致** | 照合すべきページが存在しない。🔴 **`CDX-185` の双方向チェック（RDAP registrant が web 代理店 ／ 印字 SIRET が代理店のもの）は、いずれも適用対象が無い。** | ❌ 閉じない |
>
> 🔴🔴 **結論: 本書には `✅`（造り手の署名層）と `📄`（その Archive 復元版）が 1 行も存在しない。**本文中に `✅` は一度も現れない。
> 🔴 **したがって本書は「造り手が沈黙している」型の薄いドシエであり、ブリーフの規定どおり ⚠️ must-not-say リストが本書で最も重要なセクションである。**
> ⚠️ **web 検索で返ったものは全て小売・輸入元・ブログ（`wine.com` / `cellartracker.com` / `winehog.org` / `burgundy-report.com` / `alliancewine.com` / `merchantofwine.com` / `ggmerchants.com` / `stationplazawine.com` / `grandwinecellar.com`）であり、禁止条項 2 により事実の出典として一切採用していない。**これらが述べる「4 ha」「4 代目」「2003 年就任」「樹齢 100 年超」「Marsannay blanc」等は**本書のどこにも書かない**（→ §Staff Notes ⚠️）。
> 🔴 **捏造 AI「公式サイト」は薄い造り手ほど危険である（本件はまさにその型）。本書は候補ドメインを 1 つも採用していない。**

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Marc Roy` ／ `'La Justice,' Gevrey-Chambertin` ／ 2022 ／ $430 | 🔍 OBP |
| canonical `producer` | `Domaine Marc Roy` | 🔍 |
| 法人（登記名） | **`DOMAINE MARC ROY`** | 🏛 |
| 法形態 | **SAS**（`nature_juridique` `5710`） | 🏛 |
| SIREN ／ siège SIRET | **`483298337`** ／ **`48329833700013`** | 🏛 |
| 登記住所 | **8 AVENUE DE LA GARE, 21220 GEVREY-CHAMBERTIN**（commune INSEE **`21295`**） | 🏛 |
| NAF | **`01.21Z`（Culture de la vigne）** ／ NAF2025 `01.21Y` | 🏛 |
| 設立 ／ 活動開始 | **2005-06-01** ／ **2008-01-01** | 🏛 |
| 状態 | **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| 事業所数 | **1（開設 1・過去も 1）** → 🔴 **siège drift は起きていない**（`CDX` 既知の SIRET join 破断の型に該当しない） | 🏛 |
| 代表者 | **ROY Alexandrine Sylvie（1980 年 6 月生）／ `Président de SAS`**（RNE 更新 2024-05-18 時点、唯一の登録 dirigeant） | 🏛 |
| 前身法人 | **`ROY ANDRE ET MARC`** SIREN **`778221432`**・NAF `01.1G`・同じ avenue de la Gare・**`date_fermeture` 2005-05-31 ／ 状態 `C`** | 🏛 |
| 関連法人 | **`SC DMR`** SIREN **`922311048`**・NAF `64.20Z`（持株）・**同一住所**・**設立 2022-12-03**・gérant ROY Alexandrine | 🏛 |

**Aliases**
- 🔍 `Marc Roy`（OBP メニュー印字）
- 🏛 `MARC ROY`（TTB COLA の `Brand Name`、12 件すべて）
- 🔴🔴 **`Roy` を alias にも正規化キーにもしてはならない。**`Roy` は極めて一般的なフランス人姓であり、かつ普通名詞（王）である。実測: canonical で `producer` に部分文字列 `roy` を含むレコードは **16 件・6 生産者文字列**（`Domaine Leroy` / `Maison Leroy` / `Rémi Leroy` / `Geoffroy` / `René Geoffroy` / `Domaine Marc Roy`）。**単語境界 `\broy\b` に落とすと 1 件（本生産者のみ）**になる。HVE 登録簿でも `\broy\b` は **24 行**にヒットし、うち本経営体は **0 行**、`AVENUE BARON LE ROY`（Châteauneuf-du-Pape の街路名）や `RUE DU PRÉ DU ROY`（園芸業者）まで拾う。
- ❌ **`Domaine Marc Roy` ≠ `Domaine Leroy` ≠ `Maison Leroy` ≠ `Rémi Leroy` ≠ `Georges Roy et Fils`（Chorey-lès-Beaune, HVE 登録）。**同じ OBP メニューに `Leroy` の Fixin 2009（`obp-beverage-2026-08:f92114c5cf`・$1,600）が別行として載っている。**フロアでの取り違えは実在するリスクである。**

### 🔴 何をどの軸で排除したか（`Roy` の同名衝突）

| 実体 | 軸 | 判定 |
|---|---|---|
| `DOMAINE MARC ROY` SIREN `483298337` | commune `21295` ＋ NAF `01.21Z` ＋ 登記名の完全一致 | ✅ **採用** |
| `MARC ROY` SIREN `408276566`（personne physique・dirigeant ROY Marc・**同一住所**） | **NAF `68.20B`（不動産賃貸）。**🔴 ブリーフの訂正 1 に従い **NAF 単独では排除していない**: Agence Bio に当該 SIRET の登録が無く（後述）、生産コードも Ecocert 活動文字列も存在せず、同一住所に `01.21Z` の実体が別途存在する。**3 軸で排除。** | ❌ 生産主体ではない |
| `ROY ANDRE ET MARC` SIREN `778221432` | 同一街路・旧 NAF `01.1G`（葡萄栽培）だが **2005-05-31 閉鎖** | 🕰 **前身**（2022 年の主体ではない） |
| `SC DMR` SIREN `922311048` | 同一住所・**`64.20Z`（持株会社）**・2022-12-03 設立 | 🏗 **持株**（葡萄栽培主体ではない） |
| `MARC SANCHEZ` `448541185` / `MARC SANCHEZ PHOTOGRAPHE` `448514729` | `q=marc roy` のトークン検索が拾った Côte-d'Or の写真業者 | ❌ 無関係 |
| Agence Bio `nom=marc roy` の 3 件 | commune が **ROYE / CAGNONCLES / FEUILLA**（`LEROY MARC` の養蜂業者を含む） | ❌ 無関係 |

🔴 **`recherche-entreprises` の陰性対照**: `code_commune=99999` は**エラー無しで `total_results: 0`** を返した。ブリーフの警告を本セッションで再現。**したがって 0 は facet が実在することを確かめてからしか読まない。**

---

## Overview

🏛 **Domaine Marc Roy は、Côte-d'Or 県 Gevrey-Chambertin（INSEE `21295`）の 8 avenue de la Gare に登記された、葡萄栽培（NAF `01.21Z`）を主活動とする SAS である。**法人としては 2005-06-01 設立で、同じ街路にあった前身 `ROY ANDRE ET MARC`（SIREN `778221432`）が **2005-05-31 に閉鎖された翌日**に成立している —— 登記上は途切れの無い承継である。登記上の唯一の代表者は **Alexandrine Sylvie Roy（1980 年生）**、資格は `Président de SAS`。

🏛 **生産の幅は、造り手自身の刊行物ではなく米国 TTB の COLA 登録簿からしか観測できない。**銘柄 `MARC ROY` で **12 件**の承認があり、`Fanciful Name` として **`LA JUSTICE`・`CLOS PRIEUR`・`CUVÉE ALEXANDRINE`・`LES CHAMPS PERDRIX`・`VIEILLES VIGNES`** が現れる。**うち `LES CHAMPS PERDRIX` のみ `TABLE WHITE WINE`** で、残りは全て `TABLE RED WINE`。

⚠️ **それ以外に、この造り手が自分の言葉で述べたものを本調査は 1 行も回収できなかった。**公式サイト・公式 PDF・機関フィシュのいずれも存在を確認できていない（手順 0 / 0-b）。**したがって本書の Overview はここで止まる。埋めない。**

---

## History

🏛 **登記から言えることのみ:**
- **1900-01-01 登記日付 / 2005-05-31 閉鎖** —— `ROY ANDRE ET MARC`（SIREN `778221432`、NAF `01.1G`、AV DE LA GARE 21220 Gevrey-Chambertin）。⚠️ `date_creation` の `1900-01-01` は SIRENE における**古い実体の既定値であり、創業年ではない。**創業年としては引用できない。
- **2005-06-01** —— `DOMAINE MARC ROY`（SIREN `483298337`）設立。**活動開始は 2008-01-01** と登記されている（設立日と活動開始日が 2 年半ずれている理由は登記からは読めない → ❓）。
- **2022-12-03** —— `SC DMR`（SIREN `922311048`、`64.20Z`）が**同一住所**に設立。🔴 **これは OBP 行の 2022 ヴィンテージの収穫後にあたる。**⚠️ **持株会社の設立が 2022 年の醸造主体を変えたか否かは登記から判定できない。**`DOMAINE MARC ROY` は 2005 年から現在まで一貫して `A`（活動中）であり、**2022 年を通じて存続していた** —— この点だけは確定する。

⚠️ **世代数・家族史・就任年は、公的登記にも法令にも無い。**小売プロースにはあるが採用しない（→ §Staff Notes ⚠️）。

---

## Location

🏛 **AOC Gevrey-Chambertin の地理的枠（cahier des charges 第 I 章 IV 1°、本文引用）:**
> 「La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire des communes suivantes du département de la Côte-d'Or : Brochon et Gevrey-Chambertin.」

すなわち **AOC の地理的範囲は Côte-d'Or 県の 2 コミューン（Brochon と Gevrey-Chambertin）のみ**である。

🏛 **色: 第 I 章 III** ——「L'appellation d'origine contrôlée « Gevrey-Chambertin » est réservée aux vins **tranquilles rouges**.」**赤の静止ワインのみ。**

🏛 **経営体の所在**: 8 avenue de la Gare, 21220 Gevrey-Chambertin（SIRENE 座標 `47.229158185, 4.9820557539`）。**前身法人の登記座標は `47.229752943, 4.9912685248`** と僅かに異なるが、街路名は同一（`AV DE LA GARE` / `AVENUE DE LA GARE`）。

❓ **`La Justice` の区画が Gevrey-Chambertin 側にあるか Brochon 側にあるかは、cahier des charges に記載が無い**（後述のとおり lieu-dit 名が本文に一度も現れない）。**推測しない。**

---

### 🔴 `La Justice` の格付 —— 法令による clause-by-clause 検証

### 参照した文書と、それが本当に求めた appellation か

🔴🔴 **INAO の「cahier des charges」リンクが別 AOC を配信していた実測があるため、開いた文書の同一性を先に検証した。**

| 検証 | 実測 |
|---|---|
| URL | `https://extranet.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf`（**`www.inao.gouv.fr/fichier/…` は 404 / 49,813 B / `text/html`** —— ホストを間違えると HTML が返る） |
| 取得 | **HTTP 200 ／ 452,802 B ／ `application/pdf` ／ 14 ページ** |
| ⚠️ **MIME 陰性対照** | `extranet.inao.gouv.fr/fichier/ZZZNOTAFILE12345.pdf` → **200 / 6,896 B / `text/html;charset=UTF-8`**。**ステータスもサイズも判別子にならず、MIME だけが判別する**（ブリーフの警告を本セッションで再現） |
| 文書頭の appellation 名 | **`CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « GEVREY-CHAMBERTIN »`** ✅ 求めた appellation と一致 |
| 出現回数 | `Gevrey-Chambertin` **22 回**（生）／ 正規化後 **24 回** ✅ |
| 🔴 **文書の性格** | **PNO（国内異議手続）草案。**`Version n° 2.2 du 20/10/2010`、本文に `AVERTISSEMENT ... ne saurait préjuger de la rédaction finale`。**法令そのものではない。** |

🏛 **ホモロゲーションの法令は、INAO の produit ページ本文が名指ししている**（ブリーフの訂正 2 が言う「PDF は PNO だけでも、ページ本文に décret/JORF/BO の引用がある」型に該当）:
> **`Décret n°2011-1381 du 25 octobre 2011 relatif à l'appellation d'origine contrôlée Gevrey-Chambertin - JORF n°0251 du 28 octobre 2011 page 18201 texte n°32`**（併記: `BO 44 du 4 novembre 2011`）

✅ **本書は「PNO を法として引用する」ことを避け、①効力を持つ法令として `décret n° 2011-1381` を名指しし、②PNO からは条項の構造と非数値の文言のみを読み、③数値は一切引用しない。**

### 🔴 抽出の偽ゼロ対照（3 原因すべてを振った）

| 文字列 | 生の出現数 |
|---|---|
| `Gevrey-Chambertin`（陽性対照） | **22** |
| `Gevrey -Chambertin`（ハイフン折返し型） | 0 |
| `Côte-d'Or`（U+0027 アポストロフィ） | **0** |
| `Côte-d’Or`（**U+2019**） | **2** |
| `Côte -d’Or` | 0 |
| 文書内 U+2019 / U+0027 | **313 / 42** |
| `Justice` ／ `JUSTICE` ／ `justice` | **0 / 0 / 0** |
| 正規化（ダイアクリティカル除去・アポストロフィ統一・ハイフン/空白畳み）後の `justice` | **0** |
| 同じく正規化後の `gevrey chambertin` ／ `premier cru` | **24 ／ 15** |

🔴 **`Côte-d'Or` の U+0027 = 0 / U+2019 = 2 を本セッションで再現した** —— ブリーフの (c) 原因は生きている。
✅ **しかし `La Justice` にはハイフンもダイアクリティカルもアポストロフィも含まれないため、3 原因のいずれも適用され得ない。**陽性対照が 22 で生きている以上、**この 0 は真のゼロである。**

### 条項ごとの判定

**① 🏛 第 I 章 II（Dénominations géographiques et mentions complémentaires）**
> 「Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine **ou** de la mention « premier cru » **ou de l'un et de l'autre** ...」

✅ **「climat 名を付す」ことと「premier cru を名乗る」ことは法令上 分離可能な 2 つの補足である。**したがって *Gevrey-Chambertin « La Justice »* は、premier cru を名乗らずとも成立しうる表示形式である。

**② 🏛 第 I 章 IV 2° b）—— premier cru に格付された climat の一覧**
本文は「La liste des climats classés en premier cru figure dans le tableau ci-dessous」と述べ、表を掲げる。**実測で列挙された climat 名は 26**:
`La Bossière` / `La Romanée` / `Poissenot` / `Estournelles-Saint-Jacques` / `Clos des Varoilles` / `Lavaut Saint-Jacques` / `Les Cazetiers` / `Clos du Chapitre` / `Clos Saint-Jacques` / `Champeaux` / `Petits Cazetiers` / `Combe au Moine` / `Les Goulots` / `Aux Combottes` / `Bel Air` / `Cherbaudes` / `Petite Chapelle` / `En Ergot` / `Clos Prieur` / `La Perrière` / `Au Closeau` / `Issarts` / `Les Corbeaux` / `Craipillot` / `Fonteny` / `Champonnet`

🔴🔴 **`La Justice` はこの表に無い。**（表の直読と、上記の対照付き 0 件走査の**両方**で一致。）
🔍 **副次的な確認**: `Clos Prieur` は表に在る —— そして TTB COLA は同じ造り手の `CLOS PRIEUR` を 3 回承認している。**同一造り手が premier cru の climat 名と `La Justice` を別銘柄として登録している**ことは、両者が同格でないことと整合する。

**③ 🏛 第 I 章 XII 2°（Règles de présentation et étiquetage・Dispositions particulières）—— ラベルに何を刷ってよいか**
> premier cru 区画の酒について:「lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation et imprimé en caractères dont les dimensions ... ne devront pas dépasser **celles de l'appellation**.」
> **その他の区画の酒について**:「Pour les vins issus des **autres parcelles**, lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation et imprimé en caractères dont les dimensions ... ne devront pas dépasser **la moitié de celles de l'appellation**.」

✅ **これが「ラベルに何を刷ってよいか」の法令上の答えである。**村名級区画であっても **climat / lieu-dit 名を刷ってよい。**ただし **(i) 必ず appellation 名の**後ろ**に置き、(ii) 文字の縦横寸法は appellation 名の**半分を超えてはならない**。（premier cru の場合は「同寸まで」であり、**半分の制約は村名級だけに掛かる**。）

🔴 **結論: `La Justice` は AOC Gevrey-Chambertin の premier cru climat ではない。村名級 AOC に lieu-dit 名を併記した表示である。**

---

## Farming

🔴🔴 **本節で言えることは「登録簿に無い」だけであり、「どう栽培しているか」は一切不明である。**造り手の署名層が存在しないため、栽培に関する陳述は 1 行も回収できていない。**すべての照会は 2022 ヴィンテージに対して日付を確認した。**

### 🏛 Agence Bio（有機）

| 照会 | nbTotal | 備考 |
|---|---|---|
| **facet 実在の陽性対照** `siret=75164679500011` | **1** | 返却された `siret` が要求値と一致（`SARL ARLAUD`、numeroBio 126121）→ **`siret` は実在する facet である** |
| **陰性対照** `siret=99999999999999` | **0** | ⚠️ `00000000000000` は実在事業者 2 件を返すため使っていない |
| `siret=48329833700013`（**現法人 siège**） | **0** | |
| `siret=77822143200017`（**前身法人**） | **0** | 🔴 旧 SIRET でも照会した |
| `siret=92231104800016`（**SC DMR**） | **0** | |
| `nom=marc roy` | 3 | commune が ROYE / CAGNONCLES / FEUILLA。**いずれも無関係**（`siret` を突合して確認） |

✅ **facet が実在し、陰性対照が 0 を返し、3 つの SIRET すべてで 0。かつ事業所は設立以来 1 件のみで siège drift が無い。**→ 🏛 **Agence Bio に有機事業者としての登録は無い。**
🔴 **`recherche-entreprises` の `est_bio: false` は根拠に使っていない**（失効した認証も `false` を返すため）。上の判定は Agence Bio 側の実測のみに拠る。

🔴🔴 **本セッションで新たに測定した欠陥**: Agence Bio の **`codePostal` は偽 facet** である。`?codePostal=21220` は **`nbTotal: 137025`** —— 全コーパスを返した（先頭は `0000`・`1`・`SNC LIDL` 等、Gevrey とも 21220 とも無関係）。**未証明の facet の count も 0 も信じないという規則が、本件でも成立した。**

### 🏢 Demeter France（ビオディナミ）

- `https://www.demeter.fr/adherents-sitemap.xml` —— **993 会員**。
- ✅ **陽性対照 5 件すべて通過**（`chapoutier` / `pontet-canet` / `huet` / `rossignol-trapet` / `pommard` が slug 内に存在）。
- ✅ **陰性対照** `/adherents/zzz-not-a-member-xyz/` → **404**。
- 🔴 **ブランド名だけでなく登記社名でも探した**（Demeter は SIRENE の raison sociale で slug を作るため）: `roy` → **3 件**（`leroy-benedicte` / `yohann-leroyer` / `s-a-r-l-ruppert-leroy` —— いずれも別実体）、`marc` → 6 件（`s-a-s-jean-marc-brocard` / `scea-tempe-marc` / `e-a-r-l-domaine-marcel-couturier` / `e-a-r-l-marcel-deiss` / `s-c-e-a-domaine-marc-delienne` / `sarl-domaine-marc-rougeot` —— いずれも別実体）、`gevrey` → **0**、`dmr` → **0**。
- 🔴 **判定は「見つからない」であって「認証されていない」ではない。**（`leflaive` が 0 を返す既知事例がある。）

### 🏢 Biodyvin

- 会員一覧ページを取得。✅ **陽性対照通過**: ブルゴーニュ会員として `Domaine Trapet Père et Fils | 21220 | Gevrey-Chambertin`、`Domaine Arlaud | 21220 | Morey-Saint-Denis`、`Domaine de la Romanée Conti`、`Clos de Tart` 等が列挙される（**同一コミューン 21220 の会員が実在する**）。
- **`Marc Roy` は会員一覧に無い。**
- ⚠️ **rule 12 —— ブリーフの記述と実測が食い違った点**: ブリーフは「`biodyvin.com` の会員ページは soft-404（存在しない ID が **HTTP 200 / 18,613 B** で一覧全体を返す）」とする。**本セッションの実測では `https://www.biodyvin.com/adherents/zzz-not-a-member-999/` は `404 / 196 B`** であった。**サイト構造が異なる**（現行は `/fr/liste-des-membres-biodyvin.html` に一覧が集約されている）。ブリーフの当該節は**この経路については成立しない**。⚠️ ただしこれは**ブリーフが測定した時点で誤っていたという主張ではない** —— サイトが変わった可能性を排除できないため、「本日この URL 形では soft-404 を再現しなかった」とだけ述べる。

### 🏛 HVE（Haute Valeur Environnementale）

- `data.gouv.fr` の annuaire（**2025-06-01 時点**、CSV、**25,329 行**、cp1252、🔴 `grep` せず CSV パーサで解析）。
- ✅ **陽性対照**: `GEVREY-CHAMBERTIN` の Viticulture 行が **5 件**存在（`SAS DOMAINE GALLOIS` / `SCEV DOMAINE HUMBERT` / `SAS SYLVIE ESMONIN` / `EARL DOMAINE MARCHAND FRÈRES` / `EARL DOMAINE TRAPET-ROCHELANDET`）→ **このコミューンの登録は当該ファイルに載りうる。**
- `\broy\b` → **24 行**。**うち Gevrey-Chambertin／本経営体は 0 行。**
- ⚠️ 当該 CSV に **SIREN / SIRET 列は無い**（列は `Nom ou Raison sociale` / `Adresse` / `Code Postal` / `Région` / `Département` / `Commune` / `Site internet` / 活動 / `Vente directe` / `Date de certification`）。**突合は名称＋コミューンのみ。**
- 🏛 **→ 2025-06-01 時点の HVE 登録簿に本経営体は無い。**（2022 年時点については当該版のファイルは述べていない → ❓）

### 🔴 まとめ

| 制度 | 実測 | 2022 ヴィンテージへの適用 |
|---|---|---|
| 有機（Agence Bio） | **登録無し**（facet 検証済・3 SIRET・陰性対照有効） | ❌ 2022 年に有機認証があったとは言えない |
| Demeter | **一覧に無し**（対照有効） | ⚠️ 「見つからない」まで |
| Biodyvin | **一覧に無し**（対照有効） | ⚠️ 「見つからない」まで |
| HVE | **2025-06 版に無し** | ⚠️ 2022 年時点は不明 |

🔴 **これらは「認証が無い」であって「慣行農法である」ではない。**認証を取らずに有機的な栽培をする造り手は多数存在する。**フロアでは栽培について何も言わない。**（→ §Staff Notes ⚠️）

---

## Winemaking

⚠️ **不明。**造り手の署名層が無く、canonical レコードも `winemaking` フィールドを持たない（後述）。

🏛 **法令が課す枠のみ（cahier des charges 第 I 章 IX 1°、非数値の条項に限る）:**
- 「Les vins sont vinifiés conformément aux usages locaux, loyaux et constants.」
- 「**L'utilisation de morceaux de bois est interdite.**」（木片＝チップ等の使用は禁止）
- 消費者向け発売は **収穫翌年の 6 月 30 日以降**（第 I 章 IX、`a) Date de mise en marché`）。

🔴 **PNO から数値を読んでいない。**実測で、この PDF は**取消線が消えて旧値と新値が連結する**: `「inférieure à 171  180 grammes par litre」`、`「inférieure à 180  189 grammes」`、`「est fixé à 40  50 hectolitres par hectare」`。**どちらが有効値かは PNO からは決定不能である。**したがって糖度下限・収量・アルコール度の数値は本書に一切書かない。

---

## Style

⚠️ **書けない。**造り手の官能記述が存在せず、canonical レコードは `tasting` / `tasting_en` / `description` のいずれも持たない。
🔴 **他生産者のレコードから移してはならない。**特に canonical には `La Justice` を含む散文が**別生産者（Domaine Arlaud）名義で 2 レコード**存在する（§Canonical Conflict）。**そこにある香味語を Marc Roy に転記することは禁止である。**

🏛 **法令から言える最小限**: 主要品種は **pinot noir N**、補助品種として chardonnay B・pinot blanc B・pinot gris G が認められる（補助品種は畑での混植のみ）。**AOC は赤の静止ワインに限られる。**
🔍 canonical の `color` は `Rouge`、`glassware` は `Burgundy`、`serving_temp` は `14–16°C`。

---

## Important Cuvées

### 🍷 OBP 該当行 —— `'La Justice,' Gevrey-Chambertin` 2022 / $430

| 項目 | 値 | 層 |
|---|---|---|
| 銘柄 | `MARC ROY`（TTB `Brand Name`） | 🏛 |
| キュヴェ | `LA JUSTICE`（TTB `Fanciful Name`） | 🏛 |
| appellation | AOC Gevrey-Chambertin（**村名級**） | 🏛 |
| 格付 | 🔴 **premier cru ではない**（cahier des charges の premier cru 一覧 26 climat に不在） | 🏛 |
| 色 | 赤（AOC が赤のみ） | 🏛 |
| 品種 | pinot noir N が主要品種（法令上）。⚠️ **この瓶の実際の構成は不明** | 🏛 / ⚠️ |
| 2022 の存在 | ⚠️ **一次資料で確認できていない**（下記） | ⚠️ |

🏛 **TTB COLA が `LA JUSTICE` を実在の Marc Roy 銘柄として二度証明する:**

| TTB ID | 承認日 | Fanciful Name | Class/Type | 許可番号 |
|---|---|---|---|---|
| `15175001000443` | 2015-07-14 | **LA JUSTICE** | TABLE RED WINE | `OR-I-21044` |
| `24234001000926` | **2024-08-28** | **LA JUSTICE** | TABLE RED WINE | `CA-I-4926` |

🏛 **`24234001000926` の詳細**: Status `APPROVED` ／ Brand `MARC ROY` ／ Fanciful `LA JUSTICE` ／ Origin `FRANCE` ／ **`Grape Varietal(s): N/A`** ／ 輸入者 `THOMAS WINE IMPORTS, INC.`（201 Bryant St Ste 2D, Ojai, CA 93023）。
🔴 **COLA にヴィンテージ欄は無い。**したがって **COLA は「2022 年産の La Justice が存在する」ことを述べていない。**メニューの 2022 を裏づける一次資料は本調査では得られなかった（→ §Open Questions）。⚠️ **ただしこれは「2022 が存在しない」証拠でもない。**

### 🏛 同銘柄の他キュヴェ（TTB COLA 12 件から機械的に導出）

| Fanciful Name | 承認 | 型 |
|---|---|---|
| `CUVÉE ALEXANDRINE` / `CUVEE ALEXANDRINE` | 2015-07-14、2024-08-27 | 赤 |
| `CLOS PRIEUR` | 2015-07-14、2023-09-12、2024-08-28 | 赤 —— 🔴 **これは premier cru 一覧に在る climat 名である** |
| `LA JUSTICE` | 2015-07-14、2024-08-28 | 赤 —— **一覧に無い** |
| `VIEILLES VIGNES` | 2018-03-05 | 赤 |
| `LES CHAMPS PERDRIX` | 2015-07-14 | **白**（`TABLE WHITE WINE`） |
| （Fanciful 欄が空の 3 件） | 2015-06-24、2017-08-10、2024-08-28 | 赤 |

⚠️ **COLA の承認日は瓶のヴィンテージでも発売年でもない。**上表は「この銘柄名で米国向けラベル承認が存在した」ことのみを述べる。
⚠️ **`CLOS PRIEUR` が premier cru として売られているかは COLA からは読めない**（COLA に appellation 欄が無い）→ ❓。

### 🔴 COLA の照会条件と対照（記録）

- 期間 `01/01/2012`–`08/09/2026`（⚠️ 15 年超は入力拒否となり count 行の無い 200 が返るため、範囲内に収めた）。
- ✅ **陽性対照 `BOLLINGER`（type=E）→ `Total Matching Records: 295`。COLA は本セッションで生きている。**（`curl` で取得。`urllib` の TLS 失敗と challenge を取り違えない。）
- 🔴 **偽 facet 対照**: `searchCriteria.zzzBogusField=MARC ROY` → **`Total Matching Records: 2279769`**（無フィルタ全件）。**ブリーフの警告を再現。**
- 🔴 **`productNameSearchType` を 3 値すべて実行**: **B = 12 ／ E = 12 ／ F = count 行無し（12,548 B）**。**B と E は一致したが F は一致しない** —— 3 値は入れ子ではないというブリーフの記述は、本件でも成立した（**F だけを走らせていたらゼロを報告していた**）。

---

## Staff Notes

**core 3 — フロアで言ってよいこと**

1. 🏛 **「Gevrey-Chambertin の村の造り手で、8 avenue de la Gare に構える小さな家族の SAS です。現在の代表は Alexandrine Roy。法人としては 2005 年に、それ以前の家族名義の経営体を引き継いで設立されています。」**（登記のみに基づく。世代数・面積は言わない。）
2. 🏛 **「`La Justice` は Gevrey-Chambertin の村名級の区画（lieu-dit）の名前です。プルミエ・クリュではありません。」** —— 🔴 **これは能動的に言うべきである。**canonical が premier cru と書いているため、社内資料を見たスタッフが誤る経路が実在する。
3. 🏛 **「Gevrey-Chambertin の赤は法令上ピノ・ノワールが主要品種で、AOC は赤のみ。産地は Gevrey-Chambertin と Brochon の 2 村に限られます。」**

**⚠️ must-not-say —— 🔴 本ドシエは薄い。ここが最重要である。**

1. ❌ **「プルミエ・クリュ」と言ってはならない。**canonical の `subregion` は `"Gevrey-Chambertin Premier Cru"` だが、**AOC の cahier des charges が列挙する premier cru climat 26 件に `La Justice` は無い。**ラベルにも premier cru とは書けない（村名級区画の climat 名は appellation 名の**半分以下**の文字でしか刷れない）。
2. ❌ **栽培について何も言ってはならない。**「ビオ」「ビオディナミ」「リュット・レゾネ」「有機」「サステナブル」——**すべて禁止。**Agence Bio・Demeter・Biodyvin・HVE のいずれにも登録が無い。🔴 **逆に「慣行農法です」も言ってはならない** —— 認証の不在は農法の証拠ではなく、造り手は農法について何も公表していない。**「造り手は栽培について公表していません」が正しい答えである。**
3. ❌ **`Domaine Leroy` / `Maison Leroy` / `Rémi Leroy` と混同してはならない。**同じメニューに `Leroy` の Fixin 2009（$1,600）が別行で載っている。**`Roy` は姓としても普通名詞としてもありふれており、canonical でも `roy` の部分一致は 6 生産者・16 レコードに散る。**
4. ❌ **「4 ヘクタール」「4 代目」「2003 年就任」「樹齢 100 年超」「マルサネの白も造る」を言ってはならない。**すべて小売・輸入元・ブログのプロースにのみ存在し、**一次資料での裏づけが取れていない。**（🏛 TTB COLA は `LES CHAMPS PERDRIX` という白の存在を示すが、**その appellation は述べていない** —— 「マルサネの白」と特定してはならない。）
5. ❌ **「La Justice と Les Seuvrées のアッサンブラージュ」と言ってはならない。**この文は canonical に実在するが、**`Domaine Arlaud` のヴィラージュの記述であって Marc Roy のものではない。**（§Canonical Conflict）
6. ❌ **「2022 年産です」を一次資料で裏づけたと言ってはならない。**メニューはそう刷っているが、本調査では 2022 を確認できていない。**メニューの表示として述べるのは可、確認済みの事実として述べるのは不可。**
7. ❌ **収量・糖度・アルコール度の数値を言ってはならない。**参照した cahier des charges は PNO 草案で、旧値と新値が連結している（`40 50 hectolitres` 等）。**どちらが有効値か決定できない。**

---

## Akio's Insight

---

## Canonical Conflict

### ① 🔴 `marc-roy-la-justice-2022` —— `exact` / `1.0` 行の 2 軸監査

**① 抵触する canonical ID**: `marc-roy-la-justice-2022`（単独。重複レコードは無い）
**② なぜ問題に見えるか**: matcher は `exact` / `1.0`（`producer` / `cuvee` / `vintage` すべて `exact`）を出しているが、**接合先レコードは実質的に空の骨組みであり、かつ唯一の実質的な地理主張が法令に反証される。**

#### 軸 A —— JOIN は正しいか → ✅ **正しい**

| locus | 実測 |
|---|---|
| L1 `producer == "Domaine Marc Roy"` | **1 件**（`marc-roy-la-justice-2022`） |
| L2 `producer` に `marc roy`（大小無視） | **1 件**（同一） |
| L3 `producer` に `\broy\b` | **1 件**（同一）。部分文字列 `roy` なら 16 件・6 生産者 |
| L4 `id` に `roy` | 16 件（`leroy-*` 9・`geoffroy-*` 5・`remi-leroy-*` 2 を含む）。うち `marc-roy` は 1 件 |
| L5 レコード全体の全文走査で `marc roy` | **1 件**（同一） |

✅ **5 locus すべてが同じ 1 件に収束し、他生産者への分散も、重複レコードも無い。JOIN は曖昧さ無く正しい。**

#### 🔴 `La Justice` の横断走査（ブリーフが名指しした具体的ハザード）

| パターン | レコード数 | フィールド分解 |
|---|---|---|
| `la justice` | **3** | `name` 1 ／ `description_en` 2 ／ `obp_note_en` 1 ／ `terroir_en` 1 ／ `winemaking_en` 1 |
| `justice`（単独） | **3**（増えない） | 上記 ＋ `id` 1 |

| レコード | 自身の `producer` | ヒットしたフィールド | 判定 |
|---|---|---|---|
| `marc-roy-la-justice-2022` | **Domaine Marc Roy** | `id`, `name` | ✅ 自分 |
| `arlaud-gevrey-chambertin-2023` | **Domaine Arlaud** | `description_en`, `obp_note_en`, `terroir_en`, `winemaking_en` | ⚠️ **他生産者・散文のみ** |
| `arlaud-les-sentiers-2021` | **Domaine Arlaud** | `description_en` | ⚠️ **他生産者・散文のみ** |

🔴 **ブリーフの訂正どおり、「散文ヒット＝偽ヒット」という推論は使っていない。各ヒットレコードの自身の `producer` を読んで判定した。**結果として **2 件は真に別生産者（Domaine Arlaud）のレコードであり、その散文が Arlaud 自身のヴィラージュを `La Justice` と `Les Seuvrées` のアッサンブラージュと述べている。**すなわち**ヒットは偽ではない —— 文字列は本当にそこに在り、意味も通っている。偽なのは「だから Marc Roy のレコードだ」という接合だけである。**
✅ **決定的なのはフィールド分解のほうである: 他生産者側のヒットは 5 つすべてが散文フィールドで、`name`・`id`・`classification`・`producer` には 1 件も無い。**構造フィールドだけで照合すれば衝突は起きない。**逆に散文まで matching を広げていれば、$430 の Marc Roy と Arlaud の 2 本が 1 レコードに潰れていた。**

🔍 **姉妹エージェントのバイト同一性の主張を独立に再測定した（procedure のみ借り、値は自分で測った）:**
- `arlaud-gevrey-chambertin-2023.description_en` と `arlaud-les-sentiers-2021.description_en` は **md5 `352bd6ce30ca12d7a87558d704fd8286`・489 文字で完全一致** → ✅ **主張は成立する。**
- ⚠️ **ただし精密化が要る**: `terroir_en` / `winemaking_en` / `obp_note_en` は「バイト同一」ではない —— **`arlaud-les-sentiers-2021` 側がそもそも空文字列**である（md5 `d41d8cd98f00b204e9800998ecf8427e`）。**「4 フィールドがバイト同一」ではなく「1 フィールドがバイト同一、3 フィールドは片側が不在」が正しい記述である。**

#### 軸 B —— CONTENT は正しいか → 🔴 **正しくない**

**レコードが持つフィールドは 15 個のみ**（`id` `producer` `name` `vintage` `country` `region` `subregion` `type` `color` `classification` `glassware` `indicator` `obp_format` `serving_temp` `tags`）。
**持たないもの（コーパスに存在する主要フィールド）**: `grapes`（コーパス 500 件が保持）・`description`（854）・`description_en`（854）・`obp_note`（854）・`tasting`（846）・`tasting_en`（853）・`food_pairings`（850）・`drinking_window`（834）・`terroir`（345）・`winemaking`（344）・`aging`（358）・`points`（262）・`farming`（23）。

| フィールド | 値 | 判定 | 根拠 |
|---|---|---|---|
| `producer` | `Domaine Marc Roy` | ✅ **supported** | 🏛 SIRENE 登記名 `DOMAINE MARC ROY`（SIREN `483298337`）と一致 |
| `name` | `"La Justice"` | ✅ **supported** | 🏛 TTB COLA `Fanciful Name: LA JUSTICE`（brand `MARC ROY`）× 2 件 |
| `vintage` | `2022` | ⚠️ **unsupported** | 一次資料で確認できず。COLA にヴィンテージ欄が無い。**反証はされていない** |
| `country` | `France` | ✅ **supported** | 🏛 SIRENE / COLA `Origin Code: FRANCE` |
| `region` | `Burgundy` | ✅ **supported** | 🏛 commune `21295`（Côte-d'Or、Bourgogne-Franche-Comté） |
| **`subregion`** | **`Gevrey-Chambertin Premier Cru`** | 🔴🔴 **CONTRADICTED** | 🏛 cahier des charges 第 I 章 IV 2° b) の premier cru climat 一覧 **26 件に `La Justice` は無い**。文書内の `justice` 出現数は **0**（3 種の偽ゼロ原因すべてを振った対照付き、陽性対照 22 で生存） |
| `classification` | `Gevrey-Chambertin` | ✅ **supported** | 🏛 AOC 名として正しい。**`subregion` と自己矛盾している** |
| `color` | `Rouge` | ✅ **supported** | 🏛 第 I 章 III「réservée aux vins tranquilles rouges」 |
| `type` | `Wine` | ✅ trivially supported | — |
| `glassware` / `obp_format` / `serving_temp` / `indicator` / `tags` | `Burgundy` / `By the bottle` / `14–16°C` / `#c9a84c` / `["Vintage"]` | ⚪ **N/A** | 酒についての事実主張ではなく提供・表示メタデータ。真偽判定の対象外 |
| **`grapes`** | **不在** | 🔴 **missing** | 誤りではないが、法令が pinot noir N を主要品種と定める最も基本的な情報が欠落 |
| `description` 系 8 フィールド | **不在** | 🔴 **missing** | ソムリエが読むべき記述が 1 文字も無い |

**③ 証拠**: 上表の各行に記載。法令側は `décret n° 2011-1381 du 25 octobre 2011`（JORF n°0251 du 28/10/2011 p.18201 texte n°32）が効力を持ち、条項構造は PNO 版 `Version n° 2.2 du 20/10/2010` で読んだ（同一性検証済・数値は不引用）。

**④ OBP への影響**: 🔴 **$430 の 1 行が、社内 DB 上「プルミエ・クリュ」として提示される。**ソムリエがこの `subregion` を読んでゲストに伝えれば、**それは虚偽の格付主張であり、かつ価格の正当化に直結する種類の虚偽である。**さらにレコードは `grapes` も `description` も持たないため、**この 1 フィールドが実質的にレコードの全内容であり、その全内容が誤っている。**

**⑤ 推奨解決（🔒 実行しない）**:
- `subregion` を `Gevrey-Chambertin`（または `Côte de Nuits`）に修正し、`Premier Cru` の語を除去する。
- `grapes` に `Pinot Noir` を補い、`classification` と `subregion` の整合を取る。
- 🔴 **より一般的に**: canonical の `subregion` に premier cru / grand cru を書き込んでいる全レコードについて、当該 AOC の cahier des charges の climat 一覧に対する機械照合を掛けること。**本件は 1 件の誤りではなく、`subregion` フィールドに格付を混載する設計そのものの帰結でありうる。**

**⑥ 確信度**: 🔴 **High。**premier cru 一覧の直読と、3 種の偽ゼロ原因すべてを振った 0 件走査（陽性対照 22 で生存）の**両方**が一致し、加えて同一造り手が premier cru climat 名（`Clos Prieur`）を**別銘柄**として COLA 登録していることが整合する。

### ② ⚠️ `Domaine Arlaud` の 2 レコード間の散文複製（**本書の担当外・記録のみ**）

**① ID**: `arlaud-gevrey-chambertin-2023` / `arlaud-les-sentiers-2021`
**②** 後者の `description_en` が前者と**バイト同一**（md5 `352bd6ce30ca12d7a87558d704fd8286`・489 文字）でありながら、**その本文は Gevrey-Chambertin ヴィラージュ（`La Justice` ＋ `Les Seuvrées` のアッサンブラージュ）を述べている。**`arlaud-les-sentiers-2021` は Chambolle-Musigny 1er cru `Les Sentiers` のはずである。
**③ 証拠**: 上記 md5 の独立再測定。
**④ OBP 影響**: 本書の OBP 行には無い。ただし **`La Justice` の全文検索を Marc Roy 側から掛けた者は必ずここに当たる。**
**⑤ 推奨**: `Domaine Arlaud` 担当のドシエ（`domaine-arlaud.md`）に委ねる。🔒 **本書は触れない。**
**⑥ 確信度**: High（機械的測定のみ）。

---

## Sources

**🏛 公的登記・法令**
1. `recherche-entreprises.api.gouv.fr`（SIRENE / RNE）—— SIREN `483298337`（`DOMAINE MARC ROY`）、`778221432`（`ROY ANDRE ET MARC`）、`922311048`（`SC DMR`）、`408276566`（`MARC ROY`, personne physique）。⚠️ 陰性対照 `code_commune=99999` はエラー無しで `total_results: 0`。
2. **INAO produit ページ** `https://www.inao.gouv.fr/produit/gevrey-chambertin-7700`（HTTP 200 / 420,192 B）—— 本文が **`Décret n°2011-1381 du 25 octobre 2011 … JORF n°0251 du 28 octobre 2011 page 18201 texte n°32`** および `BO 44 du 4 novembre 2011` を名指しする。✅ **ブリーフの訂正 2 が言う「PDF は PNO でもページ本文に décret 引用がある」型に該当した。**
3. **AOC Gevrey-Chambertin cahier des charges** `https://extranet.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf`（200 / 452,802 B / `application/pdf` / 14 頁 / `Version n° 2.2 du 20/10/2010`）。🔴 **PNO 草案。**appellation 同一性を文書頭で検証済（`Gevrey-Chambertin` 22 回）。**条項構造と非数値の文言のみ引用し、数値は一切引用していない。**
4. **Agence Bio opendata** `opendata.agencebio.org/api/gouv/operateurs/` —— `siret` facet を陽性対照 `75164679500011` で実在確認、陰性対照 `99999999999999` → 0。3 SIRET すべて 0。🔴 **`codePostal` は偽 facet（`21220` → 137,025 件）。**
5. **HVE annuaire** `data.gouv.fr`（2025-06-01 版 CSV、25,329 行、cp1252、CSV パーサで解析）。陽性対照 Gevrey-Chambertin 5 行。
6. **TTB COLA** `ttbonline.gov`（`curl`）—— 陽性対照 `BOLLINGER` = 295、偽 facet 対照 = 2,279,769、`MARC ROY` B=12 / E=12 / F=count 行無し。詳細 `24234001000926`。

**🏢 機関発行者**
7. **Demeter France** `adherents-sitemap.xml`（993 会員、陽性対照 5/5、陰性対照 404）。
8. **Biodyvin** 会員一覧 `/fr/liste-des-membres-biodyvin.html`（陽性対照: 21220 の Trapet Père et Fils・Arlaud 等）。⚠️ 陰性対照は **404 / 196 B**（ブリーフ記載の soft-404 は本日この形では再現せず）。

**🔍 THÉSEUS 内部**
9. `migration/out/export/db_wine_canonical.json`（928 要素、`producer` 異なり 383）—— 5 locus 走査、`La Justice` 横断走査、md5 再測定。**読み取りのみ。**
10. `obp_intake_normalized_20260804.json`（704 行）—— `obp-beverage-2026-08:d38b8559f6` を自分で抽出。

**⚠️ 採用しなかったもの**
11. `wine.com` / `cellartracker.com` / `winehog.org` / `burgundy-report.com` / `alliancewine.com` / `merchantofwine.com` / `ggmerchants.com` / `stationplazawine.com` / `grandwinecellar.com` —— **小売・輸入元・ブログ。禁止条項 2 により事実の出典として一切採用していない。**面積・世代・就任年・樹齢・Marsannay 等はここにしか存在しない。
12. **候補ドメイン 5 件** —— **1 つも採用していない**（CDX 0 行・RDAP 404・NXDOMAIN、手順 0 / 0-b）。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 4 実体を排除軸つきで確定 | **95%** |
| Overview | 🏛 登記 ＋ 🏛 COLA のみ（✅ 層が存在しない） | **55%** |
| History | 🏛 登記の承継関係のみ。家族史は 0 | **40%** |
| Location | 🏛 CDC 本文（III / IV 1°）＋ 🏛 SIRENE 座標 | **85%** |
| Farming | 🏛 4 制度すべてを対照つきで照会し「登録無し」を確定。⚠️ **実際の農法は完全に不明** | **50%** |
| Winemaking | 🏛 法令の枠のみ。造り手の記述 0。🔴 PNO 数値は不引用 | **25%** |
| Style | ⚠️ 造り手・canonical とも記述 0 | **15%** |
| Important Cuvées | 🏛 COLA 12 件（3 検索型・対照つき）＋ 🏛 格付の法令判定 | **80%** |
| Staff Notes | 🔴 must-not-say 7 項目、うち 3 項目は canonical の誤りに直接対応 | **90%** |
| Canonical Conflict | 🔍 15 フィールド全数の per-field 判定 ＋ `La Justice` 横断走査 ＋ md5 独立再測定 | **100%** |
| **総合** | | **🔴 72%** |

reached_70: YES

**帯**: **Medium。**🔴 **本ドシエには `✅`（造り手の署名層）と `📄` が 1 行も無い。**これは調査の失敗ではなく、**造り手が沈黙していることを証明した結果**である —— 候補ドメイン 5 件が CDX・RDAP・DNS の 3 系統で同時に否定され（陽性対照 2 系統が生存）、許された真正性経路 ①②③ が 1 つも閉じず、機関ディレクトリ 4 種（Demeter・Biodyvin・HVE・INAO）のいずれにも項目が無い。**残るものはすべて 🏛 と 🔍 である。**

**70% を超える理由**: ソムリエが**この行について虚偽を言わずに話せる**という基準を満たす。話せる内容は薄いが、**話してはならない内容が法令で確定している** —— 特に `La Justice` が premier cru でないことは、cahier des charges の 26 climat 一覧の直読と対照付き 0 件走査の二重で確定した。**canonical が誤っている 1 点を、フロアが能動的に打ち消せる状態になった。**

**天井の理由**: `Style` と `Winemaking` は造り手が沈黙し canonical も空であるため、**構造的に埋められない。**⚠️ **ここを埋めるには小売プロースを流用するしかなく、それは禁止条項 2 に触れる。したがって埋めない。**

---

## Open Questions

1. ❓ **2022 年産 `La Justice` の実在を示す一次資料。**🏛 TTB COLA はヴィンテージ欄を持たず、承認は 2015 と 2024 の 2 件。メニューの `2022` を裏づけも反証もできていない。⚠️ **canonical `vintage: "2022"` は unsupported のまま残す。**
2. ❓ **`La Justice` の区画は Gevrey-Chambertin 側か Brochon 側か。**cahier des charges は AOC を 2 コミューンに限るが、村名級 lieu-dit 名を本文に列挙しない（`justice` 出現数 0）。**cadastre / CVI 台帳の照会が要る。**
3. ❓ **`DOMAINE MARC ROY` の設立（2005-06-01）と活動開始（2008-01-01）が 2 年半ずれている理由。**登記からは読めない。
4. ❓ **`SC DMR`（2022-12-03 設立・`64.20Z`・同一住所）の役割。**🔴 **2022 ヴィンテージの収穫後に設立されており、2022 年の醸造・所有の主体に影響したか否かが未確定。**`DOMAINE MARC ROY` が 2022 年を通じて活動中だったことのみ確定している。
5. ❓ **実際の栽培方法。**Agence Bio・Demeter・Biodyvin・HVE のいずれにも登録が無く、造り手の陳述も存在しない。**「認証が無い」は「農法が分かる」ではない。**フロアで最も訊かれる項目が、本ドシエで最も空白である。
6. ❓ **`LES CHAMPS PERDRIX`（COLA 2015-07-14・`TABLE WHITE WINE`）の appellation。**COLA に appellation 欄が無い。**Gevrey-Chambertin AOC は赤のみであるから、この白は別 AOC である**ことだけは法令から確定する。どの AOC かは不明。
7. ❓ **`CLOS PRIEUR`（COLA 3 件）が premier cru として販売されているか。**`Clos Prieur` は cahier des charges の premier cru 一覧に在る climat 名だが、**climat 名の使用と premier cru の名乗りは法令上分離可能**（第 I 章 II）であり、COLA からは判定できない。
8. ❓ **効力を持つ現行 cahier des charges の本文。**本書は `décret n° 2011-1381` を名指ししたうえで、条項構造を PNO 草案から読んだ。**JORF / Légifrance のホモロゲート本文そのものは取得できていない**（Légifrance の該当 ID を特定できず）。**数値を扱う必要が生じた時点で、この取得が前提条件になる。**
9. ❓ **Alexandrine Roy が `Président` に就いた日付。**SIRENE / RNE は現在の役員のみを返し（RNE 更新 2024-05-18）、就任日を返さない。
10. ❓ **本経営体が 2022 年時点で HVE 登録を持っていたか。**参照した annuaire は 2025-06-01 版のみ。**過去版の照合が要る。**
