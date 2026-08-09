# Pierre Morey

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Pierre Morey"` を持つレコードは実測 0 件。**正規化（NFKD・ダイアクリティカル除去・非英数字を空白化）後の完全一致でも **0 件**。→ **これは GAP（未収録）である。**
> 🔍 **`producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔴 **intake の `proposed_canonical_producer` は `null`。**ただし本書の GAP 判定はそれに依っていない（`proposed_canonical_cuvee_id` は 297 行中 1 行しか deref しない＝パイプラインの null は主張であって証拠ではない）。**下の 5-locus 実測が根拠である。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`morey-meursault.fr` および同社の技術フィシュ PDF） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・Agence Bio opendata・INAO cahier des charges・TTB COLA・RDAP） ／ `🏢` **機関発行者**（Ecocert FR-BIO-01 証明書ポータル・Biodyvin/SIVCBD） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:2bf7aa2512` | `FRANCE \| WHITE > BURGUNDY` | `'Perrières,' Meursault Premier Cru` | 2022 | $1,040 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`・`_collision_risk: PROTECTED`） |
>
> 🔍 **intake の `evidence` は 1 行のみで、しかも保護境界の宣言である**: 「保護境界: Pierre Morey（Meursault、旧 Domaine Leflaive 醸造長）は Pierre-Yves Colin-Morey とは無関係の別ドメーヌ。姓の一致のみ。」**この判断（＝ PYCM に寄せない）は本書の実測と一致する。**⚠️ ただし evidence が述べる「旧 Domaine Leflaive 醸造長」は intake の主張であり、本書は ✅ 造り手自身の記述で独立に確認した（→ §History）。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=morey-meursault.fr&matchType=domain&output=json&fl=timestamp,original,statuscode,mimetype,digest&collapse=urlkey&limit=60000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **10,434** ⚠️ `limit=8000` では**上限で切れて 8,000 と誤読する**。上限を上げて再測した（→ `CDX-297`） |
> | 日付幅 | **2007-10-12 → 2026-05-13** |
> | ステータス内訳 | 200:10,394 / 404:28 / 301:11 / 302:1 |
> | ホスト内訳 | `www.morey-meursault.fr` 10,246 ／ `www.morey-meursault.fr:80` 188 |
> | 年別 | 2007:6,070 2008:3,394 2009:47 2011:12 2013:8 2014:5 2015:2 2016:68 2017:101 2018:46 2019:42 2020:419 2021:34 **2022:71** 2023:13 2024:75 2025:24 2026:3 |
> | PDF | **95** |
> | 🔴 **OBP のヴィンテージ（2022）を挟む捕捉** | **有り。2022 年に 71 URL。**しかも当該キュヴェの技術フィシュ本体が 2022-08-13 に捕捉されている（下記） |
> | 🔴 **当該キュヴェの直接資料（📄）** | **有り。**`📄 2022-08-13` `http://www.morey-meursault.fr/fichiers/meursault-perrieres-pierre-morey.pdf`（**309,168 B**・md5 `2e54ebb24844862c145af86d2cf1795d`）。🔴 **現行版（2026-08-09 取得）と md5 がバイト単位で同一。**→ **§Important Cuvées の Perrières 記述は 2022 年ヴィンテージ当時から一字も変わっていない。**これは「現行サイトの記述を 2022 年に適用してよいか」への直接の答えである |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `https://www.morey-meursault.fr/robots.txt` は **HTTP 200 / 23 B**、本文は **`User-agent:*` ＋ `Disallow:`（空）**。`CDX-156` の型（`robots.txt` が SPA 殻を返す）ではないことを**本文に `User-agent:` を目視して**確認した。**禁止パスは 0。取得を辞退した URL は 0 本、失われた被覆は 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 ——「文字列がそれらしい」で採用していない**
>
> 許された 3 経路のうち **①（機関の外部リンク）が 2 機関で独立に閉じ、③（RDAP ↔ 登記 siège）も閉じた。**②（機関フィシュ本文のメールドメイン）も一致する。
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **Ecocert（認証機関 FR-BIO-01）** | Agence Bio が返す証明書 URL `https://certificat.ecocert.com/entreprise/8BF904DA-16CF-4C65-9534-B0533D925645`（`DOMAINE PIERRE MOREY`・37,143 B）の「Voir le site internet」が `/…/website` へ張られ、**HTTP 302 → `https://www.morey-meursault.fr/`**。🔍 **機関側から当該ドメインへの外部リンクが立っている。**（負の対照: 存在しない UUID は **404**） |
> | ① 🏢 **Biodyvin / SIVCBD** | 会員フィシュ `https://www.biodyvin.com/en/our-members/125-domaine-pierre-morey.html` 本文に **`www.morey-meursault.fr`** への外部リンク。⚠️ **同サイトは存在しない会員 ID でも HTTP 200（18,613 B の一覧ページ）を返す**ので、頁の実在は本文の固有性で判定した（→ `CDX-296`） |
> | ② 🏢 **機関フィシュ／自社 PDF のメールドメイン** | ✅ サイト全頁フッターに `contact@morey-meursault.fr`。📄/✅ 技術フィシュ PDF は `morey-blanc@wanadoo.fr`（旧アドレス） |
> | ③ 🏛 **RDAP ↔ 登記 siège**（`rdap.nic.fr/domain/morey-meursault.fr`・8,146 B） | **registrant = `MOREY-BLANC SARL` / `13 rue Pierre Mouchoux, 21190 meursault, FR`。**🏛 SIRENE の SIREN `384800736`（`MOREY-BLANC`）siège は **`13 RUE MOUCHOUX 21190 MEURSAULT`** ＝ 一致。**registration `2006-12-14`**（transfer 2016-10-08）——**本書が依拠する全資料に先行する。** |
> | ⚠️ **代理店の混入（`CDX-185` の型）** | RDAP の **administrative / technical contact は `Rouge Cerise`（16 Bd Jules Ferry, 21200 Beaune, `info@rougecerise.com`）＝ 制作会社**であり、`mentions légales` にも `Conception / Hébergement / référencement : Rouge Cerise` と刷られる。🔴 **registrant は制作会社ではなく蔵元本人である**——「誰の番号／誰の名義か」を読んだ結果として採用した |
> | ⚠️ **RDAP の法形態が古い** | RDAP は `MOREY-BLANC **SARL**`、🏛 SIRENE の `nature_juridique` は **`5710`（SAS）**、✅ `mentions légales` も **`SAS AU CAPITAL DE 1 000 000,00 €`**。**RDAP 側の登録名義文字列が更新されていない。**真正性の判定は住所・SIREN で行い、法形態文字列には依っていない |
>
> 🔴🔴 **さらに: 造り手自身の技術フィシュが刷る URL は死んでいる。**PDF フッターは **`www.morey-meursault.com`** と刷るが、🏛 RDAP（`rdap.verisign.com/com/v1/domain/morey-meursault.com`）は **404**（陽性対照 `google.com` = 200・陰性対照 `zzq-not-a-real-domain-xyz9.com` = 404）、DNS は **NXDOMAIN**、Archive CDX（`matchType=domain`）は **0 行**。**`.com` は登記されていない。**📄 2022 年版 PDF も同じ `.com` を刷っている。→ §Staff Notes ⚠️⑦・`CDX-295`

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Pierre Morey` ／ `'Perrières,' Meursault Premier Cru` ／ 2022 ／ $1,040 | 🔍 OBP |
| 造り手の自称（サイト `<title>`） | **`Domaine Pierre Morey - Maison Morey Blanc - Viticulteurs à Meursault`** | ✅ |
| 🔴 **生産主体は 2 つある** | **① `DOMAINE PIERRE MOREY`（自社畑）／② `MOREY-BLANC`（ネゴシアン・エルヴール）** | ✅ 🏛 |
| ① SIREN / siège SIRET | **`398077834`** ／ **`39807783400016`** | 🏛 |
| ① 住所 / NAF / 状態 | **9 rue Comte Lafon, 21190 Meursault** ／ **`01.21Z` Culture de la vigne** ／ **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| ① 設立 / 法形態 | **1994-06-01** ／ 🏛 `nature_juridique` **`6597`**（⚠️ ✅ 自社は `EARL AU CAPITAL DE 500 000,00 €` と刷る。コード `6597` の公式ラベルは本セッションで取得できず） | 🏛 ⚠️ |
| ① 経営者 | **`MOREY ANNE COLETTE`（生 1976-08）＝ Gérant et associé indéfiniment responsable**／`MOREY PIERRE MARCEL CLAUDE`（生 1948-06）＝ associé／**法人 associé に `MOREY-BLANC`（SIREN 384800736）** | 🏛 |
| ② SIREN / siège SIRET | **`384800736`** ／ **`38480073600017`** | 🏛 |
| ② 住所 / NAF / 法形態 | **13 rue Pierre Mouchoux, 21190 Meursault** ／ **`46.34Z` 飲料卸** ／ **SAS（`5710`）・資本金 1 000 000 €** | 🏛 ✅ |
| ② 設立 / 状態 / 代表 | **1992-02-24** ／ **`A`** ／ **`MOREY ANNE COLETTE` = Président de SAS** | 🏛 |
| ③ 同名の個人事業（**混同禁止**） | 🏛 `PIERRE MOREY` SIREN **`305848939`**・**個人事業（`nature_juridique 1000`）**・NAF `01.21Z`・**9 rue du Comte Jules Lafon 21190 Meursault**・état `A`・`date_creation` は **`1900-01-01`（INSEE のプレースホルダ）** | 🏛 |
| TVA | ① `FR69398077834` ／ ② `FR79384800736` ／ ③ `FR64305848939` | 🏛 |
| ドメイン | `morey-meursault.fr`（registrant = MOREY-BLANC・2006-12-14 登記） ／ 🔴 **`morey-meursault.com` は未登記** | 🏛 ✅ |
| 連絡先（両社共通） | **13 rue Pierre Mouchoux, 21190 Meursault ／ 03 80 21 21 03 ／ contact@morey-meursault.fr** | ✅ |

⚠️ **住所が 2 つ並存する。**🏛 登記上、**ドメーヌの siège は 9 rue Comte Lafon**、**メゾンの siège は 13 rue Pierre Mouchoux**。✅ サイト・`mentions légales`・🏢 Biodyvin フィシュはいずれも**商業窓口として 13 rue Pierre Mouchoux のみ**を出す。**「ドメーヌの住所」を聞かれたら 13 rue Pierre Mouchoux でよいが、登記は別である。**

⚠️ **`recherche-entreprises` は SIREN `384800736` の `nom_complet` を `MOREY-BLANC (FISPECA CREATIONS)` と返す。**`FISPECA CREATIONS` は établissement の `nom_commercial` フィールドに入っている。🔒 **本書はこの文字列の由来を主張しない**（→ Open Questions 4）。**「MOREY-BLANC の別名は FISPECA CREATIONS である」とは言わない。**

### Aliases

| 別名候補 | 判定 |
|---|---|
| `Domaine Pierre Morey` | ✅ 採用（造り手の自称・登記名） |
| `Morey-Blanc` ／ `Maison Morey-Blanc` | ✅ 採用。ただし**別法人・別 NAF・別の農法認証年**であり、**ドメーヌの単なる表記ゆれではない** |
| `Anne Morey` | ⚠️ **単独では採らない。**🏛 現 gérant／Président だが、ラベル上の名称は `Pierre Morey` 系である |
| 🔴 **`Morey`（姓のみ）** | 🔴🔴 **正規化キー・別名として使用禁止。**下記の実測で 100% 誤りが出る |

🔴🔴 **姓 `Morey` は Meursault だけで「別人が多数」である（`code_commune=21412` で 🏛 実測 23 法人）。**ワインを名乗る近傍だけでも `MONIQUE JOBARD-MOREY`（`334560943`）／`DOMAINE JOBARD - MOREY`（`353313919`）／`CATHERINE MOREY (LAHAYE)`（`823774898`）／`BERTHE MOREY`（`312692643`）／`DOMAINE HERITIERS JHEAN - MOREY`（`104591193`）などが同一コミューンに並ぶ。さらに Chassagne-Montrachet には `PIERRE YVES COLIN MOREY`（`441129871`）・`SAS MOREY-COFFINET`・`DOMAINE MOREY Thomas`・`SCE MICHEL MOREY COFFINET`。
🔍 **facet の実在証明**: `code_commune=21412` → 23 件（全て `MEURSAULT`）／`code_commune=21999` → **0 件・エラー無し**。**このパラメータは効いている**（無効値で無フィルタ全件を返す型ではない）。陰性対照 `q=ZZQXWNOTAREALFIRM` → 0、陽性対照 `q=BOLLINGER` → 263。

---

## Overview

✅ **メルソー村の家族経営。「Viticulteurs à Meursault depuis 1793」を自称する。**同じ住所・同じ人間が、**自社畑の `Domaine Pierre Morey`（約 10 ha）**と、**買いブドウ／買いモストを自ら醸造・熟成するネゴシアン・エルヴール `Morey-Blanc`（1992 年設立）**の 2 つを運営する。

✅ **全畑ビオディナミ。**「Toutes les vignes du domaine sont cultivées en biodynamie.」1991 年から有機、**1997 年末に全面ビオディナミ転換**（→ §Farming で日付を登記に当てた）。

🏢 **規模**: **約 10 ha**（Biodyvin 会員フィシュ）。✅ サイトも「環境 10 ヘクタール」と述べ、**Meursault を中心に Monthelie・Pommard・Puligny-Montrachet に分散**する。

🔍 **本 OBP 行のキュヴェ `Meursault Perrières 1er cru` は、造り手の商品分類上「`Domaine Pierre Morey`」側である**（✅ サイトの `data-categories` が `domaine-pierre-morey`、フィシュ PDF の見出しも `Domaine Pierre Morey`）。**これはメゾン側ではない。**🔴 それでも**ボトルの `Mis en bouteille par` を見るまで断定はしない**（→ §Staff Notes ⚠️①・物理ラベル課題）。

---

## History

✅ **一族の起源は 16 世紀のブルゴーニュ、メルソー定着は 1793 年**（造り手の自称。一次史料は提示されていない）。

✅ **1935 年**、Pierre Morey の父 **Auguste MOREY が Domaine des Comtes Lafon の métayer（分益小作）となる。**当時 Lafon の 14 ha が **9 人の métayer に分割**されており、区画は **Perrières・Genevrières・Charmes** というメルソー最上の場所を含んでいた。
✅ **1971 年末**、Pierre MOREY が就農。Auguste から借地権を段階的に引き継ぎ、**Lafon 家・Poirier 家・Morey 家の métayer** となる。
✅ **1984 年**、Lafon 家が自家経営に戻す決定をし、**畑の引き揚げは 1991 年に完了。**
✅ **1992 年**、この**分益契約の終了（＝「3 つの高名なアペラシオンがカルトから消えた」）を補うために、ネゴシアン・エルヴール `Morey-Blanc` を設立。**🏛 SIREN `384800736` の `date_creation` は **1992-02-24** ＝ 一致。
✅ **1988 年〜2008 年 7 月の 20 年間、Pierre Morey は Puligny-Montrachet の Domaine Leflaive の régisseur（技術責任者）を務めた。**自身のドメーヌ、小規模なネゴシアン業、そして Leflaive の畑と蔵の技術全般を同時に見ていた。
✅ **1997 年末に全面ビオディナミ転換。**同時期に娘 **Anne MOREY** が働き始める（🏢 Biodyvin は「since 1998」）。
✅ **2020 年収穫から Jean-Victor が完全参加し、三世代が同時に働く体制になった。**

🏛 **登記はこの世代交代と整合する。**`DOMAINE PIERRE MOREY`（1994-06-01 設立）の現 gérant は **Anne Colette MOREY（生 1976-08）**、Pierre Marcel Claude MOREY（生 1948-06）は associé として残る。**`MOREY-BLANC` の Président も Anne。**
🔴 **`CDX-129`（ヴィンテージを造った法人が消滅している）の型は、ここでは立たない。**3 法人（`398077834` / `384800736` / `305848939`）はいずれも 2026-08-09 時点で **état `A`・`date_fermeture` 無し**であり、**2022 年収穫時（✅ 2022-08-25〜09-03）にも全て存在していた。**

---

## Location

🏛 **Meursault ＝ INSEE コミューン `21412`／県 `21`（Côte-d'Or）／郵便番号 `21190`。**（`recherche-entreprises` の `code_commune=21412` が 23 法人を全て `MEURSAULT` として返し、`21999` が 0 を返すことで facet の実在を確認済）

🔴🔴 **【格付け】`Perrières` は Meursault の premier cru 気候（climat）である。法令本文で確認した。**

🏛 **出典 2 本（INAO extranet から直接取得、MIME を検証）**

| ファイル | 実測 |
|---|---|
| `https://extranet.inao.gouv.fr/fichier/pno-cdc-AOC-Meursault-cn250612.pdf` | **952,374 B**・`application/pdf`・md5 `432a00d9d61228349f22592173b32f24`・19 頁・**2025 年 6 月 11-12 日 comité national 意見に基づく PNO**。本文に「homologué par le décret n° 2011-1689 du 28 novembre 2011」 |
| `https://extranet.inao.gouv.fr/fichier/PNOCDC-Meursault.pdf` | **453,328 B**・`application/pdf`・md5 `cadfca7a9f022fb57c299fbf1723c0bf`・15 頁・**Version n° 2.2 du 15/09/2010** の PNO |
| ⚠️ **負の対照** | `https://extranet.inao.gouv.fr/fichier/PNOCDC-Meursault-NOTAREALFILE.pdf` → **HTTP 200 / `text/html;charset=UTF-8` / 6,909 B。**🔴 **status では判別できない。MIME で判別した。** |

**抽出の生存証明（`pdftotext -layout`、62,415 字 / 50,164 字）**

| 対照語 | 2025 PNO 生／脱ダイアクリティカル | 2010 PNO 生／脱ダイアクリティカル |
|---|---|---|
| `Meursault` | 28 / 28 | 24 / 24 |
| `commune` | 11 / 11 | 4 / 4 |
| **`Perrières`** | **5 / 5** | **7 / 7** |
| `Perrieres`（アクセント無し） | **0** / 5 | **0** / 7 |
| `Genevrières` | 3 / 3 | 3 / 3 |
| `Charmes` | 3 / 3 | 3 / 3 |
| `climat` | 14 / 14 | 16 / 16 |

**`\s*-\s*` 正規化後も `Perrières` の件数は不変（5 / 7）。`P\s+e\s+r\s+r` 型の空白注入は 0 件。**→ **抽出は生きている。「0 件だから無い」を主張しうる状態にある。**

🏛 **2025 PNO・「LISTE DES CLIMATS」（`premier cru` の名を付しうる climat の列挙）——節を指定して引く**
> `- « Blagny » ; - « Charmes » ; - « Clos des Perrières » ; - « Genevrières » ; - « La Jeunellotte » ; - « La Pièce sous le Bois » ; - « Les Bouchères » ; - « Les Caillerets » ; - « Les Cras » ; - « Les Gouttes d'Or » ; - « Les Plures » ; - « Les Ravelles » ; - « Les Santenots Blancs » ; - « Les Santenots du Milieu » ; - « Perrières » ; - « Le Porusot » ; - « Porusot » ; - « Sous Blagny » ; - « Sous le Dos d'Ane ».`

🏛 **2010 PNO・附表（climat ↔ 該当リュー・ディ）**
> `Perrières` ← `Les Perrières Dessus (en partie)` / `Aux Perrières (en partie)` / `Les Perrières Dessous (en partie)` ／ **Rouge ou blanc**
> `Clos des Perrières` ← `Les Perrières Dessous (en partie)` ／ **Rouge ou blanc**

🔴 **結論（節ごとに判定した）**
1. **法令上の climat 名は `Perrières`（定冠詞 `Les` を伴わない・アクセント付き）。**両版で一致。メニュー印字 `'Perrières,'` は**法令綴りと一致する。**
2. 🔴🔴 **`Perrières` と `Clos des Perrières` は、法令上まったく別の climat である。**両者はリュー・ディ `Les Perrières Dessous` を共有するが、**列挙は独立の 2 項目。**→ §Staff Notes ⚠️③
3. ✅ **造り手は当該区画を「Perrières dessous に位置する」と書く。**これは 2010 PNO の `Les Perrières Dessous (en partie)` と整合する。
4. ⚠️ **Meursault の `premier cru` climat は白専用ではない**（附表は `Perrières` を `Rouge ou blanc` とする）。本 OBP 行は白（`FRANCE | WHITE`）で、造り手の商品も `Vin Blanc`。

⚠️ **限界を明示する。**上記 2 本は**いずれも PNO（国内異議申立手続）の文書であり、homologué された統合本文そのものではない。**2025 版は変更部を太字／打消しで示す形式であり、`pdftotext` は書式を落とす。**本書が採るのは「2010 年版と 2025 年版の双方に同じ形で現れる事項」だけである**——`Perrières` の climat 資格はその条件を満たす（2022 年ヴィンテージを両版が挟む）。
⚠️ `https://www.inao.gouv.fr/produit/meursault-blanc-7712` は **HTTP 403**（直接取得・WebFetch とも）。**製品フィシュ経由で homologué 版へ到達する経路はこのセッションでは閉じなかった。**

✅ **区画の記述（造り手・2022 年当時とバイト同一の PDF より）**: 「Située en Perrières dessous, cette parcelle est au Sud de Meursault en bordure de la commune de Puligny-Montrachet. C'est un petit clos au sol très caillouteux, ce qui s'explique par la présence d'anciennes carrières dans les environs très proches.」——**メルソー南端、ピュリニー村境の、非常に石の多い小さなクロ。近隣の古い石切場（carrières）に由来する。**日照が強く、風から守られ、地表の石が太陽を反射して熱を増す。

---

## Farming

🔴 **登記された事実（`est_bio` は使っていない）**

| 主体 | Agence Bio `numeroBio` | `etatCertification` | `datePremierEngagement` | 認証機関 | activités | productions（`anneeReferenceControle` 2026） | `mixite` |
|---|---|---|---|---|---|---|---|
| **`DOMAINE PIERRE MOREY`**（SIRET `39807783400016`） | **148537** | **`ENGAGEE`**（`dateSuspension` / `dateArret` とも **null**） | **1998-07-16** | Ecocert France（**FR-BIO-01**） | Production ＋ Préparation | `01.21.12 Raisin de cuve` = **AB** ／ `11.02 Vins de raisin` = **AB** | **Non** |
| **`MOREY-BLANC`**（SIRET `38480073600017`） | **112425** | **`ENGAGEE`**（suspension / arrêt とも null） | **2010-02-03** | Ecocert France（FR-BIO-01） | **Préparation のみ** | `11.02 Vins de raisin` = **AB** | 🔴 **Oui** |
| 個人事業 `PIERRE MOREY`（SIRET `30584893900016`） | — | — | — | — | — | — | — |

🔴 **本 OBP 行のヴィンテージ（2022）に対する日付判定**
- ✅ **ドメーヌ側**: 有機の初回関与 **1998-07-16** は **2022 年収穫（2022-08-25〜09-03）に 24 年先行**し、登記に**中断・停止の日付が無い**。→ **2022 年のこのボトルについて「有機認証事業者が造った」と言える。**
- ⚠️ **ただし Agence Bio が返す `etatProduction: AB` は `anneeReferenceControle: 2026` の状態である。**「2022 年産の当該ロットが AB 表示付きで出荷された」ことを登記が直接述べているわけではない。**言い方は「1998 年から有機認証事業者、2022 年もその状態が継続していた」に留める。**
- 🔴 **メゾン側の有機関与は 2010-02-03 と 12 年遅い。かつ `mixite: Oui`（有機と非有機を併せて扱う）。**→ **メゾン名義のボトルに「有機」を自動的に付けてはならない。**（ドメーヌ側は `mixite: Non`）

🏢 **ビオディナミ ——認証は Biodyvin であって Demeter ではない**
- 🏢 **Biodyvin（SIVCBD, Syndicat international des vignerons en culture bio-dynamique）会員フィシュ**: `Domaine Pierre Morey`／**Entry date SIVCBD: 1998**／**Biodyvin's Label: Biodyvin certified**／Code adhérent: 3。本文「All the vineyards have been cultivated bio-dynamically since 1997, natural progression after five years of organic production (Biodyvin and Ecocert certificate).」
- ⚠️ **Demeter France の会員は実測で見つからない、が「不在」とは言わない。**`https://www.demeter.fr/adherents-sitemap.xml` を列挙して **993 件**。`morey` を含む slug は **0 件**。陽性対照は通る（`s-a-chapoutier` 系 9 件・`s-a-s-chateau-pontet-canet`・`domaine-huet`・`domaine-rossignol-trapet`・**`chateau-de-pommard`**）。🔴 **しかし既知のビオディナミ実践ブルゴーニュ大手が 1 軒ヒットしない（`leflaive` = 0）ため、この sitemap を完全な会員名簿と証明できていない。**→ **本書の主張は「Demeter 会員として登録されているという証拠は得られなかった」であり、「Demeter でない」ではない。**（→ `CDX-298`）

✅ **造り手自身の農法記述**
> 「La biodynamie est une méthode de culture qui respecte les lois de la nature. **Toutes les vignes du domaine sont cultivées en biodynamie.**」
> 「Le travail des sols, l'apport éventuel de compost, favorisent le développement de la vie microbienne des sols… Les ceps étant plus résistants aux divers parasites et maladies, **nous n'utilisons que de faibles doses de produits, exclusivement naturels**, à des moments favorables.」
> 「Soignés avec attention durant toute la campagne, sains et mûrs, **vendangés manuellement**…」

⚠️ **「toutes les vignes du domaine」は文字どおりドメーヌの畑である。**✅ メゾン側は買いブドウ／買いモストであり、この文は**メゾンの調達を覆わない**（→ ✅「les achats se font chez de très bons viticulteurs, sur des approvisionnements rigoureusement choisis, en raisins ou en moûts」）。

---

## Winemaking

✅ **白（当該キュヴェが属する工程・造り手の記述）**
- 手摘み収穫 → 速やかに搬入、**選果**、軽く破砕 → **空圧式メンブレンプレス**。圧搾サイクルは「le plus délicat possible」、昇圧は非常に規則的。
- 果汁はタンクで **12〜24 時間**、**軽い静置デブルバージュ**。**最も良い澱を残す**（酵母の主要な栄養源）。
- **酵母添加なし（`pas de levurage`）**。**樽（fûts de chêne）でアルコール発酵。**
- アルコール発酵終了後から**バトナージュを週 2〜3 回、クリスマス頃まで**（年により MLF 開始まで）。
- 夏に最初のアッサンブラージュ・スーティラージュ、その後**細かい澱の上で再び樽へ。**
- 清澄（collage）は「éventuels」。**濾過は systématique ではなく millésime による。**
- **熟成期間: アリゴテ 12〜16 か月／シャルドネ 16〜24 か月。**サイト別頁では「12 à 24 mois selon les crus et les millésimes」とも書く。⚠️ **2 つの数字が並存するので、範囲を言うときは「16〜24 か月（シャルドネ）」を採る。**

⚠️ **新樽比率は公表されていない。**「fûts de chêne」としか書かれていない。**当該キュヴェ固有の樽構成・MLF の有無・生産本数は ✅ 非公表。**

✅ **赤（参考）**: 手摘み → 厳しい選果 → 原則全除梗 → **木製発酵槽**、酵母添加なし、軽いピジャージュ／ルモンタージュ、低温スタート、MLF は概ね春先、最初のスーティラージュは約 1 年後（ごく軽い SO₂）、**15〜24 か月熟成、原則清澄も濾過もせず瓶詰め。**

---

## Style

✅ **造り手が当該 climat について書く言葉（2022 年当時とバイト同一の PDF・原文）**
> 「Le Meursault Perrières est un vin **d'une structure étonnante, puissant et très minéral à la fois**, avec une **amplitude et une longueur en bouche incomparables**. Le Meursault Perrières, **aux arômes de roche et de pierre à fusil** porte donc bien son nom. C'est un **vin de très longue garde (minimum 6 à 10 ans)**, son **apogée peut dépasser les 20 ans**.」

🔍 **これは「石」の語彙で自己記述された、力と鉱物性を両立させる型である。**造り手自身が **6〜10 年は最低限の熟成**、**ピークは 20 年を超えうる**と書いている。
🔴 **2022 年ヴィンテージは 2026 年時点で 4 年目である。**造り手の基準では**「まだ最低ラインにも届いていない」。**→ §Staff Notes ⚠️④

✅ **蔵の熟成哲学（`Éloge de la lenteur`）**: 「l'élevage dure de longs mois (12 à 24 selon les crus et les millésimes)」。瓶詰め後も「nécessaire pendant encore quelques années」。

⚠️ **上記以外の香味語（柑橘・ヘーゼルナッツ等）は、本書では造り手に帰属しない。**

---

## Important Cuvées

### 🔴 OBP 行のキュヴェ: `Meursault Perrières 1er Cru` 2022 — $1,040

✅ **造り手が公表する仕様**（サイト頁および技術フィシュ PDF `meursault-perrieres-pierre-morey.pdf`・309,168 B・md5 `2e54ebb24844862c145af86d2cf1795d`）

| 項目 | 値 |
|---|---|
| 主体 | **Domaine Pierre Morey**（ネゴシアン Morey-Blanc ではない） |
| 格付 | **1er cru** |
| 面積 | **0.52 ha** |
| 平均植樹年 | **1985** |
| 品種 | **Chardonnay** |
| 位置 | **Perrières dessous**、メルソー南端・ピュリニー村境の小さなクロ |
| 土壌 | 極めて石が多い（近隣の古い石切場に由来） |
| 熟成適性 | **最低 6〜10 年、ピークは 20 年超もありうる** |

🔴 **2022 年ヴィンテージについて造り手が書いていること（`Millésimes` 頁・全文の要旨）**
2021 年秋は概ね温暖湿潤、**2022 年 1 月は本格的な冬、2 月は非常に温暖。冬の降水は不足気味。**4 月第 1 週に軽い霜のおそれ（わずかに氷点下の夜）で萌芽直後の生育が強く抑制されたが、**4 月中旬から気温が明確に回復し、5 月初めには「la végétation explose」（5 月は極端に高温）。**開花は 5 月中旬から非常に速く均一で、**極めて早熟な millésime。**6 月は雷雨で多雨だが**病害圧は大きくない。**7 月は逆に非常に乾燥し猛暑のピーク。**ヴェレゾンの大半が 7 月中に完了。**8 月中旬の 1 週間はやや不安定だったが、**糖度上昇とともに総酸が維持され、成熟は非常に良い条件で終了。**
🔴 **収穫: 2022 年 8 月 25 日〜9 月 3 日。**✅ 「Les maturités sont excellentes, les raisins magnifiques et **les volumes de production sont très bons**.」

🔍 **`Perrières` は Domaine Pierre Morey にとって唯一の Meursault 1er cru である。**✅ サイトの商品一覧（実測 53 品目を分類）では **Domaine 名義 17 品目 ／ Maison Morey-Blanc 名義 36 品目**。Meursault 1er cru のうち **`Perrières` だけが Domaine 側**で、**`Charmes` / `Genevrières` / `Bouchères` / `Gouttes d'Or` / `Poruzots` および Hospices 物はすべて Maison 側**である。→ これは floor 上の識別に直接使える。

✅ **Domaine Pierre Morey 名義の全 17 品目**（現行サイト・2026-08-09 実測）
`Bâtard-Montrachet Grand cru`（白）／`Puligny-Montrachet Champ Gain 1er cru`（白）／**`Meursault Perrières 1er cru`（白）**／`Meursault`（村・白）／`Meursault Les Tessons`（村・白）／`Meursault Les Terres Blanches`（村・白）／`Meursault Clos le Meix Tavaux`（村・白）／`Meursault Les Durots`（村・**赤**）／`Volnay Santenots 1er cru`（赤）／`Pommard Grands Epenots 1er cru`（赤）／`Monthelie 1er cru`（赤）／`Monthelie`（村・赤）／`Bourgogne Chardonnay`（2019 年以降は Côte d'Or）／`Bourgogne Pinot Noir`（同）／`Bourgogne Aligoté`／`298`（Vin de France・白）／`Fine de Bourgogne`

🏛 **米国ラベル承認（TTB COLA）——当該キュヴェを特定できるレコードは無い**
🔴 **陽性対照は生きている**（`BOLLINGER`, type `B`, 2012-08-09→2026-08-09 = **Total Matching Records: 278**）。**陰性対照 `ZZQXNOTAREALTERM` は結果 0（12,548 B の「該当なし」頁）。**⚠️ 期間を 15 年超で投げると、**HTTP 200 のまま「15 年以下にせよ」というエラー頁（39,361 B）が返り、件数行が出ない**——この形は「沈黙」ではなく入力エラーである（→ `CDX-299`）。

| 検索語 | 件数 | 判定 |
|---|---|---|
| `MOREY` | **14** | 🔴 **本生産者に帰属できるものは 0。**13 件はスペイン／イタリア産のリキュール（`LIMONCELLO` / `MANDARINCELLO` / `NARANCELLO` 等、permit `NY-I-1305` / `CT-I-21055`）。残り 1 件 `19043001000642`（2019-02-27・FRANCE・TABLE WHITE WINE・brand `MOREY`・fanciful 空欄・**申請者 `ELENTENY IMPORTS, T. ELENTENY HOLDINGS, LLC`（`NY-I-15547`）**）は、**どの Morey かを登録簿が述べていない。** |
| `PERRIERES` | **1** | `23053001000190`（2023-02-27・FRANCE・TABLE WHITE WINE・fanciful `LES VIEILLES`・brand `PERRIERES`・`FL-I-21456`）＝ **別物。** |
| `MEURSAULT` | 0 | ⚠️ `productOrFancifulName` は銘柄／ファンシフル名の欄であり、アペラシオンは入らない。**0 は不在の証拠にならない。** |

🔴 **したがって「米国輸入者は誰か」は本書では確定していない。**✅ 造り手の `Points de vente` 頁は**本文が空**（462 字・見出しのみ）で、輸入者・販売店を一切公開していない。

---

## Staff Notes

**core 3（これだけ言えれば行はさばける）**
1. ✅ **メルソーの家族経営。全畑ビオディナミ（1997 年末に全面転換、Biodyvin 認証、有機は 1998 年から Ecocert）。三世代——Pierre（1948 年生）、娘 Anne（現・経営者）、Jean-Victor（2020 年収穫から）。**
2. ✅ **Pierre Morey は 1988〜2008 年の 20 年間、ピュリニーの Domaine Leflaive の技術責任者（régisseur）を兼務していた。**
3. ✅ **この Perrières は自社畑 0.52 ha（平均植樹 1985 年）、「Perrières dessous」のピュリニー村境にある石だらけの小さなクロ。造り手自身が「構造が驚異的で、力強く、同時に非常にミネラル」「岩と火打石の香り」「最低 6〜10 年、ピークは 20 年超」と書いている。2022 年は 8/25〜9/3 収穫の極めて早熟な年で、酸が保たれ量も良かった。**

**⚠️ 言ってはいけないこと（must-not-say）**

⚠️ ① 🔴🔴 **`Pierre-Yves Colin-Morey` と結びつけない。**同じメニューに `Pierre-Yves Colin-Morey` と `Colin-Morey` が計 5 行ある（Chassagne 拠点・SIREN `441129871`）。**姓が同じだけの無関係な別ドメーヌである。**intake も `_collision_risk: PROTECTED` としてこれを明示している。同様に `Caroline Morey`（同メニュー 6 行）・`Morey-Coffinet`・`Thomas Morey` も別人。**「モレイ」だけで話を続けない。**

⚠️ ② 🔴 **同じメニューに Meursault Perrières がもう 2 行ある。**`Armand Heitz 'Les Perrières' Meursault 1er Cru 2022 $640`（`obp-beverage-2026-08:083fc13d36`）と `Michelot 'Perrières' Meursault 1er Cru 2016 $700`（`obp-beverage-2026-08:ff685d9790`）。**「ペリエール」だけでオーダーを通さない。生産者名と年を必ず復唱する。**（さらに `Simon Bize 'Les Perrières' Bourgogne 2022 $220` は**赤・別アペラシオン**。）

⚠️ ③ 🔴 **`Perrières` と `Clos des Perrières` を混同しない。**🏛 CDC の climat 一覧では**独立した 2 項目**である。**このボトルは `Clos des Perrières` ではない。**

⚠️ ④ **「今が飲み頃」と言わない。**✅ 造り手自身が「vin de très longue garde（**最低 6〜10 年**）、apogée は 20 年を超えうる」と書いている。**2022 年は 2026 年時点で 4 年目。**勧めるなら「若いが、2022 は成熟が良く酸も残った年」という言い方にする。

⚠️ ⑤ 🔴 **「Domaine Leflaive のワイン」ではない。**Pierre Morey は 1988〜2008 年に Leflaive の régisseur を務めたが、**これは彼の経歴であって、このボトルの出自ではない。**このボトルは Domaine Pierre Morey の自社畑である。

⚠️ ⑥ **`Morey-Blanc` を「同じワイン」と言わない。**🏛 **別法人・別 NAF（`46.34Z` 卸）**、**有機関与は 2010 年（ドメーヌは 1998 年）**、**`mixite: Oui`（有機と非有機を併せて扱う）。**メゾン名義のボトルに「全部ビオディナミ」を適用してはならない。✅ 造り手自身「Domaine Pierre Morey wines are distributed **exclusively** by the Morey-Blanc company」＝ **販売は共通だが、生産主体は別。**

⚠️ ⑦ 🔴 **ゲストにウェブサイトを案内するなら `morey-meursault.fr` を言う。**造り手自身の技術フィシュ PDF が刷る **`www.morey-meursault.com` は未登記のドメインである**（RDAP 404・DNS NXDOMAIN・Archive 0 行）。**印刷物に書いてあっても存在しない。**

⚠️ ⑧ **`Demeter` と言わない。**🏢 認証は **Biodyvin（SIVCBD）**。Demeter France の会員名簿（993 件の実測列挙）にヒットは 0 件。⚠️ **ただし本書はこの列挙の完全性を証明できていないので、「Demeter ではない」と断定もしない。**言えるのは「**Biodyvin 認証**」「**Ecocert の有機（FR-BIO-01）**」の 2 つだけ。

⚠️ ⑨ **新樽比率・MLF・生産本数を聞かれたら「蔵は公表していない」。**✅ 白は「fûts de chêne」「バトナージュ週 2〜3 回」「熟成 16〜24 か月」までしか公表されていない。**赤の工程（木桶・全除梗・無清澄無濾過）をこの白に移さない。**

⚠️ ⑩ **面積を言うなら「約 10 ha」。**🏢 Biodyvin フィシュの数字であり、✅ サイトも「environ 10 hectares」と書く。**内訳（区画別 ha）は Perrières の 0.52 ha 以外は公表されていない。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。**

**① 🔴 これは GAP（未収録）であって、マッチの誤りではない —— 5-locus 実測**

🔍 **canonical 928 レコードを 5 つの locus で走査した**（正規化＝ NFKD ＋ ダイアクリティカル除去 ＋ 非英数字を空白化 ＋ 小文字化）。

| locus | フィールド在存 | `morey` を含むレコード | うち **Pierre Morey** に帰属 |
|---|---|---|---|
| `producer` | **928 / 928** | **1** | **0**（`pycm-bourgogne-blanc-2020` = `Pierre-Yves Colin-Morey`） |
| `classification` | **856 / 928** ⚠️ | 6 | **0**（全て `Morey-Saint-Denis Premier Cru` ＝**地名**） |
| `subregion` | **928 / 928** | 10 | **0**（全て `Morey-Saint-Denis` 系 ＝**地名**） |
| `name` | **928 / 928** | **0** | 0 |
| `id` | **928 / 928** | **0** | 0 |

🔴 **`producer` 完全一致（生／正規化とも）= 0 件。**対照: `coche dury` = 3 件、`zzzznotaproducer` = 0 件。**走査は生きている。**
⚠️ **`classification` は 928 件中 856 件にしか存在しない。**`CDX-149` の縛り（全件に在る locus でないと不在を主張しにくい）は **`producer` / `name` / `id` / `subregion` の 4 locus では立たず、`classification` でのみ立つ。**本 GAP 判定は前 4 者に依拠している。

**② 🔴🔴 全文字列走査は 24 件返すが、フィールド分解すると 100% 誤りである**

🔍 **全フィールド（文字列およびリスト要素）に対する `morey` 部分一致 = 24 レコード。**フィールド別の出現:
`description_en` 15 ／ `obp_note_en` 12 ／ `subregion` 10 ／ `tags` 10 ／ `classification` 6 ／ `tasting_en` 6 ／ `terroir_en` 5 ／ `winemaking_en` 1 ／ `producer` 1

**分解結果**: **14 件は `Morey-Saint-Denis`（コート・ド・ニュイの村名）**、**1 件は `Pierre-Yves Colin-Morey`**、**残り 9 件も文脈は全て `Morey`＝村名の省略形**（Clos de Tart / Rousseau / Dujac / Arlaud / Cyprien Arlaud / Ponsot / Hudelot-Baillet / Egly-Ouriet）。→ **本生産者に帰属するものは 0 件。**

🔴🔴 **より狭い `pierre morey` での全文字列走査は 1 件返すが、これも誤りである。**
`jobard-meursault-1er-genevrieres-2023`（producer = **`Rémi Jobard`**）の **`description_en`** に「Pierre Morey once called it "the greatest …"」という**引用**が入っている。**フィールドは英語の散文層、レコードは別生産者。**
→ 🔴 **「散文フィールドを matching に含めるな」（`CDX-135` 系の制約）を、この生産者は最小構成で再現する。**姓 1 語ではなく**フルネーム 2 語**でも、散文層は誤りを返す。**遮断すべきは語の長さではなくフィールドである。**

**③ ⚠️ canonical には Meursault Perrières が 3 件あるが、いずれも別生産者である**

| id | producer | name | classification |
|---|---|---|---|
| `coche-dury-perrieres` | Domaine Coche-Dury | `"Les Perrières"` | Meursault Premier Cru |
| `lafon-perrieres` | Domaine des Comtes Lafon | `"Les Perrières"` | Meursault Premier Cru |
| `roulot-perrieres` | Domaine Roulot | `"Les Perrières"` | Meursault Premier Cru |

🔴 **重複でも競合でもない。**別生産者の同名 climat である。**ただし本 OBP 行を「Perrières」という文字列だけで解決しようとすると、この 3 件のいずれかに誤着地する。**（`perrieres` の全文字列走査は 7 レコード・`name` 5 / `id` 4 / `description_en` 6 / `obp_note` 5 / `obp_note_en` 5 / `tasting_en` 2。うち 2 件は **Muscadet の `Clos des Perrières`** と **Saumur の `Les Perrières`** で、**ブルゴーニュですらない。**）
⚠️ **なお canonical の 3 件はいずれも `name` を `"Les Perrières"` と書くが、🏛 CDC の climat 名は `Perrières` である。**🔒 本書は canonical の表記を修正しない（記録のみ）。

**④ 🔍 昇格時の推奨（実行しない）**

| 項目 | 内容 |
|---|---|
| ① 競合 canonical ID | **無し（GAP）** |
| ② 重複に見える理由 | 無し。**逆に、姓 `Morey` による偽陽性が 24 件ある** |
| ③ 証拠 | 上記 5-locus 表＋フィールド分解表 |
| ④ OBP への影響 | **1 行（`obp-beverage-2026-08:2bf7aa2512`）が解決不能のまま残る** |
| ⑤ 推奨（**実行しない**） | 新規 producer `Pierre Morey`（別名に `Domaine Pierre Morey`・`Morey-Blanc`／**`Morey` 単独は禁止**）＋ 新規 cuvée `Meursault Perrières 1er Cru` を起票。**`producer` / `name` / `id` / `subregion` の 4 locus のみで突合し、`description*` / `tasting*` / `obp_note*` / `terroir*` / `winemaking*` を突合対象から除外すること** |
| ⑥ confidence | **High**（不在側の対照が両方向で通っている） |

---

## Sources

**✅ 造り手の署名層（`morey-meursault.fr` —— 経路 ①×2 機関 ＋ ③ RDAP↔登記 で真正性確認済）**
- `https://www.morey-meursault.fr/`（21,579 B）— `<title>` = `Domaine Pierre Morey - Maison Morey Blanc - Viticulteurs à Meursault`
- `https://www.morey-meursault.fr/presentation/` — 家系・Lafon 分益・Leflaive régisseur・1992 年 Morey-Blanc 設立・ビオディナミ転換
- `https://www.morey-meursault.fr/savoir-faire/` — 栽培と白／赤の醸造工程
- `https://www.morey-meursault.fr/nos-vins/` — 全 53 品目（Domaine 17 / Maison 36）を `data-categories` で分類
- `https://www.morey-meursault.fr/vin/meursault-perrieres/`（26,050 字）— 当該キュヴェ
- `https://www.morey-meursault.fr/fichiers/meursault-perrieres-pierre-morey.pdf`（**309,168 B**・md5 `2e54ebb24844862c145af86d2cf1795d`）— 技術フィシュ
- `https://www.morey-meursault.fr/millesimes/`（58,832 字）— **2022 年の気象・収穫日**
- `https://www.morey-meursault.fr/mentions-legales/` — **2 法人の SIRET を明記**（`38480073600017` / `39807783400016`）
- `https://www.morey-meursault.fr/points-de-vente/`（462 字）— ⚠️ **本文が空**
- `https://www.morey-meursault.fr/robots.txt`（**23 B**・`User-agent:*` / `Disallow:` 空）

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: **10,434 URL / 2007-10-12 → 2026-05-13**
- `https://web.archive.org/web/20220813082609if_/http://www.morey-meursault.fr/fichiers/meursault-perrieres-pierre-morey.pdf`（**309,168 B**・md5 **現行版と同一**）— **2022 年ヴィンテージ当時の当該キュヴェ記述**

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search` — `code_commune=21412` で 23 法人（facet 実在を `21999`→0 で確認）。SIREN `398077834` / `384800736` / `305848939` の全フィールドを取得
- `opendata.agencebio.org/api/gouv/operateurs/?siret=…` — `39807783400016` → `numeroBio 148537`（`ENGAGEE` / `1998-07-16`）、`38480073600017` → `112425`（`ENGAGEE` / `2010-02-03`）、`30584893900016` → **0**。⚠️ **陰性対照は `99999999999999` → `nbTotal: 0`。`00000000000000` は `nbTotal: 2`（実在の 2 事業者が当該文字列を SIRET として持つ）ため対照に使えない**（本書で再現）。`?nom=MOREY` → 6 件（siret を照合し 2 件のみ採用）
- `extranet.inao.gouv.fr/fichier/pno-cdc-AOC-Meursault-cn250612.pdf`（952,374 B・md5 `432a00d9d61228349f22592173b32f24`）
- `extranet.inao.gouv.fr/fichier/PNOCDC-Meursault.pdf`（453,328 B・md5 `cadfca7a9f022fb57c299fbf1723c0bf`）
- `rdap.nic.fr/domain/morey-meursault.fr`（8,146 B）／`rdap.verisign.com/com/v1/domain/morey-meursault.com`（**404**）
- `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search` — `MOREY` 14 / `PERRIERES` 1（陽性対照 `BOLLINGER` **278**・陰性対照 `ZZQXNOTAREALTERM` 0）

**🏢 機関発行者**
- `https://certificat.ecocert.com/entreprise/8BF904DA-16CF-4C65-9534-B0533D925645`（37,143 B）— `DOMAINE PIERRE MOREY`・EU 2018/848 認証・**サイトへの外部リンク**
- `https://certificat.ecocert.com/entreprise/5B6070F6-DBB9-4C87-AD6F-B68418E366EC`（33,620 B）— `MOREY BLANC`・「Fabricant & Transformateur」のみ・**サイトリンクは 404**
- `https://www.biodyvin.com/en/our-members/125-domaine-pierre-morey.html` — Entry date 1998・Biodyvin certified・約 10 ha・アペラシオン一覧
- `https://www.demeter.fr/adherents-sitemap.xml` — 993 件の会員 URL 列挙（`morey` 0 件）

**⚠️ 沈黙・不到達**
- 🔴 `https://www.inao.gouv.fr/produit/meursault-blanc-7712` — **HTTP 403**（直接／WebFetch とも）。**homologué 版 CDC への機関経由の経路が閉じなかった。**
- 🔴 `https://www.morey-meursault.com/` — **DNS NXDOMAIN。**造り手自身の PDF が刷る URL が存在しない。
- ✅ `Points de vente` 頁が空 → **米国輸入者・販売店は造り手側から一切開示されていない。**
- ⚠️ 造り手は Facebook / Instagram / Twitter へリンクするが、**一次発信の検証可能性を担保できないため本書は採らない。**
- ⚠️ **商業・輸入業者・雑誌の散文は一切採っていない。**当該キュヴェ頁に載る第三者評（Burghound / Jasper Morris / Decanter / Vinous / Bill Nanson 等）は、**造り手が転載しているだけで一次ソースではない**ため、本書は事実として引用しない。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 3 法人全フィールド ＋ ✅ mentions légales の SIRET 2 件一致 ＋ 🏛 RDAP | **100%** |
| Overview | ✅ ＋ 🏢 Biodyvin（面積） | **90%** |
| History | ✅ 詳述（Lafon 分益・Leflaive 20 年・1992 年 Morey-Blanc）＋ 🏛 設立日が一致 | **95%** |
| Location | 🏛 CDC 2 版の climat 一覧（節指定・抽出生存証明つき）＋ ✅ 区画記述／⚠️ homologué 版は未取得 | **90%** |
| Farming | 🏛 Agence Bio 2 主体の `etatCertification`・`datePremierEngagement` ＋ 🏢 Biodyvin ＋ ✅ 造り手記述／⚠️ Demeter は完全性未証明 | **95%** |
| Winemaking | ✅ 白の全工程が一次／⚠️ 新樽比率・MLF・本数は非公表 | **80%** |
| Style | ✅ 当該 climat の記述が造り手直筆・**2022 年当時とバイト同一** | **90%** |
| Important Cuvées | ✅ 仕様 6 項目 ＋ ✅ 2022 年の気象・収穫日 ＋ Domaine/Maison 53 品目の分類 ／ 🔴 米国輸入者は不明 | **85%** |
| Canonical Conflict | 🔍 5-locus ＋ フィールド分解 ＋ 両方向の対照 | **100%** |
| **総合** | | **🔴 92%** |

reached_70: YES

**帯**: **High**。✅ 一次層が厚く（サイト 8 頁 ＋ 技術フィシュ PDF ＋ 2022 年の millésime 記述）、🏛 が独立に 5 系統（SIRENE / Agence Bio / INAO CDC / RDAP / TTB COLA）、🏢 が 2 系統（Ecocert / Biodyvin）、📄 が 10,434 URL。**ドメイン真正性は経路 ①（2 機関で独立）と経路 ③（RDAP registrant ↔ SIRENE siège、登記日 2006-12-14 が全資料に先行）で二重に閉じている。**
**天井の理由**: ① 新樽比率・MLF・生産本数が構造的に非公表、② homologué 版 CDC に機関経由で到達できなかった（403）、③ **ボトルの `Mis en bouteille par` 行を見ていない**ため Domaine/Maison の最終確定が物理ラベル待ち。

---

## Open Questions

1. 🔴 **【物理ラベル課題】このボトルの `Mis en bouteille par` 行は `Domaine Pierre Morey`（SIRET `39807783400016` / 9 rue Comte Lafon）か、`Morey-Blanc`（`38480073600017` / 13 rue Pierre Mouchoux）か。**
   ✅ **現行サイトの分類では `Meursault Perrières` は Domaine 側の唯一の Meursault 1er cru であり、Maison 側に Perrières は存在しない。**しかし 2022 年ヴィンテージのボトルそのものは見ていない。**確認すべきはラベルの 3 点だけ**: ① 表ラベルの生産者名フル表記（`Domaine Pierre Morey` か `Morey-Blanc` か）／② 裏または表下部の **`Mis en bouteille par …`** 行／③ そこに刷られた**郵便住所（`9 rue Comte Lafon` か `13 rue Pierre Mouchoux` か）**。**この 1 点で、有機認証年（1998 vs 2010）と `mixite`（Non vs Oui）のどちらを語ってよいかが決まる。**
2. ❓ **2022 年 `Meursault Perrières` の新樽比率・MLF の有無・生産本数。**✅ 非公表。**赤の工程や他キュヴェの数値を移してはならない。**
3. ❓ **米国輸入者。**🏛 COLA に帰属可能なレコードが無く（`MOREY` 14 件は全て別物または帰属不能）、✅ `Points de vente` 頁は空。**2019 年の `19043001000642`（brand `MOREY`・FRANCE・白・申請者 ELENTENY IMPORTS）が本生産者かは、登録簿からは決まらない。**
4. ❓ **`recherche-entreprises` が SIREN `384800736` の établissement `nom_commercial` に返す `FISPECA CREATIONS` の由来。**✅ 造り手側の資料に一切現れない。🔒 記録のみ。
5. ❓ **🏛 SIRENE の `nature_juridique = 6597` の公式ラベル。**✅ 自社は `EARL` と刷る。INSEE の法形態ノメンクラチュール API は認証必須・公開頁は 404 で、**本セッションではコードの正式名称を一次で取得できなかった。**
6. ❓ **Demeter France の会員名簿の完全性。**`adherents-sitemap.xml` は 993 件で陽性対照 5 件は通るが、既知のビオディナミ実践者が 1 軒ヒットしない。**「Demeter 会員でない」と言い切れる状態にない。**
7. ❓ **homologué 版（décret n° 2011-1689 の附属）Meursault CDC の全文。**INAO 製品フィシュが 403 のため、本書は PNO 2 版（2010 / 2025）の**一致部分のみ**を採った。
8. ❓ **なぜ造り手の現行 PDF が未登記ドメイン `morey-meursault.com` を刷り続けているのか。**📄 2022 年版も同一（バイト同一）。**未登記ドメインは第三者に取得されうるため、実務上のリスクである。**
