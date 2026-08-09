# Domaine Fourrier

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Fourrier"` を持つレコードは実測 1 件**（`fourrier-clos-saint-jacques`）。**全文字列走査でも `fourrier` を構造フィールドに持つのは同じ 1 件。**
> 🔴🔴 **本行のキュヴェ `Champeaux` は、928 レコードの 5 locus すべてで実測 0 件。**canonical は**この銘柄を持っていない**（下表）。本件は「canonical が別名で持っている」型でも「fallback が発火しない」型でもなく、**canonical が真に欠落している GAP** である → `CDX-347`
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（**本生産者には存在しないことを実証した。下記 手順 0-b**） ／ `📄` Internet Archive から復元した同一ドメインの旧版 ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・INAO 認定 cahier des charges（décret n° 2011-1381）・Agence Bio opendata・TTB COLA・RDAP） ／ `🏢` **機関発行者**（BIVB / Bourgogne Wines・Demeter France・Biodyvin） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:8e79ba1fd2` | `FRANCE \| RED > BURGUNDY` | `'Les Champeaux,' Gevrey-Chambertin Premier Cru` | 2018 | $1,200 | `unresolved` 0.0（`producer:exact` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **intake の `proposed_canonical_producer` は `"Domaine Fourrier"`（非 null）、`proposed_canonical_producer_id` は `producer:domaine-fourrier`。`proposed_canonical_cuvee` / `_id` は両方 `null`。**`_parts.label = "Les Champeaux"` ／ `_parts.rank = "Premier Cru"` ／ `_collision_risk = "LOW"`。**本行はブリーフの「11 件の null 混入」型ではない**——intake ファイルを自分で開いて確認した。
>
> ---
>
> 🔴 **【手順 0】5 locus 走査（`producer` / `classification` / `subregion` / `name` / `id`）——先に locus の PRESENCE を測る**
>
> | locus | 存在レコード数 / 928 | `fourrier` | `champeaux` | `gevrey` |
> |---|---|---|---|---|
> | `producer` | **928** | **1** | **0** | 0 |
> | `classification` | **856** ⚠️（72 件は欠落。ゼロを欠落と取り違えない） | 0 | **0** | 11 |
> | `subregion` | **928** | 0 | **0** | 16 |
> | `name` | **928** | 0 | **0** | 5 |
> | `id` | **928** | **1** | **0** | 5 |
>
> 🔴 **`champeaux` は 5 locus すべてで 0。**`classification` の 0 は欠落由来ではない——同じ locus で `gevrey` が 11 件返っており、locus は生きている。
>
> 🔴🔴 **ただし全フィールド（散文含む）走査では `champeaux` は 3 件出る。3 件すべてが *別の生産者* の英語散文フィールドである。**
> `mortet-gevrey-mes-cinq-terroirs-2023` の `description_en` / `obp_note_en` / `terroir_en`（Denis Mortet が村名キュヴェにブレンドする 5 つの lieu-dit の 1 つとして言及）。
> **散文フィールドへ matching を広げれば、本行（Fourrier / 2018 / $1,200）は Denis Mortet の 2023 年村名レコードに結合する。** → `CDX-348`。`CDX-135` / `CDX-211` の制約を、**新しい実測ペアで再現した。**
>
> 🔍 **`fourrier` の全フィールド走査は 5 ヒット。フィールド別に分解すると:**
> `fourrier-clos-saint-jacques` の `description_en` / `obp_note` / `obp_note_en` の 3 件（自レコード）と、**`rousseau-clos-saint-jacques` の `description_en` / `obp_note_en` の 2 件（Armand Rousseau の散文が Fourrier を比較対象として言及）。**
> ⚠️ **後者 2 件は 100% 偽陽性であり、両方とも散文フィールドである。判別子はトークン長ではなくフィールドである**——ブリーフの記述をそのまま再現した。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`、`limit=50000`——`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> 🔍 **陽性対照:** `bourgogne-wines.com` → **27,549 行**。CDX は本 session で生きている。
> ⚠️ **`limit` 切り詰めの確認:** 返却行数はいずれも `limit=50000` に遠く及ばず、切り詰めではない（`CDX` の `limit=N` 黙示切り詰め条件に該当しない）。
>
> | ドメイン | ユニーク URL | 内容 |
> |---|---|---|
> | `domaine-fourrier.com` | **1**（2024-05-22 / 200 / text/html） | ⚠️ **114 B の空殻。**下記 手順 0-b で **2024 年登録の駐車ドメイン**と判明 |
> | `domainefourrier.com` | — | ⚠️ 生存するが **Hostinger の "Parked Domain name"（32,012 B / 本文 7,141 字）** |
> | `fourrier.fr` | **8**（2006-12-23 → 2013-09-21） | ⚠️ **無関係の事業体**（`img/blue_header.png` / `img/landingpage.jpg` 等の汎用テンプレ）。Gevrey とは無関係 |
> | `domaine-fourrier.fr` / `maison-fourrier.com` / `jeanmariefourrier.com` / `fourrier-gevrey.com` | **0** | — |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コスト実測 $0）**
> 辞退した URL は **0 本**。取得した唯一の `robots.txt`（`biodyvin.com`）は本文に `User-agent: *` を確認済みで（`CDX-156` の SPA 殻型ではない）、`Disallow` を一切含まない。**失われた被覆は 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性——3 経路すべてが閉じず、✅ 層は「存在しない」と実証した**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 **機関の外部リンク** | BIVB (`bourgogne-wines.com`) の事業者検索は **404**。`vigneron-independant.com` の検索は ⚠️ **陽性対照が死亡**（`arlaud` / `trapet` / `fourrier` の 3 クエリが**バイト同数 61,800 B・本文 6,776 字で完全同一**）——**この経路からは不在を報告できない。** | ❌ 閉じず |
> | ② 📧 **公的フィシュ本文のメールドメイン** | 上記のとおり機関フィシュ自体に到達できず。 | ❌ 閉じず |
> | ③ 🏛 **RDAP 登録者 / 印字 SIRET・TVA の一致** | `domaine-fourrier.com`: 🏛 RDAP **registration 2024-05-19**、registrar **GoDaddy.com, LLC**、NS `NS23/24.DOMAINCONTROL.COM`、本文 **114 B**。**OBP のヴィンテージ（2018）より 6 年後の登録**であり、内容が無い。<br>`domainefourrier.com`: 🏛 RDAP **registration 2021-03-29**、registrar **HOSTINGER operations, UAB**、本文は Hostinger の駐車ページ。 | ❌ **両方とも駐車／スクワット。採用しない** |
>
> 🔴 **結論: Domaine Fourrier に造り手署名層（✅）は本 session の全経路で発見できなかった。**
> ⚠️ **これは「サイトが無い」の証明ではなく「本 session の許された 3 経路では到達できなかった」の証明である。**ただし ③ については **2 つの「それらしい」ドメインが両方とも実際には駐車ドメインだった**ことを実測しており、**ドメイン文字列の見た目で採用していたら 2 回とも誤っていた。**
> 🔴 **したがって本書に `✅` レイヤーの記述は 1 行も存在しない。**すべて `🏛`（登記・法令）と `🏢`（機関）と `🔍`（内部導出）である。

---

## Identity

**Canonical Name（本書の提案）**: `Domaine Fourrier`

🏛 **Gevrey-Chambertin（INSEE `21295` / 21220）に「Fourrier」名の登記法人が 3 つ現存し、3 つとも同一住所・同一代表者である。** `recherche-entreprises` / SIRENE 実測（2026-08-09 取得）:

| SIREN | 商号 | siège SIRET | NAF | 状態 | 設立 | 代表 |
|---|---|---|---|---|---|---|
| `384207015` | **SCEA DOMAINE FOURRIER** | `38420701500015` | **01.21Z**（ぶどう栽培） | **A**（活動中） | **1992-01-21** | FOURRIER JEAN-MARIE NOËL（1971-06）＝ Gérant et associé／ BOISSEAU (FOURRIER) ISABELLE（1968-11）＝ Associé |
| `384208369` | **GFA DOMAINE FOURRIER** | `38420836900015` | 68.20B（不動産賃貸） | **A** | **1992-01-21** | FOURRIER JEAN-MARIE NOËL ＝ Gérant |
| `533469656` | **FOURRIER**（enseigne: `JEAN-MARIE FOURRIER` / **`MAISON FOURRIER`**） | `53346965600011` | **46.34Z**（飲料卸） | **A** | **2011-06-20** | FOURRIER JEAN-MARIE NOËL ＝ Président de SAS |

🏛 **3 社とも siège は `7 ROUTE DE DIJON 21220 GEVREY-CHAMBERTIN`（座標 47.229549, 4.980370、commune `21295`）。**
🔴 **3 社とも 2018 年時点で活動中であり、`date_fermeture` は 3 社とも `null`。**——ブリーフが警告する「ヴィンテージを造った法人がもう存在しない」型には**該当しない。**

**Aliases（登記上の実在形）**: `SCEA Domaine Fourrier` 🏛 ／ `GFA Domaine Fourrier` 🏛 ／ `Maison Fourrier` 🏛（SAS `FOURRIER` の enseigne） ／ `Jean-Marie Fourrier` 🏛（同 enseigne） ／ `Fourrier` 🏛（SAS の raison sociale・**メニュー印字と同形**） ／ `DOMAINE FOURRIER` 🏛（TTB COLA の Brand Name）

🔴 **除外した同名エンティティと、除外した軸を明記する（surname trap）:**

| SIREN | 商号 | 除外軸 | 備考 |
|---|---|---|---|
| `438638033` | **DOMAINE JEAN MARIE FOURRIER** | 🔴 **所在地軸**（`DOM DU COLOMBIERS 34480 LAURENS`＝ Hérault、Gevrey から約 500 km）＋ **日付軸**（`date_fermeture` **2009-06-30**、2018 年より前に消滅） | ⚠️ **NAF `46.34Z` では除外していない**（ブリーフ訂正 1 に従う）。名称がほぼ同一であり、**最も危険な誤結合候補** |
| `778221465` | JEAN FOURRIER（代表 FOURRIER JEAN CLAUDE） | **日付軸**（`date_fermeture` **2002-07-31**） | 🏛 `32 RUE MAL DE LATTRE DE TASSIGNY 21220 GEVREY-CHAMBERTIN`。同一コミューンの先代世代の個人事業 |
| `778221457` | SIMONE FOURRIER | **日付軸**（`date_fermeture` **1985-11-05**） | 🏛 同上住所 |
| その他 | `recherche-entreprises` で `q=Fourrier` は **総ヒット 3,109 件** | **所在地軸**（21220 以外） | ⚠️ 上位 25 件のうち Gevrey は 1 件のみ。**姓としての Fourrier は極めてありふれる** |

⚠️❓ **どの法人が本行のボトルを造ったかは、メニューデータだけでは確定できない。**メニューは裸の `Fourrier` を印字しており、これは SAS（négoce = Maison Fourrier）の raison sociale と**バイト一致**する一方、ドメーヌ元詰めの COLA Brand Name は `DOMAINE FOURRIER` である。**列挙にとどめ、選ばない。** → `CDX-352` ／ 物理ラベル課題（§Open Questions）

---

## Overview

🏛 Gevrey-Chambertin（Côte-d'Or、AOC ジュヴレ-シャンベルタン）に本拠を置く生産者で、**ぶどう栽培会社（SCEA、NAF 01.21Z）・土地保有会社（GFA）・飲料卸会社（SAS、enseigne "Maison Fourrier"）の 3 法人構成**を採る。SCEA と GFA はいずれも **1992-01-21 設立**、négoce の SAS は **2011-06-20 設立**。🏛 3 社の代表はいずれも **Jean-Marie Noël Fourrier（1971 年 6 月生）**。

🏛 米国 TTB COLA には **Brand Name `DOMAINE FOURRIER`** および **`FOURRIER`** 名義のフランス産赤ワインのラベル認可が実在し、`CHAMPEAUX` を fanciful name とする認可を含む（下記 §Important Cuvées）。

⚠️ **これ以上の記述——畑の面積、樹齢、醸造方針、家族史——について、本 session では造り手自身が署名した一次資料に到達できなかった。**流通業者・専門誌の散文は多数存在するが、ブリーフの禁止 2 に従い**事実の出典としては採用しない。**したがって本書の Overview は意図的にここで止まる。**薄いのはリサーチの不足ではなく、実証された沈黙である。**

---

## History

🏛 **登記から言えることのみ:**
- `SCEA DOMAINE FOURRIER`（`384207015`）と `GFA DOMAINE FOURRIER`（`384208369`）は **1992-01-21 に同日設立**。
- siège の `date_debut_activite` は 2 社とも **2008-01-01**（＝ INSEE の事業所レコード更新日であり、創業日ではない）。
- 🏛 同一コミューン（`21220 GEVREY-CHAMBERTIN`、`32 rue Maréchal de Lattre de Tassigny`）に、**個人事業 `SIMONE FOURRIER`（1985-11-05 閉鎖）** と **`JEAN FOURRIER`（代表 FOURRIER JEAN CLAUDE、2002-07-31 閉鎖）** が登記されていた。
- 🏛 négoce の SAS `FOURRIER`（enseigne `MAISON FOURRIER` / `JEAN-MARIE FOURRIER`、`533469656`）は **2011-06-20 設立**。**2018 年ヴィンテージ時点で 7 年目**。

🔴 **canonical の `fourrier-clos-saint-jacques` は「ジャン-マリー・フーリエが 1994 年に祖父クロードの遺産を受け継ぎ設立」と書くが、これは登記と整合しない。**🏛 SCEA の設立は **1992-01-21** であり 1994 年ではない。また SIRENE が示すのは同コミューンの `FOURRIER JEAN CLAUDE` という個人事業主の存在のみで、**親等関係（祖父か父か）については何も述べていない。** → `CDX-350`(a)
⚠️ **登記は「1994 年に経営を引き継いだ」を否定しない**（会社設立と経営承継は別事象）。**否定できるのは「1992 設立の会社が 1994 に設立された」という文だけである。**節ごとに判定した。

❓ **1992 年より前の家族史は、本 session の一次資料では復元できなかった。**

---

## Location

🏛 **コミューン**: Gevrey-Chambertin、INSEE `21295`、郵便番号 `21220`、département `21`（Côte-d'Or）。
🏛 **登記住所（3 法人共通）**: `7 route de Dijon, 21220 Gevrey-Chambertin`（座標 47.229549 / 4.980370）。

### AOC ジュヴレ-シャンベルタンの法定枠組（🏛 homologated CDC）

🔴 **文書の同一性を先に検証した**（INAO の CDC リンクが別 AOC を配信した実測事例があるため）:
- 取得元 🏢 BIVB / Bourgogne Wines 配信 PDF（**168,701 B / 14 頁 / 42,885 字**）。
- **文書冒頭の実文字列**: 「Cahier des charges de l'appellation d'origine contrôlée « GEVREY-CHAMBERTIN » **homologué par le décret n° 2011-1381 du 25 octobre 2011, JORF du 28 octobre 2011**」。
- **出現回数**: `gevrey-chambertin` **17 回** ／ `cassis` **0 回** ／ `chambolle` 1 回。→ ✅ **要求した AOC の文書である。**
- 🔴 **これは PNO（異議手続き草案）ではなく、homologation 元の décret 番号を自ら名乗る認定テキストである。**
- ⚠️ Légifrance 直接取得は **HTTP 403 / 5,682 B の Cloudflare チャレンジ殻**（`Just a moment...`）で失敗した。**法文の引用は上記 BIVB 配信の認定 CDC に依る。**

🔴 **抽出偽ゼロの 3 原因すべてを対照に入れた**（ハイフン折返し・ダイアクリティカル・U+2019）:
本文の **U+2019 は 264 個、U+0027 は 56 個**。`champeaux` は素の抽出で 1、空白・ハイフン圧潰後も 1（`champ eaux` / `cham peaux` はいずれも 0）。ダイアクリティカルは NFKD 分解で除去。**3 変数すべてを振っても計数は変わらない。**

**Chapitre Ier, II「Dénominations géographiques et mentions complémentaires」の LISTE DES CLIMATS**（🏛 認定 CDC 原文）には、以下が列挙される:

> « Au Closeau » ; « Aux Combottes » ; « Bel Air » ; **« Champeaux »** ; « Champonnet » ; « Cherbaudes » ; « Clos des Varoilles » ; « Clos du Chapitre » ; « Clos Prieur » ; « Clos Saint-Jacques » ; « Combe au Moine » ; « Craipillot » ; « En Ergot » ; « Estournelles-Saint-Jacques » ; « Fonteny » ; « Issarts » ; « La Bossière » ; « La Perrière » ; « La Romanée » ; « Lavaut Saint-Jacques » ; « Les Cazetiers » ; « Les Corbeaux » ; « Les Goulots » ; « Petite Chapelle » ; « Petits Cazetiers » ; « Poissenot »

**節ごとの判定:**
1. ✅ **`Champeaux` は premier cru の climat として法定リストに実在する。** 同 II の 2° が「AOC 名に mention « premier cru » を付し、**以下に列挙する climat のいずれかの名を続けることができる**」と定め、3° が「climat 名のみを続ける場合も premier cru の生産条件を満たすこと」を定める。→ **メニューの `Gevrey-Chambertin Premier Cru` という格付け表記は法的に正しい。**
2. 🔴 **ただし法定綴りは « Champeaux » であり « Les Champeaux » ではない。** 同一リストは « Les Cazetiers » / « Les Corbeaux » / « Les Goulots » を**定冠詞つきで**列挙しており、**定冠詞の有無はリスト内で区別されている。**認定 CDC 本文における `les champeaux` の出現は **0 回**。
3. 🏛 **TTB COLA の側も一致する**——Brand Name `DOMAINE FOURRIER` のラベル認可 3 件はいずれも Fanciful Name を **`CHAMPEAUX`**（定冠詞なし）と登録している。
→ **メニュー印字 `'Les Champeaux,'` は法定名でも登録ラベル名でもない。** → `CDX-351`
⚠️ **これはメニューが「間違い」であることを直ちに意味しない**——`Les Champeaux` は地籍 lieu-dit 名として広く通用する形である。**本書が主張できるのは「認定 CDC の climat リストと TTB 登録ラベルはどちらも定冠詞を持たない」までである。**

**その他の法定条件（🏛 認定 CDC、premier cru に係る値）:**
- **Encépagement**: cépage principal **pinot noir N**；cépages accessoires: chardonnay B, pinot blanc B, pinot gris G（**混植のみ**、各区画で合計 **15%** まで）。
- **Rendement / rendement butoir**: AOC「Gevrey-Chambertin」**50 / 58 hl/ha**、**premier cru 相当のワインは 48 / 56 hl/ha**。
- **最低糖度 / 最低自然アルコール度**: AOC **180 g/L / 10.5%**、**premier cru 相当は 189 g/L / 11%**。
- 補糖後の総アルコール度上限: AOC 13.5%、**premier cru 14%**。
- **植栽密度**: 最低 **9,000 pieds/ha**、畝間 ≤ 1.25 m、株間 ≥ 0.50 m。
- **連続式圧搾機は禁止。**
- 区画境界は **1983-09-15 の comité national 承認**の aire parcellaire による。

⚠️ **ブリーフの「PNO PDF は追跡変更を隣接数値対に潰す（`171  180`）ので引用不可」という警告について、節ごとに判定する。**本文書は PNO ではなく認定テキストであり、上記の数値対は **2 列表**である（`50 58` = rendement + rendement butoir、`180 10,5 %` = 糖度 g/L + アルコール %）。**後者は整数と %付き値の対であって、整数どうしの隣接ではない。**したがって PNO の署名には該当しない。🔴 **ただしこの判定は本文書についてのみ成立する。一般則にはしない。**

❓ **Domaine Fourrier が Champeaux に保有する区画の面積・樹齢は、一次資料で確認できなかった。**（流通業者の散文には数値が流通しているが、採用しない → §Staff Notes 禁止事項）

---

## Farming

🔴 **3 つの認証機関を直接照会し、3 つとも「見つからない」。以下はすべて陽性対照が生存した上での実測である。**

**🏛 Agence Bio opendata（`opendata.agencebio.org/api/gouv/operateurs/`）**
- 陽性対照 `?nom=arlaud` → **nbTotal 10**（`DOMAINE ARLAUD PERE ET FILS` / `41841151800016` / 21220 MOREY-SAINT-DENIS / `datePremierEngagement` 2007-06-05 / `certificats[].etatCertification` = `ENGAGEE` を含む）。**API は生存。**
- 陰性対照 `?siret=99999999999999` → **nbTotal 0**（⚠️ `00000000000000` は無効な陰性対照のため使用していない）。
- 🔴 **SIRET 直接照会（ブリーフの「siège drift」対策として 5 法人すべてを個別に照会）:**

| 照会 SIRET | 法人 | nbTotal |
|---|---|---|
| `38420701500015` | SCEA DOMAINE FOURRIER | **0** |
| `38420836900015` | GFA DOMAINE FOURRIER | **0** |
| `53346965600011` | FOURRIER SAS（Maison Fourrier） | **0** |
| `43863803300011` | DOMAINE JEAN MARIE FOURRIER（Hérault・閉鎖） | **0** |
| `77822146500017` | JEAN FOURRIER（先代・閉鎖） | **0** |

- 姓による横断照会 `?nom=fourrier` → **nbTotal 7**。⚠️ **`?nom=` は over-return するため返却 `siret` を突合した結果、7 件は 78 / 35 / 62 / 13 / 26 / 49 / 10 の各県の別人であり、`21` 県は 1 件も無い。**
- ⚠️ `recherche-entreprises` の `est_bio` は 3 法人とも `false` だが、**ブリーフの警告に従いこれを不在の証拠としては用いない**（失効証明が `false` に見えるため）。上の SIRET 照会が本体の測定である。

**🏢 Demeter France（`adherents-sitemap.xml`、200 / 130,694 B）**
- 会員 URL **993 件**。陽性対照 5 件通過（`chapoutier` 9 / `pontet-canet` 1 / `huet` 1 / `rossignol-trapet` 1 / `pommard` 1）。
- 🔴 **屋号形と SIRENE raison sociale 形の両方で検索**（`fourrier` / `domaine-fourrier` / `scea-domaine-fourrier` / `gfa-domaine` / `maison-fourrier` / `jean-marie-fourrier`）→ **すべて 0。**（`gevrey` も 0）
- ⚠️ Demeter の WP サイト内検索（`?s=`）は会員ページを surface しないため使用していない。

**🏢 Biodyvin（`biodyvin.com/fr/liste-des-membres-biodyvin.html`、200 / 114,521 B / 本文 15,092 字）**
- ⚠️ ブリーフが挙げる `/les-vignerons/` は **404 / 196 B**。実際の会員一覧は上記パスであり、`robots.txt`（本文に `User-agent: *` を確認）が宣言する `sitemap.xml` から導出した。**過去の「動いた URL」は永続経路ではない**の再現例。
- 陽性対照通過（`zind` 1 / `trapet` 2 / `huet` 1、`domaine` 138）。陰性対照 `/vigneron/zzz-not-a-member-xyz/` → **404 / 196 B**（本サイトは soft-404 ではなく実 404 を返す）。
- **`fourrier` → 0。**（`gevrey` 1 / `chambertin` 1 は別会員に由来）

🔴 **結論（言い方を厳密に）:** **Agence Bio・Demeter・Biodyvin のいずれにも Domaine Fourrier の登録は見つからなかった。これは「認証されていない」ではなく「見つからない」である。** 有機・ビオディナミの**認証**を本書は主張しない。**同時に、認証があるとも主張できない。**

🔴🔴 **canonical の `fourrier-clos-saint-jacques` は `obp_note` に「🍇 栽培: ビオディナミ傾向、手摘み。」、`obp_note_en` に「Viticulture: Biodynamic-leaning, hand-harvested.」と書く。この記述を支える一次資料は本 session で 1 件も得られなかった**（3 認証機関すべて 0、造り手署名層は不在）。**2018 年ヴィンテージに対して言えることではない。** → `CDX-350`(b) ／ §Staff Notes 禁止事項

❓ **有機・ビオディナミ以外の栽培実務（被覆作物、耕起、防除、収穫方法）は一次資料が無く未解決。**

---

## Winemaking

❓ **一次資料なし。**造り手署名層が存在せず（手順 0-b）、機関・登記のいずれも醸造実務を記述しない。

🏛 **法定の制約としてのみ言えること**（認定 CDC、AOC Gevrey-Chambertin 全体に係る）: **連続式圧搾機は禁止**。premier cru 相当のワインは補糖後の総アルコール度が **14% を超えない**。全事業者は前年収穫の醸造量の **150% 以上の cuverie 容量**を備える。

🔴 **canonical が記す「全房 100%」「新樽比率 20〜30%」「最小限の介入」は、本書では検証できなかった。**流通業者の散文には広く流通するが、ブリーフの禁止 2 に従い採用しない。→ §Staff Notes 禁止事項

---

## Style

❓ **一次資料なし。** canonical の `tasting` / `tasting_en`（「透明感あるルビー色…エーテリカルな透明感」等）は**署名された出典を持たない THÉSEUS 内部の記述**であり、しかも **Clos Saint-Jacques のレコードに付されたもので、本行の Champeaux ではない。**本書はこれを Champeaux の style として転用しない。

⚠️ **ソムリエが style を語る必要がある場合、法定枠組（pinot noir 主体、premier cru の最低成熟度 189 g/L / 11%、収量上限 48 hl/ha）と「未確認である」ことの明示に留めるのが唯一安全な経路である。**

---

## Important Cuvées

### 本 OBP 行: `'Les Champeaux,' Gevrey-Chambertin Premier Cru` 2018 — $1,200

🔴 **canonical はこの銘柄を持たない。**5 locus 走査で `champeaux` は **928 件中 0 件**（手順 0）。**GAP である。** → `CDX-347`

🏛 **TTB COLA による裏づけ（本 session で COLA は生存）:**
- 陽性対照 `BOLLINGER`: **B=292 / F=3 / E=295**（`Total Matching Records` を取得）。陰性対照 `ZZQXNOTAWINE9999`: **B/F/E すべて 12,548 B・カウント行なし**。⚠️ `searchCriteria.brandName` は fake facet のため使用せず、`productOrFancifulName` + `productNameSearchType` のみ。日付範囲は 15 年以内（2012-01-01 → 2026-08-09）に収め、入力拒否形（39.4 kB エラーバナー）を回避した。
- 🔴 **B / F / E の相互不整合を、同一生産者の 2 語で正反対に実測した:**

| クエリ | B | F | E |
|---|---|---|---|
| `FOURRIER` | **20** | **0** | **20** |
| `CHAMPEAUX` | **0** | **33** | **33** |
| `DOMAINE FOURRIER` | 377 | 3 | 380 |

  **B だけ走らせれば `CHAMPEAUX` は偽ゼロ、F だけ走らせれば `FOURRIER` が偽ゼロになる。**3 値すべて必須というブリーフの規則を、**単一生産者内の相補ペアで再現した。**
  ⚠️ `DOMAINE FOURRIER`（長い文字列）が `FOURRIER` より**多く**返す（377 > 20）のは、`DOMAINE` 単独が広く一致しているためであり、**文字列を長くしても絞り込まれない。**

- 🏛 **`CHAMPEAUX` / E の結果（33 件中 1 頁目 20 件を取得・パース）に、Brand Name `DOMAINE FOURRIER` の認可が 3 件実在する:**

| TTB ID | 認可日 | Brand Name | Fanciful Name | Class/Type | Origin |
|---|---|---|---|---|---|
| `14060001000042` | **2014-03-25** | `DOMAINE FOURRIER` | **`CHAMPEAUX`** | TABLE RED WINE | FRANCE |
| `15223001000117` | **2015-09-04** | `DOMAINE FOURRIER` | **`CHAMPEAUX`** | TABLE RED WINE | FRANCE |
| `15341001000075` | **2015-12-29** | `DOMAINE FOURRIER` | **`CHAMPEAUX`** | TABLE RED WINE | FRANCE |

  詳細ページ（`viewColaDetails.do`）で 2 件を個別に確認: `Type of Application: LABEL APPROVAL`、`Grape Varietal(s): N/A`、**`Wine Vintage` 欄は空**。
  🔴 **したがって COLA からは「Domaine Fourrier が Champeaux を米国向けに元詰め・ラベル登録している」ことは言えるが、「2018 年ヴィンテージの認可がある」ことは言えない。**⚠️ **同時に「無い」とも言えない**——`Total Matching Records: 33` に対し取得したのは 1 頁目 20 件のみである。**ページングを完走していないため、不在は主張しない。**

🔍 **同一 climat の他生産者が COLA に多数現れる**（`JOSEPH DROUHIN` / `DOMAINE TORTOCHOT` / `DOMAINE MAUME` / `DUGAT-PY` / `DOMAINE RENE LECLERC` / `DOMAINE BOUREE` / `RENE BOUVIER` / `MAISON ROCHE DE BELLENE` 等）。**Champeaux は複数所有者に分割された climat である**という点で、これは 🏛 の裏づけになる。

### canonical が持つ唯一の Domaine Fourrier レコード（本行ではない）

| id | name | vintage | classification |
|---|---|---|---|
| `fourrier-clos-saint-jacques` | `"Clos Saint-Jacques"` | **`—`** | `Gevrey-Chambertin Premier Cru` |

🔴 **`vintage` の値がハイフン（`—`、U+2014）であり年号ではない。**この 1 件は構造上、**いかなる OBP 行の `vintage_state` も満たせない。** → `CDX-349`
🏛 **`Clos Saint-Jacques` 自体は認定 CDC の climat リストに « Clos Saint-Jacques » として実在する**（上記 §Location）。**銘柄の実在は法令側で確認できる。**

---

## Staff Notes

**core 3 —— フロアでこれだけは言える（すべて一次資料に裏づけがある）**

1. 🏛 **「ジュヴレ-シャンベルタン村の造り手で、Champeaux は法定の premier cru climat です。」** 認定 cahier des charges（décret n° 2011-1381 du 25 octobre 2011）の LISTE DES CLIMATS に « Champeaux » が明記されている。品種は **pinot noir 主体**（補助品種は混植で最大 15%）、premier cru の収量上限は **48 hl/ha**（butoir 56）、最低自然アルコール **11%**。
2. 🏛 **「造り手は Gevrey-Chambertin の 7 route de Dijon に本拠を置き、ドメーヌ（SCEA、1992 年登記）とネゴス（Maison Fourrier、2011 年登記）の両方を持ちます。代表は Jean-Marie Fourrier です。」** SIRENE 実測。**2018 年時点で両社とも活動中。**
3. 🏛 **「Champeaux は複数の造り手が分け合う畑で、この造り手の Champeaux は米国向けにも正式にラベル登録されています。」** TTB COLA に Brand Name `DOMAINE FOURRIER` / Fanciful Name `CHAMPEAUX` の認可が 3 件（2014・2015 ×2）。同 climat には Drouhin、Dugat-Py、Tortochot、Maume 等の認可も並ぶ。

---

⚠️⚠️ **must-not-say —— 言ってはならないこと（本ドシエは薄い。薄いドシエほどこの節が重要である）**

1. 🔴 **「ビオディナミです」「有機です」「ビオディナミ寄りの栽培です」と言ってはならない。** Agence Bio（5 SIRET すべて 0、陽性対照生存）・Demeter（993 会員、陽性対照 5 件通過、屋号形と登記社名形の両方で 0）・Biodyvin（陽性対照 3 件通過、0）。**canonical の `obp_note` にある「ビオディナミ傾向」は出典を持たない。** ✅ 言ってよい形: **「認証機関の公開登録では確認できませんでした」**。
2. 🔴 **「全房 100% です」「新樽は 20〜30% です」「最小限の介入です」と言ってはならない。** 造り手の署名資料が存在せず、canonical の当該記述は検証できていない。
3. 🔴 **「1994 年に設立されました」「祖父クロードから受け継ぎました」と言ってはならない。** 🏛 SCEA の登記設立は **1992-01-21**。SIRENE は同コミューンの `FOURRIER JEAN CLAUDE`（個人事業、2002-07-31 閉鎖）の存在を示すのみで、**親等関係については何も述べていない。**
4. 🔴 **「Champeaux の区画は 0.21 ha です」「1919 年植樹です」と言ってはならない。** これらは流通業者の散文にのみ現れ、一次資料で確認できていない。
5. 🔴 **Clos Saint-Jacques の話をこのボトルの話として語ってはならない。** canonical が Domaine Fourrier について持つ唯一のレコードは Clos Saint-Jacques であり、**その tasting note・畑の記述（0.89 ha、三方を森 等）は本行の Champeaux のものではない。** 🔴 **canonical の当該 `obp_note` は市場価格帯（$400〜$1,200+）まで書いているが、これは Clos Saint-Jacques についての記述であり、本行の $1,200 とは無関係である。**
6. 🔴 **「Rousseau より軽い／Rousseau とは違う」といった比較を、このボトルについて語ってはならない。** canonical の当該比較記述も Clos Saint-Jacques のものである。
7. ⚠️ **「ドメーヌ元詰めです」と断定してはならない。** メニュー印字は裸の `Fourrier` であり、これは négoce 法人（SAS `FOURRIER`、enseigne `MAISON FOURRIER`）の登記社名と一致する一方、ドメーヌ元詰めの COLA Brand Name は `DOMAINE FOURRIER` である。**ラベル実物を見るまで確定しない。** ✅ 言ってよい形: **「ボトルでお確かめします」**。
8. ⚠️ **「Les Champeaux が正式名です」と言ってはならない。** 認定 CDC の法定 climat 名は **« Champeaux »**（定冠詞なし）、TTB 登録も `CHAMPEAUX`。⚠️ **逆に「メニューが間違っている」とも言わない**——`Les Champeaux` は地籍 lieu-dit 名として通用する形である。
9. ⚠️ **公式サイトを案内してはならない。** `domaine-fourrier.com` は **2024-05-19 登録の GoDaddy 駐車ドメイン（本文 114 B）**、`domainefourrier.com` は **Hostinger の駐車ページ**。**どちらも造り手のものではない。**

---

## Akio's Insight

---

## Canonical Conflict

**重複・競合レコードは「なし」。** `producer == "Domaine Fourrier"` を持つ canonical レコードは実測 1 件のみであり、重複していない。

🔴 **ただし本行について、重複ではない 2 種の canonical 側の問題を escalate する（解決はしない）。**

### ① `Champeaux` の GAP と、散文フィールドへの拡張が生む誤結合

① **競合 canonical ID**: 該当なし（GAP）。参考として `fourrier-clos-saint-jacques`（唯一の Fourrier レコード）と `mortet-gevrey-mes-cinq-terroirs-2023`（`champeaux` を散文に持つ唯一のレコード群）。
② **重複に見える理由**: 該当なし。**逆に、散文一致で matching を拡張すると重複が「生成される」。**
③ **証拠**: 5 locus 走査で `champeaux` は 928 件中 **0**（`classification` の locus presence 856 を先に測定済み、欠落由来のゼロではない）。全フィールド走査では **3 ヒットで、3 件すべてが `mortet-gevrey-mes-cinq-terroirs-2023` の `description_en` / `obp_note_en` / `terroir_en`**。
④ **OBP 影響**: 本行（$1,200 / 2018）が **Denis Mortet の 2023 年村名レコードに結合しうる。**価格・生産者・ヴィンテージ・格付けのすべてが異なる。
⑤ **推奨解決（実行しない）**: canonical に Domaine Fourrier の `Gevrey-Chambertin Premier Cru "Champeaux"` レコードを新設する。🔴 **matching を散文フィールドへ広げる修正は採らない。**
⑥ **確信度**: 走査は再現可能で決定的。**高。**

### ② `fourrier-clos-saint-jacques` の内容欠陥

① **canonical ID**: `fourrier-clos-saint-jacques`。
② **重複に見える理由**: 該当なし（単独レコード）。
③ **証拠**: (a) `vintage` が `"—"`（年号でない）。(b) 「1994 年設立／祖父クロード」が 🏛 SIRENE の SCEA 設立 1992-01-21 と整合しない。(c) 「ビオディナミ傾向」を支える登録が 3 認証機関すべてに無い（陽性対照生存下）。(d) `obp_note` / `obp_note_en` が市場価格帯（$400〜$1,200+）を含む——**流通側の情報が canonical に混入している。**
④ **OBP 影響**: 本行には直接結合しないが、**同一生産者の唯一のレコードであるため、ソムリエが「Fourrier といえば」で参照した瞬間に誤述に直結する。**
⑤ **推奨解決（実行しない）**: (a) `vintage` をヴィンテージレス表現として明示的に扱えるようスキーマ側で区別、(b)(c)(d) の記述を出典つきで再検証。
⑥ **確信度**: (a)(d) は決定的。(b) は**「1992 年設立の会社が 1994 年に設立された」の部分のみ**確実で、経営承継年については未判定。(c) は「登録が見つからない」であって「認証されていない」ではない。**中〜高（節ごとに異なる）。**

---

## Sources

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search`（SIRENE 由来）: `q=Domaine Fourrier`（total 4）／`q=Fourrier Gevrey`（total 5）／`q=Fourrier`（total 3,109）／SIREN 個別照会 `384207015`・`384208369`・`533469656`・`438638033`・`778221465`・`778221457`。取得 2026-08-09。
- 🏢🏛 **認定 cahier des charges AOC « GEVREY-CHAMBERTIN »**、homologué par le **décret n° 2011-1381 du 25 octobre 2011**（JORF 2011-10-28）。BIVB / Bourgogne Wines 配信 PDF、168,701 B / 14 頁 / 42,885 字。⚠️ **文書同一性を検証済み**（冒頭見出し ＋ `gevrey-chambertin` 17 回 / `cassis` 0 回）。
  ⚠️ **Légifrance 直取得は失敗**（`legifrance.gouv.fr/loda/article_lc/LEGIARTI000021183716/...` → **HTTP 403 / 5,682 B の Cloudflare チャレンジ殻**）。**法文の引用はすべて上記 BIVB 配信の認定 PDF に依る。**
- 🏛 **Agence Bio opendata** `opendata.agencebio.org/api/gouv/operateurs/`: 陽性対照 `?nom=arlaud`（nbTotal 10・生存）／陰性対照 `?siret=99999999999999`（nbTotal 0）／SIRET 5 件個別照会（すべて 0）／`?nom=fourrier`（nbTotal 7、21 県 0）。
- 🏛 **TTB COLA** `ttbonline.gov/colasonline/`: 陽性対照 `BOLLINGER` B=292/F=3/E=295（生存）／陰性対照 `ZZQXNOTAWINE9999`（3 値とも 12,548 B・カウント行なし）／`FOURRIER` B=20/F=0/E=20／`CHAMPEAUX` B=0/F=33/E=33／詳細 `viewColaDetails.do?ttbid=14060001000042`・`15341001000075`。**`curl` で取得**（`CERTIFICATE_VERIFY_FAILED` は発生せず）。
- 🏛 **RDAP**: `rdap.verisign.com/com/v1/domain/domaine-fourrier.com`（registration 2024-05-19 / GoDaddy）、`…/domainefourrier.com`（registration 2021-03-29 / Hostinger）。

**🏢 機関発行者**
- **Demeter France** `demeter.fr/adherents-sitemap.xml`（200 / 130,694 B / 会員 993 件）。陽性対照 5 件通過。
- **Biodyvin** `biodyvin.com/fr/liste-des-membres-biodyvin.html`（200 / 114,521 B / 本文 15,092 字）。⚠️ ブリーフ記載の `/les-vignerons/` は 404；`robots.txt` → `sitemap.xml` から実パスを導出。陰性対照 404。

**📄 Internet Archive**
- CDX `matchType=domain` / `limit=50000`。陽性対照 `bourgogne-wines.com` 27,549 行（生存）。対象ドメインは上表のとおり。**Archive の停止は発生していない。**

**⚠️ 事実の出典として採用しなかったもの**
- wine-searcher / K&L / Berry Bros. & Rudd / Thatcher's / Saratoga / La Passion du Vin / Rue Pinard / winewithseth 等の**流通業者・愛好家サイトの散文**。区画面積 0.21 ha、1919 年植樹、全房発酵、1994 年承継といった記述はこれらにのみ現れる。**禁止 2 に従い採用しない。**
- ⚠️ `vigneron-independant.com` の検索: **陽性対照が死亡**（`arlaud` / `trapet` / `fourrier` の 3 クエリが 61,800 B / 本文 6,776 字で完全同一）。**この経路からは不在も存在も報告しない。**
- ⚠️ `bourgogne-wines.com/recherche/?q=fourrier` → **HTTP 404**。事業者ディレクトリ経路は開かなかった。

---

## Confidence

reached_70: NO

🔍 **概算 65%。** 満たした項目と満たせなかった項目を分けて記す。

**✅ 満たした（すべて一次資料）**
- **Identity**: 🏛 3 現存法人 ＋ 3 除外法人を SIREN・SIRET・NAF・状態・設立日・代表者まで特定。除外軸を軸ごとに明記。
- **Location**: 🏛 INSEE `21295` ／ 登記住所 ／ **認定 CDC を文書同一性検証つきで引用**し、`Champeaux` の premier cru 資格を法令で確定。
- **Farming**: 🔴 **3 認証機関を陽性対照つきで直接照会し、「見つからない」を実証。** canonical のビオディナミ主張を反証可能な形で無効化。
- **Important Cuvées**: 🏛 TTB COLA でドメーヌ元詰め Champeaux ラベルの実在を確認、OBP 行に接続。canonical GAP を確定。
- **Staff Notes core 3 ＋ 9 項目の must-not-say**。
- **✅ 層の不在を実証**（3 経路 ＋ CDX ＋ RDAP ＋ 2 駐車ドメインの内容確認）。

**❌ 満たせなかった（パディングしない）**
- **Overview / History / Winemaking / Style が実質空である。**造り手署名層が存在せず、機関・登記は栽培・醸造・スタイルを記述しない。
- **2018 年ヴィンテージ固有の情報が 0。** COLA の Champeaux 認可 3 件はいずれも 2014–2015 であり、`Wine Vintage` 欄は空。33 件中 20 件しか取得しておらず、**2018 認可の不在は主張していない。**
- **ドメーヌ／ネゴス の帰属が未確定**（§Open Questions）。

🔴 **判定理由**: ソムリエは本書だけで**偽を述べずに**このボトルを語れる（core 3 ＋ must-not-say により担保）。しかし **語れる内容が法令と登記に限られ、ワインそのものについて言えることが無い。**ブリーフの「パディング禁止」に従い、**70% には届いていないと明示する。**⚠️ **不足しているのは evidence ではなく knowledge であり、evidence の側は尽くしたと考える**（ブリーフの sub-bar 有効条件）。

---

## Open Questions

1. 🔴🔴 **【物理ラベル課題・最優先】このボトルはドメーヌ元詰めか、ネゴス（Maison Fourrier）か。**
   **なぜメニューデータでは決着しないか**: メニュー印字は裸の `Fourrier` で、🏛 これは SAS `FOURRIER`（enseigne `MAISON FOURRIER` / `JEAN-MARIE FOURRIER`、SIREN `533469656`、2011 年設立、2018 年時点で活動中）の raison sociale と一致する。一方 🏛 TTB COLA のドメーヌ側ラベルは Brand Name を `DOMAINE FOURRIER` と登録し、裸の `FOURRIER` Brand でも別途 20 件の認可が存在する（うち `AUX ECHEZEAUX` / `LES PETITS VOUGEOT` / `AUX REAS` / `LES CHAUMES` / `CLOS DE BEZE` 等、Gevrey 以外の climat を含む）。
   **何を見れば決まるか**: ボトル裏ラベルの ① `Mis en bouteille par` の記載（`au domaine` か否か）② 印字された **SIRET / TVA 番号**（`38420701500015` = SCEA なら ドメーヌ、`53346965600011` = SAS なら ネゴス）③ 表ラベルの `Domaine` の有無。
   🔴 **決着するまで「ドメーヌ元詰め」と言わない。列挙にとどめ、選ばない。**
2. 🔴 **2018 年ヴィンテージの Champeaux について、TTB COLA に認可があるか。** `CHAMPEAUX` / E = 33 件のうち 1 頁目 20 件しか取得していない。**残りのページを走査すれば決着する。**（現状では不在を主張していない）
3. ❓ **Domaine Fourrier の Champeaux 区画面積・樹齢。** 一次資料が無い。**INAO の aire parcellaire（1983-09-15 承認、各コミューン役場に寄託）または CVI / 収穫申告が唯一の 🏛 経路。**
4. ❓ **造り手署名層は本当に存在しないのか。** 本 session では 3 経路すべてが閉じず、2 つの「それらしい」ドメインは駐車ドメインだった。⚠️ **BIVB の事業者ディレクトリ（404）と `vigneron-independant.com`（陽性対照死亡）は再試行の価値がある。**
5. ❓ **1992 年より前の家族史、および Jean-Marie Fourrier の経営承継年。** 🏛 登記は 1992-01-21 の SCEA 設立と、`FOURRIER JEAN CLAUDE` の個人事業（2002-07-31 閉鎖）を示すのみ。**「1994 年に承継」は否定も肯定もできていない。**
6. ❓ **`DOMAINE JEAN MARIE FOURRIER`（SIREN `438638033`、34480 Laurens、2009-06-30 閉鎖）は Gevrey の Jean-Marie Fourrier と関係があるか。** 所在地軸と日付軸で本行からは除外したが、**同名であるため、将来の照合で再び誤結合の候補になる。**
