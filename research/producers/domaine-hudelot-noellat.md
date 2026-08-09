# Domaine Hudelot-Noëllat

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Hudelot-Noëllat"` を持つレコードは実測 4 件**（`hudelot-noellat-le-charme-2014` / `hudelot-rsv` / `hudelot-richebourg` / `hudelot-les-suchots`）。
> 🔴 **全文字列走査（NFD 除去 + lowercase、全フィールド）で `hudelot` または `noellat` を含むレコードは実測 15 件。**内訳は本ドメーヌ 4 ／ **`Domaine Hudelot-Baillet` 4**（別法人・同じシャンボール村）／ **`Domaine Leroy` 7**（`description` 中の `Domaine Charles Noëllat` 買収記述）。**`Hudelot` も `Noëllat` も、単独では一意キーにならない。**
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`www.domaine-hudelot-noellat.com` 本体 ＋ 同ドメインが配信する各キュヴェの技術フィシュ PDF） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令・公的登録簿**（`recherche-entreprises`/SIRENE・`geo.api.gouv.fr`・INAO 産品登録・BO-AGRI・Agence Bio opendata・RDAP/Verisign・TTB COLA） ／ `🏢` **機関発行者** ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:6c20fb121c` | `FRANCE \| RED > BURGUNDY` | `'Les Charmes,' Chambolle-Musigny Premier Cru` | 2014 | $1,180 | `candidate` 0.0（`producer:alias` / `cuvee:candidate` / `vintage:candidate`） |
>
> 🔴 **本バッチで唯一の `cuvee_state: candidate` 行である。**下記 §「`candidate` とは何か」で、この状態が **この intake ファイルにおいて実際に何を指しているか**を先に機械計測した。**「ほぼ正しい」の意味ではない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> `https://web.archive.org/cdx/search/cdx?url=domaine-hudelot-noellat.com&matchType=domain&output=json&fl=timestamp,original,mimetype,statuscode,digest,length&collapse=digest&limit=200`
>
> | 項目 | 実測 |
> |---|---|
> | 行数（`collapse=digest`） | **124** |
> | 日付幅 | **2017-06-26 → 2026**（年別 2017:35 / 2018:21 / 2019:9 / 2021:4 / 2022:43 / 2023:2 / 2024:6 / 2025:3 / 2026:1） |
> | 捕捉の空白 | **2020 年が 0 件。**⚠️ 1 年の空白はあるが、前後の資産パスと `digest` が連続しており、テナント交替の痕跡は無い |
> | ドメイン乗り換えの痕跡 | **無し。**2017 年の `assets/vin/vougeot/`・`assets/vin/chambolle/Alain_Hudelot.png`・`assets/importateur/` と、2026 年ライブの資産パスが同一体系 |
> | 🔴 **OBP のヴィンテージ（2014）を挟む捕捉** | **無い。**最古の捕捉は **2017-06-26**、🏛 RDAP のドメイン登録は **2015-10-22**。**2014 年当時のこのドメインは存在しない。**→ 2014 年物そのものの造り手記述は Archive からは回収できない |
> | 📄 **最重要の復元** | `20171005043024` の `js/app.min.f19d2a27.js` を `id_` 生再生で取得。**MD5 `2ccc376a8b6e0c7687d0d6ed1d2e3517`、2026-08-09 のライブ配信ファイルと バイト完全一致（149,676 字）。**→ **造り手の全キュヴェ技術データは 2017-10 以降 一度も改訂されていない。** |
> | 辞退した URL（`CDX-45`） | **1 本**（下記） |
>
> 🔍 **`CDX-45` の判定 —— 辞退 1 本・実測コスト $0**
> ✅ `robots.txt` は **実在する平文**（`text/plain`、本文に `User-agent: *` を確認。`CDX-156` の「SPA 殻が `robots.txt` を騙る」型ではない）。内容は **`Disallow: /mentions-legales` の 1 行のみ**。
> 🔴 **`mentions légales` は本来 SIRET・法的運営者を刷る頁であり、真正性経路の本命である。本書はこれを取得しなかった**（ライブ・Archive の `20240326014030` 捕捉とも）。
> ✅ **コストは 0 と実測した。**制限外の兄弟 path（各キュヴェの技術フィシュ PDF）が**同じ情報を刷っている**：`Domaine Hudelot-Noëllat / 5 ancienne RN 74, 21220 Chambolle-Musigny / tel +33 (0)3 80 62 85 17 / fax +33 (0)3 80 62 83 13 / mail contact@domaine-hudelot-noellat.com / web www.domaine-hudelot-noellat.com`。**この住所は 🏛 SIRENE の siège `5 ANCIENNE ROUTE NATIONALE 74 21220 CHAMBOLLE-MUSIGNY` と実質一致する。**→ 経路 ②③ が制限外で閉じた。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 「文字列がそれらしい」では採用していない（`CDX-93` / `CDX-185` / Batch 27 の「機関リンクだけでは足りない」）**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関の外部リンク | ⚠️ **閉じていない。**🏛 INAO 産品頁（`chambolle-musigny-premier-cru-les-charmes-8804`）は ODG（`Syndicat de défense des AOC Chambolle-Musigny…`）と OC（SIQOCERT）を刷るが、**個別生産者へのリンクは持たない。** | ❌ |
> | ② 公式フィシュ本文のメールドメイン | ✅ **閉じた。**造り手自身が配信する技術フィシュ PDF（`assets/wine/Domaine_Hudelot-Noellat_Chambolle-Musigny_Premier-Cru_Les-Charmes.pdf`、414,656 B、`application/pdf`）のフッターが **`mail : contact@domaine-hudelot-noellat.com`** を刷る。**⚠️ 同一 HTML には Web 制作会社 Aneox の `contact@aneox.com` も在る（`CDX-185` 型）——本書が採ったのは前者のみ。** | ✅ |
> | ③ RDAP ↔ 登記 siège | ✅ **閉じた。**🏛 RDAP（`rdap.verisign.com/com/v1/domain/DOMAINE-HUDELOT-NOELLAT.COM`、HTTP 200／陰性対照 `ZZQXNOTAREALDOMAIN99999.COM` は 404）: **registration `2015-10-22T17:08:37Z`／expiration `2026-10-22`／status `active`／registrar `Namebay SAM`。**🔴 **登録日 2015-10-22 は、本書が依拠する全資料（最古の Archive 捕捉 2017-06-26）に先行する。**ドロップ→再登録の窓が存在しない。さらにフィシュの siège 住所が SIRENE と一致。 | ✅ |
> | 補強 | 🔍 **サイト本文の人名が登記と一致する。**✅「Fondé en 1962 par Alain Hudelot … géré par son petit-fils, Charles van Canneyt」／🏛 SIRENE `901464206` の dirigeants に **`VAN CANNEYT` Charles Alain Georges（1988 年生・gérant）** と **`HUDELOT (NOELLAT)` Odile Charlotte Jeanne（1939 年生・associée）**。 | ✅ |
>
> ⚠️ **ドメイン推測は本書でも 0/4 だった。**`hudelot-noellat.com`／`hudelotnoellat.com` は Archive に 2015 年の捕捉があるが 🏛 RDAP は **404（未登録）**、`hudelot-noellat.fr` は CDX 0 行。**採用したのは推測が当たったからではなく、②③ が独立に閉じたからである。**
>
> ---
>
> 🔴🔴 **【手順 0-c】`candidate` はこの intake ファイルで実際に何を指すか —— 推定せず数えた（`CDX-311`）**
>
> intake 704 行を Python で明示 decode して集計（`grep` 不使用）:
>
> | フィールド | `exact` | `alias` | `candidate` | `unresolved` |
> |---|---|---|---|---|
> | `match_state` | 89 | 65 | **16** | 534 |
> | `producer_state` | 518 | 32 | **1** | 153 |
> | `cuvee_state` | 216 | 74 | **16** | 398 |
> | `vintage_state` | 154 | 0 | **16** | 534 |
>
> 🔴 **`cuvee_state == "candidate"` は 16 行。これは 1 つの状態ではなく、機構の異なる 2 集団が同じラベルの下に畳まれている。**
>
> | 型 | 行数 | `proposed_canonical_cuvee` | `evidence` が述べる内容 |
> |---|---|---|---|
> | **A：列挙された曖昧性** | **9 行**（Gosset ×2 / Roederer ×3 / Philipponnat / Egly-Ouriet / Bérêche ／＋ Pommery は生産者階層の candidate） | **`null`** | 「ラベル `X` が canonical の **2〜4 キュヴェに同程度に該当し一意に決まらない**」——**候補名は散文の中にだけ列挙される** |
> | **B：単一の無根拠な推測** | **7 行**（Ramonet ×2 / de Montille ×4 / **本行**） | **1 件だけセット** | 「**文字列類似のみ（ratio 0.87〜0.91）… 同定根拠なし。**」——matcher 自身が同定根拠の不在を宣言している |
>
> 🔴 **候補「集合」を保持する機械可読フィールドは存在しない。**A 型 9 行の候補集合は `evidence` の日本語散文を構文解析しない限り復元できず、B 型 7 行では候補は**常に 1 件**で、代替案は記録されない。
> 🔴 **したがって `candidate` は「ほぼ正しい」を意味しない。**A 型では「≥2 件が等しく該当」、B 型では「1 件の当て推量」を意味する。**本行は B 型である。**
> 🔍 `evidence` に「候補」「candidates」の語を含む行は **0 行**（機械確認）。
> ⚠️ `confidence` は 16 行すべて **0.0**。ただしこれは `vintage_state != exact` の AND ゲートの帰結であり、それ自体は情報を持たない。
> 🔴 **本書は §Canonical Conflict `C-1` で、この 1 件の候補を 6 locus に分解して照合した。結論は「候補レコードは正しく、matcher が唯一使った locus（label）が canonical 側で壊れている」である。**

---

## Identity

**Canonical Name**: `Domaine Hudelot-Noëllat`
（🏛 SIRENE `nom_raison_sociale` = `DOMAINE HUDELOT-NOELLAT`／✅ サイトの表記は **`Domaine Hudelot-Noëllat`**、トレマ有り）

**Aliases**

| 別名 | 層 | 根拠 |
|---|---|---|
| `Alain Hudelot-Noellat` | ⚠️ メニュー／流通側 | OBP 行の `source_producer_raw`。**造り手の現行資料にこの綴りは 0 回。**創業者名（Alain Hudelot）＋ 妻の旧姓（Noëllat）に由来する旧世代表記 |
| `Hudelot-Noëllat` | ✅ | ✅ サイト `<title>` が `Hudelot Noëllat`（ハイフン無し）、本文は `Hudelot-Noëllat` |
| `ALAIN HUDELOT` | 🏛 | **2014 年物を造った法人の登記名そのもの**（§Location 参照） |
| 🔴 `Hudelot` 単独 | **使用禁止** | 🏛 `recherche-entreprises` `q=Hudelot` は全国 **232 件**、Côte-d'Or だけで **79 件**。うち NAF `01.21Z`（ぶどう栽培）が **同じシャンボール村に 2 件**：本ドメーヌと **`DOMAINE HUDELOT BAILLET`（SIREN `451563118`・21 rue Basse・gérant LE GUEN）**。他に `DOMAINE PATRICK HUDELOT`（Villars-Fontaine）、`BERNARD HUDELOT`・`HENRY HUDELOT`（同）。**コミューンでも NAF でも分離できず、SIREN でしか分離できない。** |
| 🔴 `Noëllat` 単独 | **使用禁止** | 🏛 `q=Noellat&departement=21` は **33 件**。ヴォーヌ-ロマネ村だけで NAF `01.21Z` が **`DOMAINE MICHEL NOELLAT`（378880975）／`EARL DU VIGNOBLE GEORGES NOELLAT`（388646846）／`INDIVISION NOELLAT MICHEL`（429246952）／`AS SIRUGUE NOELLAT`（830908356）**、さらに `MAXIME CHEURLIN NOELLAT`（808777726）。**シャンボール村にも別の `MARCEL NOELLAT`（778173492・閉鎖）が在る。**加えて canonical 側では `Domaine Leroy` の 7 レコードが `Domaine Charles Noëllat` を本文に持つ |

🔍 **トレマの計測（両方向で検証した）**
`recherche-entreprises` に `q=Noellat` と `q=Noëllat` を投げると **結果は 33 件で完全に同一**、`q=Hudelot Noellat` と `q=Hudelot Noëllat` も **3 件で同一**。→ **この登録簿はダイアクリティカルを畳む。**⚠️ **一方 canonical の `producer` フィールドは `Domaine Hudelot-Noëllat`（トレマ有り）で固定されており、メニュー綴り `Noellat` との素朴な完全一致は 0 件になる。**本書の走査は全て NFD 除去後に行った。

| 出典 | 綴り |
|---|---|
| OBP メニュー | `Alain Hudelot-Noellat`（トレマ無し） |
| canonical `producer` | `Domaine Hudelot-Noëllat`（トレマ有り） |
| 🏛 SIRENE `nom_raison_sociale` | `DOMAINE HUDELOT-NOELLAT`（トレマ無し・全角大文字） |
| ✅ サイト本文 | `Hudelot-Noëllat`（トレマ有り） |
| ✅ フィシュ PDF 見出し | `DOMAINE HUDELOT-NOELLAT`（トレマ無し）／フッターは `Domaine Hudelot-Noëllat`（有り）——**同一 PDF 内で不統一** |

---

## Overview

✅ **ヴージョ／シャンボール-ミュジニー境のコート・ド・ニュイに拠る、ピノ・ノワール専業のドメーヌ。**造り手自身の記述は **「Fondé en 1962 par Alain Hudelot, le domaine compte 10 hectares répartis sur 4 villages et 15 appellations. Il est aujourd'hui géré par son petit-fils, Charles van Canneyt.」**（1962 年 Alain Hudelot 創業／10 ha／4 村／15 アペラシオン／現在は孫の Charles van Canneyt が運営）。

🔍 **「10 ha」は造り手の公表キュヴェ表と一致しない。**✅ 15 キュヴェの `area` を合計すると **8.78 ha**。⚠️ 差 1.22 ha の説明は造り手の資料に無い（メタヤージュ／買い葡萄／未公表区画のいずれとも書かれていない）。**「約 10 ha」と語るのは造り手の自称としてのみ許され、「所有 10 ha」と断定してはならない。**

✅ 4 村は **ヴォーヌ-ロマネ／シャンボール-ミュジニー／ヴージョ／ニュイ-サン-ジョルジュ**（キュヴェ表から導出、造り手の「4 villages」と整合）。グラン・クリュは **リシュブール・ロマネ-サン-ヴィヴァン・クロ・ド・ヴージョ**。

🔴 **OBP の 1 行は `Chambolle-Musigny 1er Cru "Les Charmes" 2014`。**このキュヴェは ✅ 造り手のキュヴェ表に **`Chambolle-Musigny 1er Cru - Les Charmes`** として実在し、🏛 INAO 産品登録にも **`Chambolle-Musigny premier cru Les Charmes`** として登録されている。**canonical が持つ `"Le Charme"` という名は、造り手の全資料に 0 回しか現れない**（§Canonical Conflict `C-1`）。

---

## History

✅ **1962 年、Alain Hudelot がドメーヌを創設**（サイト本文）。⚠️ **これ以上の沿革を造り手は公表していない。**買収・分割・世代交代の年表は ✅ 層に存在しない。

🏛 **登記から確定できる範囲**（推測を入れない）:

| 事実 | 実測 |
|---|---|
| ドメーヌ名の `Noëllat` は誰か | `HUDELOT (NOELLAT)` **Odile Charlotte Jeanne（1939 年生）** —— 🏛 SIREN `901464206` および `438871279` の associée。旧姓 Noëllat |
| Charles van Canneyt の続柄 | ✅ サイト「**son petit-fils**（Alain Hudelot の孫）」。🏛 登記が独立に裏付ける: 同社 associée に **`VAN CANNEYT (HUDELOT)` Claire（1964 年生）** と **`GAUNOUX (HUDELOT)` Delphine（1967 年生）** が並び、gérant が **`VAN CANNEYT` Charles Alain Georges（1988 年生）** と **`GAUNOUX` Henri（1991 年生）**。**姓の括弧内が旧姓を表す SIRENE の慣行に従えば、Hudelot 家の娘 2 名がそれぞれ van Canneyt 家・Gaunoux 家に嫁ぎ、その子世代が gérant を務める構図になる** |
| 🔴🔴 canonical との矛盾 | canonical `hudelot-rsv` は **「2011年にベルギー人投資家シャルル・ファン・カネイトが取得」／`Belgian investor Charles van Canneyt acquired it in 2011`** と書く。✅ と 🏛 は **一族内承継**を示しており、「外部投資家による取得」ではない。→ `C-3` |

⚠️ **「2011 年」という年そのものは本書では検証できていない。**🏛 登記に 2011 年の出来事は無く（下表）、✅ も年を書かない。**canonical の「2011」は本書が肯定も否定もしない。**否定したのは「ベルギー人投資家が取得した」という**性格づけ**のみである。

---

## Location

🏛 **AOC 側**（INAO 産品登録 `chambolle-musigny-premier-cru-les-charmes-8804`、HTTP 200。陽性対照 `…-les-amoureuses-8799` = 200、陰性対照 `/produit/8799`〜`/produit/8820` の数字のみ経路は **27 件すべて 404**、綴り違い `chambolle-musigny-premier-cru-les-charmes-{8794..8822}` も **8804 以外すべて 404**）:

- 登録名: **`Chambolle-Musigny premier cru Les Charmes`**／`Vin tranquille`
- 統括法令: **`Décret n° 2011-1545 du 14 novembre 2011 relatif à l'appellation d'origine contrôlée « Chambolle-Musigny »` — JORF n°0266 du 17 novembre 2011 page 19291 texte n° 31**
- 🏛 INAO 本文: **「L'AOP Chambolle-Musigny englobe notamment 24 lieux-dits (appelés "climats" en Bourgogne) classés en premiers crus, le grand cru AOP Musigny … et la majeure partie de l'AOP Bonnes-Mares」**
- 🔴 **他コミューンの `Charmes` を持ち込んでいないことの根拠**: 🏛 INAO 本文 **「L'aire géographique ne couvre que la commune de Chambolle-Musigny」**。**AOP Chambolle-Musigny の地理的領域はシャンボール-ミュジニー 1 村のみ**であるから、その premier cru `Les Charmes` は定義上この村の climat である。**ジュヴレ-シャンベルタン村の `Charmes-Chambertin` は別個の AOP として INAO に独立登録されている**（`/produit/charmes-chambertin-7720`、HTTP 200 実測）。**ムルソー 1er Cru の `Charmes` は本 run では INAO 側で個別確認していない**（`❓` 3）が、**上の 1 村限定条項により、いずれもシャンボールの premier cru ではありえない。**
- ODG: `Syndicat de défense des AOC Chambolle-Musigny, Chambolle-Musigny 1er cru, Vougeot et Vougeot 1er cru`、5 ruelle du Lavoir, 21220 CHAMBOLLE-MUSIGNY／Président: BOILLOT Clément
- OC: `SIQOCERT`（132 route de Dijon, 21200 BEAUNE, SIRET `50066766200018`）／INAO Dijon

🔴🔴 **cahier des charges 本文は入手できていない。理由を実測で示す（`CDX-316`）**
INAO の Chambolle-Musigny 3 頁（`chambolle-musigny-7683`／`…-premier-cru-8793`／`…-les-amoureuses-8799`）の「Accéder au cahier des charges」は **すべて同一の BO-AGRI 文書 `document_administratif-e86a7a8a-07ef-470c-b050-7de95dcd5da4`** を指す。取得すると **HTTP 200・`application/pdf`・579,095 B・120 頁**だが、**中身は `Cahier des charges de l'appellation d'origine contrôlée « CASSIS », homologué par le décret n° 2011-1505 du 10 novembre 2011`** である。抽出テキスト 409,650 字中、`Chambolle-Musigny` は **1 回**しか現れず、その 1 回は**別 AOC の「aire de proximité immédiate」のコミューン列挙の中**である。**本書は条項単位の引用を CDC からは行わず、🏛 INAO 産品登録の本文と décret 番号に留めた。**
⚠️ PNO 草案経路も死んでいる: INAO 自身が刷る `www.inao.gouv.fr/fichier/PNOCDC-Chambolle-Musigny.pdf` は **HTTP 404（49,816 B）**、陰性対照 `…/ZZQXNOTREAL99999.pdf` も **404（49,813 B）** で**バイト数で区別できない**。`extranet.inao.gouv.fr/fichier/<任意>.pdf` は **HTTP 200 / `text/html;charset=UTF-8` / 6,900〜6,903 B**（ファイル名でサイズが変動）——**MIME で判定した。**（`CDX-319`）

🔍 **抽出生存対照（ゼロを信じる前に必ず走らせた）**
| 対照語 | 生カウント | 判定 |
|---|---|---|
| `dénomination géographique` | **25** | ✅ ダイアクリティカルは抽出を生き延びている |
| `appellation d'origine contrôlée`（U+2019 版） | **120** | ✅ |
| `Chambolle -Musigny` / `Chambolle- Musigny`（ハイフン折返し 2 型） | **0 / 0** | ✅ 折返しは起きていない |
| 🔴 `Côte-d'Or`（ASCII `'` = U+0027） | **0** | 🔴 **偽のゼロ** |
| 🔴 `Côte-d’Or`（U+2019） | **3** | 🔴 **実在する。**同文書のアポストロフィは U+2019 が 2,148 個、U+0027 が 286 個 |

🔴 **これは本書が新規に測った第 3 のゼロ要因である（`CDX-317`）。**プロジェクトの既知要因は「ハイフン折返し」と「ダイアクリティカル」だったが、**本件のゼロはそのどちらでもなく、タイポグラフィック・アポストロフィ U+2019 が原因だった。**⚠️ ブリーフが記録する姉妹 agent の計測（`Côte-d'Or` 生 0・実在 3 回）と**数値が偶然一致する**が、**本書の文書での機構はハイフンではない。**ブリーフの記述が誤りだと主張するのではなく、**同じ数字が別機構からも出る**という追加事実として記録する。

🏛 **法人側 —— 2014 年物を造った実体は、今日の実体ではない**

| 実体 | SIREN / SIRET | NAF | 状態 | 期間 |
|---|---|---|---|---|
| 🔴 **`ALAIN HUDELOT`（個人事業者 EI・`est_entrepreneur_individuel: true`・nature 1000・dirigeant HUDELOT Alain Pierre）** | `305840522` / siège `30584052200018` | `01.21Z` | **`C`（廃止）**・établissement `F` | 創業 `1900-01-01` → **`date_fermeture 2021-07-31`** |
| `DOMAINE HUDELOT-NOELLAT`（nature 6597・gérants van Canneyt / Gaunoux） | `901464206` / siège `90146420600019` | `01.21Z` | `A` | 設立 `2021-07-15`・**活動開始 `2021-08-01`** |
| `GFV HUDELOT NOELLAT`（土地保有・groupement foncier viticole） | `438871279` | `68.20B` | `A` | `2001-06-28` 〜 |

🔴🔴 **`2014` 年産の当事者は現行法人ではなく、廃止済みの個人事業 `ALAIN HUDELOT`（SIRET `30584052200018`）である。**旧 EI の閉鎖（2021-07-31）と新社の活動開始（2021-08-01）は **1 日で継いでおり、siège 住所も同一**（`5 ANCIENNE ROUTE NATIONALE 74 21220 CHAMBOLLE-MUSIGNY`）。**証明書・所有・組織形態に関する記述は、必ずこの日付境界の どちら側かを言わなければならない。**
⚠️ **登記名は `Hudelot-Noëllat` ですらない。**2014 年当時、SIRENE 上のこの経営体の名は **`ALAIN HUDELOT`** である。

⚠️ **村の帰属が造り手内部で割れている。**✅ サイト本文は **「À Vougeot, en côte de Nuits」**（ヴージョ）と書くが、✅ 同じサイトが配信するフィシュ PDF のフッターと 🏛 SIRENE の siège はいずれも **`21220 Chambolle-Musigny`**（INSEE コード `21133`、🏛 `geo.api.gouv.fr` で確認）。**「ヴージョとシャンボールの境、住所はシャンボール-ミュジニー」と言うのが安全。**「ヴージョの造り手」と断定してはならない。

---

## Farming

✅ **造り手が公表しているのは、全 15 キュヴェに共通する次の 3 点だけである。**
- **`Vendange et tri manuels`**（手摘み・手選果）
- **`Fermentation uniquement par des levures indigènes`**（野生酵母のみ）
- **`Les vins ne sont ni collés ni filtrés`**（無清澄・無濾過）
✅ 品種は **ピノ・ノワール専業**（唯一の例外は `Bourgogne Aligoté` 0,26 ha）。✅ 本文 **「Le Pinot Noir est le cépage exclusif」**。

🔴 **有機/ビオディナミの認証は 無い。**🏛 Agence Bio opendata で計測（陽性対照 `?nom=hudelot` = **`nbTotal 4`** 生存／陰性対照 `?siret=99999999999999` = **0**。⚠️ ブリーフ通り `00000000000000` は無効な陰性対照なので使っていない）:

| クエリ | 結果 |
|---|---|
| `?siret=30584052200018`（🔴 **2014 年当時の旧 EI**） | **`nbTotal 0`** |
| `?siret=90146420600019`（現行社） | **`nbTotal 0`** |
| `?nom=noellat` | **`nbTotal 0`** |
| `?nom=hudelot-noellat` | **`nbTotal 0`** |
| `?nom=hudelot`（陽性対照） | **4 件**。いずれも別人 —— `SCEA HUDELOT PATRICK`（`101963`・ARRETEE 2018-09-01）／`DOMAINE PATRICK HUDELOT`（`104722`・**ENGAGEE**・Certipaq Bio・premEng 2018-09-01）／`HUDELOT FRANCOISE`（Objat）／`HUDELOT MARGAUX`（Lourmarin・ARRETEE 2024-11-28） |

🔴 **旧 SIRET と新 SIRET の両方で照会した**（ブリーフの siège ドリフト警告に従う）。**どちらも 0。陽性対照は生存。よって「不在」を報告してよい。**
⚠️ 認証状態は `certificats[].etatCertification` を読んでいる（トップレベル `etatCertification` は全レコード `null`）。
⚠️ `recherche-entreprises` の `est_bio` は旧 EI・現行社とも `false` だが、**これは根拠として用いていない**（有効な認証しか追跡しないため）。

⚠️ **HVE・テッラ・ヴィティス等の他認証も、造り手は一切主張していない。**サイトの表現は **「nous essayons d'œuvrer au plus proche de la nature ; en retrait, nous l'écoutons et nous la respectons」** という散文であり、**認証の主張ではない。**
🔴 **canonical の `持続可能農法` / `Sustainable farming` という記述には一次的裏付けが無い**（§`C-2`）。**フロアで「サステナブル農法です」と言ってはならない。**

---

## Winemaking

✅ **`Chambolle-Musigny 1er Cru "Les Charmes"` の技術フィシュ（造り手自身の PDF・FR/EN 2 ロケール一致）**

| 項目 | ✅ 造り手の値 |
|---|---|
| 品種 | Pinot Noir |
| 面積 | **0,21 ha** |
| 区画 | **2 parcelles exposées Est**（東向き 2 区画） |
| 土壌 | argilo-calcaire（粘土石灰質） |
| 樹齢 | **平均 55 年** |
| 生産量 | **1,200 本** |
| 除梗 | **80%**（＝ 全房 20%） |
| 発酵 | ピジャージュ、**野生酵母のみ** |
| 清澄・濾過 | **いずれも行わない** |
| 熟成 | **樽 16 か月・新樽 40%**（FR `40% fûts neufs` / EN `40% new barrels` —— **2 ロケール一致**） |

🔍 **ドメーヌ全体の新樽比率の階層**（✅ 15 キュヴェ全数を実測）: Grand Cru 50% ／ `Les Suchots` 40% ／ **`Les Charmes` 40%** ／ 他 1er Cru 30% ／ 村名 20% ／ `Bourgogne Pinot Noir` **新樽 0%（2〜8 年樽）**。除梗は **80%**（`Bourgogne` 系のみ 100%）。熟成は全赤で **16 か月**。

⚠️ **造り手の 2 ロケールが割れているキュヴェが 2 つある**（`Les Charmes` ではない）: `Les Malconsorts` FR 30% / EN 50%、`Les Beaumonts` FR 30% / EN 50%。⚠️ `Bourgogne Aligoté` は FR `levures indigènes` / EN `selected yeasts` と**正反対**。⚠️ `Bourgogne Passetoutgrain` の `color` が `blanc` と入力されている（品種は Pinot Noir）。**造り手のデータ自体に入力誤りが在ることの実測であり、✅ 層でも 1 ロケールだけを引いてはならない。**

🔴 **これは 2014 年の記述ではない。**このフィシュは 📄 2017-10-05 の Archive 捕捉とライブが **MD5 完全一致**であり、**日付を持たない静的な標準仕様書**である。**「2014 年はこう造った」と語ってはならない。**「ドメーヌの標準仕様（2017 年以降 不変の公表値）」として語ること。

---

## Style

✅ **造り手自身の `Les Charmes` の記述（全文・これ以上は無い）**: **`moyenne de 55 ans. Belle complexité, fruits rouge, tannins élégants`**（EN: `about 55 years. Nice complexity, red berries, elegant tannins.`）。

🏛 **INAO による AOP Chambolle-Musigny の官能記述**（村レベル・キュヴェ固有ではない）: **「Les vins arborent une robe rubis lumineuse. Ils associent rondeur et acidité modérée, à une structure tannique très fine. Ils se caractérisent fréquemment par des arômes intenses de fruits rouges, rappelant la framboise ou la fraise confite, souvent mêlés de notes de sous-bois ou de violette.」**

⚠️ **`Les Charmes 2014` 固有のテイスティング記述は、✅ にも 🏛 にも存在しない。**造り手はヴィンテージ別のコメントを一切公表していない。**「2014 は…」と語る材料は本書には無い。**

---

## Important Cuvées

✅ **造り手公表の全 15 キュヴェ**（`area` / `production` は造り手の値。合計 8.78 ha）

| # | キュヴェ | 格付 | 面積 | 生産量 | 新樽 |
|---|---|---|---|---|---|
| 1 | Richebourg | Grand Cru | 0,29 ha | 1,400 本 | 50% |
| 2 | Romanée-Saint-Vivant | Grand Cru | 0,48 ha | 2,400 本 | 50% |
| 3 | Clos de Vougeot | Grand Cru | 0,69 ha | 3,600 本 | 50% |
| 4 | Vosne-Romanée Les Malconsorts | 1er Cru | 0,14 ha | **300 マグナム** | 30%⚠️ |
| 5 | Vosne-Romanée Les Suchots | 1er Cru | **0,46 ha** | 2,500 本 | 40% |
| 6 | Vosne-Romanée Les Beaumonts | 1er Cru | 0,32 ha | 1,900 本 | 30%⚠️ |
| 7 | 🔴 **Chambolle-Musigny Les Charmes** | **1er Cru** | **0,21 ha** | **1,200 本** | **40%** |
| 8 | Nuits-Saint-Georges Les Murgers | 1er Cru | 0,68 ha | 4,000 本 | 30% |
| 9 | Vougeot Les Petits Vougeot | 1er Cru | 0,54 ha | 3,000 本 | 30% |
| 10 | Nuits-Saint-Georges Les Bas de Combes | Village | 0,21 ha | 1,200 本 | 30% |
| 11 | Vosne-Romanée | Village | 0,78 ha | 5,000 本 | 20% |
| 12 | Chambolle-Musigny | Village | 0,85 ha | 12,000 本 | 20% |
| 13 | Bourgogne Pinot Noir | Régionale | 2,34 ha | 18,000 本 | 0% |
| 14 | Bourgogne Aligoté（白） | Régionale | 0,26 ha | 1,800 本 | — |
| 15 | Bourgogne Passetoutgrain | Régionale | 0,53 ha | 3,000 本 | — |

🔴 **OBP 行との対応 —— `#7` で確定した。**
- ✅ **キュヴェ名**: 造り手は `Chambolle-Musigny 1er Cru - Les Charmes` と刷る。**メニューの `'Les Charmes,' Chambolle-Musigny Premier Cru` と一致する。**
- 🔴 **`"Le Charme"` は造り手の全コーパスに 0 回。**実測: `app.js`（149,676 字・全キュヴェデータを含む）で `Le Charme` **0** / `Les Charmes` **2** ／ トップ HTML で `Charme` **0** ／ フィシュ PDF で `Le Charme` **0** / `Les Charmes` **1**。
- 🔴 **希少性**: **年産 1,200 本の 1er Cru。**$1,180 という価格は、この生産規模を踏まえて語れる。
- 🏛 **輸入経路**: ✅ 造り手のインポーター表（📄 2017 年版と同一ファイル）の米国欄は **`SKURNIK Wines`（48 W 25th St, 9th Floor, New York, NY 10010）** と **`Down to Earth Wines`（Wilmington, DE）** の 2 者。⚠️ **これは静的な公表表であり、2014 年物の実際の輸入者を意味しない。**
- ⚠️ **TTB COLA では確認できていない。**🏛 `ttbonline.gov` に `curl`（`urllib` ではなく）で 3 クエリ（`BOLLINGER` 陽性対照 / `ZZQXNOTREAL99999` 陰性対照 / `HUDELOT`）を投げたところ、**3 本とも HTTP 200・`text/html;charset=ISO-8859-1`・39,359〜39,368 B**、内容は**結果表ではなく検索フォーム頁**で、`Total Matching Records:` の文字列自体が **0 回**（`enable JavaScript` も support ID も無い＝ブリーフの 6 形態のいずれとも異なる **第 7 の沈黙形態**、`CDX-318`）。🔴 **陽性対照が死んでいるため、COLA からは不在を一切報告しない。**

---

## Staff Notes

**核心 3 点（これだけ言えば足りる）**
1. 🔴 **「シャンボール-ミュジニー 1er Cru レ・シャルム、2014。造り手はユドロ-ノエラ、年産 1,200 本の小区画です。」** —— ✅ 0,21 ha・東向き 2 区画・樹齢平均 55 年・粘土石灰質。造り手のコメントは **「複雑さがあり、赤い果実、エレガントなタンニン」**。
2. ✅ **「1962 年に Alain Hudelot が興したドメーヌで、いまはその孫 Charles van Canneyt が動かしています。」** —— ✅ サイト明記 ＋ 🏛 登記の associé 構成（Odile Hudelot née Noëllat、Claire van Canneyt née Hudelot）が独立に裏付ける。**ドメーヌ名の「ノエラ」は創業者の妻の旧姓です**、と言える。
3. ✅ **「造りは全キュヴェ共通で、手摘み・手選果、除梗 80%、野生酵母のみ、無清澄・無濾過、樽 16 か月。このレ・シャルムは新樽 40%。」** —— ✅ フィシュ実測。ピノ・ノワール専業のドメーヌ。

⚠️ **must-not-say（言ってはならないこと）—— 本書で最重要**

1. 🔴🔴 **「ル・シャルム」と呼んではならない。**canonical は `"Le Charme"` という名を持つが、**造り手はその名を一度も使っていない**（0/3 資料）。正しくは **`Les Charmes`（複数形）**。
2. 🔴🔴 **`Domaine Hudelot-Baillet` の「レ・シャルム」と混同してはならない。****同じシャンボール-ミュジニー村に、同じ `Les Charmes` 1er Cru を出す別のドメーヌが登記されている**（🏛 SIREN `451563118`・gérant LE GUEN・21 rue Basse）。**canonical にも `hudelot-baillet-charmes` が別レコードで存在し、`subregion`・`classification` は本行とバイト同一である。**区別は**造り手名だけ**でつく。ユドロ-バイエは 0,63 ha・全房 0%・新樽 25〜30%——**数字を取り違えると全部ずれる。**
3. 🔴 **「シャルム＝シャンベルタン」と繋げてはならない。**別村（ジュヴレ-シャンベルタン）の**独立したグラン・クリュ AOP** であり、🏛 INAO に別登録（`charmes-chambertin-7720`）。**AOP シャンボール-ミュジニーの地理的領域はシャンボール村 1 村のみ**（🏛 INAO）。ムルソーの 1er Cru `Charmes` も同様に無関係。
4. 🔴 **「ベルギー人投資家が 2011 年に買収した」と言ってはならない。**canonical の 3 レコードがそう書くが、✅ 造り手は **「son petit-fils」** と書き、🏛 登記は一族内承継を示す。**買収の物語は一次資料に無い。**
5. 🔴 **「オーガニック」「ビオディナミ」「サステナブル農法」と言ってはならない。**🏛 Agence Bio に **旧 SIRET・新 SIRET とも 0 件**（陽性対照生存）。造り手は認証を一切主張していない。canonical の `持続可能農法` は無出典。
6. 🔴 **「2014 年はこう造った」と語ってはならない。**造り手の技術フィシュは **2017 年以降 バイト単位で不変の静的仕様書**であり、ヴィンテージ別記述は存在しない。**しかも 2014 年物を造った法人（個人事業 `ALAIN HUDELOT`）は 2021-07-31 に廃止済みで、現在の `DOMAINE HUDELOT-NOELLAT` 社は 2021-08-01 開業の別法人である。**
7. ⚠️ **「10 ヘクタールの所有」と断定してはならない。**造り手は「10 ha」と書くが、公表キュヴェの面積合計は **8.78 ha**。「約 10 ha と自ら言っています」に留める。
8. ⚠️ **「ヴージョの造り手」と断定してはならない。**サイト本文は「À Vougeot」だが、フィシュと 🏛 登記の住所は **21220 Chambolle-Musigny**。
9. ⚠️ **「DRC / ルロワに次ぐ」「コスパ最良の RSV」等の相対評価をこの行で使わない。**canonical の当該表現は本行のキュヴェ（`Les Charmes`）ではなく、グラン・クリュ 2 本のレコードに属する。**しかもその根拠は canonical 内にしか無い。**
10. ⚠️ **輸入元を名指ししない。**✅ の輸入者表は静的で、2014 年物の輸入者を述べていない。🏛 COLA は本セッションで陽性対照が死んでおり、検証できていない。

---

## Akio's Insight

---

## Canonical Conflict

🔴 **5 件を escalate する。いずれも本書では実行していない。canonical は読み取りのみ・無変更。**

### `C-1` — 🔴🔴 `hudelot-noellat-le-charme-2014` の `name` が、造り手の全資料に存在しない文字列である

① **canonical ID**: `hudelot-noellat-le-charme-2014`（`producer: "Domaine Hudelot-Noëllat"` / `name: "\"Le Charme\"" ` / `vintage: "2014"`）
② **なぜ衝突に見えるか**: 🔍 **matcher はこのレコードを OBP 行 `obp-beverage-2026-08:6c20fb121c` の唯一の候補として提示し、`evidence` に「文字列類似のみ（ratio 0.90）: 'Les Charmes' vs '"Le Charme"'。同定根拠なし。」と自ら記した。**🔴 **しかしレコードそのものは、名前以外の全フィールドが本行と一致する。**
③ **証拠** —— **6 locus をフィールドごとに照合した**:

| locus | OBP 行 | canonical `hudelot-noellat-le-charme-2014` | 判定 |
|---|---|---|---|
| producer | `Alain Hudelot-Noellat`（旧世代表記） | `Domaine Hudelot-Noëllat` | ✅ 同一ドメーヌ（`producer_state: alias`） |
| vintage | `2014` | `"2014"` | ✅ **バイト同一** |
| `_parts.printed_rest` | `Chambolle-Musigny Premier Cru` | `classification` = `Chambolle-Musigny Premier Cru` | ✅ **バイト同一** |
| appellation | `Chambolle-Musigny` | `subregion` = `Chambolle-Musigny Premier Cru` | ✅ |
| color | `FRANCE \| RED` セクション | `Rouge` | ✅ |
| 🔴 label | `Les Charmes` | `"Le Charme"` | 🔴 **不一致。かつ canonical 側が誤り** |

🔴 **`"Le Charme"` は造り手の公表コーパスに 0 回**（`app.js` 0／トップ HTML 0／フィシュ PDF 0）。**造り手・🏛 INAO 産品登録・OBP メニューの 3 者はすべて `Les Charmes` である。**
🔴 **当該レコードはフィールド 15 個の骨組みのみで `description` を持たない**（canonical で `description` 欠落は 928 件中 74 件、`id` が `-2014` で終わるのは 17 件）。`obp_format: "By the bottle"` と `tags: ["Vintage"]` を持ち、同じ生産者の他 3 レコード（23 フィールド・description 完備・`vintage: "—"`）とは明確に別系統である。⚠️ **本書はこのレコードの生成経路を調査していない**（ブリーフの実装禁止）。
④ **OBP への影響**: 🔴🔴 **高い。**$1,180 のボトルについて、**ソムリエがキュヴェ名を間違って呼ぶ**ことになる。しかも `confidence 0.0` のため「未解決」に見え、**実際には正しいレコードが在るのに接続されない**という二重の損失。
⑤ **推奨（未実行）**: **`name` を `"Les Charmes"` に改め、`hudelot-noellat-le-charme-2014` を本 OBP 行に接続する。**⚠️ **`id` の変更は `C-4` の非統合ガードに触れるため、慎重に。**
⑥ **Confidence**: 🔴 **High**（✅ 3 資料 ＋ 🏛 INAO 登録 ＋ メニューの 4 者一致、canonical 単独が外れ値）

### `C-2` — 🔴 グラン/プルミエ・クリュの面積・新樽比率が、造り手の公表値と一致しない

① **canonical ID**: `hudelot-les-suchots` / `hudelot-richebourg` / `hudelot-rsv`
② **なぜ衝突に見えるか**: canonical の `description` / `obp_note` が刷る数値が、✅ 造り手のフィシュと合わない。
③ **証拠**:

| 項目 | canonical | ✅ 造り手（2017 以降不変） | 差 |
|---|---|---|---|
| `Les Suchots` 所有面積 | **0.92 ha** | **0,46 ha** | 🔴 **2 倍** |
| `Les Suchots` 新樽 | 30〜50% | **40%** | 帯 |
| `Richebourg` 所有面積 | 0.27 ha | **0,29 ha** | 小 |
| `Richebourg` 新樽 | 50〜70% | **50%** | 帯 |
| `RSV` 所有面積 | 0.48 ha | **0,48 ha** | ✅ 一致 |
| 栽培 | **`持続可能農法` / `Sustainable farming`** | **記載なし**（🏛 Agence Bio 0 件・認証主張なし） | 🔴 無出典 |

⚠️ **本書は canonical 側が「古い値」である可能性を排除できていない**（造り手のフィシュも 2017 年以降不変で、2014 年時点を述べていない）。**ただし `Les Suchots` の 2 倍差は経年変化として説明しにくい。**
④ **OBP への影響**: 🔴 **中。**本 OBP 行のキュヴェ（`Les Charmes`）ではないが、**同一ドメーヌを語る際に staff がこれらのレコードを参照する。**
⑤ **推奨（未実行）**: **面積と新樽比率を造り手の公表値に合わせ、出典として造り手フィシュ PDF を記す。`持続可能農法` の語は削除する。**
⑥ **Confidence**: **Medium-High**（✅ は High。ただし「2014 年時点の値」は未確定）

### `C-3` — 🔴🔴 canonical 3 レコードが所有承継を「ベルギー人投資家による 2011 年の取得」と記述している

① **canonical ID**: `hudelot-rsv` / `hudelot-richebourg` / `hudelot-les-suchots`
② **なぜ衝突に見えるか**: `hudelot-rsv` **「2011年にベルギー人投資家シャルル・ファン・カネイトが取得」** ／ `description_en` **「Belgian investor Charles van Canneyt acquired it in 2011」**。他 2 件も「2011 年〜」「新体制」を前提に書かれている。
③ **証拠**: ✅ 造り手 **「Fondé en 1962 par Alain Hudelot … Il est aujourd'hui géré par son petit-fils, Charles van Canneyt.」**（**孫**）。🏛 SIRENE `901464206` の associés に **`HUDELOT (NOELLAT)` Odile（1939）／`VAN CANNEYT (HUDELOT)` Claire（1964）／`GAUNOUX (HUDELOT)` Delphine（1967）**、gérants に **`VAN CANNEYT` Charles Alain Georges（1988）／`GAUNOUX` Henri（1991）**。**同じ構成が土地保有体 `GFV HUDELOT NOELLAT`（`438871279`・2001 年設立）にも見られる。**
⚠️ **本書は「2011 年」という年そのものは否定していない**（🏛 登記に 2011 年の事象は無く、✅ も年を書かない）。**否定したのは「外部投資家による取得」という性格づけのみ。**
④ **OBP への影響**: 🔴 **中〜高。**ソムリエが**一族の物語を投資家の物語に置き換えて語る**ことになる。この価格帯の客に対しては致命的。
⑤ **推奨（未実行）**: **「ベルギー人投資家が取得」を削除し、「創業者 Alain Hudelot の孫 Charles van Canneyt が運営（造り手公表）」に置き換える。年号は出典が無いので落とす。**
⑥ **Confidence**: 🔴 **High**（✅ と 🏛 が独立に一致）

### `C-4` — 🔴🔴 `Domaine Hudelot-Baillet` との統合ガード（統合してはならない・本書は resolve していない）

① **canonical ID**: `hudelot-noellat-le-charme-2014` ⟷ `hudelot-baillet-charmes`
② **なぜ衝突に見えるか**: **`subregion` と `classification` が両者とも `Chambolle-Musigny Premier Cru` でバイト同一**、`name` は `"Le Charme"` / `"Les Charmes"`、`producer` は `Domaine Hudelot-Noëllat` / `Domaine Hudelot-Baillet`。**`Hudelot` 前方一致・`Charmes` 部分一致のいずれでも衝突する。**intake の `_collision_risk` も `MEDIUM` として同じ警告を出している。
③ **証拠**: 🏛 **2 者は別法人である。**`DOMAINE HUDELOT-NOELLAT` SIREN `901464206`（5 ancienne RN 74・gérants van Canneyt/Gaunoux） ⟷ `DOMAINE HUDELOT BAILLET` SIREN `451563118`（21 rue Basse・gérants LE GUEN Dominique/Tanguy・2004 年設立）。**同一コミューン（21133）・同一 NAF（01.21Z）——コミューンでも NAF でも分離できない。**技術値も別: ユドロ-バイエは 0,63 ha・樹齢 25〜70 年・**全房なし**・新樽 25〜30%。
④ **OBP への影響**: 🔴 **統合されれば $1,180 の行が別ドメーヌのワインとして提供される。**
⑤ **推奨（未実行）**: **両 ID を明示的な「非統合ペア」として登録し、`Hudelot` および `Charmes` を単独マッチキーとして使わない制約を課す。**（実装は本書の範囲外）
⑥ **Confidence**: 🔴 **High**

### `C-5` — ⚠️ `Domaine Leroy` 7 レコードが本文に `Noëllat` を持つ（重複ではないが、マッチング上の危険）

① **canonical ID**: `leroy-musigny` / `leroy-chambertin` / `leroy-richebourg` / `leroy-rsv` / `leroy-bonnes-mares` / `leroy-mazis-chambertin` / `leroy-latricieres`
② **なぜ衝突に見えるか**: 🔍 **canonical 全文字列走査で `noellat` にヒットする 15 件のうち 7 件が `Domaine Leroy` である。**いずれも `description` / `obp_note` 中の **`Domaine Charles Noëllat`（1988 年に Lalou Bize-Leroy が買収）** への言及。
③ **証拠**: 上記 7 件を実測。**`Domaine Charles Noëllat` は本ドメーヌとは別実体である**（🏛 `q=Noellat&departement=21` の 33 件に `CHARLES NOELLAT` の現存登記は無く、ヴォーヌ-ロマネ村の `GEORGES NOELLAT`(778269613)・`HENRI NOELLAT`(778269555)・`MICHEL NOELLAT`(304298847) はいずれも別 SIREN）。
④ **OBP への影響**: **現時点で衝突なし。**🔴 **ただし prose フィールドへマッチングを拡張すると、本行がルロワの 7 レコードに引き寄せられる。**（ブリーフの「prose フィールドは matching から除外必須」と同じ型の実例）
⑤ **推奨（未実行）**: **`description` / `obp_note` を matching 対象から除外する制約を明文化する。**
⑥ **Confidence**: **High**（走査は機械的）

---

## Sources

**✅ 造り手の署名層**（真正性は【手順 0-b】経路 ②③ で閉じた）
- `https://www.domaine-hudelot-noellat.com/` —— HTTP 200・73,942 B・単一頁 SPA（`/contact`・`/vins`・`/le-domaine` 等 6 経路すべてが同一の 73,942 B を返すことを実測）
- `https://www.domaine-hudelot-noellat.com/js/app.min.f19d2a27.js` —— 150,373 B・**全 15 キュヴェの技術データ・輸入者表・ノード定義を含む本体**
- `https://www.domaine-hudelot-noellat.com/assets/wine/Domaine_Hudelot-Noellat_Chambolle-Musigny_Premier-Cru_Les-Charmes.pdf` —— 414,656 B・`application/pdf`・**当該キュヴェの公式技術フィシュ**
- `https://www.domaine-hudelot-noellat.com/robots.txt` —— `text/plain`・本文に `User-agent: *` を確認・`Disallow: /mentions-legales`

**📄 Archive（同一ドメインの旧版）**
- `https://web.archive.org/web/20171005043024id_/http://www.domaine-hudelot-noellat.com/js/app.min.f19d2a27.js` —— **MD5 `2ccc376a…`、ライブとバイト完全一致**
- CDX（`matchType=domain`）124 行・2017-06-26 → 2026

**🏛 公的登記・法令・登録簿**
- `recherche-entreprises.api.gouv.fr` —— 陽性対照 `DOMAINE LEROY` = 82 件／陰性対照 `ZZQXQXQXNOTREAL9999` = 0／`code_commune=99999` = 0。SIREN `305840522`・`901464206`・`438871279`・`451563118`・`794170654` を個別取得
- `geo.api.gouv.fr/communes?nom=Chambolle-Musigny` —— code `21133` / CP `21220`
- INAO 産品登録 `https://www.inao.gouv.fr/produit/chambolle-musigny-premier-cru-les-charmes-8804`（HTTP 200・陽性/陰性対照とも実施）、`…/charmes-chambertin-7720`（HTTP 200）
- **`Décret n° 2011-1545 du 14 novembre 2011`（JORF n°0266 du 17 novembre 2011 p.19291 texte n°31）** —— 番号のみ引用。🔴 **本文は未取得**（Légifrance は `HTTP 403` の Cloudflare チャレンジ、INAO のリンクは Cassis の CDC）
- Agence Bio opendata —— 陽性対照 `?nom=hudelot` = 4／陰性対照 `?siret=99999999999999` = 0
- RDAP Verisign —— 陽性 `DOMAINE-HUDELOT-NOELLAT.COM` = 200／陰性 = 404
- ⚠️ TTB COLA —— **陽性対照 `BOLLINGER` が死亡。本書は COLA から一切の不在を報告しない。**

**⚠️ 使用しなかったもの**
- `www.domaine-hudelot-noellat.com/mentions-legales`（`robots.txt` により辞退・コスト 0 と実測）
- BO-AGRI `document_administratif-e86a7a8a-…`（**中身が AOC Cassis の CDC** のため、Chambolle の条項引用には使えない）
- 商流・雑誌記事の類は **1 件も使用していない**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE（5 SIREN 個別取得）＋ ✅ ＋ 🔍 canonical 全走査／同名衝突を SIREN 単位で分離 | **100%** |
| Overview | ✅ 本文 ＋ ✅ キュヴェ表 15 件全数／⚠️ 「10 ha」と実測 8.78 ha の差は未解決 | **90%** |
| History | ✅ 創業年・続柄 ＋ 🏛 associés の旧姓構成が独立に裏付け／⚠️ 沿革の詳細は造り手が非公表 | **70%** |
| Location | 🏛 INAO 産品登録本文（1 村限定条項）＋ 🏛 INSEE ＋ 🏛 法人 3 件の日付境界／🔴 **CDC 本文は入手不能（INAO のリンクが別 AOC）** | **80%** |
| Farming | ✅ 3 点 ＋ 🏛 Agence Bio を旧新 2 SIRET で照会・陽性対照生存／⚠️ 認証以外の栽培詳細は非公表 | **85%** |
| Winemaking | ✅ 当該キュヴェの技術値 10 項目を一次確認・FR/EN 2 ロケール一致／🔴 ヴィンテージ別記述は存在しない | **90%** |
| Style | ✅ 造り手の 1 文 ＋ 🏛 INAO の村レベル官能記述／⚠️ 2014 固有の記述は皆無 | **65%** |
| Important Cuvées | ✅ 全 15 キュヴェの面積・生産量・新樽を実測 ＋ OBP 行を `#7` に確定 | **95%** |
| Canonical Conflict | 🔍 4 レコード × 6 locus をフィールド単位で一次照合 ＋ 別法人 2 件を SIREN で分離 | **100%** |

reached_70: YES

**総合: 88%。帯: High。**
✅ 一次層が厚い（サイト本体 ＋ 全キュヴェ技術データ ＋ 当該キュヴェの公式 PDF）。🏛 が独立に 6 系統（SIRENE / geo INSEE / INAO 産品登録 / Agence Bio / RDAP / BO-AGRI）。📄 が 124 行・**うち 1 本はライブと MD5 完全一致**。ドメイン真正性は経路 ②③ が独立に閉じ、経路 ① は閉じないことを実測した。
**天井の理由**: ① **cahier des charges の条項本文が構造的に入手できない**（INAO 自身のリンクが別 AOC の CDC を返し、Légifrance は 403、PNO は 404）。② **造り手がヴィンテージ別の記述を一切公表しておらず、技術フィシュは 2017 年以降不変の静的文書**であるため、`2014` に固有の言明が原理的に作れない。③ **2014 年物の当事者法人は 2021 年に廃止済み**で、当時の記録に到達する公開経路が無い。

---

## Open Questions

1. ❓ **AOC Chambolle-Musigny の cahier des charges 本文（`Décret n° 2011-1545` 附属）をどこから取るか。**🔴 INAO の 3 頁すべてが **AOC Cassis の CDC** を指し、`PNOCDC-Chambolle-Musigny.pdf` は 404、Légifrance は Cloudflare 403。**24 の premier cru climat の法定列挙を一次で読めていない。**
2. ❓ **「10 hectares」と実測 8.78 ha の差 1.22 ha は何か。**メタヤージュ／買い葡萄／未公表区画のいずれとも造り手は書いていない。
3. ❓ **ムルソー 1er Cru の `Charmes` を 🏛 INAO 側で個別確認していない。**（論理的排除は 1 村限定条項で足りているが、産品 ID を押さえていない）
4. ❓ **canonical の「2011 年」の出所。**✅ にも 🏛 にも 2011 年の事象は無い。**否定はしていない。**
5. ❓ **`"Le Charme"` という文字列の発生源。**造り手コーパスに 0 回。canonical のこのレコードは menu 由来の骨組みに見えるが、**生成経路は調査していない**（ブリーフの実装禁止）。
6. ❓ **`CHARLES VAN CANNEYT` SIREN `794170654`（Beaune・NAF `46.34Z`・2013-07-05 設立・établissement 2014-07-01）と本ドメーヌの関係。**🔴 **同社の gérant は `BJORKLUND Johan Axel` であって Charles van Canneyt ではない。**名称が一致するだけの別実体か、ネゴス部門か、本書では判定できない。⚠️ **`46.34Z` を理由に除外はしていない**（ブリーフの訂正 ①）。**2014 年物との関係が未確定のため、輸入・流通の記述には用いなかった。**
7. ❓ **`Les Malconsorts` / `Les Beaumonts` の新樽比率が造り手の FR と EN で割れている（30% / 50%）理由。**`Les Charmes` は 2 ロケール一致（40%）なので本行には影響しない。
8. ❓ **2014 年物の米国輸入者。**✅ の輸入者表は静的、🏛 COLA は陽性対照死亡。**不在ではなく、未測定。**
