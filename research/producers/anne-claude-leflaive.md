# Anne-Claude Leflaive（メニュー印字）／ 実体 = Domaine Clau de Nell（SCE Clau de Nell）

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
>
> 🔴🔴 **本書のタイトルはメニューの印字であり、生産者名ではない。**🏛 **メニューが生産者欄に刷る `Anne-Claude Leflaive` は、本 OBP 行のヴィンテージ（2022）の 7 年前、2015-04-06 に死去した人物である**（INSEE 死亡者ファイル、下記 §Identity）。**2022 年産を造った登記上の主体は `SOCIETE CIVILE D'EXPLOITATION CLAU DE NELL`（SIREN `504451154`）である。**
>
> 🔴🔴 **`Leflaive` を alias・正規化キー・マッチングキーとして使ってはならない（`D-2026-08-05-08` の再現条件）。**🏛 実測: `recherche-entreprises` に `LEFLAIVE` を投げると **116 法人**が返る。本エステートの登記名に `Leflaive` の文字列は**一切含まれない**。本書は `research/producers/domaine-leflaive.md` にも `research/producers/olivier-leflaive.md` にも統合しない。
>
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）の実測**
> - **`producer == "Clau de Nell"` に一致するレコード: 0 件。**
> - **5 locus 全文字列走査**（`producer` / `name` / `id` / `appellation_id` / `region`）: `clau de nell` = **0 / 0 / 0 / 0 / 0**、`anne-claude` = **0 / 0 / 0 / 0 / 0**、`anne claude` = **0 / 0 / 0 / 0 / 0**。
> - **散文 11 フィールド走査**（`description` / `description_en` / `tasting` / `tasting_en` / `house_style` / `terroir` / `winemaking` / `obp_note` / `obp_note_en` / `confidence_note` / `aging`）: `clau de nell` = **0 件**。
> - ⇒ 🔴 **本生産者は canonical に存在しない（GAP）。**pipeline の `proposed_canonical_producer: null` は「主張」であって証拠ではない（brief）が、**本書の自前走査が独立に同じ結論に達した。**
> - 🔴 **`leflaive` の全文字列走査は罠を再現した。**構造 locus では **7 件**（`producer` 7 ／ `id` 7、いずれも `Domaine Leflaive` の Burgundy レコード）、**散文フィールドでは 43 ヒット**——うち **`Domaine Leflaive` 以外の生産者のレコードが 8 件**（`mortet-gevrey-mes-cinq-terroirs-2023` / `lafon-montrachet` / `lafon-perrieres` / `pierre-ronde-bourgogne-chard` / `sauzet-batard` / `auvenay-chevalier` ほか）。**姓の全文一致を matching に拡張すれば、Loire の 1 行が Burgundy の別生産者 5 軒に接続する。**（brief「散文フィールドに matching を広げない」の実測裏づけ）
> - 🔍 canonical の `region == "Loire"` は **54 件**あるが、そのうち **Clau de Nell のものは 0 件**。`producer` 異なり数は **実測 383**（384 は引用しない・`CDX-69`）。
>
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`claudenell.fr` — 真正性確認済、下記 手順 0-b） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・INSEE 死亡者ファイル（matchID）・Agence Bio opendata・INAO） ／ `🏢` **機関発行者**（Ecocert France・Demeter France） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:c8e2b7bf4e` | `FRANCE \| WHITE > LOIRE` | `Anne-Claude Leflaive` ／ `'Clau de Nell,' Chenin Blanc` | 2022 | $255 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **intake 実測**: `proposed_canonical_producer` = `null`、`proposed_canonical_producer_id` = `null`、`_collision_risk` = **`PROTECTED`**、`_parts.label` = `"Clau de Nell"`、`_parts.varietal` = `"chenin blanc"`、`_parts.appellation` = **空文字列**、`_parts.appellation_display` = **`"Chenin Blanc"`**（🔴 品種名が appellation 表示欄に入っている → `CDX-310`）。
> 🔍 **intake の `evidence` は 1 行だけで、内容は正しい**——「保護境界: Anne-Claude Leflaive の Loire のエステート Clau de Nell。Bourgogne の Domaine Leflaive とは別エステート・別 AOC。」**本書はこの境界判断を 🏛 で独立に確認した（§Identity）。**⚠️ ただしこの evidence 行も `Anne-Claude Leflaive` を現在の所有者であるかのように書いており、**2015 年の死去には触れていない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=claudenell.fr&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype&collapse=urlkey&limit=8000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **1,154** |
> | 🔍 **truncation 検査** | **1,154 ≠ limit 8,000 → 打ち切りではない**（同僚 agent の警告に従い確認） |
> | 日付幅 | **2013-05-14 → 2026-04-18** |
> | ステータス内訳 | 200:1097 / 404:31 / 301:11 / 503:8 / `-`:6 / 400:1 |
> | ホスト内訳 | `claudenell.fr` 1065 ／ `www.claudenell.fr:80` 51 ／ `www.claudenell.fr` 37 ／ `mail.claudenell.fr` 1 |
> | 年別 | 2013:44 2015:77 2016:6 2019:32 2020:109 2021:278 **2022:174 2023:195** 2024:183 2025:24 2026:32 |
> | PDF | **44** |
> | 🔴 **OBP のヴィンテージ（2022）を挟む捕捉** | **有り。2022 年 174 URL・2023 年 195 URL。**しかも下記のとおり**当該キュヴェの技術資料と直販ページの両方が回収できた** |
> | 🔴 **旧版に残る当該キュヴェの直接資料** | **6 本以上。**特に 📄 `2025-11-07` の boutique 捕捉が **Chenin AOC Anjou 2022 を「Disponible / 45,50 €」として掲載**（現行サイトからは 2022 が消えている）。技術シート 4 世代（2020 / 2021 / 2023-01 / 2023-07）を回収 |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・実測コスト ＄0）**
> ✅ `claudenell.fr/robots.txt` は **93 B / `text/plain`**、本文に `User-agent:` を確認（`robots.txt` が SPA 殻を返す型ではない）。内容は
> `User-agent: * / Disallow: /swf/ / Disallow: /fts/ / Disallow: /demo/ / Disallow: /sav/ / Disallow: /wp/`。
> 🔴 **`Disallow: /wp/` は `/wp-content/` に前方一致しない。**本書が依拠した技術シートは全て `/wp-content/uploads/…` 配下であり、**禁止対象ではない。**禁止 5 パスのいずれにも本書は触れていない。**辞退 0 本・失われた被覆 0。**
> ⚠️ **ただし `mentions-legales-credits` は再利用を制限する**——「Les exploitations ou reproductions de tout ou partie de ce site sont interdites sans autorisation préalable」。これは**取得**ではなく**再利用**の制限。本書は複製せず、出典明示の短い引用にとどめる。
>
> 🔴 **【md5 による「現行散文を 2022 に適用してよいか」の検証】**
> 📄 `web.archive.org/web/20230924100717id_/https://claudenell.fr/wp-content/uploads/2023/07/Fiche-technique_Chenin-CDN.pdf` = **610,770 B / md5 `89cc24d521f6e98e6eea2e26846b61c8`**
> ✅ 同 URL のライブ版（2026-08-09 取得）= **610,770 B / md5 `89cc24d521f6e98e6eea2e26846b61c8`**
> 🔍 **バイト同一。**⇒ **この技術シートは 2023-09-24 以降 2026-08-09 まで一度も変更されていない。**2022 年産のリリース時期を含む区間で不変であることが証明できたので、**その記述を 2022 年産に適用してよい。**
> ⚠️ **ただし 2022 年の「生育年」そのものを述べる資料ではない**（シートはヴィンテージ非記載）。この区別は保つ。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 「文字列がそれらしい」で採用していない**
>
> 🔴🔴 **本件は経路 ③（RDAP 登録者 ↔ 登記 siège）が単独では偽陰性を出す実例である。**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 **機関の外部リンク** | 🏛 Agence Bio が本経営体（numeroBio `145203`）の認証機関として名指す **Ecocert France** の証明書ページ `https://certificat.ecocert.com/entreprise/0DB4F02B-346D-401C-AB39-F8EF0BD5F3C4`（41,291 B）が **`CLAU DE NELL / 9 Bis Rue des Noyers - Ambillou-château 49700 Tuffalun`** を掲載し、「Voir le site internet」が **HTTP 302 → `https://claudenell.fr/`** に解決した | ✅ **閉じた** |
> | ① 🏢 **機関の外部リンク（2 本目・独立）** | **Demeter France** 会員ページ `https://www.demeter.fr/adherents/s-c-e-a-clau-de-nell/`（77,744 B）が **`9 Bis, Rue Des Noyers / Sauné / 49700 TUFFALUN / 02 41 59 35 29 / http://www.claudenell.com`** を掲載 | ✅ **閉じた**（`.com` 側） |
> | ③ 🏛 **RDAP 登録者 ↔ 登記 siège** | 🔴 **失敗。**`rdap.nic.fr/domain/claudenell.fr`: registration **2012-12-06**、registrant = **`CULTURE VIN` / 575 AVENUE VICTOR HUGO / 69140 Rillieux-la-Pape**（Rhône 県）。**登記 siège（Maine-et-Loire）と一致しない** | 🔴 **偽陰性を出す** |
> | ③′ 🏛 **サイトが刷る SIRET ↔ 登記 SIRET** | ✅ `claudenell.fr/mentions-legales-credits/`: **「le présent site claudenell.fr et .com est la propriété de : SCE Clau de Nell, 9 B rue des Noyers, 49700 Ambillou-Château / Capital social : 5 000 € – Siret n° 50445115400018」**。🏛 SIRENE の siège SIRET は **`50445115400018`** ——**バイト一致** | ✅ **閉じた** |
>
> 🔴🔴 **③ が失敗した理由が同じページに書いてある。**同 `mentions légales` の Crédits 節が **「Conception et réalisation : Culturevin, 575 avenue Victor Hugo, 69140 Rillieux-la-Pape / contact@culture-vin.fr」** と明記する。**RDAP の registrant は制作した web 代理店であって、乗っ取りでも無関係事業でもない。**
> ⇒ 🔴 **`CDX-304`: 経路 ③ は「RDAP registrant == 登記 siège」ではなく「RDAP registrant == 登記 siège **または** サイトが刷る SIRET/TVA == 登記のそれ」と読まねばならない。**brief の `mentions légales` 注意書き（「代理店の SIRET かもしれない」）は**逆向きにも効く**——ここでは**代理店が RDAP 側に、事業者が SIRET 側に**現れた。
> 🔍 **RDAP 登録日 2012-12-06 は、本書が依拠する最古の資料（📄 2013-05-14 の捕捉）より前である。**登録日の前提条件は満たしている。

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字（生産者欄） | **`Anne-Claude Leflaive`** | 🔍 OBP |
| メニュー印字（ワイン欄） | `'Clau de Nell,' Chenin Blanc` ／ 2022 ／ $255 | 🔍 OBP |
| 🔴 **2022 年産を造った登記上の主体** | **`SOCIETE CIVILE D'EXPLOITATION CLAU DE NELL`**（略称 `SCE CLAU DE NELL`） | 🏛 |
| SIREN / siège SIRET | **`504451154`** ／ **`50445115400018`** | 🏛 |
| siège | **9 B rue des Noyers Sauné, 49700 TUFFALUN**（INSEE commune `49003`、旧 Ambillou-Château） | 🏛 |
| 設立 / 状態 | **2008-05-23** ／ **`A`（活動中）・`date_fermeture` = `None`** | 🏛 |
| 法的形態 / NAF | 6599（société civile）／ **`01.21Z` culture de la vigne** | 🏛 |
| 資本金 | **5 000 €** | ✅ |
| 従業員規模 | tranche `02`（2023 年基準） | 🏛 |
| 造り手の自称 | **`Domaine Clau de Nell`**（技術シート・contact 頁の署名） | ✅ |
| 🏢 Demeter 登録名 | **`SCEA CLAU DE NELL`** ⚠️ **法的形態の表記が SIRENE（`SCE`）と割れる。**住所・電話は一致 | 🏢 |
| gérant | **Christian JACQUES**（1953-11 生・`Gérant et associé indéfiniment responsable`） | 🏛 |
| 他の associé（自然人） | **Sylvain Michel POTIN**（1979-02 生・`Associé indéfiniment responsable`） | 🏛 |
| 🔴 associé（**法人**） | **`HOLDING PHENIX`** SIREN **`901647339`**・設立 **2021-07-05**・7 rue des Abreuvoirs 21640 **Gilly-lès-Cîteaux**・NAF `66.30Z`・**président = Christian JACQUES（同一人物）** | 🏛 |
| **Aliases** | ✅ `Clau de Nell` ／ `Domaine Clau de Nell` ／ 🏛 `SCE Clau de Nell` ／ 🏢 `SCEA Clau de Nell` | — |
| 🔴 **alias にしてはならない** | **`Leflaive`** ／ **`Anne-Claude Leflaive`** ／ **`Domaine Leflaive`** | 🔴 |

### 🔴🔴 メニューが名指す人物と、このエステートの関係（🏛 のみで述べる）

🏛 **INSEE 死亡者ファイル（matchID / `deces.matchid.io`）実測**
`Anne-Claude Marie Jacqueline LEFLAIVE` ／ 生 **1956-01-17 Neuilly-sur-Seine** ／ 没 **2015-04-06 Talant（Côte-d'Or）**。
🔍 **陽性対照**: `Jacques Chirac` → `Jacques René Chirac` 生 1932-11-29 / 没 2019-09-26 が首位で返る（登録簿は生きている）。
🔍 **本 OBP 行のヴィンテージは 2022。死去の 7 年後である。**
🔍 **かつ、造り手自身が「Chenin の最初のミレジムは 2015」と書いている。**⇒ ✅ 造り手の記述と 🏛 登記を合わせても、**Anne-Claude Leflaive 本人が仕込んだ Chenin は、存在したとしても最初期の 1 ヴィンテージのみであり、2022 は含まれない。**

🏛 **Bourgogne の 2 ドシエ（`domaine-leflaive.md` / `olivier-leflaive.md`）の主体との関係 —— 登記上の接続は「無い」**

| 対象 | SIREN | siège | SCE CLAU DE NELL と共有する dirigeant / 法人 |
|---|---|---|---|
| `SOCIETE CIVILE D'EXPLOITATION CLAU DE NELL` | `504451154` | 49700 Tuffalun | — |
| `DOMAINE LEFLAIVE` | `778245316` | 21190 Puligny-Montrachet | **0**（gérant = Brice Bricheteau de La Morandière） |
| `DOMAINES LEFLAIVE` | `490715836` | 21190 Puligny-Montrachet | **0** |
| `OLIVIER LEFLAIVE FRERES` | `332160092` | 21190 Puligny-Montrachet | **0**（監査役会 13 名に一致無し） |
| `LEFLAIVE SAS` | `884378621` | 21190 Puligny-Montrachet | **0** |

🔴 **SIREN・住所・NAF・dirigeant のいずれにも重なりが無い。**⇒ ✅🏛 **「Clau de Nell は Domaine Leflaive の一部／別ラベル／セカンド」は誤りである。**

🏛 **登記に唯一残る `Leflaive` の痕跡は、閉鎖済みの別法人 `C L A C` である。**

| 項目 | 実測 | 層 |
|---|---|---|
| 商号 / 商業名 | **`C L A C`**（`nom_commercial` = **`CLAU DE NELL`**） | 🏛 |
| SIREN | **`492074745`** | 🏛 |
| siège | **7 rue des Abreuvoirs, 21640 Gilly-lès-Cîteaux（Côte-d'Or）** | 🏛 |
| 設立 / **閉鎖** | **2006-09-15** ／ 🔴 **`date_fermeture` = 2023-08-07**（établissement は 2023-06-27 閉鎖・`etat_administratif` = `C`） | 🏛 |
| NAF | `47.29Z`（小売） ——**栽培ではない** | 🏛 |
| dirigeants | **Christian JACQUES**（1953-11・Président de SAS）／ **Charlotte JACQUES-LEFLAIVE**（1986-09）／ **Claire JACQUES-LEFLAIVE**（1992-07）／ **Marine JACQUES-LEFLAIVE**（1981-04）——いずれも Directeur Général | 🏛 |

🔍 **したがって 🏛 だけで言えることは次の 3 点に限られる。**
1. **`Clau de Nell` という商業名を持つ法人が Côte-d'Or に別に存在し、2023-08-07 に閉鎖された。**
2. **その法人の役員 3 名は `JACQUES-LEFLAIVE` という複合姓を登記している。**
3. **Christian JACQUES（1953-11 生）は、その閉鎖法人の président であり、同時に Loire の生産法人 `SCE CLAU DE NELL` の gérant であり、さらにその associé である `HOLDING PHENIX` の président でもある。**

🔴 **これ以上の親族関係を 🏛 から導いてはならない。**姓の一致は登記上の証明ではない（`LEFLAIVE` の全文検索が 116 法人を返す環境である）。
⚠️ **造り手自身は ✅ 層で家族関係を明示している**（下記 §History）。**本書はそれを ✅ として引用し、🏛 と混ぜない。**

🔴 **法人承継の判定（brief の必須確認事項）**: **`SCE CLAU DE NELL` は 2008-05-23 設立以来一度も閉鎖されておらず、2022 年産の生産主体は現行 SIRET と同一である。**⇒ **旧 SIRET / 新 SIRET を分けて登記簿に当てる必要は無い。**（一方、上記 `C L A C` は 2023 年に閉鎖しているが、**NAF は小売であり、栽培・醸造の主体ではない。**）

---

## Overview

✅🏛 **Domaine Clau de Nell は、Maine-et-Loire 県 Tuffalun（旧 Ambillou-Château）、Angers と Saumur の間に位置する 12 ha 一枚地のエステートである。**運営主体は 2008 年設立の `SCE Clau de Nell`（SIREN `504451154`）で、gérant は Christian Jacques、régisseur は 2009 年着任の Sylvain Potin。🏛 **Agence Bio に numeroBio `145203` で登録され、Ecocert France の認証は `datePremierEngagement` 2016-02-12・状態 `ENGAGEE`（`certificats[].etatCertification`）。**🏢 **Demeter France の会員登録もあり、会員ページは「Vin blanc AOP Anjou blanc "Chenin blanc" 2021 - 2022 - 2023」を製品として明示的に列挙する。**⇒ **本 OBP 行の 2022 年産は、有機・ビオディナミ双方の認証の射程内にある。**

🔴 **OBP 行が指すワインは、エステートが造る唯一の Chenin であり、2022 年産の表示は `AOC Anjou`（AOP Anjou blanc）である。**✅ 造り手の技術シートおよび 🏢 Demeter 会員ページが独立に一致する。⚠️ **ただし同じ「Chenin」という名のワインは、2020 年産まで `IGP Val de Loire`（さらに古い版の表記は `IGP Chenin`）だった**——下記 §Important Cuvées。**ヴィンテージを言わずに appellation を語ってはならない。**

---

## History

🔴 **本節は ✅（造り手の自称）と 🏛（登記）を明示的に分けて書く。**

| 年 | ✅ 造り手の記述（`claudenell.fr/le-domaine/`） | 🏛 登記で確認できるか |
|---|---|---|
| **2006** | **`CLAC` という会社を Anne-Claude Leflaive、その夫 Christian Jacques、土壌微生物学者 Claude・Lydia Bourguignon が設立。**ビオディナミのフランス人生産者の輸出を助けるのが趣旨 | 🏛 **`C L A C` SIREN `492074745` は 2006-09-15 設立**——**年は一致。**⚠️ **設立時の出資者・役員の氏名は現行登記からは読めない**（現行 dirigeants は Christian Jacques と Jacques-Leflaive 姓の 3 名） |
| **2006** | Anne-Claude と Christian が Clau de Nell の当時の所有者と出会う。**当時 8 ha（Cabernet Franc / Grolleau / Cabernet Sauvignon）、樹齢平均 60 年・一部は 100 年超、2000 年からビオディナミ** | ⚠️ **🏛 で確認不能。**前所有者の法人は特定していない |
| **2008** | **前所有者の破綻を受けて 2 人がドメーヌを購入** | 🏛 **`SCE CLAU DE NELL` 2008-05-23 設立**——**年・月まで整合** |
| **2009** | **Sylvain Potin が régisseur として着任** | 🏛 **Sylvain Michel POTIN（1979-02 生）は現在 `associé indéfiniment responsable`**——役職の登記は `associé`、`régisseur` は雇用上の呼称 |
| **2012** | **Chenin を 1.5 ha 植樹**（Claude・Lydia Bourguignon の助力） | ⚠️ 🏛 で確認不能 |
| **2015** | ✅ **Chenin の最初のミレジムは 2015** | 🏛 **Anne-Claude Leflaive の死去は 2015-04-06**（INSEE） |
| **2017** | Grolleau を 0.5 ha 追加 | ⚠️ 🏛 で確認不能 |
| **2018** | Chenin をさらに 1.5 ha 追加 | ⚠️ 🏛 で確認不能 |
| **2021** | 5 番目のキュヴェ `Blanc de Noir` を発表 | 📄 boutique 捕捉と整合（`Blanc de Noir` の最古ヴィンテージは 2020） |
| **2021-07-05** | — | 🏛 **`HOLDING PHENIX`（SIREN `901647339`）設立。**現在 `SCE CLAU DE NELL` の法人 associé |
| **2022** | ✅ **Charlotte がチームに合流し、販売・広報を担当** | 🏛 Charlotte JACQUES-LEFLAIVE（1986-09 生）は `C L A C` の DG として登記されていた |
| **2023** | ✅ 常勤チームが揃う（Christian＝経営、Sylvain＝régisseur、Cyril＝畑、Arnaud＝醸造所、Sonia＝管理） | 🏛 **`C L A C` は 2023-08-07 に閉鎖** |

✅ **造り手自身が「Anne-Claude Leflaive は Christian Jacques の妻」「3 人の娘 Marine / Charlotte / Claire」と明記している。**🔍 これは登記上の複合姓 `JACQUES-LEFLAIVE`（3 名・生年 1981 / 1986 / 1992）と整合するが、**続柄そのものは 🏛 では確認していない。**
✅ **Christian Jacques は土木（TP）技師として 30 年以上ディジョンの企業を率いたのち、2006 年に葡萄酒の世界に入ったと自ら書く。**
⚠️ **これ以上の Anne-Claude Leflaive 個人史（Bourgogne での経歴・ビオディナミ転換の年号など）は本書では述べない。**それは `research/producers/domaine-leflaive.md` が扱う別法人の記録であり、**本 OBP 行の生産者の記録ではない。**

---

## Location

| 項目 | 実測 | 層 |
|---|---|---|
| コミューン | **Tuffalun（旧 Ambillou-Château）49700**、INSEE `49003`、Maine-et-Loire 県（49）、Pays de la Loire | 🏛 |
| 座標（siège） | 47.275502464 / -0.325457413 | 🏛 |
| 位置づけ | ✅ 「**Angers と Saumur の間**」 | ✅ |
| 面積 | ✅ **12 ha 一枚地（d'un seul tenant）、森と畑に囲まれる** | ✅ |
| 標高 | ✅ **最高点 101 m** | ✅ |
| 土壌（エステート全体） | ✅ 南側は表土 10 cm が**沖積由来の砂質ローム（石英主体）**、深部は**砂質・粘土質**。北側は**粘土質・砂質**。**地下約 40 m まで Tuffeau（Anjou-Touraine の細粒石灰岩）** | ✅ |
| 土壌（Chenin 区画） | ✅ **argilo-limoneux、grès（砂岩）と silex rouges（赤いシレックス）が tuffeau の上に乗る** | ✅ |
| 土壌分析 | ✅ **Claude・Lydia Bourguignon** | ✅ |
| 🏛 **AOC Anjou 地理的領域に含まれるか** | ✅ **含まれる。**INAO の CDC 本文が生産区域に **「Tuffalun (anciens territoires des communes déléguées d'Ambillou-Château, Louerre et Noyant-la-Plaine)」** を、また収穫・醸造区域に **「Ambillou-Château」** を列挙する | 🏢 ⚠️（下記の限定つき） |

⚠️🔴 **INAO の CDC について、本書が取得できた範囲を正確に述べる。**
- 🏢 INAO 自身の製品ページ（`www.inao.gouv.fr/produit/cabernet-danjou-24323`、576,145 B）から辿れる CDC PDF は **2 本とも「Procédure nationale d'opposition（PNO）」の草案**である：`3.1-CDC-Anjou-modifié.pdf`（464,317 B・`application/pdf`・2018-09-06 の全国委員会意見に続く PNO）と `3.1-CDC-Anjou-Cabernetd-Anjou-Roséd-Anjou-PNO.pdf`（507,901 B・2022-06-02 の PNO）。
- 🔍 **陰性対照**: `extranet.inao.gouv.fr/fichier/THIS-DOES-NOT-EXIST-42.pdf` → **HTTP 200 / `text/html` / 6,902 B**。⇒ **上記 2 本は MIME `application/pdf` であり、殻ではない。**（brief の警告どおり status も size も判別子にならない。**MIME で判定した。**）
- 🔴 **homologué（施行）版の本文は取得できなかった。**`www.inao.gouv.fr/show_texte/5567` は **HTTP 404 / 49,803 B**、製品ページ `produit/anjou-rouge-18107` は **HTTP 403 / 49,869 B**（🔍 **404 と 403 の差はわずか 66 B——INAO でも size は判別子にならない**）。Légifrance は curl に対し **Cloudflare 403 / 5,905 B（"Just a moment..."）**。
- 🏛 **Légifrance の記事本文からは、現行の施行令が「Arrêté du 12 janvier 2024 homologuant le cahier des charges des AOC « Anjou », « Cabernet d'Anjou » et « Rosé d'Anjou »」であり、その第 2 条が「L'arrêté du 7 octobre 2022 relatif aux appellations d'origine contrôlées « Anjou », « Cabernet d'Anjou » et « Rosé d'Anjou » est abrogé.」であることのみ確認できた。**
- ⇒ 🔴 **本書は施行版の条文を引用しない。**下記の 2 条項は **2 本の PNO 草案が 4 年隔てて同一の文言を持つこと**をもって記録するにとどめ、**「法令がこう定める」とは書かない。**

🏢 **2 本の PNO 草案が一致して記載する内容（引用は最小限）**
- **AOC « Anjou » 白の静止ワイン**: 「Cépage principal : chenin B (ou pineau de la Loire)」／「Cépages accessoires : chardonnay B, sauvignon B」。
- **経営体における比率規則**: 「La proportion des cépages accessoires est inférieure ou égale à 20 %」、かつ **assemblage は「同じ比率」に従う**。
- ⇒ 🔍 **AOC Anjou の白は chenin 主体（accessoire 合計 20% 以下）である、という構造は 2 草案で一貫している。**❓ **施行版で同一かは未確認。**

---

## Farming

| 項目 | 実測 | 層 |
|---|---|---|
| 🏛 **有機（AB）** | **numeroBio `145203`**・`datePremierEngagement` **2016-02-12**・認証機関 **Ecocert France**・`certificats[].etatCertification` = **`ENGAGEE`**（`dateSuspension` / `dateArret` とも `None`） | 🏛 |
| 🏛 認証対象の production | **`01.21.12 Raisin de cuve` = `AB`** ／ **`11.02 Vins de raisin` = `AB`** ／ ほか `01.24.10.2 Pommes de table`・`01.24.29.1 Autres fruits à pépins`・`01.92 Gel fixe/friche` | 🏛 |
| 🔴 **2022 ヴィンテージとの照合** | **2016-02-12 ＜ 2022。⇒ 2022 年産は有機認証の期間内にある。**（brief 必須チェック：本バッチで 2 生産者が「認証開始がヴィンテージより後」だった型に、本件は**該当しない**） | 🏛 |
| 🏢 **ビオディナミ（Demeter）** | **`SCEA CLAU DE NELL` として Demeter France 会員登録あり。**会員ページの製品リストが **「Vin blanc AOP Anjou blanc "Chenin blanc" **2021 - 2022 - 2023**」** を明示 ⇒ **2022 年産が Demeter の枠内にあることを機関側の頁が述べている** | 🏢 |
| ✅ ビオディナミ実務 | **「Applications biodynamiques, infusions et décoctions de plantes. Ces travaux sont faits suivant les rythmes du calendrier biodynamique.」**（Chenin 技術シート）。瓶詰めは **「jour « fleur »」** に | ✅ |
| ✅ 畑作業 | **chaussage d'automne（秋の培土）／ décavaillonnage de printemps（春の株間耕）／ labours（耕耘）／ enherbement naturel（自然草生）** | ✅ |
| ✅ 仕立て | **Guyot mixte** | ✅ |
| ✅ 収量 | **約 28 hl/ha**（Chenin） | ✅ |
| ✅ 収穫 | **手摘み・12 kg のカジェット・区画で選果・完熟を待つ・「grains dorés」の選別** | ✅ |
| 🏛 `est_bio`（`recherche-entreprises`） | `true` | 🏛 |

🔴🔴 **Demeter について、方法上の重要な計測（`CDX-305`）**
- **`demeter.fr` の WordPress サイト内検索（`?s=clau+de+nell`）は会員ページを返さない。**⚠️ 陰性対照 `?s=zzzqqqxxnotaterm` = 74,054 B、`?s=clau+de+nell` = 80,890 B、`?s=biodynamie` = 85,703 B ——**サイズは動くが、返るのは編集コンテンツのヒットだけである。**
- **会員登録簿に到達する経路は `https://www.demeter.fr/adherents-sitemap.xml`（130,694 B・`text/xml`・`<loc>` 実測 993 件）である。**
- 🔍 **陽性対照**（同僚 agent の計測を自前で再現）: `chapoutier` 9 件・`pontet-canet` 1 件・`huet` 1 件。🔍 **陰性対照**: `https://www.demeter.fr/adherents/zzz-not-a-member-xyz/` → **HTTP 404 / 72,078 B**（会員ページは実在の facet である）。
- 🔴 **`leflaive` は sitemap に 0 件。**同僚 agent の計測と一致する。**しかし本件では偽陰性にならなかった** ——本エステートは **`s-c-e-a-clau-de-nell`** として登録されているからである。🔴 **「姓で引いて 0 だったから非認証」という推論が、まさにここで誤りを生むところだった。**
- ⇒ 🔴 **もしサイト内検索だけを使っていたら、本書は「Demeter 会員でない」と誤報告していた。**

⚠️ **Demeter 会員ページは認証開始日を印字していない。**⇒ **「いつからビオディナミ認証か」は言えない。**言えるのは **「機関の会員ページが 2022 年の Chenin を製品として列挙している」** までである。
⚠️ ✅ **造り手は 2000 年から（前所有者の時代から）ビオディナミだと書くが、これは ✅ 層の自称であり、🏢 側に対応する年号は無い。**

---

## Winemaking

✅ **Chenin（技術シート・FR 版、2023-09-24 以降ライブまで md5 不変 → 2022 年産に適用可）**

| 工程 | 記述 | 層 |
|---|---|---|
| 圧搾 | **Pressurage lent et doux, vendange entière**（ゆっくり穏やかに、全房） | ✅ |
| 澱引き | **Débourbage à froid**（低温デブルバージュ） | ✅ |
| 発酵 | **fermentation longue en levures indigènes**（野生酵母による長い発酵） | ✅ |
| 熟成 | **12 か月、細かい澱の上で、「pièces bourguignonnes de 5 vins」（5 回使用のブルゴーニュ型 228 L 樽）、troglodytique（岩窟）のカーヴにて。その後 6 か月ステンレスタンク** | ✅ |
| 瓶詰め | **「jour « fleur »」に、terre による軽い濾過ののち** | ✅ |

⚠️🔴 **同じシートの英語版が 2 箇所で食い違う（`CDX-308`）。**
- FR「**Pressurage** lent et doux」 ⇔ EN「**Gentle cap punching**」（圧搾 ⇔ ピジャージュ。**別工程である**）。
- FR「en jour « **fleur** »」 ⇔ EN「on a "**fruit** day"」（ビオディナミ暦の**別の日**である）。
- ⇒ 🔴 **英語シートを一次値として使わない。FR を採る。**
⚠️ 2023-07 版と 2025-07 版の FR で **発酵容器の記述位置が動いている**（2023 は「発酵を樽で」、2025 は発酵の記述から樽が落ち、熟成節にのみ残る）。⇒ ❓ **「発酵そのものを樽で行うか」は確定しない。**

---

## Style

✅ **造り手が Chenin について書く語**（`claudenell.fr/les-vins/` #chenin）:
「Un vin frais et droit（フレッシュで真っ直ぐ）」「fruits blancs et jaunes（白い果実・黄色い果実）」「fleurs d'acacia（アカシアの花）」「côté beurré, légèrement toasté（バターのニュアンス、軽いトースト）」「acidité minérale dû au terroir（テロワール由来のミネラルな酸）」。
✅ 造り手自身の要約は **「Un vin angevin avec une identité bourguignonne」**（ブルゴーニュ的な個性を持つアンジュのワイン）。
✅ **供出温度: 11–14 °C（冷やして）**。
✅ **料理の相性（造り手が挙げるもの）**: バターでソテーしたホタテ（軽くヴァニラを効かせて）／生クリームとセップ茸のタリアテッレ／淡水魚とオーブンのサツマイモ／焼き茄子＋ライムのヨーグルトソース・コリアンダー・ザクロ。

⚠️ **これらはヴィンテージ非特定の記述である。**2022 年産固有のテイスティングノートは ✅ にも 🏢 にも存在しない。

---

## Important Cuvées

✅ **エステートのラインアップ（現行 5 キュヴェ、`claudenell.fr/les-vins/` ＋ boutique）**

| キュヴェ | 表示 | 品種 | ✅ 蔵出し価格（75 cl TTC・2026-08-09） |
|---|---|---|---|
| **Chenin** | **AOC Anjou** | Chenin Blanc | **45,50 €**（現行は **2023 年産のみ**） |
| Blanc de Noir | **Vin de France** | Cabernet Franc から造る白 | 43,50 €（2023） |
| Cabernet Franc | AOC Anjou | Cabernet Franc（4.5 ha の古木） | 31,50 €（2016–2022） |
| Violette | AOC Anjou | Cabernet Franc ＋ Cabernet Sauvignon | 33,00 €（2020–2022） |
| Grolleau | **IGP Val de Loire** | Grolleau（赤として仕立てる） | 35,50 €（2017–2022） |

### 🔴 本 OBP 行のワイン ——『'Clau de Nell,' Chenin Blanc』2022

🔍 **同定は一意である。**エステートが造る Chenin Blanc のワインは **`Chenin` ただ 1 つ**。もう 1 本の白 `Blanc de Noir` は **Cabernet Franc から造る白**であり、Chenin ではない。⇒ **メニューの「Chenin Blanc」は `Chenin`（AOC Anjou）を指す。物理ラベル確認タスクは不要。**

🔴 **2022 年産の実在と表示の証明**

| 出典 | 実測 | 層 |
|---|---|---|
| 🏢 Demeter France 会員ページ | **「Vin blanc AOP Anjou blanc "Chenin blanc" **2021 - 2022** - 2023」** | 🏢 |
| 📄 `web.archive.org/web/20251107095136id_/https://claudenell.fr/boutique/` | **「Chenin AOC Anjou … **2022** 75cl **Disponible** 45.50 €」**（同捕捉で 2021 も Disponible） | 📄 |
| ✅ ライブ boutique（2026-08-09） | Chenin AOC Anjou は **2023 のみ**。**2022 は売り切れ** | ✅ |

🔍 **価格の位置づけ**: 蔵出し **45,50 € TTC / 75 cl** に対し、OBP は **$255**。**通貨換算をせずに述べても、名目で約 5.6 倍**である。⚠️ **蔵出し 45,50 € は現在掲示されている 2023 年産の価格であり、2022 年産の当時の価格ではない**（📄 2025-11-07 捕捉でも 2022 は同じ 45,50 € と掲示されていたが、これは在庫末期の掲示価格である）。

🔴🔴 **アペラシオン表示はヴィンテージによって 3 通りある（`CDX-307`）——本書で最も事故を起こしやすい事実**

| 資料 | 日付 | Chenin の表示 |
|---|---|---|
| 📄 `uploads/2020/04/cdn-ft_chenin.pdf` | 2020-09-25 捕捉 | **`IGP Chenin`** |
| 📄 `uploads/2020/11/cdn-ts-chenin.pdf`（EN） | 2021-05-13 捕捉 | **`IGP Chenin`** |
| 📄 `uploads/2023/01/cdn-ft_chenin.pdf` | 2023-02-02 捕捉 | **`IGP Val de Loire`** |
| 📄 boutique | 2023-03-30 捕捉 | **`Chenin IGP Val de Loire`**（掲載ヴィンテージは 2016 / 2017 / 2018） |
| 📄 `uploads/2023/07/Fiche-technique_Chenin-CDN.pdf` | 2023-09-24 捕捉 | **`AOC Anjou`** |
| ✅ 同 URL ライブ | 2026-08-09 | **`AOC Anjou`**（md5 一致・不変） |
| 🏢 Demeter 会員ページ | 2026-08-09 | **IGP Val de Loire = 2017–2020 ／ AOP Anjou blanc = 2021–2023** |

🔍 **🏢 Demeter の製品リストが切替点を年単位で確定させる: 2020 年産までが IGP、2021 年産から AOP Anjou blanc。**
⇒ ✅🏢 **本 OBP 行の 2022 年産は `AOC Anjou`（AOP Anjou blanc）である。**
⇒ 🔴 **「Clau de Nell の Chenin は IGP Val de Loire」は、2020 年以前については正しく、2022 については誤りである。**

---

## Staff Notes

**核心 3 点（これだけ言えれば床に立てる）**
1. **ロワール、アンジュのドメーヌ Clau de Nell。**Angers と Saumur の間、Tuffalun（旧 Ambillou-Château）にある **12 ha 一枚地**。tuffeau（石灰岩）の上に粘土・砂・赤いシレックス。**このワインは AOC Anjou の Chenin Blanc、2022 年産。**
2. **有機認証（Ecocert、2016 年〜）とビオディナミ（Demeter 会員）。**Demeter の会員ページは 2022 年の Chenin を製品として列挙している。**畑は秋の培土・春の株間耕・自然草生、植物の煎液、ビオディナミ暦。収量は約 28 hl/ha、手摘み 12 kg カジェット。**
3. **造りは「アンジュのワインにブルゴーニュの個性」という蔵の言葉どおり。**全房でゆっくり穏やかに圧搾、低温デブルバージュ、**野生酵母で長く発酵、5 回使いのブルゴーニュ型 228 L 樽で澱とともに 12 か月、岩窟のカーヴで。そのあとステンレスで 6 か月。**白い果実と黄色い果実、アカシアの花、バターと軽いトースト、テロワール由来のミネラルな酸。**11–14 °C で。**

### ⚠️ 言ってはならないこと（must-not-say）

⚠️ ① 🔴🔴 **「Anne-Claude Leflaive が造っている」と絶対に言わない。**🏛 INSEE の死亡者ファイルで **2015-04-06 死去**（Talant、Côte-d'Or）。**このボトルは 2022 年産で、7 年後である。**メニューは生産者欄に人名を刷っているが、**造っているのは `SCE Clau de Nell`、gérant は Christian Jacques、régisseur は Sylvain Potin。**
⚠️ ② 🔴🔴 **「ドメーヌ・ルフレーヴのロワール版／セカンド／同じ蔵」と言わない。**🏛 **SIREN も住所も NAF も役員も、`Domaine Leflaive`（`778245316`）・`Domaines Leflaive`（`490715836`）・`Olivier Leflaive Frères`（`332160092`）・`Leflaive SAS`（`884378621`）のいずれとも一切重ならない。**言ってよいのは **「Bourgogne の Leflaive とは別の法人・別の産地」** まで。
⚠️ ③ **家族関係を語るなら「蔵自身がそう書いている」と添える。**✅ サイトは Anne-Claude Leflaive を Christian Jacques の妻、Marine / Charlotte / Claire を 3 人の娘と記す。🏛 登記で裏が取れるのは **「`JACQUES-LEFLAIVE` という複合姓の役員 3 名が、2023 年に閉鎖された別法人 `C L A C` に登記されていた」** ことまでで、**続柄そのものではない。**
⚠️ ④ 🔴 **「IGP ヴァル・ド・ロワールのシュナン」と言わない（このヴィンテージでは誤り）。**2020 年産まで IGP、**2021 年産から AOP Anjou blanc**。**このボトルは 2022 = AOC Anjou。**逆に「昔から AOC Anjou」も誤り。
⚠️ ⑤ **樹齢を言わない。**✅ 技術シートは **「Âge : 8 ans」** と書くが、**この数値は 2020-09-25 の版から 2026-08-09 のライブまで一度も更新されていない**（md5 でも本文でも確認）。**シートはヴィンテージ非記載であり、8 年がどの年の 8 年か決まらない。**✅ 別途「Chenin は 2012 年に 1.5 ha、2018 年にさらに 1.5 ha 植樹」とは言える。
⚠️ ⑥ **「シュナン 100%」と断定しない。**🏢 PNO 草案は AOC Anjou 白の accessoire（chardonnay B / sauvignon B）を **20% 以下**まで許す。✅ **造り手はセパージュ比率を公表していない。**言えるのは「AOC Anjou の白＝シュナン主体」まで。
⚠️ ⑦ **「ビオディナミ認証は◯年から」と言わない。**🏢 Demeter 会員ページに**認証開始日の印字が無い**。🏛 で日付が確定しているのは**有機（AB）の `datePremierEngagement` 2016-02-12** のみ。✅ 「2000 年からビオディナミ」は**前所有者の時代についての蔵の自称**である。
⚠️ ⑧ **英語の技術シートを引かない。**FR「pressurage（圧搾）」が EN で「cap punching（ピジャージュ）」に、FR「jour « fleur »（花の日）」が EN で「fruit day（果実の日）」になっている。**蔵自身の英訳が 2 箇所で本文と食い違う。**
⚠️ ⑨ **MLF・新樽比率・SO2・生産本数を聞かれたら「蔵は公表していない」。**✅ シートに記載が無い。**他キュヴェ（Cabernet Franc / Violette / Grolleau / Blanc de Noir）の仕様を Chenin に移さない。**
⚠️ ⑩ **蔵出し価格を口にするなら「現行は 2023 年産で 45,50 €」と年を付ける。**2022 年産は蔵元では完売しており、現在は掲示が無い。

---

## Akio's Insight

---

## Canonical Conflict

**なし。**

🔍 **canonical に本生産者のレコードが 1 件も存在しない（GAP）**ため、衝突しうる ID の組が構成されない。実測は本書冒頭のとおり——5 locus × 3 検索語すべて 0 件、散文 11 フィールドで `clau de nell` 0 件、`region == "Loire"` の 54 件にも含まれない。

🔒 **ただし、将来 canonical に登録する際の衝突条件を記録しておく（解決はしない）。**
- 🔴 **`Leflaive` を alias / 正規化キーに入れれば、`Domaine Leflaive` の canonical 7 レコード（`leflaive-macon-verze-2022` / `leflaive-puligny-2022` / `leflaive-clavoillon-2013` / `leflaive-batard-2021` / `leflaive-montrachet` / `leflaive-chevalier` / `leflaive-bienvenues-batard`）と即座に衝突する。**
- 🔴 **散文フィールドまで一致を広げれば、さらに `mortet-gevrey-mes-cinq-terroirs-2023` / `lafon-montrachet` / `lafon-perrieres` / `pierre-ronde-bourgogne-chard` / `sauzet-batard` / `auvenay-chevalier` など、`Domaine Leflaive` ですらないレコードが 8 件巻き込まれる（実測）。**
- 🔍 **推奨（実行しない）**: canonical の `producer` は **`Domaine Clau de Nell`**、`aliases` は **`Clau de Nell` / `SCE Clau de Nell`** のみ。**`Anne-Claude Leflaive` はメニュー印字として `source_producer_raw` 側にのみ保持し、`aliases` には入れない。**`appellation` は **ヴィンテージ依存**（≤2020: IGP Val de Loire ／ ≥2021: AOC Anjou）であるため、**生産者レベルではなくレコードレベルで持つ必要がある。**
- 🔍 **確信度**: 衝突条件の記述は **High**（実測）。推奨の採否は Akio / orchestrator の判断。

---

## Sources

**✅ 造り手の署名層（`claudenell.fr` — 経路 ①×2 ＋ 印字 SIRET 一致で真正性確認済）**
- `https://claudenell.fr/`（44,406 B）
- `https://claudenell.fr/le-domaine/`（67,177 B）— Histoire / Philosophie / L'équipe
- `https://claudenell.fr/les-vins/`（72,769 B）— 全 5 キュヴェの表示・記述・供出温度・料理
- `https://claudenell.fr/la-terre/`（48,280 B）— 12 ha・101 m・土壌・Bourguignon による土壌分析
- `https://claudenell.fr/boutique/`（68,395 B）— 蔵出し価格と在庫ヴィンテージ
- `https://claudenell.fr/contact/`（41,309 B）— 9 bis rue des Noyers / 役割と連絡先
- `https://claudenell.fr/mentions-legales-credits/`（51,981 B）— **`SCE Clau de Nell` / 資本金 5 000 € / Siret `50445115400018`** / 出版責任者 Claire Jacques-Leflaive / 制作 Culturevin
- `https://claudenell.fr/wp-content/uploads/2023/07/Fiche-technique_Chenin-CDN.pdf`（**610,770 B / md5 `89cc24d521f6e98e6eea2e26846b61c8`**）— **AOC Anjou** 表記の Chenin 技術シート
- `https://claudenell.fr/wp-content/uploads/2025/07/Fiche-technique_Chenin-CDN.pdf`（631,348 B）
- `https://claudenell.fr/robots.txt`（93 B / `text/plain`）

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: **1,154 URL / 2013-05-14 → 2026-04-18**（limit 8,000・打ち切りなし）
- `…/20251107095136id_/https://claudenell.fr/boutique/` — 🔴 **Chenin AOC Anjou 2022 「Disponible」45,50 €**
- `…/20230330114840id_/https://claudenell.fr/boutique/` — **Chenin IGP Val de Loire**（2016–2018）
- `…/20230924100717id_/…/2023/07/Fiche-technique_Chenin-CDN.pdf`（610,770 B・md5 ライブと一致）
- `…/20230202134445id_/…/2023/01/cdn-ft_chenin.pdf`（331,451 B）— **IGP Val de Loire**
- `…/20200925235602id_/…/2020/04/cdn-ft_chenin.pdf`（290,708 B・md5 `a0b942692fe79ccdaaaf4128e3adbf0e`）— **IGP Chenin**
- `…/20210513161008id_/…/2020/11/cdn-ts-chenin.pdf`（1,013,657 B）— **IGP Chenin**（EN）

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search?q=CLAU DE NELL` → **2 法人**（`504451154` 活動中・Tuffalun ／ `492074745` 閉鎖 2023-08-07・Gilly-lès-Cîteaux）
- 同 `?q=504451154` / `?q=492074745` / `?q=901647339` / `?q=408395309` / `?q=778245316` / `?q=490715836` / `?q=332160092` — dirigeants・siège・NAF・設立日
- 🔍 同 `?q=LEFLAIVE` → **`total_results` 116**（部分文字列マッチの危険性の実測）
- `deces.matchid.io/deces/api/v1/search?lastName=Leflaive&firstName=Anne-Claude` — **Anne-Claude Marie Jacqueline Leflaive / 1956-01-17 Neuilly-sur-Seine / 2015-04-06 Talant**（陽性対照 `Jacques Chirac` 生存確認済）
- `opendata.agencebio.org/api/gouv/operateurs/?siret=50445115400018` → **`nbTotal` 1 / numeroBio `145203`**（陰性対照 `?siret=99999999999999` → **0**）。🔍 **top-level `etatCertification` は `None`。値は `certificats[].etatCertification` = `ENGAGEE` にある**（brief の記述を再現・確認）
- ⚠️ 同 `?nom=CLAU%20DE%20NELL` → **`nbTotal` 2**。うち 1 件は **`CLAUDINE MONCLUS`（SIRET `84368989400015`）** ——🔴 **`nom` facet も部分文字列で誤爆する。`siret` で突合すること。**
- `extranet.inao.gouv.fr/fichier/3.1-CDC-Anjou-modifié.pdf`（464,317 B・`application/pdf`・PNO 2018-09-06）
- `extranet.inao.gouv.fr/fichier/3.1-CDC-Anjou-Cabernetd-Anjou-Roséd-Anjou-PNO.pdf`（507,901 B・`application/pdf`・PNO 2022-06-02）
- 🔍 陰性対照 `extranet.inao.gouv.fr/fichier/THIS-DOES-NOT-EXIST-42.pdf` → **200 / `text/html` / 6,902 B**
- Légifrance `JORFARTI000048982717` — 「Arrêté du 12 janvier 2024 homologuant le cahier des charges des AOC « Anjou », « Cabernet d'Anjou » et « Rosé d'Anjou »」第 2 条（2022-10-07 の arrêté を廃止）
- `rdap.nic.fr/domain/claudenell.fr` — registration **2012-12-06**、registrant **CULTURE VIN**（= 制作代理店）

**🏢 機関発行者**
- `certificat.ecocert.com/entreprise/0DB4F02B-346D-401C-AB39-F8EF0BD5F3C4`（41,291 B）— **CLAU DE NELL / 9 Bis Rue des Noyers - Ambillou-château 49700 Tuffalun**、EU 2018/848 認証、外部リンク → `claudenell.fr`
- `www.demeter.fr/adherents-sitemap.xml`（130,694 B・993 `<loc>`）— 会員の列挙（陽性対照 chapoutier 9 / pontet-canet 1 / huet 1）
- `www.demeter.fr/adherents/s-c-e-a-clau-de-nell/`（77,744 B）— **AOP Anjou blanc "Chenin blanc" 2021-2022-2023 ／ IGP Val de Loire "Chenin blanc" 2017-2020**、住所・電話
- 🔍 陰性対照 `www.demeter.fr/adherents/zzz-not-a-member-xyz/` → **404 / 72,078 B**
- `www.inao.gouv.fr/produit/cabernet-danjou-24323`（576,145 B）— CDC PDF への機関側リンク

**⚠️ 沈黙・不到達・報告できない不在**
- 🔴 **TTB COLA は本セッションでも閉じている。陽性対照 `BOLLINGER` が死んでいる**（`…publicSearchColasBasicProcess.do?action=search` ＋ `productOrFancifulName` ＋ `productNameSearchType=B` ＋ 15 年以内 → **200 / 39,361 B**、`Total Matching Records:` の出現 **0 回**）。🔍 **`CLAU DE NELL` = 39,364 B、`LEFLAIVE` = 39,360 B。size は語ごとに 1–4 B しか動かず判別子にならない**（brief の記述を再現）。⇒ 🔴 **COLA を根拠にした不在は一切報告しない。**
- 🔴 **INAO の homologué 版 CDC 本文は取得できなかった**（`show_texte` 404 / 製品ページ 403 / Légifrance は Cloudflare 403）。⇒ **法令条項として引用しない。**
- ⚠️ **2022 年産固有のテイスティングノート・分析値（アルコール度数・残糖・pH・総酸・生産本数）は ✅ にも 🏢 にも存在しない。**
- ⚠️ **`claudenell.com` / `clau-de-nell.com`（連絡先メールのドメイン）は本書では検証していない。**依拠した資料はすべて `claudenell.fr` 上のものである。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE ＋ 🏛 INSEE 死亡者ファイル ＋ ✅ mentions légales（SIRET バイト一致） | **100%** |
| Overview | ✅ ＋ 🏛 ＋ 🏢（2 機関） | **95%** |
| History | ✅ 詳述、🏛 が 2 点（2006 / 2008）で年月まで一致、他は ✅ のみと明示 | **80%** |
| Location | ✅ 詳述 ＋ 🏛 INSEE commune ／ ⚠️ CDC は PNO 草案どまり | **85%** |
| Farming | 🏛 Agence Bio（日付確定・ヴィンテージ照合済）＋ 🏢 Demeter（2022 を明示列挙）＋ ✅ 実務詳述 | **95%** |
| Winemaking | ✅ 全工程 ＋ 📄 md5 で 2022 適用可を証明 ／ ⚠️ EN 版と 2 箇所齟齬・MLF 等は非公表 | **85%** |
| Style | ✅ 造り手の語 ／ ⚠️ ヴィンテージ非特定 | **75%** |
| Important Cuvées | ✅ 全 5 キュヴェ ＋ 蔵出し価格 ＋ 🏢📄 で 2022 の実在と表示を二重確認 | **95%** |
| Staff Notes | ⚠️ must-not-say 10 項（うち 3 項は 🏛 で反証済み） | **100%** |
| Canonical Conflict | 🔍 5 locus ＋ 散文 11 フィールドの自前走査 | **100%** |
| **総合** | | **🔴 91%** |

reached_70: YES

**帯**: **High**。✅ 一次層が厚く（サイト 7 頁 ＋ 技術シート 2 世代）、🏛 が独立に 4 系統（SIRENE / INSEE 死亡者ファイル / Agence Bio / INAO）、🏢 が 2 系統（Ecocert / Demeter）、📄 が 1,154 URL。**ドメイン真正性は経路 ① が 2 本独立に閉じ、さらに印字 SIRET が登記とバイト一致した（経路 ③ は単独では偽陰性を出した）。**
**天井の理由**: ① INAO の施行版 CDC が取得できず、appellation 規則を法令として引用できない。② TTB COLA が閉鎖中で米国輸入登録の照合ができない。③ 2022 年産固有の分析値・生産本数が非公表。

---

## Open Questions

1. ❓ **`SCE CLAU DE NELL`（🏛）と `SCEA CLAU DE NELL`（🏢 Demeter）の法的形態の食い違い。**住所・電話は一致するため同一主体とみなしたが、**Demeter 側の表記が古い／誤りである可能性**を排除していない。
2. ❓ **Demeter 認証の開始日と有効期間。**会員ページに印字が無い。**2022 年産が製品リストに載っていること以上のことは言えない。**
3. ❓ **IGP → AOP Anjou blanc への切替（2021 年産から）の理由と、AOC 申請・認可の日付。**✅ 造り手も 🏢 も理由を述べていない。
4. ❓ **Chenin のセパージュ比率（chardonnay / sauvignon の accessoire を使っているか）。**✅ 非公表。
5. ❓ **2022 年産の発酵容器。**2023-07 版シートは「樽で発酵」と読め、2025-07 版はその記述を落としている。**どちらが 2022 年産の実務か確定しない。**
6. ❓ **`HOLDING PHENIX`（SIREN `901647339`・2021-07-05 設立・Gilly-lès-Cîteaux）が `SCE CLAU DE NELL` の associé になった日付と持分。**🏛 は現在の associé であることしか述べない。**2022 年時点で既に associé だったかは未確認。**
7. ❓ **`C L A C`（SIREN `492074745`）の 2023-08-07 閉鎖が、エステートの輸出・流通経路に与えた影響。**🏛 は閉鎖の事実のみ。**この行の $255 という米国価格の経路とは無関係と断定できない。**
8. ❓ **INAO の施行版 CDC（arrêté du 12 janvier 2024、および 2022 年収穫時に有効だった arrêté du 7 octobre 2022）の本文。**3 経路とも不到達。
9. ❓ **メニューが生産者欄に `Anne-Claude Leflaive` を刷った出所。**✅ 蔵の資料・🏢 機関の資料のいずれも生産者を `Clau de Nell` / `SCE Clau de Nell` / `SCEA Clau de Nell` と表記し、**人名を生産者名として使っている一次資料は 0 件。**⇒ 🔴 **メニュー側が誤っている可能性が高いが、輸入業者のラベル表記を確認していないため断定しない。物理ラベル確認タスクを推奨。**
