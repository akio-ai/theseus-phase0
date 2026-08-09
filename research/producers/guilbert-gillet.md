# Guilbert Gillet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Guilbert Gillet` を `producer` に持つレコードは実測 1 件**（`guilbert-gillet-savigny-rouge-2022`）。全文字列走査での出現数は `Guilbert` 4・`Gillet` 2・`Planchots` **1**。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **`384` は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 🔍 **`source_section` を持つ canonical レコードは実測 0 件**（`CDX-149` を本バッチで再確認）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・INAO cahier des charges・cadastre.data.gouv.fr・Agence Bio opendata・HVE annuaire・TTB COLA） ／ `🏢` **機関発行者**（BIVB / Vins de Bourgogne・Bureau Veritas Certification） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 印字 | vintage | 価格 | `_parts.label` | matcher |
> |---|---|---|---|---|---|---|
> | `obp-beverage-2026-08:bfcbc9f8e3` | `FRANCE \| RED > BURGUNDY` | `Savigny-lès-Beaune` | 2022 | $420 | 🔴 **`null`** | `unresolved` 0.0（`producer_state: exact`） |
> | `obp-beverage-2026-08:692bdf1965` | `FRANCE \| RED > BURGUNDY` | `'Les Planchots du Nord,' Savigny-lès-Beaune` | 2022 | $460 | `Les Planchots du Nord` | `unresolved` 0.0（`producer_state: exact`） |
>
> 🔴 **2 行とも `_parts.rank` が `null` である。メニューは `Les Planchots du Nord` に格付を一文字も刷っていない。**
>
> ---
>
> 🔴🔴 **【本ドシエの中心】ブリーフが指定した 2 つの問いは、いずれも法令・登記・地籍の本文だけで決着した。しかも答えは互いに逆向きである。**
>
> **① `Les Planchots du Nord` は premier cru ではない。村名（village）レベルの実在 lieu-dit である。**
> **したがって「格付を刷らない」というメニューの表記は正しい。`CDX-151`（メニューが誤りの側）ではなく `CDX-131`（メニューが正しくラベルを写している側）である。**
>
> **② その一方で、`Les Planchots du Nord` という文字列は canonical に実在する —— ただし *別のワインの* `winemaking_en` の中に、3 区画ブレンドの構成要素として。**
> 🔴🔴 **すなわち本生産者の 2 行は、`CDX-135` の「実在するのに取りこぼす」型と、その *完全な鏡像*「実在しないのに引き当ててしまう」型を、同時に 1 生産者の上に立てている。** → §Canonical Conflict `C-1` / `C-2`
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> 🔴 **造り手のドメインは、許された 3 経路のいずれでも導出できなかった。したがって CDX プローブは起動できていない。**
>
> | 経路 | 実測 | 結果 |
> |---|---|---|
> | ① 🏢 **機関ディレクトリの外部リンク** | 🏢 **BIVB / Vins de Bourgogne の Savigny-lès-Beaune 生産者一覧**（`comp_id=2278&action=viewFicheWithVigneron&id=399`・122,034 字）に **`Guilbert` は 0 ヒット・`Gillet` は 0 ヒット** | 🔴 **閉鎖**（フィシュ自体が無い） |
> | ② 🏢 **機関フィシュ本文のメール／サイトドメイン**（`CDX-134`） | 🏛 Agence Bio の当該事業者レコードは **`siteWebs: []`**・`telephone: null`。🏢 Bureau Veritas 証明書フィシュ（`certifie.bureauveritas.fr/organisme/184019`・8,743 字）は **住所のみ**、メール 0 件・外部リンク 0 件 | 🔴 **閉鎖** |
> | ③ 🏛 **RDAP registrant × INSEE siège 住所** | 候補ドメインが得られないため**起動不能** | 🔴 **閉鎖** |
> | 🔴 **名前順列によるドメイン推測** | **一切行っていない**（`D-2026-08-08-14`：通算 0/40、2 度「実在する無関係な事業」を返している） | — |
>
> 🔴 **したがって本書に `✅`（造り手の署名層）は一行も無い。**
> 🔴 **`📄` も 0 本である。**
> **辞退した URL（`CDX-45`）: 0 本。**robots.txt / ToS による辞退は本 run では一度も発生していない。
>
> ⚠️ **これが本ドシエの上限を決めている。**栽培の実践・醸造・スタイル・区画面積・樹齢・年産量について、**本書は造り手の言葉を一つも持たない。**
>
> ---
>
> 🔴 **【手順 1】🏛 INAO cahier des charges —— 抽出の生存証明を先に立てた（ブリーフ規則 6 / `CDX-132`）**
>
> ⚠️ **まず 3 本の URL が偽物だった。**`extranet.inao.gouv.fr/fichier/` に対する `CDCSavigny-les-Beaune.pdf` / `PNOCDC-Savigny-les-Beaune.pdf` / `CDC-Savigny-les-Beaune.pdf` は **いずれも HTTP 200 を返すが、実体は `Content-Type: text/html` の 6,901–6,905 B のエラーページ**（`<title>INAO Extranet</title>`）である。`CDX-106` / `CDX-143` の型。**本文を読まなければ「CDC が存在しない」と書くところだった。**
> ✅ **同一エンドポイントの陽性対照は生存**: `PNOCDC-Chassagne-Montrachet.pdf` → **HTTP 200 / `application/pdf` / 500,694 B**（md5 `be11beb8c54ba15ade4c535f2d8bc5ea`）。**したがって上の 3 本の失敗はエンドポイントの死ではなくファイル名の誤りである。**
>
> 🏛 **正しいファイル名は `PNOCDCSavigny-les-Beaune.pdf`（`PNOCDC` の後にハイフンが無い）。**
> **HTTP 200 / `application/pdf` / 444,875 B / md5 `b60bc8c28a64d1953c78643570defe05` / `pdftotext -layout` で 47,955 字抽出。**
>
> **🔴 抽出の生存証明（文書内対照語・4 通りの正規化で不変）**
>
> | 対照語 | raw | `\s*-\s*` 正規化 | ダイアクリティカル除去 | 両方 |
> |---|---|---|---|---|
> | `Savigny-lès-Beaune` | **24** | 24 | 24 | 24 |
> | `Beaune` | **34** | 34 | 34 | 34 |
> | `climat` | **14** | 14 | 14 | 14 |
> | `premier cru` | **12** | 12 | 12 | 12 |
> | `Vergelesses` | **6** | 6 | 6 | 6 |
> | `Dominode` | **1** | 1 | 1 | 1 |
> | 🔴 **`Planchots`** | 🔴 **0** | 🔴 **0** | 🔴 **0** | 🔴 **0** |
>
> 🔴 **ハイフン空白注入の直接検査**: `SAVIGNY\s+-\s*LES` → **0 件**、`Savigny\s+-\s*l` → **0 件**、`l[eè]s -` → **0 件**。一方 `lès\s*-\s*Beaune` は **29 件**。**すなわち本 PDF ではハイフン前後への空白注入は起きていない。**
> ✅ **抽出は生きている。したがって `Planchots` の 0 は「抽出の沈黙」ではなく「文書に無い」を意味する。**
>
> ⚠️ **`CDX-157` の検査も実施した。**本文書中 `LISTE DES CLIMATS` 相当の premier cru 一覧表は **offset 3,868 の 1 か所のみ**、`CAHIER DES CHARGES` の見出しはすべて `«SAVIGNY-LÈS-BEAUNE»` を伴う。**複数 AOC の束ではない。**
>
> ---
>
> 🔴🔴 **【手順 2】premier cru climat 一覧を自分で読んだ —— 22 件、`Les Planchots du Nord` は無い**
>
> 🏛 **IV.-2° b)**: `« Pour pouvoir adjoindre la mention « premier cru », les vins sont issus exclusivement des vignes situées dans l'aire parcellaire de production particulière telle qu'approuvée par l'Institut national de l'origine et de la qualité lors de la séance du comité national compétent du 14 février 1985. […] La liste des climats classés en premier cru figure dans le tableau ci-dessous : »`
>
> 🏛 **表の全 22 行（法令表記のまま・`COMMUNE / NOM DE CLIMAT / LIEUDIT`）**
>
> | # | NOM DE CLIMAT | LIEUDIT |
> |---|---|---|
> | 1 | Les Charnières | Les Charnières |
> | 2 | Les Talmettes | Les Talmettes |
> | 3 | Les Vergelesses | Aux Vergelesses (en partie) |
> | 4 | Bataillère | Aux Vergelesses (en partie) |
> | 5 | Basses Vergelesses | Basses Vergelesses |
> | 6 | Aux Fourneaux | Aux Fourneaux (en partie) |
> | 7 | Champ Chevrey | Aux Fourneaux (en partie) |
> | 8 | Les Lavières | Les Lavières (en partie) |
> | 9 | Aux Gravains | Aux Gravains |
> | 10 | Petits Godeaux | Petits Godeaux |
> | 11 | Aux Serpentières | Aux Serpentières (en partie) |
> | 12 | Aux Clous | Aux Clous (en partie) |
> | 13 | Aux Guettes | Aux Guettes (en partie) |
> | 14 | Les Rouvrettes | Les Rouvrettes (en partie) |
> | 15 | Les Narbantons | Les Narbantons |
> | 16 | Les Peuillets | Les Peuillets (en partie) |
> | 17 | Les Marconnets | Bas Marconnets |
> | 18 | La Dominode | Les Jarrons (en partie) |
> | 19 | Les Jarrons | Les Jarrons (en partie) |
> | 20 | Les Hauts Jarrons | Haut Jarrons |
> | 21 | Redrescul | Redrescut (en partie) |
> | 22 | Les Hauts Marconnets | Les Hauts Marconnets |
>
> 🔴 **`Les Planchots du Nord` はこの 22 件に無い。**
>
> ✅ **独立した第 2 の 🏛 公式ソースが行数まで一致した。**`inao.gouv.fr/produit/savigny-les-beaune-premier-cru-rouge-9525` は当 AOP が **「22 lieux-dits（ブルゴーニュでは climats と呼ばれる）を premier cru に分類している」** と記し、**`Les Planchots du Nord` はページのどこにも現れない。**同ページが挙げる homologation の根拠は **`Décret n° 2011-1792 du 5 décembre 2011`**（JORF n°0283 du 07/12/2011, p. 20696, texte n° 69）。
> ⚠️ **本書が本文を読んだ PDF は `Version n°2.2 du 21/09/2010` の procédure nationale d'opposition（PNO）文書であり、homologué 版そのものではない。**両者は **climat 数 22 で一致**しているが、**逐条で同一であることは証明していない**（ブリーフの警告どおり、同一 AOC の 2 版が逆の答えを出した先例がある）。→ `❓` Open Questions 5
>
> ---
>
> 🔴🔴 **【手順 3】では `Les Planchots du Nord` は何なのか —— 🏛 地籍で実在を確認した**
>
> 🏛 **`cadastre.data.gouv.fr`（etalab-cadastre / latest）の lieux-dits GeoJSON。**
> ⚠️🔴 **ここで新種の罠を踏みかけた（`CDX-209`）。**`geo.api.gouv.fr` によれば Savigny-lès-Beaune の **INSEE commune code は `21590`**（郵便番号 `21420`）である。ところが**誤って `21582` で取得した要求も HTTP 200 で 46,054 B の正常な lieux-dits GeoJSON を返した** —— 82 features / 64 lieux-dits。**その中に Savigny の climat は 1 つも無い**（`Dominode` `Narbantons` `Vergelesses` `Jarrons` すべて 0）。**コード違いは正常応答と区別がつかない。**
>
> 🏛 **正しい `21590` の実測**: **168 features / 144 の異なる lieu-dit 名。**
>
> 🔴 **`PLANCHOT` を含む地籍 lieu-dit は 2 件**:
> - 🏛 **`LES PLANCHOTS DU NORD`**
> - 🏛 `LES PLANCHOTS DE LA CHAMPAGNE`
>
> ✅ **同一データセット内の陽性対照（法令の premier cru 名が地籍に在るか）—— 17 語中 15 語が生存**:
> `LES NARBANTONS` / `AUX VERGELESSES` + `BASSES VERGELESSES` / `LES LAVIERES` / `AUX SERPENTIERES` / `AUX GUETTES` / `BAS MARCONNETS` + `LES HAUTS MARCONNETS` / `HAUTS JARRONS` + `LES JARRONS` / `LES CHARNIERES` / `LES TALMETTES` / `AUX GRAVAINS` / `LES GODEAUX` + `PETIT GODEAUX` / `LES PEUILLETS` / `ROUVRETTES` / `AUX CLOUS` / `REDRESCUT`。
> **したがって地籍データセットは生きており、`LES PLANCHOTS DU NORD` の存在は有効な存在である。**
>
> ⚠️ **対照が落ちた 2 語は、いずれも「不在」ではなく *綴りの相違* だった（`CDX-213`・`CDX-153` 同族）**:
> - **`Dominode`** → 地籍に該当名なし。**法令自身が `LIEUDIT` 欄に `Les Jarrons (en partie)` と書いている** —— `La Dominode` は climat 名であって地籍 lieu-dit 名ではない。**法令が内部で整合している。**
> - **`Fourneaux`** → 🔴 **法令は `Aux Fourneaux`、地籍は `AUX FOURNAUX`。**さらに 🔴 **法令自身が climat 名 `Redrescul` と lieudit 名 `Redrescut` を書き分け、地籍は `REDRESCUT`。**
> 🔴 **すなわち法令・地籍の突合は、ダイアクリティカルだけでなく母音の綴り差でも 0 を返しうる。**
>
> 🔴 **canonical が別レコードの `winemaking` で挙げる 3 区画は、3 つとも地籍に実在した**: `AUX CHAMPS DES PRUNIERS` / `LES PLANCHOTS DU NORD` / `AUX PETITS LIARDS`。
>
> ---
>
> 🔴🔴 **【手順 4】法令は「村名ワインが climat 名を刷ること」を明示的に想定している**
>
> 🏛 **II.- Dénominations géographiques et mentions complémentaires**:
> `« Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine ou de la mention « premier cru » ou de l'un et de l'autre pour les vins répondant aux conditions de production fixées pour ces mentions dans le présent cahier des charges. »`
>
> 🏛 **XII.-2° Règles de présentation et étiquetage — Dispositions particulières**（**決定的**）:
> `« Pour les vins issus de parcelles classées en premier cru telles que définies au point IV (2°), lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation et imprimé en caractères dont les dimensions […] ne devront pas dépasser celles de l'appellation. »`
> 🔴 `« Pour les vins issus des **autres parcelles**, lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation et imprimé en caractères dont les dimensions […] ne devront pas dépasser **la moitié** de celles de l'appellation. »`
>
> 🔴🔴 **法令は premier cru 区画と「その他の区画」の双方について climat 名の表示規則を定めている。すなわち「村名 AOC ＋ climat 名・格付表示なし」は cahier des charges が明示的に予定した表記である。**
> 🔴 **`Les Planchots du Nord` に格付が刷られていないのは、欠落でも誤りでもない。法令上そうあるべき姿である。**
>
> ---
>
> 🔴 **【手順 5】🏛 TTB COLA —— 本 run ではブロックされた。不在を報告してはならない**
>
> **ブリーフ規則 7 の訂正版レシピ（`CDX-188`）どおりに実行した**: `publicSearchColasBasicProcess.do` に `searchCriteria.productOrFancifulName` ＋ `searchCriteria.productNameSearchType=E` ＋ 12 か月窓（`01/01/2024`–`12/31/2024`、≤15 か月を満たす）を POST。
>
> | 照会 | HTTP | size | md5 | `Your support ID is:` | `Total Matching Records:` |
> |---|---|---|---|---|---|
> | ✅ **陽性対照 `BOLLINGER`**（`CHAMPAGNE` は死んでいる） | 200 | 51,922 | `6e66b9d6cc57e60bc058532b120563c3` | 🔴 **2 回** | 🔴 **無し** |
> | `PLANCHOTS` | 200 | 46,238 | `d49330e7865d1110b883abfcb067e4b5` | 🔴 **2 回** | 🔴 **無し** |
>
> 🔴🔴 **陽性対照がチャレンジ本文を返した。したがって本 run で COLA 照会は一度も実行できていない**（`CDX-133` の判別子・`CDX-111` の規律）。
> 🔴 **本書は「COLA に登録が無い」とは書かない。**
> 🔴 **`CDX-214`: ブリーフ規則 7 が伝える `CDX-182`（「COLA は必ずしもブロックされていない」）は、恒久的な解除ではなくセッション／IP 依存である。陽性対照は毎回引き直さなければならない。**
> 🔴 **COLA が使えていれば、本ドシエ最大の `❓`（ラベルに実際どう刷られているか・輸入名義）は直接解けた可能性が高い。これが本 run で失われた最大の情報である。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Guilbert Gillet`**（🔍 2 行とも同一・`producer_state: exact`） |
| **Canonical Name（本書の推奨）** | **`Guilbert Gillet`**（現行 canonical の表記と一致。変更不要） |
| 🏛 **法人名（Dénomination）** | **`DOMAINE GUILBERT GILLET`**（INSEE avis de situation 本文） |
| 🏛 **SIREN** | **`882011927`** |
| 🏛 **SIRET（siège・唯一の établissement）** | **`88201192700010`** |
| 🏛 **法形態 / NAF** | **SAS（`5710`）／ `01.21Z` Culture de la vigne** |
| 🏛 **設立 / 状態** | **2020-02-21 ／ `A`（活動中）・`date_fermeture` 無し**（`date_mise_a_jour` `2026-08-08T11:05:25`・`date_mise_a_jour_rne` `2026-07-27T12:00:02`） |
| 🏛 **Président（自然人）** | **`GUILBERT BENJAMIN GUY FRANCOIS`（生 1991-04）** |
| 🏛 **Directeur Général（法人）** | 🔴 **`LES BOUISSES`／SIREN `447971490`** → 下記 |
| 🏛 **Enseigne / Nom commercial** | 🔴 **無し**（`liste_enseignes: null` / `nom_commercial: null`） |
| 🏛 **établissement 数** | **1**（開設 1・閉鎖 0） |
| ✅ **公式サイト** | 🔴 **本調査では導出できなかった。**許された 3 経路すべて閉鎖（冒頭「手順 0」） |
| 🏛 **有機事業者登録** | 🔴 **有り。ただし `datePremierEngagement 2024-07-13`・état `C2`（転換 2 年目）** → §Farming |
| 🔍 **canonical id** | **`guilbert-gillet-savigny-rouge-2022`（1 件のみ）** |

### 🔴🔴 「Guilbert」と「Gillet」は 2 人の別人であり、後者は Paris の持株会社を通じて入っている

🏛 **登記が述べているのは、次の 3 点である。**

| | 🏛 **DOMAINE GUILBERT GILLET** | 🏛 **LES BOUISSES** |
|---|---|---|
| **SIREN** | **`882011927`** | **`447971490`** |
| **法形態 / NAF** | SAS（`5710`）／ **`01.21Z` ブドウ栽培** | SAS／🔴 **`64.20Z` 持株会社の活動** |
| **設立** | **2020-02-21** | **2003-03-13** |
| **状態** | **`A`** | **`A`** |
| **siège** | **2 CHEMIN DES PLANCHOTS, 21420 SAVIGNY-LES-BEAUNE** | 🔴 **49 RUE DE PONTHIEU, 75008 PARIS** |
| **Président** | **`GUILBERT BENJAMIN GUY FRANCOIS`（生 1991-04）** | 🔴 **`GILLET RENE ETIENNE MARCEL`（生 1946-08）** |
| **本ドメーヌにおける役職** | Président | 🔴 **Directeur Général（法人格として）** |

🔴🔴 **ドメーヌ名の後半 `Gillet` に対応する自然人が登記上に実在する: `René Etienne Marcel GILLET`（生 1946-08）。ただし彼は個人としてではなく、Paris 8 区に siège を置く持株会社 `LES BOUISSES`（NAF `64.20Z`）の président として、その法人が本ドメーヌの Directeur Général を務める、という形で入っている。**
🔴 **すなわち本ドメーヌは「1991 年生まれの栽培家」と「1946 年生まれの出資側」の 2 者構成である。**
⚠️🔴 **登記が述べて「いない」こと（本書は主張しない）**: 両者の血縁・出資比率・持分・`LES BOUISSES` が資金を出したか否か・どちらがワインを決めるか。**役職名以外の関係は一次資料で確認していない。** → `❓` Open Questions 2

### 🔴 同じ住所に閉鎖済みの個人事業者がもう 1 つある（`CDX-129` / `CDX-212`）

🏛 **`BENJAMIN GUILBERT`／SIREN `882575129`／Entrepreneur individuel（`1000`）／NAF `01.21Z`／設立 `2020-03-15`／状態 `C`（cessée）／唯一の établissement `88257512900011` は状態 `F`／住所は同じ `2 CHEMIN DES PLANCHOTS`／`dirigeant` は同一人物 `GUILBERT BENJAMIN GUY FRANCOIS`。**
🔴 **その enseigne は `SAS DOMAINE GUILBERT GILLET` である** —— 個人事業者名義が SAS の名を掲げている。

🔴🔴 **2 つの公的エンドポイントが食い違った（`CDX-212`・`CDX-141` / `CDX-159` の再現）**
- 🏛 `recherche-entreprises` は SIREN `882575129` に **`date_fermeture: null`** を返す（状態は `C`、開設 établissement 数は `0`）。
- 🏛 **INSEE avis de situation（`88257512900011`・PDF 168,513 B）本文は `Etablissement fermé depuis le 15/03/2020` と刷る。**
🔴 **閉鎖日は PDF にしか存在しない。しかもその日付は設立日（2020-03-15）と同一である —— この個人事業者は登記された日に閉じている。**

🔴 **したがって `CDX-129` の問い（2022 年の収穫を行った法人は今も存在するか）は明快に片づく: 2022 年 8–9 月の収穫時点で活動していたのは SAS `DOMAINE GUILBERT GILLET`（2020-02-21 設立・現在も `A`）ただ 1 社である。**

### ⚠️ 同一住所に別の生産者がいる。混同禁止

🏛 **`2 CHEMIN DES PLANCHOTS, 21420 SAVIGNY-LES-BEAUNE` には、登記上さらに 2 社が siège を置く。**
- 🏛 **`DOMAINE CLOS DE LA CHAPELLE (LOUIS BOILLOT - DOMAINE LOUIS BOILLOT)`／SIREN `821756327`／NAF `01.21Z`／設立 2016-08-01／`A`／`est_bio: true`**
- 🏛 **`LES CLIMATS`／SIREN `995021011`／NAF `68.20B`（不動産賃貸）／設立 2025-12-10／`A`**

🔴 **住所の一致は同一性の証明ではない**（`CDX-103`）。**本書は 3 社の関係について何も主張しない。** → `❓` Open Questions 3

---

## Overview

🔴 **本ドシエが一次資料で確定できたのは、次の 5 系統である。**

**①** 🏛 **`DOMAINE GUILBERT GILLET`（SIREN `882011927`）は 2020-02-21 設立の SAS・ブドウ栽培業（`01.21Z`）で、Savigny-lès-Beaune の `2 chemin des Planchots` に唯一の établissement を置き、現在も活動中である。** → §Identity
**②** 🏛 **Président は 1991 年 4 月生まれの `Benjamin Guy François Guilbert`。Directeur Général は Paris の持株会社 `LES BOUISSES` であり、その président が `René Etienne Marcel Gillet`（1946 年 8 月生）である。** → §Identity
**③** 🏛 **メニューの `Les Planchots du Nord` は Savigny-lès-Beaune の地籍に実在する lieu-dit だが、cahier des charges の premier cru 22 climat には含まれない。村名レベルの climat 表示であり、格付を刷らないのは法令上正しい。** → 冒頭 手順 2–4 / §Important Cuvées
**④** 🏛 **有機認証は実在するが、`datePremierEngagement` は 2024-07-13、生産状態は `C2`（転換 2 年目・2025 年参照）である。OBP の 2022 年産は、この engagement より 2 年前の収穫である。** → §Farming
**⑤** 🏛 **2022 年産赤は、法令上 2023-05-31 以降 消費者向け販売が可能。2026-08 のリスト掲載は法令と整合する。** → §Important Cuvées

🔴 **`✅`（造り手自身の言葉）は本書に一行も無い。**
⚠️ **したがって栽培の実践・醸造・スタイル・区画面積・樹齢・年産量については、本書は何も主張しない。**
⚠️🔴 **canonical レコードはこれらを豊富に記述しているが、それは THÉSEUS 内部データ（🔍）であって一次資料ではない。本書はそれを事実として引用しない。**その真偽は §Canonical Conflict で扱う。

---

## History

🔴 **本書の「歴史」は、すべて 🏛 登記の日付である。造り手が語った沿革は一行も取得していない。**

| 🏛 日付 | 出来事（**登記が述べたことのみ**） |
|---|---|
| **2003-03-13** | `LES BOUISSES`（SIREN `447971490`・SAS・NAF `64.20Z` 持株会社・Paris 8 区）設立。**président は `GILLET RENE ETIENNE MARCEL`（生 1946-08）。** |
| **2016-08-01** | 同住所となる `DOMAINE CLOS DE LA CHAPELLE (LOUIS BOILLOT…)`（SIREN `821756327`）設立。 |
| 🔴 **2020-02-21** | 🔴 **`DOMAINE GUILBERT GILLET`（SIREN `882011927`・SAS・NAF `01.21Z`）設立。** |
| **2020-03-15** | 🔴 **個人事業者 `BENJAMIN GUILBERT`（SIREN `882575129`）登記。**🔴 **同日付で établissement は閉鎖されている**（INSEE avis 本文）。enseigne は `SAS DOMAINE GUILBERT GILLET`。 |
| **2022 年 8–9 月** | 🔍 **OBP の 2 本のヴィンテージ（2022）の収穫期。**🏛 **この時点で活動していたのは SAS `882011927` のみ。** |
| 🔴 **2024-07-13** | 🔴 **Agence Bio への `datePremierEngagement`（有機転換の開始）。**認証機関 Bureau Veritas Certification France（`FR-BIO-10`）、`etatCertification: ENGAGEE`。 |
| **2025-12-10** | 同住所に `LES CLIMATS`（SIREN `995021011`・NAF `68.20B`）設立。 |
| **2026-08-08 現在** | 🔴 **`DOMAINE GUILBERT GILLET` は `A`。`date_fermeture` 無し。** |

⚠️🔴 **上の表を「ドメーヌの物語」として読んではならない。**
**登記は法人の設立・住所・役職・状態しか述べない。「誰がどこで修業したか」「畑をいつ何 ha 取得したか」「誰を師と仰ぐか」は、いずれも本調査が一次資料で確認していない。** → §Staff Notes ⚠️ / §Canonical Conflict `C-3`

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Bourgogne — Côte de Beaune 🏛 |
| 🏛 **Commune** | **Savigny-lès-Beaune（郵便番号 `21420`・INSEE commune code `21590`）** |
| 🏛 **住所（siège）** | **2 CHEMIN DES PLANCHOTS, 21420 SAVIGNY-LES-BEAUNE** |
| 🏛 **座標（INSEE）** | **`47.0458457925895, 4.85014669381595`** |
| 🏢 **第 2 の機関による住所確認** | 🏢 **Bureau Veritas Certification 証明書フィシュ**: `DOMAINE GUILBERT GILLET / 2 CHEMIN DES PLANCHOTS / 21420 / Savigny-lès-Beaune` |

🔴 **ドメーヌの所在地名「chemin des Planchots」は、メニューが刷るキュヴェ名 `Les Planchots du Nord` と同じ地名に由来する。**🏛 **地籍にも `LES PLANCHOTS DU NORD` と `LES PLANCHOTS DE LA CHAMPAGNE` の 2 つの lieu-dit が実在する。**
⚠️ **ただし「ドメーヌがその区画を所有する」ことを登記も地籍も述べていない。道路名と区画名の一致は所有の証明ではない。** → `❓` Open Questions 1

### 🏛 AOC `Savigny-lès-Beaune` の法的定義（INAO cahier des charges PNO v2.2 / 21-09-2010・homologation は `Décret n° 2011-1792 du 05/12/2011`）

| | |
|---|---|
| **地理的範囲** | 🏛 **Côte-d'Or 県 `Savigny-lès-Beaune` の 1 コミューンのみ**（収穫・醸造・熟成すべて） |
| **色と種類** | 🏛 **tranquille の白または赤** |
| **補足地理呼称** | 🏛 **`Côte de Beaune` は赤の tranquille に限る**（付す場合は不可分・同一書体同一寸法同一色） |
| **区画承認** | 🏛 **INAO 全国委員会 1985 年 2 月 14 日の会合**（村名・premier cru とも） |
| **premier cru climat 数** | 🏛 **22**（CDC 表・INAO produit ページとも一致） |
| **赤の cépage** | 🏛 **主要品種 `pinot noir N`／補助品種 `chardonnay B` `pinot blanc B` `pinot gris G`**（各区画内で合計 **15 %** まで） |
| **白の cépage** | 🏛 **`chardonnay B` と `pinot blanc B`** |
| **植栽密度（法定下限）** | 🏛 **9,000 pieds/ha 以上。畝間 ≤ 1.25 m、株間 ≥ 0.50 m** |
| **収量（赤・村名）** | 🏛 **50 hl/ha**（butoir **58 hl/ha**） |
| **収量（赤・premier cru）** | 🏛 **48 hl/ha** |
| **収量（白・村名）** | 🏛 **57 hl/ha**（butoir **64 hl/ha**）／premier cru 白 butoir **62 hl/ha** |
| **補糖後の総アルコール上限** | 🏛 **13.5 %**（村名）／**14 %**（premier cru climat 由来） |
| **禁止事項** | 🏛 **連続圧搾機（pressoirs continus）禁止・木片（morceaux de bois）の使用禁止** |
| **熟成（赤）** | 🏛 **収穫翌年 5 月 15 日まで**（白は 4 月 15 日まで）。熟成中の容器温度 ≤ 25 °C |
| **販売開始（赤）** | 🏛 **収穫翌年 5 月 31 日以降**（白は 4 月 30 日以降） |

⚠️ **収量の数値は、旧値と新値が併記（旧値に取り消し線）される PNO 文書から読んでいる**（例: 赤は `40 50`、白は `45 57`）。**本書は新値を採った。**⚠️ **homologué 版と逐語同一であることは証明していない。** → `❓` Open Questions 5
⚠️ **上表は AOC の法的枠であって、この造り手の畑ではない。**`Guilbert Gillet` の所有区画・面積・樹齢は、本調査で一つも確定していない。

---

## Farming

🔴 **この節は 3 つの公的登録簿だけで構成されている。造り手の実践については何も主張しない。**
🔴 **`CDX-76` / `CDX-138` に従い、認証を「生産者レベルの真偽値」として扱わない。以下はすべて 機関 × 期間 × scope × 法人 の 4 軸で書いてある。**

### 🏛 ① Agence Bio 事業者レジストリ（`opendata.agencebio.org`）— **登録は在る。ただし 2024 年から**

| 項目 | 🏛 実測値 |
|---|---|
| **numeroBio** | **`63975`** |
| **raisonSociale** | **`DOMAINE GUILBERT GILLET`** |
| **SIRET** | **`88201192700010`**（＝ SAS の siège。個人事業者側ではない） |
| **gerant（本文表記）** | **`Benjamin Guilbert`** |
| **認証機関** | 🏛 **Bureau Veritas Certification France（`FR-BIO-10`）** |
| **etatCertification** | **`ENGAGEE`**（`dateSuspension` `null` / `dateArret` `null`） |
| 🔴 **datePremierEngagement** | 🔴🔴 **`2024-07-13`**（`dateNotification` も `2024-07-13T09:07:44`） |
| 🔴 **scope（production）** | **`Raisin de cuve`（code `01.21.12`）— これ 1 件のみ** |
| 🔴 **生産状態** | 🔴🔴 **`C2`**（`anneeReferenceControle: 2025`） |
| **annuaireActivites** | `Viticulture` ／ **categories** `Vente aux consommateurs` ／ **mixite** `Non` |
| **siteWebs** | 🔴 **`[]`（空）** → ドメイン導出経路②を閉じた |
| **dateMaj** | `2025-07-28` |

✅ **陽性対照（同一パラメータ `siret=`）**: 1 本目 `82175632700018` は **`nbTotal: 0`（対照失敗）**。🔴 **`CDX-111` に従い、この時点で不在を報告することを差し控えた。**2 本目 **`51542025500033`（`VIGNOBLE DES CABOTTES - SAVIGNY`・engagement 2019-06-27）→ `nbTotal: 1`。生存。**
**したがって以降の `siret=` 照会結果は有効である。**
🏛 **`siret=88257512900011`（閉鎖済み個人事業者）→ `nbTotal: 0`。**（有効な不在）

🔴🔴 **この節で最も重要な事実。**
**`datePremierEngagement` は `2024-07-13` である。OBP の 2 本はいずれも `2022` 年産 —— 収穫は 2022 年 8–9 月であり、有機転換の開始より約 2 年前である。**
🔴 **さらに 2025 年参照の生産状態は `C2`（転換 2 年目）であって、`AB`（認証取得済み）ではない。**
🔴 **したがって「2022 年産のこのワインは有機認証ワインである」とは、登録簿からは一切導けない。**
⚠️ **これは「2022 年に有機的な栽培をしていなかった」ことの証明でもない。**認証は opt-in であり、engagement 以前の実践について登録簿は何も述べない。**実践については本書は何も主張しない。**
🔴 **`biodynamie`（ビオディナミ）については、本調査が引いたどの登録簿にも記載が一つも無い。**

### 🏛 ② `recherche-entreprises` の `complements.est_bio`

| SIREN | 法人 | `est_bio` |
|---|---|---|
| **`882011927`** | **DOMAINE GUILBERT GILLET** | **`true`** |
| `882575129` | BENJAMIN GUILBERT（EI・閉鎖） | **`false`** |

⚠️ **`est_bio: true` は真偽値であり、`C2`（転換中）か `AB`（認証済）かを区別しない。**🔴 **この 1 ビットだけを見て「オーガニック」と書くと、上記 ① の日付と状態が消える。**

### 🏛 ③ HVE — `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（data.gouv、`au 01/06/2025`、CSV 3,240,226 B）

🔴 **`CDX-98` に従い、`grep` せず Python で明示 decode（`utf-8-sig` / `utf-8` は position 43 の `0xE9` で失敗 → `latin-1`）し、`csv.DictReader`（delimiter `;`）で読んだ。実測 25,329 行。**

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照 `SAS T.P.A.`**（`LEFLAIVE` は死んでいる） | 🔴 **1 行。生存。**`21200 BEAUNE / COTE-D'OR / 認証日 29/03/2024` |
| `Nom ou Raison sociale` に `GUILBERT`（全国） | **1 行。うち `COTE-D'OR` は 0 行。** |
| `Nom ou Raison sociale` に `GILLET`（全国） | **12 行。うち `COTE-D'OR` は 0 行。** |
| `Code Postal == 21420` | **11 行。**`EARL DOMAINE MAURICE CHAPUIS` / `EARL DOMAINE PHILIPPE GIRARD` / `EARL DOMAINE PHILIPPE ET ARNAUD DUBREUIL` / `PLAIT MICHEL & DIDIER` / `SCEA DOMAINE JEAN-BAPTISTE LEBREUIL` / `SAS DOMAINE RAPET` / `SCEA DU DOMAINE POISOT-PIGUET` / `SCEA DOMAINE DUBREUIL-FONTAINE` / `EI ISABELLE DOUDET` / `SCE AGNES ET JEAN JACQUES GIRARD` / `SCEA GUILLEMOT PIERRE`。🔴 **`GUILBERT GILLET` は無い。** |

⚠️ **HVE は opt-out（カバー率 ~29 %）であり、不在は signal ではない**（`CDX-138`）。**この不在は `2025-06-01` 時点のスナップショットに対するものである。**

### 🔴 結論（この節が主張できる最大値）

🔴 **有機の登録は実在する。ただし engagement は 2024-07-13、scope は `Raisin de cuve` のみ、状態は `C2`（転換中）、保有法人は SIREN `882011927` である。**
🔴🔴 **OBP の 2022 年産は、この engagement の 2 年前の収穫であり、有機認証の射程に入らない。**
🔴 **ビオディナミ・HVE については、記録が一つも無い。**

---

## Winemaking

🔴 **本調査は醸造について造り手の記述を一行も取得していない。**
**全房／除梗・圧搾・発酵容器・樽・新樽比率・熟成月数・SO2・清澄／濾過・瓶詰め・分析値 —— いずれも主張しない。**
⚠️🔴 **canonical はこれらを詳細に記述しているが（除梗 100 %・旧樽のみ 18 か月・無清澄無濾過・手作業瓶詰 1 日約 900 本など）、それは THÉSEUS 内部データであって一次資料ではない。本節はそれを事実として採用しない。** → §Canonical Conflict `C-3`

🏛 **法令が課す下限・禁止事項だけを、法令の言葉として記録する（造り手の実践ではない）。**
- 🏛 **禁止**: `« Les pressoirs continus sont interdits. »`（連続圧搾機の禁止）／`« L'utilisation de morceaux de bois est interdite. »`（木片の使用禁止）
- 🏛 **混植区画の赤**: `« Les vins rouges produits à partir de parcelles complantées en mélange de plants, sont vinifiés par assemblage de raisins. »`
- 🏛 **補糖後の総アルコール上限**: **13.5 %**（村名）／**14 %**（premier cru climat 由来）
- 🏛 **熟成（赤）**: `« Les vins rouges font l'objet d'un élevage au minimum jusqu'au 15 mai de l'année qui suit celle de la récolte. »` 熟成中の容器温度は **25 °C 以下**に管理されること
- 🏛 **販売開始（赤）**: `« […] les vins rouges ne sont mis en marché à destination du consommateur qu'après le 31 mai de l'année qui suit celle de la récolte. »`
- 🏛 **瓶詰ロット**: 事業者は分析証明および `registre` を管理機関の求めに応じ提示する義務。裸瓶の保管庫は **5 °C〜22 °C**

⚠️ **上記は AOC の全生産者に等しく課される条件であって、`Guilbert Gillet` を特徴づける情報ではない。**

---

## Style

🔴 **本ドシエはスタイルについて一切主張しない。**
**造り手のテイスティングノートが存在せず（公式サイト未導出・🏢 BIVB にフィシュ無し）、🏢 機関のノートも取得できていない。**
⚠️ **`CDX-140`: 機関・造り手いずれのテイスティングノートも、ヴィンテージをまたいで逐語的に再利用される。仮に第三者ノートが見つかっても 2022 のものとは限らない。**
⚠️🔴 **canonical の `tasting_note` / `tasting_en`（赤いベリー・チェリー・プラム／塩気のミネラル 等）は一次資料の裏付けを持たない。ソムリエが「造り手いわく」として読み上げてはならない。** → §Staff Notes ⚠️ ⑦

---

## Important Cuvées

### 🔍 OBP 掲載分（THÉSEUS intake より・**全 2 本・両方 `unresolved` 0.0・両方 2022 年の赤**）

| # | row_id | 印字 | `_parts.label` | `_parts.rank` | VT | 価格 | 🏛 **法令上の standing（本書の中心的判定）** |
|---|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:bfcbc9f8e3` | **`Savigny-lès-Beaune`** | 🔴 **`null`** | `null` | **2022** | **$420** | ✅ **村名 AOC `Savigny-lès-Beaune`（赤）。**climat 名を伴わない表示は II が明示的に許す |
| 2 | `obp-beverage-2026-08:692bdf1965` | **`'Les Planchots du Nord,' Savigny-lès-Beaune`** | `Les Planchots du Nord` | 🔴 **`null`** | **2022** | **$460** | 🔴🔴 **村名 AOC ＋ 村名レベル climat（lieu-dit）。premier cru ではない。格付を刷らないのが法令上正しい** |

### 🔴🔴 `Les Planchots du Nord` の statutory standing —— 3 つの 🏛 ソースが一致した

| 問い | 🏛 ソース | 実測 |
|---|---|---|
| **premier cru climat か？** | 🏛 INAO CDC `IV.-2° b)` の 22 行表（抽出生存を証明済み） | 🔴 **否。22 climat に含まれない。`Planchots` は文書全体で 0 ヒット（4 通りの正規化で不変）** |
| **同上（第 2 の公式ソース）** | 🏛 `inao.gouv.fr/produit/…-premier-cru-rouge-9525` | 🔴 **否。「22 lieux-dits」と明記し、`Les Planchots du Nord` は現れない** |
| **そもそも実在する地名か？** | 🏛 `cadastre.data.gouv.fr`（commune `21590`・168 features / 144 lieux-dits・対照 15/17 生存） | ✅ **実在する。`LES PLANCHOTS DU NORD`** |
| **村名ワインが climat 名を刷ってよいか？** | 🏛 INAO CDC `II` ＋ `XII.-2°` | ✅ **よい。**`XII.-2°` は **premier cru 以外の区画**について climat 名の文字寸法規則（appellation の **半分以下**）を定めている |

🔴🔴 **結論: `Les Planchots du Nord` は「premier cru climat」でも「架空の名」でもなく、Savigny-lès-Beaune の実在する村名レベル lieu-dit である。メニューが格付を刷っていないのは、法令が要求する正しい表記である。**
✅ **本件は `CDX-151`（メニューが誤りの側）ではない。`CDX-131`（メニューが正しくラベルを写しており、綴りの差だけが問題）に近い形である。**

⚠️ **本書が主張しないこと**: このボトルが **単一区画（monopole ないし単一 lieu-dit）** であること。**法令は climat 名を刷る条件を「その区画由来であること」と定めるが、本調査はこのボトルの区画構成を確認していない。** → `❓` Open Questions 1
⚠️ **価格差（$420 → $460、1.10 倍）は premier cru との格差というより同格内の区画差と整合的だが、これは推論であって証拠ではない。本書は価格から格付を導かない。**

### 🏛 2022 年産の法令上の販売可能性

🏛 **熟成は最低 2023-05-15 まで、消費者向け販売は 2023-05-31 以降。**
🔴 **2026-08 のリストに 2022 年産が載っていることは法令と整合する。**
⚠️ **これは「このボトルが実在する」ことの証明ではなく、「法令が禁じていない」ことの確認である。**

### 🔍 canonical 側の対応（詳細は §Canonical Conflict）

🔍 **canonical は `Guilbert Gillet` のレコードを 1 件しか持たない**（`guilbert-gillet-savigny-rouge-2022`・`name: "Savigny-lès-Beaune Rouge"`）。
🔴 **メニューは 2 本を刷っている。canonical の 1 件は 1 行目（`label: null`・$420）に対応し、2 行目（`Les Planchots du Nord`・$460）に対応する canonical レコードは存在しない。**

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① サヴィニー・レ・ボーヌの造り手。今夜の 2 本はどちらも 2022 年の赤で、同じ村の中の「広い方」と「区画名つき」。**
「**サヴィニー・レ・ボーヌの造り手**です。**今夜は 2 本、どちらも 2022 年の赤**。**村名のサヴィニー**と、**『レ・プランショ・デュ・ノール』という区画名がついたもの**、という組み立てです。」

**② 『レ・プランショ・デュ・ノール』に格付が書かれていないのは、間違いではない。**
「**この区画名には、プルミエ・クリュのような格付は付きません。**
**サヴィニー・レ・ボーヌのプルミエ・クリュは法令で 22 区画と決まっていて、その一覧にこの名前は入っていないからです。**
**一方で、フランスの地籍にはこの区画名が実在します。**
**法令は、プルミエ・クリュ以外の区画についても『区画名を書いてよい（ただし文字は産地名の半分以下）』と定めていますので、**
**『格付なしで区画名だけ』というこの表記が、法令どおりの正しい姿です。**」

**③ ドメーヌの名前は 2 人の名字である。**
「**『ギルベール・ジレ』は、2 つの名字が並んだ名前です。**
**フランスの商業登記では、代表者が 1991 年生まれのバンジャマン・ギルベール、**
**そして共同で経営に入っているのがジレ家の側（1946 年生まれのルネ・ジレ）です。**
**それ以上の関係については、こちらから確かなことは申し上げられません。**」

### 追加で使える一手

- **産地の枠**: 「**サヴィニー・レ・ボーヌは、コート・ド・ボーヌの中でも 1 つの村だけで完結する AOC** です。**収穫も醸造も熟成も、この村の中で行うことが法令で決められています。**」
- **区画の話に逃がす**: 「**この村のプルミエ・クリュは 22 区画。**『**レ・ヴェルジュレス**』『**ラ・ドミノード**』『**レ・ナルバントン**』といった名前が並びます。**今夜の『プランショ・デュ・ノール』はその一覧の外にある、村名クラスの区画名です。**」
- **ドメーヌの住所**: 「**ドメーヌの所在地が『シュマン・デ・プランショ（プランショ小道）』という名前なんです。**」⚠️ **ただし「だからその畑を持っている」とは言わない**（登記も地籍もそれを述べていない）。
- **2022 年について**: 「**2022 年産の赤は、法令上 2023 年 5 月 31 日以降に販売できるようになったものです。**（**熟成は最低でも 2023 年 5 月 15 日まで**と決められています。）」
- **品種**: 「**サヴィニーの赤は、主要品種がピノ・ノワール**です。**補助品種として シャルドネ・ピノ・ブラン・ピノ・グリ が区画あたり合計 15 % まで認められています。**」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が沈黙している**）

1. 🔴🔴 **「レ・プランショ・デュ・ノールはプルミエ・クリュだ」と言わない。**
   **🏛 cahier des charges の premier cru 一覧 22 件に無く、🏛 INAO の produit ページにも現れない。**（**逆に「存在しない畑だ」とも言わない —— 🏛 地籍に実在する。**）
2. 🔴🔴 **「オーガニック（ビオ）のワインです」と 2022 年産について言わない。**
   🏛 **Agence Bio の `datePremierEngagement` は `2024-07-13`、生産状態は `C2`（転換 2 年目）。2022 年の収穫は engagement の 2 年前である。**
   （**登録が無いことは実践していないことの証明ではない。実践については何も言わない。**）
3. 🔴🔴 **「ビオディナミ」と言わない。** **本調査が引いたどの登録簿にも記載が一つも無い。**
4. 🔴🔴 **「馬で耕している」「1 日 900 本を手作業で瓶詰めしている」「旧樽だけで 18 か月」と言わない。**
   **これらは canonical（社内 DB）の記述であって、一次資料の裏付けを本調査は一つも取得していない。**造り手の公式サイトは導出できず、🏢 BIVB にフィシュが無く、🏛 COLA はブロックされた。
5. 🔴🔴 **「ジャッキー・トリュショの弟子」「ラムブレイ／ド・モンティーユ／オー・ブリオンで修業した」と言わない。**
   **経歴を述べる一次資料を本調査は一つも持っていない。**
6. 🔴 **創業年・面積・区画数・年産・樹齢を言わない。**
   🏛 **`2020-02-21` は「法人 SAS の設立日」であって「ドメーヌの創業年」ではない。**「3.6 ha」「1950 年代植樹」「樹齢約 70 年」はいずれも登記・法令・地籍のどこにも無い。
7. 🔴 **テイスティングノートを造り手の言葉として語らない。** **公式の記述が一行も無い。**
8. 🔴 **第三者点数を言わない。**
9. ⚠️ **「同じ住所のクロ・ド・ラ・シャペル（ルイ・ボワイヨ）と同じドメーヌだ」と言わない。**
   🏛 **`2 chemin des Planchots` には別 SIREN の法人が 3 つ登記されている（`882011927` / `821756327` / `995021011`）。住所の一致は同一性ではない。**
10. ⚠️ **「公式サイトに載っている」「輸入元の資料にある」と言わない。** **本調査は造り手の公式サイトを一つも確認していない（許された 3 経路すべて閉鎖）。**
11. ⚠️ **「2022 年はまだリリースされていない」と言わない。** 🏛 **法令上は 2023-05-31 以降 販売可能である。**
12. ⚠️ **「バンジャマン・ギルベールとルネ・ジレは親子／親戚だ」と言わない。** **登記は役職しか述べない。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **3 件を escalate する。いずれも本書では実行していない。**🔒 **記録のみ。canonical も matcher も一切変更していない。**

### `C-1` — 🔴🔴 `label: null` 行が canonical に実在するのに落ちている（`CDX-135` / `-147` / `-174` の 6 例目・`CDX-211`）

① **canonical ID**: **`guilbert-gillet-savigny-rouge-2022`**（`producer: "Guilbert Gillet"`・`vintage: "2022"`・`color: "Rouge"`）
② **OBP 行**: `obp-beverage-2026-08:bfcbc9f8e3`（`_parts.label: null`・`unresolved` / `0.0`・`producer_state: exact`）
③ **バイト単位の実測（ブリーフ指定の検査）**:

| canonical フィールド | 値 | メニュー文字列 `Savigny-lès-Beaune`（`53617669676e792d6cc3a8732d426561756e65`）との関係 |
|---|---|---|
| 🔴 **`subregion`** | **`Savigny-lès-Beaune`** | 🔴🔴 **バイト単位で完全一致（`==` が `True`）** |
| **`classification`** | `Savigny-lès-Beaune AOC` | **部分集合として含む** |
| **`name`** | `Savigny-lès-Beaune Rouge` | **部分集合として含む** |
| **`tags[1]`** | `Savigny-lès-Beaune` | **完全一致** |
| **`source_section`** | 🔴 **存在しない** | ✅ **`CDX-149` を再確認: canonical 928 件中 `source_section` を持つのは 0 件。キュヴェ名の繰り上がりは起きていない** |

🔴🔴 **すなわち matcher は、`subregion` にバイト単位で完全一致する文字列を持つ同一生産者・同一ヴィンテージ・同一色のレコードを目の前にしながら、`confidence 0.0` / `unresolved` を出している。**
🔍 **evidence 行は `'Guilbert Gillet' の canonical キュヴェ 1 件に一致無し: 'savigny les beaune'` と刷る —— 比較対象が `name`（`Savigny-lès-Beaune Rouge`）だけであり、`subregion` も `classification` も読んでいないことを自ら示している。**
④ **OBP への影響**: 🔴 **本来 1 対 1 で解決すべき行が未解決のまま残り、昇格時に重複レコードを生む。**
⑤ **推奨（未実行）**: **`unresolved` 行の突合に `subregion` / `classification` を含めること。**⚠️ **ただし `C-2` を読むまで実装してはならない —— 単純な全文一致への拡張は、次項で誤結合を生む。**
⑥ **Confidence**: 🔴 **High**（バイト単位の実測）

### `C-2` — 🔴🔴 その完全な鏡像。`Les Planchots du Nord` は canonical に「在る」が、**別のワインの構成要素として**（新種・`CDX-211`）

① **canonical ID**: **同じ `guilbert-gillet-savigny-rouge-2022`**
② **OBP 行**: `obp-beverage-2026-08:692bdf1965`（`_parts.label: "Les Planchots du Nord"`・`unresolved` / `0.0`）
③ **バイト単位の実測**: 🔴 **canonical 928 件全文で `Planchots` は 1 ヒットのみ。その 1 ヒットは次の場所にある。**

| canonical フィールド | 出現形 |
|---|---|
| 🔴 **`winemaking_en`** | `« Blend of three plots: Aux Champs des Pruniers, **Les Planchots du Nord**, Aux Petits Liards. »` |
| （`winemaking` 和文） | 「オー・シャン・デ・プルニエ」「**レ・プランショ・デュ・ノール**」「オー・プティ・リアール」**の 3 区画をブレンド** |
| `name` / `classification` / `subregion` | 🔴 **いずれにも無い** |

🔴🔴 **すなわち canonical が持つ唯一の `Les Planchots du Nord` は、「レ・プランショ・デュ・ノールという名のワイン」ではなく、「レ・プランショ・デュ・ノールを *3 分の 1 として含む* 別のワイン」の説明文である。**
🔴🔴 **メニューの 2 行目に対応する canonical レコードは存在しない。これは真の不在である。**
🔴🔴 **したがって本生産者の 2 行は、単一の matcher 欠陥の *両側* を同時に示している ——**
- **1 行目 = 実在するのに落とす（`C-1`・false miss）**
- **2 行目 = 実在しないのに引き当てうる（`C-2`・false join）**

🔴 **`C-1` の素朴な修正（「`unresolved` 行を canonical の全文に当てる」）を実装すると、2 行目が `guilbert-gillet-savigny-rouge-2022` に結合する。**
🔴 **その結合は「ブレンドの構成区画」を「単一区画キュヴェ」として同一視するものであり、$420 のワインと $460 のワインを 1 本に潰す。**
④ **OBP への影響**: 🔴🔴 **重複 1 件（1 行目の取りこぼし）と誤結合 1 件（2 行目）が、`match_state` で一括処理すると同時に発生する。**`CDX-136` が A. Margaine で観測した構造が、ここでは**同一 canonical レコードを共有する 2 行**という、より密な形で現れている。
⑤ **推奨（未実行）**: **突合に使うフィールドを `name` / `classification` / `subregion` / `tags` に限定し、`winemaking*` / `description*` / `obp_note*` などの散文フィールドを絶対に含めないこと。**🔴 **散文フィールドは「このワインが何であるか」ではなく「このワインが何から作られたか」を書いており、意味論が逆である。**
⑥ **Confidence**: 🔴 **High**（canonical 全文走査の実測 1 ヒットとその位置）

### `C-3` — ⚠️ canonical の散文が、一次資料の裏付けを持たないまま断定的である（`CDX-146` 型・`CDX-167` の逆）

① **canonical ID**: `guilbert-gillet-savigny-rouge-2022`
② **なぜ衝突に見えるか**: 🔴 **`CDX-167` が測ったのは「`exact`/`1.0` が prose の *無い* レコードに結合する」ケースだった。本件はその逆で、`unresolved`/`0.0` のレコードが *極めて豊富な* prose を持つ。**`description` / `description_en` / `producer_bg` / `winemaking` / `winemaking_en` / `tasting_note` / `obp_note` の 7 フィールドが、経歴・区画・樹齢・面積・醸造・瓶詰速度まで具体的に記述する。
③ **証拠（🏛 が裏づけた部分と、裏づけられなかった部分）**:

| canonical の記述 | 🏛 一次資料の状態 |
|---|---|
| 「ベンジャマン・ギルベール（**1991 年生**）」 | ✅ **裏づけあり。**登記 `GUILBERT BENJAMIN GUY FRANCOIS`・`date_de_naissance 1991-04` |
| 「**2020 年**に設立」 | ✅ **裏づけあり。**SAS 設立 `2020-02-21` |
| 「サヴィニーの畑と小さな醸造所」「サヴィニー・ルージュ」 | ✅ **裏づけあり。**siège は Savigny-lès-Beaune・NAF `01.21Z` |
| 「レ・プランショ・デュ・ノール」等 **3 区画名** | ✅ **地名としては裏づけあり。**3 つとも 🏛 地籍 `21590` に実在 |
| 「畑は**ビオロジック**」 | 🔴 **2022 年産については裏づけ無し。**Agence Bio engagement は **2024-07-13**・状態 `C2` |
| `tags` の **`Biodynamic`** | 🔴🔴 **裏づけ皆無。**どの登録簿にも記載が無い |
| 「**3.6 ha**」「**1950 年代植樹**」「樹齢約 70 年」「1 日約 900 本」「旧樽 18 か月」「馬で耕作」 | 🔴 **裏づけ無し。**登記・法令・地籍のいずれも述べない。造り手の一次資料は 0 件 |
| 経歴（ラムブレイ／ド・モンティーユ／E.ギガル／トランバック／オー・ブリオン／トリュショ） | 🔴 **裏づけ無し** |
| 🔴 **`Gillet` 側の存在** | 🔴🔴 **canonical は一言も触れていない。**🏛 登記は `LES BOUISSES`（SIREN `447971490`）が Directeur Général であり、その président が `GILLET RENE ETIENNE MARCEL`（生 1946-08）だと述べる。**ドメーヌ名の半分が説明されていない。** |

⚠️ **本書は「canonical の記述が誤りだ」とは言わない。**登記・法令・地籍は面積・樹齢・醸造・経歴について肯定も否定もしない。**述べられるのは「本調査の一次資料では確認できなかった」ということだけである。**
🔴 **ただし `Biodynamic` タグと、2022 年産に対する「ビオロジック」の含意の 2 点は、🏛 Agence Bio の日付と状態に照らして *積極的に誤解を招く*。**
④ **OBP への影響**: ⚠️ **ソムリエがこの散文をそのまま読み上げると、認証状態（`C2`・2024 年 engagement）と食い違う説明を客に行う。**
⑤ **推奨（未実行）**: **① `tags` から `Biodynamic` を外すか出典を付す ② ビオロジック記述にヴィンテージ限定と engagement 日付を添える ③ `producer_bg` に `Gillet` 側（`LES BOUISSES` / René Gillet）を補う ④ 面積・樹齢・瓶詰速度に `source` を付す。**
⑥ **Confidence**: **Medium-High**（🏛 の日付と状態は High。prose 全体の当否判定には造り手の一次資料が要る）

---

## Sources

### 🏛 公的登記・法令・地籍

| # | ソース | 実測 |
|---|---|---|
| 1 | 🏛 **`recherche-entreprises.api.gouv.fr`** — `q=guilbert gillet&code_commune=21590` | `total_results 2`（`882011927` / `882575129`）。`q=guilbert` では 4 件（同住所の `821756327` / `995021011` を含む） |
| 2 | 🏛 **同 API** — `q=447971490` | `LES BOUISSES`・NAF `64.20Z`・Paris 8 区・président `GILLET RENE ETIENNE MARCEL`（生 1946-08） |
| 3 | 🏛 **INSEE avis de situation** `api-avis-situation-sirene.insee.fr/identification/pdf/88201192700010` | HTTP 200 / `application/pdf` / **180,247 B**。`Dénomination: DOMAINE GUILBERT GILLET` / `Catégorie juridique 5710 - SAS` |
| 4 | 🏛 **同** `…/88257512900011` | HTTP 200 / **168,513 B**。🔴 **`Etablissement fermé depuis le 15/03/2020`** / `Enseigne: SAS DOMAINE GUILBERT GILLET` |
| 5 | 🏛 **INAO cahier des charges** `extranet.inao.gouv.fr/fichier/PNOCDCSavigny-les-Beaune.pdf` | HTTP 200 / `application/pdf` / **444,875 B** / md5 `b60bc8c28a64d1953c78643570defe05` / `pdftotext -layout` **47,955 字**。Version n°2.2 du 21/09/2010（PNO） |
| 6 | 🏛 **INAO produit** `inao.gouv.fr/produit/savigny-les-beaune-premier-cru-rouge-9525` | **「22 lieux-dits classés en premier cru」**・homologation `Décret n° 2011-1792 du 05/12/2011` |
| 7 | 🏛 **`cadastre.data.gouv.fr`** — `etalab-cadastre/latest/geojson/communes/21/21590/cadastre-21590-lieux_dits.json.gz` | HTTP 200 / **76,457 B** / **168 features・144 lieux-dits**。`LES PLANCHOTS DU NORD` 実在 |
| 8 | 🏛 **`geo.api.gouv.fr/communes`** | Savigny-lès-Beaune = code **`21590`**・CP `21420` |
| 9 | 🏛 **Agence Bio opendata** `opendata.agencebio.org/api/gouv/operateurs/?siret=88201192700010` | `nbTotal 1`・numeroBio `63975`・**engagement `2024-07-13`**・`C2`・Bureau Veritas `FR-BIO-10` |
| 10 | 🏛 **HVE annuaire**（data.gouv・`au 01/06/2025`） | CSV **3,240,226 B**・`latin-1` + `csv.DictReader(delimiter=';')` で **25,329 行**。`21420` は 11 行、`GUILBERT GILLET` 無し |
| 11 | 🏛 **TTB COLA** `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` | 🔴 **ブロック。**陽性対照 `BOLLINGER` も `Your support ID is:` ×2 |

### 🏢 機関発行者

| # | ソース | 実測 |
|---|---|---|
| 12 | 🏢 **BIVB / Vins de Bourgogne** — Savigny-lès-Beaune 生産者一覧（`comp_id=2278&action=viewFicheWithVigneron&id=399`） | HTTP 200 / **122,034 字**。✅ **陽性対照生存**（`Ponnelle` 6・`Ampeau` 6・`Arnoux` 6・`Bichot` 6・`Belin` 6・`Girard` 8）／🔴 **`Guilbert` 0・`Gillet` 0** |
| 13 | 🏢 **Bureau Veritas Certification** `certifie.bureauveritas.fr/organisme/184019` | HTTP 200 / **8,743 B**。`DOMAINE GUILBERT GILLET / 2 CHEMIN DES PLANCHOTS / 21420 / Savigny-lès-Beaune`。**メール 0・外部リンク 0** |

### 🔍 THÉSEUS 内部

| # | ソース | 実測 |
|---|---|---|
| 14 | 🔍 `migration/out/export/db_wine_canonical.json`（read-only） | 928 要素・`producer` 異なり **383**・`Guilbert Gillet` は **1 件**・`Planchots` は **1 ヒット**（`winemaking_en` 内）・`source_section` を持つレコード **0 件** |
| 15 | 🔍 evidence packet `b26/guilbert-gillet.json` | OBP 2 行・canonical 1 件 |

### ✅ / 📄

🔴 **`✅`（造り手の署名層）: 0 件。**🔴 **`📄`（Internet Archive）: 0 件。**
**理由は冒頭「手順 0」のとおり、ドメイン導出の許された 3 経路がすべて閉鎖したためである。**
**辞退した URL（`CDX-45`）: 0 本。**

---

## Confidence

| 節 | 到達度 | 主な根拠 / 欠落 |
|---|---|---|
| **Identity** | **95 %** | 🏛 2 法人 + 持株会社の完全な登記。SIREN / SIRET / 法形態 / NAF / 設立 / 状態 / 役員（生年月まで）。欠落は enseigne のみ（そもそも無い） |
| **Overview** | **85 %** | 🏛 のみで 5 系統。造り手の自己記述が皆無 |
| **History** | **70 %** | 🏛 登記の日付のみ。**創業経緯・修業歴・畑取得の物語は 0** |
| **Location** | **95 %** | 🏛 住所・座標・commune code・地籍 144 lieux-dits・AOC 法的枠を本文から。所有区画は不明 |
| **Farming** | **90 %** | 🏛 3 登録簿を 4 軸（機関 × 期間 × scope × 法人）で。陽性対照は全経路で生存（Agence Bio は 2 本目で成功）。**実践は 0** |
| **Winemaking** | **25 %** | 🏛 法令の下限・禁止事項のみ。**造り手の実践は一行も無い** |
| **Style** | **5 %** | 🔴 **一次資料 0。本書は何も主張しない** |
| **Important Cuvées** | **95 %** | 🔴 **本ドシエの最高到達点。**中心的問い（`Les Planchots du Nord` の statutory standing）を 🏛 3 ソースの一致で決着。抽出生存も証明済み |
| **Staff Notes** | **90 %** | 芯 3 点すべてに 🏛 の裏づけ。禁止事項 12 件 |
| **Canonical Conflict** | **95 %** | 🔴 **バイト単位の実測で 3 件。うち `C-2` は新種（false miss と false join の同時発生）** |
| **Sources** | **95 %** | 15 ソース・すべて size / md5 / 行数つき。陽性対照の生死も記録 |
| 🔴 **総合** | 🔴 **77 %** | **`✅` / `📄` 層が完全に空であることが唯一かつ決定的な制約。**🏛 層は本バッチ最高水準に近い |

reached_70: YES

⚠️ **この 77 % は「造り手について 77 % 分かった」ではなく、「本ドシエの各節が主張しうる最大値に対して 77 % 埋まった」である。**
🔴 **`Style` 5 % と `Winemaking` 25 % は、造り手の声が一切回収できないことの直接の帰結であり、追加の 🏛 作業では埋まらない。**

---

## Open Questions

1. ❓🔴 **`Les Planchots du Nord` のボトルは、実際に当該 lieu-dit の単一区画から造られているか。**
   🏛 **地名の実在と法令上の表示適格は確定した。しかしこのボトルの区画構成は確認していない。**⚠️ **ドメーヌの所在地が `chemin des Planchots` であることは、当該区画の所有を意味しない。**
   → **解ける経路**: 🏛 COLA のラベル画像（本 run ではブロック）／✅ 造り手の公式資料（未導出）。

2. ❓🔴 **`Benjamin Guilbert` と `René Gillet` / `LES BOUISSES` の関係は何か。**
   🏛 **登記が述べるのは役職（Président / Directeur Général）だけである。**血縁・出資比率・持分・意思決定の所在はいずれも未確認。
   → **解ける経路**: 🏛 INPI-RNE の actes（本 run で未取得）／BODACC の公告。

3. ❓ **`2 chemin des Planchots` の 3 法人（`882011927` / `821756327` `Clos de la Chapelle - Louis Boillot` / `995021011` `LES CLIMATS`）は、施設を共有しているのか、単に同一番地に登記しているだけか。**
   🏛 **登記は住所の一致しか述べない。**

4. ❓ **2022 年産のラベルには何がどう刷られているか**（`Savigny-lès-Beaune` の後に `Les Planchots du Nord` が半分以下の文字寸法で置かれているか／`Côte de Beaune` を伴うか／輸入者名義）。
   🔴 **🏛 COLA が唯一の直接経路であり、本 run ではブロックされた。**

5. ❓⚠️ **本書が読んだ CDC は `Version n°2.2 du 21/09/2010` の PNO 文書である。2022 年収穫を支配した homologué 版（`Décret n° 2011-1792 du 05/12/2011` 系列の最新）と逐条同一か。**
   ✅ **premier cru climat 数 22 は 2 つの公式ソースで一致した**が、**収量等の数値は PNO の新旧併記から新値を採っている。**⚠️ **ブリーフの警告どおり、同一 AOC の 2 つの公式版が逆の答えを出した先例がある。**

6. ❓ **2022 年当時、畑がどのように耕作されていたか。**
   🏛 **Agence Bio の engagement は 2024-07-13 であり、それ以前について登録簿は沈黙する。**⚠️ **沈黙は否定ではない。**
