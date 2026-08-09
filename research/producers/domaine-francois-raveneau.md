# Domaine François Raveneau

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine François Raveneau"` を持つレコードは実測 1 件（`raveneau-montee-de-tonnerre-2021`）。**
> 🔍 **全文字列走査（NFD 分解＋結合記号除去で `raveneau` を検索）は 2 件を返す。**うち 1 件は別生産者 `vatan-neore-2018`（Edmond et Anne Vatan）で、`obp_note` / `tasting` の**散文中に「ラヴノーのシャブリ」という比喩として本生産者名が現れているだけ**である。🔴 **これは `D-2026-08-09-03`（散文フィールドを matching に載せると価格の異なる 2 本が 1 レコードに潰れる）の実例であり、本書は散文ヒットをマッチとして数えない。実マッチは 1 件。**
> 🔍 **5 locus 実測**: ① `producer` 完全一致 = **1** ／ ② `producer` ダイアクリティカル無視部分一致 = **1** ／ ③ `name` に `montee de tonnerre` = **1** ／ ④ `id` に `raveneau` = **1** ／ ⑤ 全文字列 = **2（うち散文 1）**。**5 locus すべてが同一の 1 レコードを指し、取り落としも誤結合も無い。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔴 **intake の `proposed_canonical_cuvee_id` = `cuvee:domaine-francois-raveneau-montee-de-tonnerre` は canonical のどの `id` にも解決しない**（実 `id` は `raveneau-montee-de-tonnerre-2021`）。**join key として使っていない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`www.raveneau.fr` — 経路 ③ で真正性確認済） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・INAO cahier des charges および INAO 産品頁の規制テキスト・Agence Bio opendata・AFNIC RDAP・TTB COLA） ／ `🏢` **機関発行者**（ODG Fédération de défense de l'appellation Chablis） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:43a726e49f` | `FRANCE \| WHITE > BURGUNDY` | `'Montée de Tonnerre,' Chablis Premier Cru` | 2021 | $1,680 | `exact` 1.0（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔴🔴 **本行は `exact` / 1.0 である。本プロジェクトではこの状態は 5 バッチ連続で「正しさの情報を持たない」と実測されている（`exact`/1.0 の 89 行中 88 行が canonical に join し、そのうち 40 行 = 45.5% が `description` を一切持たない）。本書の中心作業は 1.0 を verification の代用にしないこと——マッチ先レコードを造り手の一次資料に 1 フィールドずつ照合し、支持／未確認／矛盾を明示することである。結論は §Canonical Conflict に置いた。**
> 🔍 **先に結論を書く: 矛盾フィールドは 0、支持 11、未確認 2、意味のずれ 2、そして「在るべきで無い」フィールドが 10 前後。**本レコードは**誤っていないが、ほぼ空である**（`grapes` すら無い）。**この 2 つは別の話であり、`1.0` はその区別に触れていない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`CDX-176` に従い `prefix` + `/*` は使わない）**。**陽性対照 `inao.gouv.fr` = 20,000 行（limit 到達・2003→2026）で生存を確認**したうえで測った。⚠️ 本バッチで報告された Internet Archive の停止（ConnectionRefused）には遭遇していない。以下は全て 2026-08-09 11:2x–11:4x EDT の実測。
>
> | ドメイン | 実測 |
> |---|---|
> | **`raveneau.fr`** | **ユニーク URL 107（`collapse=urlkey`）／総捕捉 206。**ホストは `www.raveneau.fr` のみ 107/107。ステータス `-`（revisit）71 / `200` 34 / `404` 1 / `400` 1。年別 **2007:3 / 2024:102 / 2025:2**。日付幅 2007-10-12 → 2025-10-13 |
> | 🔴 **2007 年層の正体** | **造り手ではない。**`20071012144849 id_` を復元すると本文は **`Filnet . www.raveneau.fr Nom de domaine hébergé par :`** ——**パーキング頁**。2008 年捕捉も digest 同一（`QE2KRE…`）。**つまり「1999 年登録の古いドメイン」であっても、2009–2020 の 12 年間は捕捉ゼロ、2021 年は `403`、実体のあるサイトは 2024 年以降にしか存在しない。** |
> | 🔴🔴 **OBP のヴィンテージ（2021）を挟む捕捉** | **無し。**2021 年の捕捉は 3 本すべて `403`（本文なし）。**✅ 層の全記述は 2024 年以降の頁であり、2021 年産の収穫・醸造について述べた造り手の同時代文書は 1 本も回収できない。**→ §Sources ⚠️・§Staff Notes ⚠️⑤ |
> | 📄 として使える層 | **有り（ただし 2024–2025 のみ）**。`20250112194555` の Montée de Tonnerre 頁と `20240622095525` の Notre histoire 頁は、**現行頁と本文が一致**（3,12 hectare／lieux-dits／1948 年 Dauvissat 婚／10 hectares）。**本書はこれを「現行記述が 2024 年時点で既に同一だった」ことの確認にのみ用い、2021 年への遡及には用いない。** |
> | `raveneau.com` | 3 行のみ（2021 `403` / 2025 `302` / robots `404`）。**実体なし。**RDAP 上の登録者名は非公開（registrar IONOS のみ）。**本書は採らない。** |
> | 🔴 `domaine-raveneau.com` | 2 行（2024-05-30 `200` / 2025-07-10 revisit・digest 同一）。**復元本文はテキスト 0 バイト。**RDAP は **2024-05-19 登録・GoDaddy・`client delete/renew/transfer/update prohibited` の 4 点ロック・登録者名なし**。🔴 **「文字列がそれらしい」ドメインの典型。本書は一切採らない。**（`CDX-185` の系） |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・実測コスト 0）**
> ✅ `https://www.raveneau.fr/robots.txt` は **116 B**、本文に `User-agent: *` を目視確認（`CDX-156` の型＝SPA 殻を返す `robots.txt` ではない）。内容は `Disallow: /wp-admin/` ／ `Allow: /wp-admin/admin-ajax.php` ／ `Sitemap: https://www.raveneau.fr/wp-sitemap.xml` の 3 行のみ。**禁止されているのは管理画面 1 パスだけで、コンテンツ側の制限は 0 本。辞退した URL 0、失われた被覆 0。**
> ⚠️ **ただし `mentions-legales` III は「Les contenus de ce site … sont la propriété exclusive du Domaine Raveneau. Toute reproduction, distribution, modification, retransmission ou publication de ces éléments, partielles ou totales, est strictement interdite sans l'accord express écrit」と定める。**これは**取得**ではなく**再利用**の制限である。本書は複製せず、出典を明示した短い引用と日本語での要約にとどめる。
> 🔍 **sitemap 列挙は完全に成功**: `wp-sitemap.xml` → page 6 URL ＋ `nos-vins` 11 URL。**造り手が公開している散文頁は全 17 頁で、本書はそのうち 15 頁を取得した**（残り 2 は画像用 CPT とユーザー sitemap）。**「造り手が沈黙している」型ではない。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性——「文字列がそれらしい」で採用していない。経路 ① は本バッチで durable でないと実測されたため、RDAP 登録日と conjoin した。**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 機関ディレクトリの外部リンク | **閉じなかった。**INAO の産品頁（`chablis-premier-cru-montee-de-tonnerre-23067`）は ODG（Fédération de défense de l'appellation Chablis, 2 rue Pierre Lerouge 89800 Chablis, SIRET `49796415500012`）しか載せず、**個別生産者へのリンクを一切持たない。**🏛 Agence Bio の `siteWebs` facet は本生産者のレコード自体が存在しないため空。 | ❌ 未閉 |
> | ② 🏛 公的フィシュ本文のメールドメイン | **閉じなかった。**AFNIC RDAP の registrant email は **`dimitri@eole.fr`** ——**制作／保守業者のアドレスであって造り手のドメインではない。**⚠️ **ここで `eole.fr` を「関連ドメイン」として拾うのは経路の誤用であり、行っていない。** | ❌ 未閉 |
> | ③ 🏛 **RDAP ↔ 登記 siège の一致** | ✅ **閉じた。**AFNIC RDAP `raveneau.fr` の registrant vCard は **`fn` / `org` = `Domaine Raveneau`、`adr` = `9 rue de Chichée / CHABLIS / 89800 / FR`、`contact type: ORGANIZATION`**。🏛 SIRENE（`recherche-entreprises`）の **`FRANCOIS RAVENEAU SAS` SIREN `399508555` の siège は `9 RUE DE CHICHEE 89800 CHABLIS`（SIRET `39950855500014`）**。**組織名と siège 住所が独立に一致する。** | ✅ **閉** |
> | ③ の補強（自称側） | ✅ `mentions-legales` I: **`Domaine Raveneau – 9 rue de Chichée à Chablis`／`Directrice de la publication : Isabelle Raveneau`**。🏛 SIRENE の現 `Directeur Général` は **`RAVENEAU-VALLADE (RAVENEAU) ISABELLE`（生 1983-06）**。**役職名まで一致する。** | ✅ |
> | 🔴 RDAP 登録日 × 依拠する資料の前後 | `raveneau.fr` **registration `1999-05-03`**・`status: active`・**`transfer 2021-02-22`**・registrant handle `DR29721-FRNIC` は **`2021-02-18` 生成**・expiration `2027-02-22`。**依拠する ✅ 資料は 2024–2026 年の頁であり、現 registrant の登録（2021-02）を後にする。前後関係は満たす。**⚠️ **本バッチで実測された「ドメインが失効し無関係な第三者に再登録されていた」型は、Archive 側にドロップ窓のゼロ捕捉ギャップが出る。本件は 2009–2020 に捕捉ギャップがあるため念のため 2007 年層を復元したが、旧層は無関係企業ではなく Filnet のパーキング頁であり、テナント交代ではない。** | ✅ |
> | ⚠️ 一致しなかった 1 点（隠さない） | RDAP の registrant `tel` は **`+33.386942742`**、✅ `mentions-legales` の電話は **`03 86 42 17 46`**。**両者は別番号である。**RDAP の email が制作業者であることと整合し、**電話も業者側の登録値と読むのが最も自然だが、確証はない。**🔴 **本書は「組織名＋siège 住所＋公表責任者の役職」の 3 点一致で真正性を採り、電話の不一致は解消せず記録する。** | ⚠️ |

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `François Raveneau` ／ `'Montée de Tonnerre,' Chablis Premier Cru` ／ 2021 ／ $1,680 | 🔍 OBP |
| canonical の `producer` | **`Domaine François Raveneau`** | 🔍 |
| 造り手の自称 | **`Domaine Raveneau`**（全頁 `<title>` = `Raveneau Chablis \| …`、`mentions-legales` の éditeur、RDAP の `org`） | ✅ 🏛 |
| ⚠️ **表記の差** | **`Domaine François Raveneau` という文字列を、造り手も登記も刷っていない。**造り手は `Domaine Raveneau`、登記は `FRANCOIS RAVENEAU SAS`。canonical の値は**両者の合成**であり、**実質は正しいが verbatim ではない。**（→ §Canonical Conflict ①） | ⚠️ |
| 法人（現・稼働体） | **`FRANCOIS RAVENEAU SAS`**／SIREN **`399508555`**／siège SIRET **`39950855500014`** | 🏛 |
| 設立 / 状態 | **1995-01-01** ／ **`A`（活動中）・`date_fermeture` なし**・établissement 1（うち開設 1） | 🏛 |
| NAF / 法形態 | **`01.21Z` Culture de la vigne** ／ **`5710`（SAS）**・従業員規模 `03`（2023 年）・IDCC `7024` | 🏛 |
| 現・役員 | **`RAVENEAU MAXIME`（生 1990-02）Président de SAS** ／ **`RAVENEAU-VALLADE (RAVENEAU) ISABELLE`（生 1983-06）Directeur Général**（＋ 会計監査人 1 法人） | 🏛 |
| 住所 | **9 rue de Chichée, 89800 Chablis**（`commune` INSEE `89068`・座標 47.8110 / 3.8022） | 🏛 ✅ |
| ドメイン | **`www.raveneau.fr`**（WordPress・テーマ Bridge・自社管理の専用サーバー、インフラ運用 IONOS SARL・解析 Matomo） | ✅ |
| 米国輸入者 | **測れていない。**TTB COLA は本セッションで陽性対照 2 語が同時に死亡（下記） | ⚠️ |

🔴 **`Raveneau` は Chablis で複数の登記体を指す。切り分けを明示する。**🏛 `recherche-entreprises`（クエリ `raveneau chablis` = 7 件、陽性対照 `bollinger` = 263 件・`CHAMPAGNE BOLLINGER` SIREN `334594777` を含む）で全件を読み、以下のとおり同定・除外した。

| SIREN | 名称 | 状態 | NAF | siège | 判定 |
|---|---|---|---|---|---|
| **`399508555`** | **`FRANCOIS RAVENEAU SAS`** | **A** | **`01.21Z` ブドウ栽培** | **9 rue de Chichée 89800 Chablis** | ✅ **本書の対象。RDAP・mentions légales と一致。** |
| `539999037` | `GFR RAVENEAU-DAUVISSAT` | A | `68.20B` 不動産賃貸 | 18 rue du Panonceau 89800 Chablis | 🏛 **土地保有体**（groupement foncier rural・2011-12-07 設立）。役員は **`RAVENEAU BERNARD`（生 1950-09、gérant）・`RAVENEAU JEAN-MARIE`（生 1955-10）・`MOREDDU PIERRE`**。**醸造主体ではない。** |
| `350828414` | `GFA RAVENEAU` | A | `68.20B` | 18 rue du Panonceau 89800 Chablis | ⚠️ **同住所の別 GFA（1989-05-02 設立）。役員は `GIRAULT` 姓 3 名のみで Raveneau 姓の役員を持たない。**本書は本生産者の運営主体として扱わない。→ ❓ |
| `425712494` | `FRANCOIS RAVENEAU`（個人事業） | **C（閉鎖 2000-09-21）** | `01.1G` | rue Benjamin Constant 89800 Chablis | 🏛 **創業者本人の個人事業体。2000 年に閉鎖済み。** |
| `425610300` | `JACQUES RAVENEAU` | **C（閉鎖 1987-12-31）** | `39.02`（非農業） | 16 rue Auxerroise 89800 Chablis | ❌ **ブドウ栽培ですらない。無関係。** |
| `852155472` | `RAVENEAU COURTAGE & CONSEILS` | A | `46.17B` 保険・仲介 | 89800 Chablis | ❌ **同姓の保険仲介業。無関係。** |
| `319980967` | `JEAN RAVENEAU` | A | `68.20A` | 13500 Martigues | ❌ **Bouches-du-Rhône。無関係。** |

⚠️ **同姓の別 Chablis 生産者との混同も潰した。**🏛 Agence Bio で `nom=dauvissat` は 89800 の 2 事業者（`EARL DOMAINE JEAN DAUVISSAT PERE ET FILS` SIRET `31714545600024`／`VINCENT DAUVISSAT` SIRET `31757784900019`）を返す。**これらは別法人・別 SIRET であり、本生産者ではない。**🔴 **ただし両家は無関係ではない**——✅ 造り手自身が 1948 年の **François Raveneau × Andrée Dauvissat** の婚姻を創業として語り、🏛 登記側にも **`GFR RAVENEAU-DAUVISSAT`** という土地保有体が実在する。**「縁戚だが別ドメーヌ」が正確な言い方。**

🔴 **`CDX-129`（ヴィンテージを造った法人がもう存在しない）の型は立たない。**`FRANCOIS RAVENEAU SAS` は 1995 年設立・現在も `A`。**2021 年の収穫時にも、翌春の瓶詰め時にも、この法人は存在していた。**
⚠️ **ただし逆向きの注意が要る。**🏛 SIRENE の役員欄は**照会時点（2026-08-09 更新）の値**しか返さない。**Maxime / Isabelle が 2021 年時点で法的代表だったかは登記からは読めない。**✅ 造り手は Isabelle 2010 年・Maxime 2017 年の参画を述べるが、**代表就任時期は述べていない。**→ §Open Questions ③

---

## Overview

✅ Chablis の中心部、9 rue de Chichée に本拠を置く家族経営のドメーヌ。造り手自身の記述では **1948 年、François Raveneau が Andrée Dauvissat と結婚した時点を創業**とし、当初は Chablis の多くと同じく多角農業（polyculture）だった。1960〜70 年代のトラクターと春の霜対策の普及とともにブドウ栽培に専業化し、現在は **10 ヘクタール**を家族で耕作する。

✅ 品揃えは **Petit Chablis 1・Chablis（village）1・Premier Cru 6・Grand Cru 3 の計 11 キュヴェ**で、Premier Cru は **Montée de Tonnerre / Vaillons / Butteaux / Chapelot / Montmains / Forêt**、Grand Cru は **Les Clos / Blanchot / Valmur**。**OBP の 1 行はそのうち Premier Cru で最も大きい区画（3.12 ha）から来る。**

🏛 法令面では、Chablis は cahier des charges 上 **単一 AOC「Chablis」**であり、`premier cru` はそれに付す**補足表示（mention complémentaire）**である（CDC 第 I 章 II 1°）。**Montée de Tonnerre はその climat 一覧に載る正規の climat であり、かつ 4 つからなる 1 グループの筆頭名でもある**（後述）。

⚠️ **本ドシエは「造り手が沈黙している」型ではない。**✅ 一次頁 15 本を全て読めた。**一方で、造り手は分析値・生産本数・ヴィンテージ別の記述を一切公表しておらず、2021 年に固有の一次記述は存在しない。**厚みの上限はここで決まる。

---

## History

✅ 以下は全て造り手自身の `notre-histoire` 頁の記述（📄 2024-06-22 捕捉も本文一致）。

| 年 | 出来事 | 層 |
|---|---|---|
| **1948** | **François Raveneau が Andrée Dauvissat と結婚。ここを「ドメーヌの歴史の始まり」とする。**当時は Chablis の多くと同様 polyculteur | ✅ |
| 1960s–70s | トラクター・春の霜への防護など技術の進歩でドメーヌが発展。François がブドウ栽培に専念 | ✅ |
| **1978** | **Jean-Marie が学業を終えて父のもとに戻る** | ✅ |
| **1995** | **François が引退。Bernard が、ブルゴーニュのネゴシアンでのキャリアを経て兄弟に合流** | ✅ |
| **1995-01-01** | 🏛 **`FRANCOIS RAVENEAU SAS`（SIREN `399508555`）設立日。**✅ の「1995 年」と一致する | 🏛 |
| **2000-09-21** | 🏛 創業者名義の個人事業 `FRANCOIS RAVENEAU`（SIREN `425712494`）が閉鎖。**法人化の完了に対応する** | 🏛 |
| **2010** | **Bernard の娘 Isabelle が参画** | ✅ |
| **2011-12-07** | 🏛 `GFR RAVENEAU-DAUVISSAT` 設立（Bernard・Jean-Marie が無限責任社員）。**婚姻に由来する両家名が土地保有体の商号に残っている** | 🏛 |
| **2014** | **Petit Chablis の最初のミレジム**（2010 年植栽の区画） | ✅ |
| **2017** | **Jean-Marie の息子 Maxime が参画** | ✅ |
| 2026 現在 | 🏛 **Maxime が Président、Isabelle が Directeur Général。**✅ `vins` 頁も「**ISABELLE, MAXIME ET LEUR ÉQUIPE**」と書く | 🏛 ✅ |

⚠️ **創業年の言い方に注意。**✅ 造り手は **1948 年**を「歴史の始まり」とするが、それは**婚姻の年**であって法人の設立年ではない。🏛 登記上の個人事業の作成日は `1957-12-25`、`JACQUES RAVENEAU` は `1956-12-25` ——🔍 **12 月 25 日が並ぶのは INSEE が古い年次を丸めるときのプレースホルダであり、実際の創業日ではない。「登記は 1957 年創業と言っている」とは言えない。**

---

## Location

🏛 **CDC 第 I 章 IV 1°（aire géographique）**: 収穫・醸造・仕上げは Yonne 県の以下 17 コミューンで行う——Beine, Béru, **Chablis**, La Chapelle-Vaupelteigne, Chemilly-sur-Serein, **Chichée**, Collan, Courgis, Fleys, Fontenay-près-Chablis, Lignorelles, Ligny-le-Châtel, Maligny, Poilly-sur-Serein, Préhy, Villy, Viviers。
🏛 **CDC 第 I 章 IV 2° a**: 区画レベルの delimitation は **1978-01-31 の comité national の議決**による。

🏛 **INAO 産品頁 `chablis-premier-cru-montee-de-tonnerre-23067` が掲げる 1er Cru 分類表（décret du 27 février 1978 系）の該当行は次のとおり。**

| climat | コミューン | 地籍 section | 地籍 lieudit |
|---|---|---|---|
| **Montée de Tonnerre** | **Chablis（Fyé）** | **P 2** | **Montée de Tonnerre** |
| Chapelot | Chablis（Fyé） | P 2 | Les Chapelots |
| Pied d'Aloup | Chablis（Fyé） | P 2 | Pied d'Aloup |
| Côte de Bréchain | Chablis（Fyé） | P 2 / Ru | Sous Pied d'Aloup / Côte de Bréchain |
| （比較）Mont de Milieu | Chablis（Fyé）／Fleys | P 2 ／ A 4 | Mont de Milieu 他 |

🔍 **したがって「Montée de Tonnerre は Chablis 村（Fyé 地区）の地籍 P2 に在る」は法令由来で言い切れる。**✅ 造り手も **「Sérein 川の右岸、Grands Crus のすぐ隣（`juste à coté des Grands Crus`）」**と書き、**斜面の中腹と上部**に区画を持つと述べる。**両者は矛盾しない。**

⚠️ **CDC 本文は climat ごとのコミューンを書かない。**上表は CDC ではなく INAO 産品頁が掲載する分類令の表である。**層を分けて引くこと。**

---

## Farming

✅ 造り手の `philosophie-viticulture-et-vinification` 頁がこの節の唯一の一次源であり、記述は短い。**盛らずにそのまま置く。**

- ✅ **「traditionnelle et raisonnée」**（伝統的かつ理性的＝ raisonnée）と自称。
- ✅ 具体的な作業として挙げるのは **labours（耕耘）／ ébourgeonnage（芽かき）／ palissage soigné（丁寧な誘引）／ travaux en verts（緑の作業）／ rendements maitrisés（収量の抑制）／ vendanges manuelles（手摘み）**。
- ✅ **「Petit Chablis から Grands Crus まで、全ての区画と全てのワインが同じ注意を受ける」**と明記。
- ✅ Montée de Tonnerre の植栽年次は **1/3 が 1950 年代・1/3 が 1970 年代・1/3 が 1990 年代**。🔍 **2021 年の収穫時点では、最も若い 1990 年代の樹でも樹齢 30 年前後に達している。**

🔴🔴 **有機・ビオディナミではない。これは 3 系統が独立に支持する。**

| 検証 | 実測 |
|---|---|
| 🏛 Agence Bio `siret` facet | **`39950855500014`（現 siège）→ `nbTotal: 0`。**🔴 **siège drift 対策として過去・関連の 3 SIRET も個別に照会**——`42571249400011`（閉鎖済 EI）→ **0**、`35082841400028`（GFA RAVENEAU）→ **0**、`53999903700010`（GFR RAVENEAU-DAUVISSAT）→ **0**。 |
| 🏛 Agence Bio `nom` facet | `nom=raveneau` → **2 件。だが 2 件とも Chablis ではない**（`GAEC RAVENEAU` = 49390 Vernoil-le-Fourrier／もう 1 件 = 02820 Aubigny-en-Laonnois）。`nom=francois raveneau` → **0**。 |
| 🔴 **facet 実在の証明（0 を信じる前に）** | **`?zzzzfacet=zzz` は `nbTotal: 137025`（全コーパス）を返す**——未知 facet は黙って無視される。**`?siret=00000000000000` は `nbTotal: 2` を返す**（siret 欄が文字通り 0 の実在事業者）——**本バッチで警告された通り、この facet の非ゼロは一致の証明ではない。返ってきた `siret` を実際に照合した。**`?nom=chateau` = 1207 で `nom` facet の生存を確認。 |
| 🔴 **同一コミューンの陽性対照** | **`nom=dauvissat` → 2 件、両方とも 89800（Chablis / Milly）、両方とも `certificats` を 1 件保持**（`VINCENT DAUVISSAT` の `datePremierEngagement` は **2021-04-27**）。**すなわち Agence Bio は Chablis のブドウ栽培事業者を実際に収録しており、本生産者の 0 は「登録簿が Chablis を知らない」ためではない。** |
| ⚠️ `recherche-entreprises` の `est_bio` | `FRANCOIS RAVENEAU SAS` は **`est_bio: false`**。🔴 **本バッチの実測に従い、これは単独では有機不在の証拠として採らない**（失効・取下げでも `false` になる）。**上の Agence Bio 実測と、✅ 造り手自身の `raisonnée` 表明があって初めて言える。** |
| 🔴 **ヴィンテージ 2021 との突合** | **主張自体が存在しないので日付矛盾も生じない。**⚠️ **逆に、認証を「持っていた」と言える年も 1 年も無い。** |

⚠️ **`raisonnée` は認証ではない。**造り手は HVE・Terra Vitis 等いかなる第三者認証にも言及していない。**「lutte raisonnée を自称している」以上のことは言えない。**

---

## Winemaking

✅ 造り手の記述は 2 文しかない。**これが全てである。**

- ✅ **「La vinification se fait avec un minimum d'intervention.」**（最小限の介入）
- ✅ **「Après des fermentations en cuves, les vins sont élevés pour 10 mois en barriques et mis en bouteilles au printemps suivant.」** ——🔍 **発酵はタンク（cuves）、その後 10 か月の樽（barriques）熟成、翌春に瓶詰め。**
- 🔍 **これを 2021 年に当てはめると、2021 年秋収穫 → 樽熟 10 か月 → 2022 年春瓶詰め、という順序になる。**⚠️ **ただし造り手が「2021 年もそうした」と述べた文書は存在しない**（📄 層が 2024 年より前に届かない）。**一般的手順として述べ、当該年の事実として述べない。**

🔴 **公表されていない項目を列挙しておく（推測で埋めない）。**
❓ 樽の容量・新樽比率・樽材／製樽業者 ／ ❓ **feuillette（132 L）使用の有無** ／ ❓ マロラクティック発酵の有無と扱い ／ ❓ 圧搾機の型 ／ ❓ 酵母（自然／培養） ／ ❓ SO2 量 ／ ❓ 澱との接触・バトナージュ ／ ❓ アルコール度数・pH・総酸 ／ ❓ 生産本数。**canonical にもこれらは 1 つも入っていない（§Canonical Conflict）。**

🏛 **法令が課す枠（造り手の選択ではなく AOC の下限・上限）**。CDC より：
- **品種は Chardonnay B のみ**（第 I 章 V）。
- **収量 58 hl/ha・rendement butoir 68 hl/ha**（premier cru の表示を受け得るワイン。AOC Chablis は 60 / 70）。
- **収穫時の最低糖度 170 g/L・最低自然アルコール 10.5%**（premier cru。AOC Chablis は 161 g/L・10%）。
- **補糖後の総アルコールは premier cru で 13.5% を超えない**（AOC Chablis は 13%）。
- **木片（morceaux de bois）の使用は禁止。連続式圧搾機（pressoirs continus）は禁止。**
- **熟成中の容器温度は 25℃ 以下。**
- **残糖は 3 g/L 以下**（総酸が 4.13 g/L 酒石酸相当以上なら 4 g/L 以下）。
- 植栽密度は最低 5,500 本/ha、畝間 1.20 m 以下、株間 0.80 m 以上。剪定は 1 株 14 芽・1 m² あたり 10 芽が上限（cordon de Royat／Guyot simple・double／taille Chablis）。

---

## Style

✅ 造り手が Montée de Tonnerre について書くのは 1 文だけ：**「Très complexe, bien équilibrée, la Montée de Tonnerre allie également puissance, longueur et minéralité.」**——**複雑さ・均衡、そして力強さ・長さ・ミネラル感を兼ねる。**

✅ 同じ頁が畑について：**「Sérein 川の右岸、Grands Crus のすぐ隣に位置し、Montée de Tonnerre は偉大なワインの資質を全て備えている」**。
✅ 隣接する自社 Chapelot との対比が有用：**Chapelot は Montée de Tonnerre より「plus raffiné et élégant（より洗練され優雅）」**と造り手自身が書く。🔍 **つまり同じ斜面の中で、造り手は Montée de Tonnerre を「力」、Chapelot を「優雅」に振り分けている。**

🏢 INAO の産品説明（AOP Chablis 全体について・個別キュヴェではない）：**辛口白、生き生きとして果実味があり、ミネラル感が特徴。熟成で芳香の複雑さと繊細さを増し、8〜10 年の保管で頂点に達する vin de garde。**⚠️ **これは appellation レベルの一般記述であり、この 1 本の記述ではない。**

⚠️ **サードパーティのスコア・テイスティングノートは本書に入れない**（トレードの散文は事実の源ではない）。canonical にも `tasting` / `points` は無い。

---

## Important Cuvées

✅ 造り手が公開する全 11 キュヴェ。**面積は全て造り手の公表値。**

| キュヴェ | 格 | 面積 | 造り手の記述（要約） |
|---|---|---|---|
| **`Montée de Tonnerre`** | **1er Cru** | **3,12 ha** | **OBP の 1 行。**右岸、GC のすぐ隣。**区画は斜面の中腹（lieu-dit `Chapelot`）と上部（lieu-dit `Pied d'Aloup`）。**1/3 が 1950s、1/3 が 1970s、1/3 が 1990s 植栽 |
| `Chapelot` | 1er Cru | 1,1 ha | **「Montée de Tonnerre の lieu-dit」の古樹の区画選抜。**MdT より洗練・優雅、複雑さと長さ、良い熟成能力 |
| `Butteaux` | 1er Cru | 1,5 ha | Monts Mains の lieu-dit、斜面最上部、非常に粘土質、風が強く冷涼。1/3 が 1950s、2/3 が 1980s 初頭 |
| `Vaillons` | 1er Cru | 0,49 ha | 70 年代末植栽、中腹、日照に恵まれる |
| `Montmains` | 1er Cru | 0,36 ha | 中腹の平坦部、1990 年代初頭植栽 |
| `Forêt` | 1er Cru | 0,67 ha | Monts Mains の lieu-dit、斜面下部で風を避ける、Butteaux より粘土が少ない。2/3 が 1990s 初頭、1/3 が 2000s 初頭 |
| `Les Clos` | Grand Cru | 0,5 ha | 真南向き・中腹。1/4 が 1963、2/4 が 1976、1/4 が 1989 |
| `Blanchot` | Grand Cru | 0,67 ha | 斜面上部・日照良好。1/3 が 1970、**2/3 が 1935** |
| `Valmur` | Grand Cru | 0,75 ha | 60 年代末植栽。急斜面で最も作業が困難 |
| `Chablis` | Village | 1,11 ha | 2 区画（Monts Mains の裏 2000s 初頭／Forêt 向かいの谷 1980s 末） |
| `Petit Chablis` | — | 0,82 ha | 2010 年植栽、Vaudésirs 上の台地、白く小石の多い純 Portlandien。**初ミレジムは 2014** |

🔍 **面積の算術（造り手サイト内の自己整合性チェック）**: 上表 11 行の単純合計は **11.09 ha** で、造り手が 2 か所で書く **「10 hectares」**と一致しない。**ところが `Chapelot`（1,1 ha）を「Montée de Tonnerre の lieu-dit の区画選抜」という造り手自身の説明どおり 3,12 ha の内数として二重計上を外すと、合計は 9.99 ha となり 10 ha にほぼ厳密に一致する。**
🔴 **この算術は、Chapelot が Montée de Tonnerre 保有地の内側から抜かれていることを支持する。**❓ **ただし造り手は「Chapelot を抜いた残りが Montée de Tonnerre になる」とは書いていない。**本書はこれを 🔍 導出として置き、確定事実として扱わない。→ §Open Questions ②

---

🔴🔴 **OBP の 1 行に固有の、法令由来の最重要事項（ここが本ドシエの核心）**

🏛 **CDC 第 I 章 II の climat 一覧は、climat をハイフンで区切った「グループ」として並べる。該当グループはこれである。**

> **`- « Montée de Tonnerre », « Chapelot », « Côte de Bréchain », « Pied d'Aloup » ;`**

🏛 **そして直後の 4°: 「Le nom du climat principal, indiqué en tête de chaque groupe distingué par un tiret dans la liste ci-dessus, peut, conformément aux usages, être donné aux vins provenant de tous les climats constituant le même groupe.」** ——**グループ先頭の主要 climat 名は、慣行に従い、同一グループを構成する全 climat 由来のワインに与えることができる。**

🔍 **したがって「Montée de Tonnerre」というラベルは、法令上、Chapelot・Côte de Bréchain・Pied d'Aloup 由来のブドウにも適法に付せる。**
✅ **そして本生産者の場合、それは仮定の話ではない。**造り手自身が Montée de Tonnerre の区画を **「斜面の中腹（lieu-dit `Chapelot`）と上部（lieu-dit `Pied d'Aloup`）」**と明記している。🔴 **すなわち、この $1,680 の 1 本のブドウは、造り手自身の記述に従えば Chapelot と Pied d'Aloup の lieux-dits に立つ樹から来る。**
⚠️ **用語の層が違う点も潰しておく**——**造り手は Chapelot / Pied d'Aloup を Montée de Tonnerre の「lieu-dit」と呼び、CDC は同一グループ内の別「climat」として列挙する。**表現は割れるが、CDC 4° がまさにこの慣行を追認しているので、**両者は矛盾ではなく、法令が慣行を法制化した関係にある。**

🏛 **綴りの検証（メニュー・canonical・法令の 3 者一致）**。CDC 一覧の表記は **`« Montée de Tonnerre »`**。**OBP メニュー印字・canonical `name`・CDC の 3 者で綴りは完全一致**（大文字 M、é、小文字 `de`）。**メニューは正しい。**🔍 **本項では「ゼロ」を結論に使う前に抽出生存の対照を走らせた**——(a) 生の抽出で `Montée de Tonnerre` = 1、(b) 空白正規化後 = 1、(c) ダイアクリティカル除去後 `Montee de Tonnerre` = 1（**アクセントで消えない**）、(d) 陽性対照 `Chablis` = 34 / `premier cru` = 15 / `climat` = 22、(e) 陰性対照 `Zzqx` = 0、(f) ハイフン対照 `Vaux-Ragons` は生でも `\s*-\s*` 正規化後でも **0** ——🔍 **これは抽出の失敗ではなく、CDC が実際に `« Vaux Ragons »` とハイフン無しで綴っているためである（対照が正しく 0 を返した例）。**
🔍 **3 版の照合**: homologué 版（décret n° 2011-1752 du 2 décembre 2011）と 2 本の PNO 版（2025-06-23 の comité national 意見に続く国内異議手続き版）で、**climat 一覧 40 名は集合として完全一致（対称差 0）。**⚠️ **PNO 版は「最終文言を予断しない」と自ら断る草案であり、本書は数値・条文を homologué 版から引いた。係属中の改定は本行に関係する部分を変えていない。**

---

## Staff Notes

**核 3（言ってよいこと・言うべきこと）**

① ✅🏛 **「Chablis のど真ん中、9 rue de Chichée の家族経営。1948 年に François Raveneau が Andrée Dauvissat と結婚したところから始まり、今は 4 代目の Isabelle と Maxime が回しています。畑は全部で 10 ヘクタール。」** ——**造り手の自己記述と登記（Maxime = Président / Isabelle = Directeur Général）が独立に一致する、この生産者で最も堅い一節。**

② 🏛✅ **「Montée de Tonnerre は Sérein 川の右岸、Grand Cru のすぐ隣。区画は 3.12 ヘクタールで、この蔵の 1er Cru では最大です。樹は 1950 年代・70 年代・90 年代が 3 分の 1 ずつ。」** ——**面積・植栽年次は造り手の公表値、位置は INAO の分類表（Chablis 村 Fyé 地区・地籍 P2）で裏が取れている。**

③ ✅ **「造りは介入を最小限に。タンクで発酵させてから樽で 10 か月、翌春に瓶詰めします。畑は手摘み、耕耘して、収量を抑える。」** ——**造り手の 2 文をそのまま。これ以上の技術値は蔵が出していないので、出さない。**

---

⚠️ **must-not-say（$1,680 = 本メニューで 2 番目に高い 1 本。ここは長くする）**

⚠️ ① 🔴🔴 **「Montée de Tonnerre という畑のブドウです」と言い切らない。**🏛 CDC 第 I 章 II 4° は、グループ先頭名を同一グループ（Chapelot / Côte de Bréchain / Pied d'Aloup）由来のワインに付すことを認めている。**そして ✅ 造り手自身が、この区画は lieu-dit `Chapelot` と `Pied d'Aloup` に在ると書いている。**正しい言い方は **「Montée de Tonnerre の斜面の、中腹の Chapelot と上部の Pied d'Aloup に区画があります」**。**これは減点ではなく、Chablis の 1er Cru 名の作られ方そのもので、知っている側の説明になる。**

⚠️ ② 🔴 **「Chapelot は別の畑」と言わない。**同じ蔵が Chapelot を別キュヴェで出しているが、✅ 造り手はそれを **「Montée de Tonnerre の lieu-dit の、古樹の区画選抜」**と説明している。**別畑ではなく、同じ斜面の中の抜き出し。**🔍 面積の算術（11.09 ha vs 公表 10 ha、Chapelot を内数にすると 9.99 ha）もこの読みを支持する。**「Chapelot のほうが上位/下位」とも言わない**——✅ 造り手の対比は上下ではなく **MdT =「力・長さ・ミネラル」／ Chapelot =「より洗練・優雅」**である。

⚠️ ③ 🔴 **「オーガニック」「ビオディナミ」「ナチュラル」と言わない。**🏛 Agence Bio に現 siège SIRET を含む関連 4 SIRET すべてで登録 0（**同じ 89800 の Dauvissat 2 者は証書付きで登録されているという同一コミューンの陽性対照つき**）。✅ 造り手の自称は **`traditionnelle et raisonnée`**。**言えるのは「lutte raisonnée を掲げ、手摘み・耕耘・収量抑制を行う」まで。**⚠️ **HVE / Terra Vitis 等の第三者認証にも造り手は一切言及していない。「認証は取っていないはず」も断定しない——「公表されていません」と言う。**

⚠️ ④ 🔴 **樽の話を盛らない。**✅ が言うのは **「タンク発酵 → 樽 10 か月 → 翌春瓶詰め」**だけ。**新樽比率・樽のサイズ・feuillette（132 L）・製樽業者・MLF の有無は蔵が一切公表していない。**🔴 **とくに「feuillette を使う蔵」と言わない**——業界の語りに広く出るが、**造り手の頁にその語は無い。**🏛 **なお AOC は木片（morceaux de bois）の使用を禁じているので、「オークチップ」は法令上あり得ない。**

⚠️ ⑤ 🔴🔴 **蔵のサイトの記述を「2021 年の話」として語らない。**✅ 現行サイトの内容は Internet Archive で **2024 年より前に 1 度も捕捉されていない**（2021 年の捕捉は 3 本すべて `403`、2009–2020 は捕捉ゼロ、2007–08 年層は Filnet のパーキング頁）。**造り手が 2021 年産について書いた同時代の文書は 1 本も存在しない。**「一般にこう造ります」と「2021 年はこうでした」を混ぜない。

⚠️ ⑥ 🔴 **「Bernard と Jean-Marie が造っています」と現在形で言わない。**🏛 2026 年の登記の役員は **Maxime（Président）と Isabelle（Directeur Général）**、✅ サイトも「Isabelle, Maxime et leur équipe」。**Bernard・Jean-Marie は 🏛 土地保有体 `GFR RAVENEAU-DAUVISSAT` の社員として登記に残る。**⚠️ **逆に「2021 年は Maxime と Isabelle が代表だった」とも言わない——登記は照会時点の役員しか返さない。**

⚠️ ⑦ 🔴 **「Chablis Premier Cru」を独立した AOC のように言わない。**🏛 CDC 第 I 章 I / II 1°：**AOC は「Chablis」ひとつで、`premier cru` はそれに付す補足表示**である（さらに 3° により、`premier cru` を付けずに climat 名だけを続けることも認められる）。canonical が `classification` に持つ `Chablis Premier Cru` は**ラベル上の表記形**であって appellation 名ではない。

⚠️ ⑧ 🔴 **数字を作らない。****生産本数・アルコール度数・残糖・pH・スコアはどこにも公表がない。**🏛 法令から言えるのは上限下限だけ（収量 58 hl/ha・butoir 68、最低自然アルコール 10.5%、補糖後総アルコール 13.5% 以下、残糖 3 g/L 以下）。**「実際にどうだったか」ではない。**

⚠️ ⑨ 🔴 **他の Raveneau / Dauvissat と混ぜない。**Chablis 89800 には `GFA RAVENEAU`（Raveneau 姓の役員を持たない不動産体）、`RAVENEAU COURTAGE & CONSEILS`（保険仲介）、`JACQUES RAVENEAU`（1987 年閉鎖・非農業）が登記されている。**`Vincent Dauvissat` と `Jean Dauvissat Père et Fils` は別法人の別ドメーヌ。**「縁戚だが別の蔵」が正しい。

⚠️ ⑩ 🔴 **「Grand Cru の隣だから Grand Cru 級」と言わない。**✅ 造り手が書くのは位置（`juste à coté des Grands Crus`）と資質（`a toutes les qualités d'un grand vin`）であり、**格の主張ではない。**同蔵は Les Clos / Blanchot / Valmur を別に持っている。

⚠️ ⑪ **`domaine-raveneau.com` を公式サイトとして案内しない。**🏛 RDAP で **2024-05-19 登録・GoDaddy・登録者名非公開・4 点ロック**、Archive 復元でテキスト 0 バイト。**公式は `www.raveneau.fr` のみ**（RDAP 登録者 `Domaine Raveneau` / 9 rue de Chichée が SIRENE の siège と一致）。

---

## Akio's Insight

---

## Canonical Conflict

**重複・競合する canonical レコードは「なし」。**🔍 5 locus 全てが `raveneau-montee-de-tonnerre-2021` 1 件のみを指し、`vatan-neore-2018` のヒットは散文中の比喩である。

🔴 **ただし本節の主題は重複ではない。ブリーフが求めた「`exact`/1.0 のマッチ先レコードを、造り手の一次資料に 1 フィールドずつ照合する」監査結果を置く。**

**対象レコード `raveneau-montee-de-tonnerre-2021`（保有フィールド 15：`id` `producer` `name` `vintage` `country` `region` `subregion` `type` `color` `classification` `glassware` `indicator` `obp_format` `serving_temp` `tags`）**

| フィールド | 値 | 一次資料との照合 | 判定 |
|---|---|---|---|
| `producer` | `Domaine François Raveneau` | ✅ 造り手は `Domaine Raveneau`、🏛 登記は `FRANCOIS RAVENEAU SAS`。**どちらもこの文字列を verbatim では刷らない** | ⚠️ **実質支持／逐語は不一致** |
| `name` | `"Montée de Tonnerre"` | 🏛 CDC の `« Montée de Tonnerre »`、✅ 造り手頁、OBP 印字と**綴り完全一致**（抽出生存対照つき） | ✅ **支持** |
| `vintage` | `2021` | 🔴 **どの一次資料でも確認できない。**✅ 造り手はヴィンテージ別の記述を持たず、📄 は 2024 年より前に届かず、🏛 TTB COLA は本セッション陽性対照が死亡（後述）。**矛盾もしていない。** | ❓ **未確認**（皮肉にも matcher が `vintage:exact` と付けた唯一のフィールド） |
| `country` | `France` | 🏛 CDC IV 1°（Yonne 県） | ✅ 支持 |
| `region` | `Burgundy` | 🏛 INAO 産品頁「Bourgogne の辛口白」 | ✅ 支持 |
| `subregion` | `Chablis Premier Cru` | ⚠️ **これは subregion ではなく格付である。**地理単位としての subregion は `Chablis`（Yonne）。`classification` と同値で冗長 | ⚠️ **意味のずれ**（下記のとおり DB 全体の慣行） |
| `classification` | `Chablis Premier Cru` | 🏛 INAO は `Chablis premier cru Montée de Tonnerre` を 1 つの denomination として公示する。⚠️ CDC 上は AOC =「Chablis」＋ 補足表示。⚠️ **climat 名が落ちている** | ⚠️ **支持だが不完全** |
| `color` | `Blanc` | 🏛 CDC III「AOC Chablis は白の非発泡ワインに限る」 | ✅ 支持 |
| `type` | `Wine` | 🏛 同上（vins tranquilles） | ✅ 支持 |
| `obp_format` | `By the bottle` | 🔍 OBP 行と一致 | ✅ 支持 |
| `glassware` | `White Burgundy` | 🔍 THÉSEUS 内部の編集値。外部一次資料の対象外 | 🔍 内部 |
| `indicator` | `#c9a84c` | 🔍 同上 | 🔍 内部 |
| `serving_temp` | `10–13°C` | ⚠️ **一次資料に対応する記述が無い。**造り手も INAO も供出温度を書いていない。矛盾はしない | ⚠️ **無根拠だが無害** |
| `tags` | `["Vintage"]` | 🔍 内部 | 🔍 内部 |
| `id` | `raveneau-montee-de-tonnerre-2021` | 🔍 内部 | 🔍 内部 |

🔴 **監査結果: 矛盾 0 / 支持 8 / 意味のずれ 3 / 未確認 1 / 内部値 4。**⚠️ **1.0 の「join は正しい」という主張自体は、本件では本当に正しかった。前バッチの反例（`alias`/0.9 が正レコードに当たっていた例）と同じく、confidence と正しさが偶然そろった側の 1 件である。**

🔴🔴 **しかし本レコードの本質的な問題は誤りではなく、空であることである。**canonical 928 件のフィールド分布を実測すると、`description` 854/928・`obp_note` 854/928・`tasting` 846/928・`food_pairings` 850/928・`drinking_window` 834/928・`grapes` 500/928 が存在するのに対し、**本レコードはそのいずれも持たない。**保有 15 フィールドは全 928 件が持つ必須 13 ＋ `classification` ＋ `indicator` のみ——**すなわち本レコードは「骨組みだけの行」である。**

🔴 **とりわけ `grapes` の欠落は指摘に値する。**🏛 CDC 第 I 章 V は **「Les vins sont issus exclusivement du cépage chardonnay B.」** と定め、✅ 造り手も全 11 キュヴェに `100 % Chardonnay` と書く。**法令と造り手が一致して固定している値ですら、canonical には入っていない。**「join できた」ことは「中身がある」ことを 1 ミリも含意しない、という測定がここでも再現した。

**escalation（6 点・実行しない）**

| # | 内容 |
|---|---|
| ① 競合 canonical ID | **重複なし。**単独レコード `raveneau-montee-de-tonnerre-2021` の**内容欠落**と、`producer` 文字列の**非 verbatim 性**、`subregion` の**意味のずれ**の 3 点 |
| ② 重複に見える理由 | 該当なし（重複ではない）。`vatan-neore-2018` のヒットは `obp_note` / `tasting` 内の比喩であり、🔴 **散文フィールドを matching に載せた場合にのみ誤結合になる**（`D-2026-08-09-03`） |
| ③ 根拠 | 上表。🏛 CDC（homologué 版・décret n° 2011-1752）、🏛 INAO 産品頁の分類表、✅ `raveneau.fr` 15 頁、🏛 SIRENE、🏛 AFNIC RDAP |
| ④ OBP への影響 | **$1,680 の 1 行が、`grapes` すら持たない骨組みレコードに紐づいている。**現状の canonical だけではフロアで 1 文も話せない。**メニュー側は正しい**（綴りが CDC と完全一致） |
| ⑤ 推奨（実行しない） | (a) `grapes: ["Chardonnay 100%"]` を 🏛 CDC V ＋ ✅ 由来として付与 (b) `subregion` を `Chablis` に、格付は `classification` に一本化する方針を DB 横断で検討（**Chablis 系 5 レコード全てが同じ慣行なので単独修正はしない**） (c) `classification` に climat 名を含む INAO 公示形 `Chablis premier cru Montée de Tonnerre` を持たせるか検討 (d) `serving_temp` の由来を記録 (e) `description` / `terroir` を本ドシエから起こす |
| ⑥ confidence | **High**（フィールド保有はプログラムで実測、法令・造り手記述は原文を読んだ）。⚠️ **`vintage: 2021` の妥当性のみ Medium 未満——独立確認の経路が本セッションでは全て閉じている** |

---

## Sources

**✅ 造り手の署名層（`www.raveneau.fr` — 経路 ③ RDAP ↔ SIRENE siège で真正性確認済）**
- `https://www.raveneau.fr/`（61,260 B）— トップ
- `https://www.raveneau.fr/notre-histoire/`（54,580 B）— 1948 年の Raveneau × Dauvissat、Jean-Marie 1978、Bernard 1995、Isabelle 2010、Maxime 2017、10 ha
- `https://www.raveneau.fr/philosophie-viticulture-et-vinification/`（56,941 B）— `traditionnelle et raisonnée`、手摘み、タンク発酵 → 樽 10 か月 → 翌春瓶詰め、11 キュヴェの構成
- `https://www.raveneau.fr/nos-vins/chablis-premier-cru-montee-de-tonnerre/`（52,730 B）— **3,12 ha・100% Chardonnay・lieux-dits `Chapelot`/`Pied d'Aloup`・植栽年次**
- `https://www.raveneau.fr/nos-vins/chablis-premier-cru-chapelot/` 他 1er/GC/village/Petit Chablis 全 11 頁 — 面積・植栽年次・区画記述
- `https://www.raveneau.fr/mentions-legales/`（52,975 B）— `Domaine Raveneau – 9 rue de Chichée à Chablis`・`Directrice de la publication : Isabelle Raveneau`・著作権条項
- `https://www.raveneau.fr/robots.txt`（116 B）／ `https://www.raveneau.fr/wp-sitemap.xml`（536 B）— 全 17 URL を列挙

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: ユニーク 107 URL / 総捕捉 206 / 2007-10-12 → 2025-10-13（陽性対照 `inao.gouv.fr` = 20,000 行で生存確認）
- `https://web.archive.org/web/20250112194555id_/https://www.raveneau.fr/nos-vins/chablis-premier-cru-montee-de-tonnerre/` — 現行と本文一致
- `https://web.archive.org/web/20240622095525id_/https://www.raveneau.fr/notre-histoire/` — 現行と本文一致
- `https://web.archive.org/web/20071012144849id_/http://www.raveneau.fr/` — 🔴 **Filnet のパーキング頁**（造り手の旧版ではない）

**🏛 公的登記・法令**
- `extranet.inao.gouv.fr/fichier/AGRT1119731D-Chablis-CDC-publication-BO.pdf`（134,027 B・homologué：décret n° 2011-1752 du 2 décembre 2011, JORF 2011-12-06）— **本書の法令引用は全てこの版**
- `extranet.inao.gouv.fr/fichier/CDC-Chablis-250623-PNO.pdf`（581,528 B）／ `extranet.inao.gouv.fr/fichier/PNO-cdc-Chablis-cn23062930.pdf`（147,997 B）— PNO 草案 2 本。**climat 一覧 40 名は homologué 版と対称差 0**
- `www.inao.gouv.fr/produit/chablis-premier-cru-montee-de-tonnerre-23067`（472,339 B）— 分類表（Chablis (Fyé) / section P 2）、`Classement en 1er Cru`（version consolidée du 12 Mar 1986・Art. 1er 修正 A. 17 nov. 1986）、ODG 情報
- `recherche-entreprises.api.gouv.fr/search?q=raveneau+chablis` = 7 件（陽性対照 `q=bollinger` = 263 件・`CHAMPAGNE BOLLINGER` `334594777` 生存）。個別照会 `399508555` / `350828414` / `539999037` / `425712494` / `425610300`
- `opendata.agencebio.org/api/gouv/operateurs/` — `siret` 4 種すべて 0／`nom=raveneau` 2 件（いずれも Chablis 外）／**陽性対照 `nom=dauvissat` = 89800 の 2 者（証書あり）**／facet 実在対照 `?zzzzfacet=zzz` = 137,025・`?siret=00000000000000` = 2・`?nom=chateau` = 1,207
- `rdap.nic.fr/domain/raveneau.fr` — registrant `Domaine Raveneau` / 9 rue de Chichée 89800 CHABLIS / registration 1999-05-03 / transfer 2021-02-22
- `rdap.verisign.com/com/v1/domain/domaine-raveneau.com` — 2024-05-19 / GoDaddy / 4 点ロック / 登録者名なし。**`domaineraveneau.fr` `francois-raveneau.fr` `raveneau-chablis.fr` 他 6 ドメインは RDAP 404**

**⚠️ 沈黙・不到達（ここから不在を主張していない）**
- 🔴🔴 **TTB COLA: 本セッションでは何も測れていない。**`publicSearchColasBasicProcess.do?action=search` ＋ `productOrFancifulName` ＋ `productNameSearchType=B` ＋ 2011-01-01〜2026-08-09 で 6 語を照会し、**`BOLLINGER`（49,074 B）・`KRUG`（50,182 B）の陽性対照 2 語がともに死亡。**全 6 語が **HTTP 200・44–50 KB・本文に `Please enable JavaScript`** を返し、`Total Matching Records:` は 1 件も出現しなかった（沈黙形態 6）。🔴 **陽性対照が死んだので、COLA からの不在は一切報告しない**（`CDX-111`）。🔍 **新しい観察: 同じ殻でも本文長が語ごとに異なる（`ZZZQXNONSENSE` 44,378 B ／ `RAVENEAU` 46,290 B ／ `KRUG` 50,182 B）。バイト長も沈黙の判別子にならない。**
- ⚠️ TTB `ttbonline.gov` は本環境で証明書検証に失敗し、検証を無効化して取得した。**したがって上記は内容の測定としても弱い。**
- ⚠️ **INAO 産品頁は個別生産者へリンクを持たない。**Agence Bio の `siteWebs` facet も本生産者のレコード自体が無いため使えない。**経路 ① と ② は閉じていない。**
- 🔴 **`recherche-entreprises` の `matching_etablissements` は全照会で空配列**（`q` が SIREN・社名の場合）。**siège 以外の établissement を突き止める用途には使えなかった。**本件は `nombre_etablissements: 1` なので影響なし。
- ⚠️ **トレード（輸入業者・小売・雑誌）の散文は一切採用していない。**面積・植栽年次・造りは全て造り手の公表値、法令数値は全て CDC 原文。
- ❌ **Wikipedia は使用していない。**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE ＋ ✅ mentions légales ＋ 🏛 RDAP（3 層一致）＋ 同姓 6 法人の除外 | **95%** |
| Overview | ✅ 一次のみで構成 | **90%** |
| History | ✅ 6 イベント ＋ 🏛 設立日・閉鎖日・役員生年で独立に整合 | **90%** |
| Location | 🏛 CDC IV ＋ 🏛 INAO 分類表（コミューン・地籍 section まで）＋ ✅ | **95%** |
| Farming | ✅ 明示 ＋ 🏛 Agence Bio 4 SIRET × 0（同一コミューン陽性対照つき）／⚠️ 第三者認証は完全に沈黙 | **80%** |
| Winemaking | ✅ 2 文のみ ＋ 🏛 CDC の法定枠 8 項目／🔴 蔵が技術値を一切非公表 | **60%** |
| Style | ✅ キュヴェ固有 1 文 ＋ ✅ Chapelot との対比／⚠️ ヴィンテージ固有記述ゼロ | **65%** |
| Important Cuvées | ✅ 全 11 キュヴェの面積・植栽年次 ＋ 🔍 面積算術 ＋ 🏛 CDC 4° のグループ規定 | **95%** |
| Staff Notes | ⚠️ 11 項目、うち 2 項目が法令直結 | **95%** |
| Canonical Conflict | 🔍 15 フィールド × 一次照合を全数実施 ＋ 928 件のフィールド分布実測 | **100%** |
| **総合** | | **🔴 86%** |

reached_70: YES

**帯**: **High**。✅ 造り手の一次頁 15 本を全取得（sitemap 完全列挙）、🏛 が独立に 5 系統（INAO CDC 原文 3 版・INAO 産品頁の分類令・SIRENE・Agence Bio・AFNIC RDAP）、📄 が 107 URL。**ドメイン真正性は経路 ③ が単独で閉じ、RDAP 登録日との conjoin も満たした。経路 ① / ② は閉じていないので、そう書いた。**
**天井の理由**: ① 造り手が**分析値・生産本数・樽仕様・MLF を 1 つも公表していない**（`Winemaking` の構造的上限）。② **2021 年に固有の一次記述が存在せず、📄 層も 2024 年より前に届かない**（`Style` と `vintage` の上限）。③ **TTB COLA が陽性対照ごと死んでおり、米国流通側からの独立確認が本セッションでは取れない。**

---

## Open Questions

1. ❓🔴 **canonical `raveneau-montee-de-tonnerre-2021` の `vintage: 2021` を独立に確認する経路。**✅ 造り手はヴィンテージ別記述を持たず、📄 は 2024 年止まり、🏛 COLA は陽性対照ごと死亡。**矛盾は無いが、本セッションでは確認もできていない。**次セッションで COLA の陽性対照が生きたら最初に当てる。
2. ❓ **`Chapelot`（1,1 ha）は `Montée de Tonnerre`（3,12 ha）の内数か。**🔍 面積の算術（内数にすると 9.99 ha で公表 10 ha に一致、外数だと 11.09 ha で不一致）はそう示唆するが、✅ 造り手はそう書いていない。**内数なら、瓶詰めされる Montée de Tonnerre の実効面積は約 2.0 ha になる——価格の説明に直結するので、確定させる価値が高い。**
3. ❓ **2021 年収穫時の法的代表者。**🏛 SIRENE は照会時点の役員しか返さない。**Maxime の Président 就任時期・Isabelle の DG 就任時期は未確定。**（INPI の登記変更履歴が経路候補）
4. ❓ **`GFA RAVENEAU`（SIREN `350828414`、18 rue du Panonceau、役員は `GIRAULT` 姓 3 名）と本ドメーヌの関係。**`GFR RAVENEAU-DAUVISSAT` と siège 住所が同一であることが偶然か否かを確認できていない。**本書はどちらも運営主体として扱っていない。**
5. ❓ **AFNIC RDAP の registrant 電話 `+33.386942742` と ✅ mentions légales の `03 86 42 17 46` の不一致。**制作業者（`dimitri@eole.fr`）の登録値と読むのが自然だが確証なし。
6. ❓ **`raveneau.com`（1999-05-04 登録・IONOS・2025 年に `302`）の帰属。**RDAP は登録者名を公開しない。**`raveneau.fr` と同じ registrar・登録翌日という並びは示唆的だが、経路として閉じない。本書は採らない。**
7. ❓ **2009–2020 の Archive 捕捉ギャップ 12 年の間、`raveneau.fr` に何があったか。**前後（2007–08 パーキング、2021 `403`）から見て実体サイトは無かったと読めるが、**捕捉ゼロは不在の証明ではない。**
8. ❓ **canonical の `serving_temp: 10–13°C` の出所。**一次資料に対応記述なし。DB 内の編集規則と推測されるが記録が無い。
9. ❓ **Chablis 系 canonical 5 レコードが `subregion` に格付を入れている慣行の是非。**単独修正はせず、DB 横断の方針決定に回す。
