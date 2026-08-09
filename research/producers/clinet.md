# Clinet (Château Clinet)

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 レコード）に本生産者のレコードは実測 0 件。**
> 5 locus（`producer` / `classification` / `subregion` / `name` / `id`）すべてで `clinet` の部分一致は **0 件**。全フィールド全文字列走査では **2 hit**、いずれも **1 レコード `bordeaux-vintage-1986-guide` の `obp_note` / `obp_note_en`**（当該レコード自身の `producer` は **`"Bordeaux"`**＝ヴィンテージ参照レコードであり、生産者レコードではない）。
> 🔴 **したがってこれは matcher の取り落としではなく、canonical 側の GAP である。**ただし判定は intake の `proposed_canonical_producer: null` に依拠していない（同フィールドはパイプラインの主張であって証拠ではない）——上記は本書自身の走査である。
> 🔍 **locus の PRESENCE を先に実測した**（0 が欠損由来でないことを保証するため）: `producer` 928/928・`subregion` 928/928・`name` 928/928・`id` 928/928・**`classification` 856/928**。**`classification` だけは 72 件で不在であり、この locus の 0 は単独では弱い。**他 4 locus は全件在るので、GAP 判定は成立する。
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。
> ⚠️ **prose field の hit を自動的に偽と見なしてはいない**（`CDX-218` の訂正に従う）。上記 2 hit は hit レコード自身の `producer` を読んで判定した。**なお当該 prose は Pomerol の並びに `Clinet` と `l'Eglise-Clinet` を隣接して列挙しており、THÉSEUS 内部にも既に混同軸が存在することの証拠である。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`chateauclinet.com`／`shop-clinet.com`。両者とも刷る SIRET が SIRENE と一致・下記手順 0-b） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・INAO/BO-AGRI 公示 cahier des charges・Légifrance・Agence Bio opendata・TTB COLA） ／ `🏢` 機関発行者 ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:28020a9223` | `FRANCE \| RED > BORDEAUX` | `"Clinet"` ／ `"Pomerol"` | 2017 | $380 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **intake の `evidence` は「canonical 384 生産者に一致・別名・近似いずれも無し」と刷るが、`384` は実測 383 である**（`CDX-69`）。**結論の向き（不一致）は本書の独立走査で支持されるが、evidence の数値は引用しない。**
> 🔍 `confidence 0.0` は `vintage_state != exact` による AND-gate 崩落を含むため、それ自体は情報を持たない。本行は `producer_state` も `cuvee_state` も `unresolved` であり、崩落の有無に関わらず未解決である。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`prefix` + `/*` は使わない）**
>
> `https://web.archive.org/cdx/search/cdx?url=<domain>&matchType=domain&output=json&fl=timestamp,original,statuscode,digest&collapse=urlkey&limit=50000`
>
> | ドメイン | ユニーク URL | 日付幅 | 備考 |
> |---|---|---|---|
> | `chateauclinet.com` | **579** | **2001-02-24 → 2025-11-11** | 🔴 `limit=50000` に対し 579 ＝ **limit 値ではないので truncation ではない**（`CDX-208`） |
> | `shop-clinet.com` | **2** | 2025-02-21 のみ | 事実上未捕捉 |
> | `byclinet.com` | **0** | — | 捕捉なし |
>
> **`chateauclinet.com` の内訳**
>
> | 項目 | 実測 |
> |---|---|
> | ステータス | 200:514 / 404:59 / 301:4 / 302:2 |
> | ホスト | `www.chateauclinet.com` 482 ／ `…:80` 70 ／ `chateauclinet.com` 20 ／ `…:80` 2 ／ 破損ホスト文字列 5 |
> | 年別 | 2001:3 2004:1 2005:1 2007:6 2008:1 2011:4 2013:14 2014:42 2015:153 2016:10 **2017:35 2018:47** 2019:146 2020:3 2021:1 2022:3 2023:14 2024:46 2025:49 |
> | PDF | 6 |
> | 🔴 **OBP のヴィンテージ（2017）を挟む捕捉** | **有り**（2017:35・2018:47） |
> | 🔴 **ドメイン乗っ取り／ドロップ窓の検査**（`CDX-221` 系の警告に従う） | ⚠️ **RDAP の `registration` は 2004-08-30 だが CDX の最古捕捉は 2001-02-24 で、RDAP より 3 年半古い。**そこで最古捕捉を実読した: 📄 `2001-02-24` の本文は **`Château Clinet  Under Construction … Email info@chateauclinet.com`**（`Clinet` 2 回・`Pomerol` 0 回、2,031 B）＝ **同一の造り手であり、無関係な第三者テナントではない。**2004・2005 にも捕捉があり、登録日を跨ぐゼロ捕捉窓は無い。**乗っ取り型（機関リンクが失効ドメインを指し続ける型）ではない。** |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ⚠️ `https://www.chateauclinet.com/robots.txt` は **HTTP 404 / `text/html` / 3,541 B**（本文は `<title>404</title>` の自前エラーページ）。**本文に `User-agent:` は現れない**ので `CDX-156` の型（SPA 殻を `robots.txt` として掴む）ではなく、**単に robots.txt が存在しない**。よって**取得を制限する規範は無い。**
> ⚠️ **ただし ✅ `mentions-legales` §4 は再利用側を制限する**——利用は個人的・私的な範囲に限られ、集団的／業務的利用と電子的頒布は禁じる旨を定める。**これは「取得」ではなく「再利用」の制限**であり、本書は複製せず、出典を明示した短い引用にとどめた。**辞退した URL は 0 本、失われた被覆は 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性——「文字列がそれらしい」では採らない**
>
> 許された 3 経路のうち **③（刷られた SIRET／TVA と登記の一致）が 2 ドメインで独立に閉じた。**
>
> | 経路 | 実測 |
> |---|---|
> | ③ 🏛 **`chateauclinet.com`** | ✅ `mentions-legales`: **「Groupe Clinet, société à responsabilité limitée au capital de 8 156 552 €, immatriculée au RCS à Libourne sous le numéro B 450 300 884. - Numéro SIRET 45030088400035 - N° TVA intracommunautaire : FR57450300884」**。🏛 `recherche-entreprises`: **SIREN `450300884` = `GROUPE CLINET`、siège SIRET `45030088400035`。刷られた SIRET は SIRENE とバイト同一**、かつ **TVA `FR57450300884` の下 9 桁 = SIREN**。二重に一致。 |
> | ③ 🏛 **`shop-clinet.com`** | ✅ CGU: **「Editeur SARL GROUPE CLINET … Siret 45030088400035 - 4 Chemin de Bourgneuf - 33500 - Pomerol」**。**同一 SIRET**、かつ**住所も SIRENE の siège（`4 CHEMIN DE BOURGNEUF 33500 POMEROL`）と一致。** |
> | ① 機関の外部リンク | ❓ 本書では機関側リンクを閉じていない。③ が 2 ドメインで独立に閉じたため、① に依拠していない。 |
> | RDAP 併走（`CDX-93`） | 🏛 `chateauclinet.com`: registration **2004-08-30**、expiration 2026-08-30、状態 `clientDeleteProhibited` / `clientTransferProhibited`。登録者は redact され **registrar entity のみ**——**したがって RDAP 単独では真正性を閉じられず、閉じたのは刷られた SIRET の側である**（`CDX-185` の鏡像側）。`shop-clinet.com`: registration **2024-10-23**（＝ 2017 ヴィンテージより後発。本書は同ドメインを 2017 の事実の典拠には使っていない）。 |
>
> 🔴 **重要な帰結（混同軸そのもの）: 両ドメインを刷っているのは `SARL GROUPE CLINET`（NAF `46.34Z` ＝飲料卸／négoce）であって、ブドウ栽培主体の `CHATEAU CLINET`（SIREN `333633311`, NAF `01.21Z`）ではない。**§Identity で両者を列挙する。**本書はどちらが「造り手」かを選ばない。**
>
> ⚠️ **2 つの ✅ 署名層が住所で食い違う。**`chateauclinet.com` の `mentions-legales` は `Groupe Clinet` の siège social を **「16, Chemin de Feytit, 33500 POMEROL」**と刷るが、🏛 SIRENE の `GROUPE CLINET` siège は **`4 CHEMIN DE BOURGNEUF`**、`CHATEAU CLINET` siège は **`16 CHE CHATEAU CLINET`** である。**刷られた住所はいずれの登記 siège とも一致しない**（`shop-clinet.com` の側は一致する）。**SIRET が一致している以上、真正性は揺らがないが、住所の一文は引用しないこと。**

---

## Identity

**Canonical Name（提案）**: `Château Clinet`
**OBP 印字**: `Clinet`（裸の château 名）

🔴 **`Clinet` は裸の château 名であり、Pomerol（33500）には `Clinet` を含む登記主体が複数ある。**🏛 `recherche-entreprises`（`q=chateau clinet` → `total_results` 9、`q=clinet` → 90。`code_postal=33500` facet は実在を確認済み: 9 → 8 に絞り、`code_postal=99999` は `total_results` を返さない）で列挙し、**軸を明示して除外した**。

| SIREN | raison sociale | 状態 | NAF | siège | 判定 |
|---|---|---|---|---|---|
| `333633311` | **CHATEAU CLINET** | A（1985-07-01 設立、5 établissements／うち開設 3） | `01.21Z` 栽培 | `16 CHE CHATEAU CLINET 33500 POMEROL` | 🔴 **本行の栽培主体候補。**dirigeants: **LABORDE JEAN-LOUIS**（gérant et associé indéfiniment responsable）／**LABORDE RONAN JOSSELIN**（gérant）／**GROUPE CLINET**（associé indéfiniment responsable） |
| `450300884` | **GROUPE CLINET** | A（2003-07-01 設立、3 établissements／開設 1） | `46.34Z` 飲料卸 | `4 CHEMIN DE BOURGNEUF 33500 POMEROL` | 🔴 **2 つの公式ドメインを刷っている主体。**dirigeants: LABORDE JEAN-LOUIS／LABORDE RONAN JOSSELIN（**同一 gérant**） |
| `398897546` | SCEA CHATEAU L'EGLISE CLINET | A（1994-10-19） | `01.21Z` | `CHATEAU L'EGLISE CLINET 33500 POMEROL` | ❌ **除外軸＝人的支配。**dirigeants は全員 **DURANTOU** 家。Laborde と交わらない。**別 château（Château L'Église-Clinet）。** |
| `326232766` | GFA L EGLISE CLINET | A（1982-11-01） | `68.20B` 不動産 | `CHAT L EGLISE CLINET 33500 POMEROL` | ❌ 同上（DURANTOU 家）。⚠️ **`DURANTOU FRANCOIS` が `Liquidateur` として登記されている**が、本行とは無関係 |
| `414359885` | GFA FEYTIT-CLINET | A（1997-10-21） | `68.20B` | `DOM DU CHATEAU FEYMT CLINET 33500 POMEROL` | ❌ **除外軸＝人的支配。**gérant は **CHASSEUIL MICHEL JACK**。**別 château（Château Feytit-Clinet）。** |
| `421824608` | SOCIETE FINANCIERE DU CHATEAU CLINET | **C（廃止）** | `64.20Z` 持株 | `29 CRS GEORGES CLEMENCEAU 33000 BORDEAUX` | ❌ 除外軸＝**状態と所在**。ボルドー市内の持株会社で état `C`。⚠️ **état は `C` だが `date_cessation` は `None`**——閉鎖 2 フィールドが揃わない既知の型 |

⚠️ **NAF だけでは除外していない。**`GROUPE CLINET` は `46.34Z`（飲料卸）だが、これを理由に「造り手ではない」とは判定していない（`46.34Z` の主体がワイナリー本体であった実測例があるため）。**除外はすべて「dirigeant が別家系」「état が廃止」の軸で行った。**

🔴 **同一住所に集まる同一 gérant の主体群（列挙するが、選ばない）。**🏛 `4 CHEMIN DE BOURGNEUF 33500 POMEROL` には **`GROUPE CLINET`(46.34Z)**・**`COMPAGNIE FINANCIERE DES GRANDS VINS DE TOKAJ SA (CFGVT)`(46.34Z)**・**`JLL PARTICIPATIONS`(64.30Z)** の 3 主体が同居する。**`CFGVT` はハンガリー Tokaj の Pajzos を指し、実際に ✅ 自社 e-boutique は `Pajzos` 各種を併売している**——すなわちこれは Pomerol 単体ではなく**グループである。**
🔍 さらに `SCEA PETIT LECUYER`（SIREN `479518326`, `01.21Z`, `16 CHEMIN DE FEYTIT 33500 POMEROL`）が存在し、**✅ e-boutique が売る `Château Lecuyer`（Pomerol）と符合する。**⚠️ **`chateauclinet.com` が刷る「16, Chemin de Feytit」はこの主体の登記住所と同じ通りである。**❓ 本書はこの符合を「同一グループ」と断定しない（🏛 登記上の資本関係を確認していない）。

**Aliases（実測されたもののみ）**
- ✅ `Château Clinet`（e-boutique 商品名・サイト表題）
- ✅ `Clinet`（✅ `L'Expérience` 頁は `Clinet` 単独を反復使用する。**OBP の裸文字列はこの造り手自身の用法と整合する**）
- 🏛 `CHATEAU CLINET`（SIRENE raison sociale）
- ⚠️ **`Groupe Clinet` は法人名であって銘柄名ではない。**メニュー・canonical のいずれでも別名として扱ってはならない。

🔴 **混同してはならない別生産者（すべて Pomerol・すべて登記で別主体）**: **Château L'Église-Clinet**（Durantou）／**Château Feytit-Clinet**（Chasseuil）／**Clos L'Église**。🔍 THÉSEUS の canonical prose（`bordeaux-vintage-1986-guide`）も `Clinet` と `l'Eglise-Clinet` を**同一行に並べて**列挙している。

---

## Overview

✅ Château Clinet は Pomerol の台地上（plateau）に位置する赤ワイン専業の所有地で、造り手自身は **11.5 ha・メルロー 75%／カベルネ・ソーヴィニヨン 25%・樹齢平均 40 年**と記す。✅ 同家は「**少なくとも 1595 年から Clinet の名を持つ**」畑に連なる所有地であるとし、Pomerol の教会前にある **1934 年植樹のメルロー区画「Grand Vigne」**を挙げる。🏛 登記上、栽培主体は `CHATEAU CLINET`（SIREN 333633311, NAF 01.21Z）、販売・情報発信主体は `GROUPE CLINET`（SIREN 450300884, NAF 46.34Z）であり、**両者は同一の gérant（Jean-Louis Laborde／Ronan Laborde）を戴く。**✅ Ronan Laborde は **2004 年に Château Clinet の指揮を執り**、所有は **1999 年以来の家族所有**と記される。⚠️ **Pomerol には公的な格付けが存在しない**——🏛 在職 cahier des charges にも homologation 法令にも crus の classement 条項は無い（§Staff Notes 必読）。

---

## History

- ✅ 畑は「**少なくとも 1595 年から Clinet の名を帯びている**」と造り手自身が記す。❓ **一次史料（登記・裁判記録等）を本書は確認していない**ので、これは造り手の署名層の主張として保持する。
- ✅ **1999 年以来の家族所有**（`propriété familiale depuis 1999`）。🏛 これと整合して、`SOCIETE FINANCIERE DU CHATEAU CLINET`（持株、`64.20Z`）が **1999-02-01 に設立**されている（現在は état `C`）。🔍 **設立年が取得年と一致するのは強い符合だが、資本の実体を確認していないので「取得スキーム」と断定しない。**
- ✅ **2004 年、Ronan Laborde が指揮を執る。**以後、✅ 造り手自身が挙げる変化は 4 点——**改植（replantation）／環境配慮型の栽培方式の展開／新しい生産施設の建設／ワイン流通の再編。**
- 🏛 `GROUPE CLINET`（négoce, `46.34Z`）の設立は **2003-07-01**、`CHATEAU CLINET` の設立は **1985-07-01**。🔍 **「流通の再編」は登記上、2003 年の négoce 設立とその後の直販体制に対応する。**
- 🏛 `shop-clinet.com` の登録は **2024-10-23**（RDAP）。🔍 直販 e-boutique 自体は近年の層である。

---

## Location

- 🏛 **AOC Pomerol**、Gironde 県。在職 cahier des charges（下記）の地理的範囲は **Pomerol 全域＋ Libourne の一部（1928-12-29 ボルドー民事裁判所判決による区域。北は Barbanne 川、東は Pomerol 市境、南は Tailhas の小川、西は県道 910 号ほか）＋ Lalande-de-Pomerol の annexe 1 記載の 1 区画**。⚠️ **その Lalande-de-Pomerol の区画は、homologation 時点の経営体から売買・譲渡・交換で切り離されると Pomerol の権利を失う。**
- 🏛 区画範囲（aire parcellaire）は **1936-09-13 および 2000-02-03/04 の全国委員会承認**による。
- ✅ 造り手は所在を **Pomerol の台地上（plateau）の高み**、赤い鎧戸と揃いのバラで見分けられる控えめな建物、と記す。✅ 連絡先住所は **16, Chemin de Feytit, 33500 POMEROL**。⚠️ **この住所は 🏛 SIRENE のどの Clinet 系 siège とも一致しない**（手順 0-b 参照）——**住所は口頭で言わない。**
- ✅ 土壌は **砂・粘土・グラーヴの均衡**と記される。📄 2014 年版はより具体的に「**深い粘土の下層土をグラーヴが覆う**」「**根は 2〜3 m に達する**」と記していた。

---

## Farming

- ✅ **11.5 ha。メルロー 75% ／ カベルネ・ソーヴィニヨン 25%。樹齢平均 40 年。**（現行サイト、2026 実測）
- 🔴⚠️ **造り手自身の 2 つの層が encépagement で矛盾する。**📄 Archive 2014-12-28 の `our-vineyard` は **「メルロー 90%／カベルネ・ソーヴィニヨン 9%／カベルネ・フラン 1%」・樹齢平均 40 年**と記す。✅ 現行サイトは **75%／25%・カベルネ・フラン記載なし・樹齢平均 40 年**。**同一ドメインの署名層どうしの矛盾であり、第三者の誤りではない。**
  🔴 **2017 ヴィンテージにとっての帰結: どちらの比率も 2017 のものとして名指せない。**2014 の記述は 2017 より前、現行の記述は 2017 より後である。**セパージュ比率は口頭で言わない**（§Staff Notes）。🔍 なお ✅ 現行の 75/25 は **カベルネ・フランを含まない**点で 📄 2014 の 90/9/1 と質的にも異なる。
- ✅ **1934 年植樹のメルロー区画「Grand Vigne」**（Pomerol の教会前）が造り手により名指しされている。これは両層で矛盾しない。
- 🔴 **有機・ビオディナミの認証は無い。**🏛 Agence Bio opendata: `?siret=33363331100027` → `nbTotal 0`、`?siret=45030088400035` → `nbTotal 0`、`?nom=clinet` → `nbTotal 0`。
  ✅ **陽性対照（同一 session）**: `?nom=leflaive` → 4、`?nom=pontet-canet` → 1、`?nom=chapoutier` → 19、`?nom=huet` → 48。
  ✅ **`siret` facet の実在証明**（0 が facet 不在の産物でないことの担保）: `?siret=33515866300013`（Agence Bio が返した CHATEAU PONTET-CANET 自身の siret）→ **`nbTotal 1`**。**facet は実在し、絞る。**
  ✅ **陰性対照**: `?siret=99999999999999` → `nbTotal 0`。
  ⚠️ `recherche-entreprises` の `est_bio` は 6 主体すべて `false` だが、**本書はこれを不在の証拠として使っていない**（`est_bio` は現行認証のみを追う）。**根拠は陽性対照と facet 実在証明を通した Agence Bio 側の 0 である。**
  ⚠️ **siège drift の可能性は残る。**Agence Bio を**現行 siège SIRET のみ**で叩くと旧 siège 下の認証を取り落とす既知の型がある。本書は 2 主体の siège SIRET に加え `?nom=` でも 0 を得ているが、**過去の別 SIRET 下の認証を排除しきってはいない**（§Open Questions）。
- ⚠️ **造り手の環境に関する記述は、認証名を一つも挙げない。**✅ 現行サイトは「生態系の保護」「自然と共存する」「介入より共存」「痕跡を残さない」等の散文で語り、📄 2014 年版も見出しは `AN ECO-FRIENDLY APPROACH` だが**認証への言及は無い。**✅ `L'Histoire` が挙げる具体語は **`développement de conduites écoresponsables`（環境配慮型の栽培方式の展開）**のみ。**これは認証ではない。**

---

## Winemaking

すべて ✅ 現行サイト `L'Histoire`（造り手の署名層）。**2017 特定ではなく、現行の記述である。**

- **手選果**。除梗・破砕前に手作業で選別する旨を記す。
- **重力式・地下の cuvier**。厚い石壁の**埋設された醸造室**で、重力による移送を優先する。**円錐形の容器**で果粒を各槽へ穏やかに運ぶ。
- **区画別発酵**。ステンレスの**小容量サーモ管理槽**で区画ごとに分離して発酵。**樽熟成中も分離を維持し、最終アッサンブラージュで初めて合流させる。**
- **熟成は平均約 16 か月、フレンチオーク樽。**複数のトヌリエ・複数の森・複数のチョーフ（焼き）・複数のサイズを使い分ける。⚠️ **新樽比率は造り手が公表していない**（deferrable）。
- **圧搾**は「差別化抽出を制御する最新のプレス」、樽には**膨張式のボンド**で密閉。
- ⚠️ **MLF・酵母・バトナージュ・SO2 についての記述は無い。**（deferrable、かつ `Unknown`）

---

## Style

- ✅ 造り手自身は Clinet を **`Rouge`（赤）**という一語に集約し、`éclat`（輝き）・`puissance`（力）・`intensité`・`harmonie` を自称する。⚠️ **これはブランド散文であって官能記述ではない。**
- 📄 造り手による唯一の具体的な官能記述は **2016 ヴィンテージ**のもの: 深いルビー、ブラックベリー・プラム・グリオットチェリーに軽い焙煎香、**力強くも極めて柔らかい口当たり**。⚠️ **これは 2016 の記述であり、2017 に転用してはならない。**
- 🏛 構造的に確かなこと: **Pomerol は赤の静止ワインのみ**（cahier des charges I〜III）。認められる品種は **cabernet franc N・cabernet-sauvignon N・cot N（malbec / pressac）・merlot N・petit verdot N** の 5 種。

---

## Important Cuvées

🔴 **OBP 行 `Clinet / Pomerol / 2017 / $380` は、メニュー情報だけではグラン・ヴァンに固定できない。**理由は 2 つあり、両方とも実測である。

**① Bordeaux ブロックの構造的欠落（本書で自ら再検証した）**
🔍 704 行のうち `source_section` に `BORDEAUX` を含む行は **69 行**。**その 69/69 すべてで `_parts.label` が `null`。**全 704 行での `label` が `null` の行は **292 行**（41.5%）。**すなわち Bordeaux ブロックは 100% がキュヴェ名を持たず、全体平均より際立って欠落している。**Bordeaux 行は他セクションがキュヴェを刷る位置に**アペラシオンを刷る**（本行の `_parts.appellation_display` = `Pomerol`、`printed_rest` = `Pomerol`）。
⚠️ **これは「Batch 12 でそう決まっているから」ではなく、上の 69/69 と 292/704 を本書が自分で数えた結果である。**

**② この造り手は 2017 年当時、同じ Pomerol AOC で複数の銘柄を出していた**
✅ 造り手自身の e-boutique（`shop-clinet.com`、editeur = GROUPE CLINET、SIRET 一致）の全レンジ実測:

| 銘柄 | AOC | 蔵出し価格（2026-08-09 実測） | 位置づけ |
|---|---|---|---|
| **Château Clinet** | POMEROL | 126,00 € | グラン・ヴァン |
| **Fleur de Clinet** | POMEROL | 42,00 € | 🔴 **セカンド** |
| **Château Lecuyer** | POMEROL | 53,00 € | 別 château（🏛 `SCEA PETIT LECUYER` と符合） |
| **By Clinet** | POMEROL | 32,00 € | ❓ 位置づけの造り手記述を得られず |
| **Ronan by Clinet** ／ Blanc ／ Rosé | BORDEAUX 他 | 10,90 / 9,90 / 9,90 € | AOC Bordeaux。**Pomerol ではない** |
| Pajzos（La Bulle Brut／Hárslevelű／5 Puttonyos 他） | TOKAJ | 15,50 € 〜 | ハンガリー。🏛 `CFGVT` と符合 |

🔴 **セカンドの名は `Fleur de Clinet` であり、造り手自身が明言している。**✅ 商品頁本文: **「Second Vin de la propriété, depuis le millésime 2016」**——**アッサンブラージュ 95% メルロー／5% カベルネ・ソーヴィニヨン**、グラン・ヴァンと同じ栽培・醸造・熟成の手当てを受けるが、より早く開くと記す。
🔴🔴 **「depuis le millésime 2016」＝ 2017 ヴィンテージの時点でセカンドは既に存在した。**したがって **2017 は分離不能性が現に成立している年である。**

⚠️ **ただし「2016 に生まれた」わけではない。**📄 Archive 2014-12-28 の同ドメインのナビは既に **`Our wines: Château Clinet Pomerol / Fleur de Clinet Pomerol / Ronan by Clinet`** を並べており、🏛 TTB COLA にも **2011-04-26 以降の `FLEUR DE CLINET` 承認**が連続して存在する。🔍 **したがって造り手の「depuis le millésime 2016」は「2016 年産から**正式に**当該所有地のセカンド・ヴァンと位置づけた」と読むのが実測に整合する。銘柄自体は 2011 年には既に米国流通していた。**⚠️ この読みは推論であり、造り手はそう書いていない（§Open Questions）。

**③ 名前が THÉSEUS の両層に現れるかの実測（ブリーフ指定）**
🔍 **OBP 704 行**: `fleur de clinet` **0 行**／`eglise` **0 行**／`ronan` **0 行**／`clinet` **1 行**（本行のみ）／`pomerol` **3 行**（本行・`Evangile` 2018 $1320・`La Conseillante` 2017 $875）。
🔍 **canonical 928 レコード**: `Fleur de Clinet` **0 件**（`clinet` 全文字列 hit は前掲の 1 レコード 2 フィールドのみ）。
🔴 **結論: セカンドの名は THÉSEUS のどちらの層にも一切存在しない。**したがって「メニューに両方載っているから区別されている」という反証経路も無い。

**④ 米国流通の実測（TTB COLA）** — 🏛 陽性対照を通した上での計測。
✅ **対照（同 session）**: `BOLLINGER` → B=**290** / F=**3** / E=**293**。**COLA は生存。**⚠️ 3 型が相互に非包含であることも再現した。

| 文字列 | B | F | E |
|---|---|---|---|
| `CLINET` | 10 | 1 | **11** |
| `CHATEAU CLINET` | 189 | 1 | **190** |
| `FLEUR DE CLINET` | 27 | (count 行なし) | **27** |
| `RONAN BY CLINET` | 37 | (count 行なし) | **37** |
| `LECUYER` | (count 行なし) | (count 行なし) | (count 行なし) |

⚠️ **長い文字列は絞らない**が再現した（`CLINET` 11 → `CHATEAU CLINET` 190）。⚠️ `LECUYER` の 3 型すべてと `FLEUR…/F`・`RONAN…/F` は **12,548 B の count 行なし応答**（既知の沈黙形の一つ）——**0 とは記録しない。**
🔴 **`FLEUR DE CLINET` は 2011-04-26 から 2019 年まで少なくとも 20 件の COLA が実在し、うち 6 件が 2018 年承認**（IL / NY / OH / MO / TX / CA / DC / FL / MA 等、多数の輸入者）。**すなわち 2017 ヴィンテージ期のセカンドは米国で現に流通している。**→ **物理ラベル確認タスクの根拠。**

**⑤ 起こすべきタスク（`D-2026-08-06-04` に従い、これは完了を阻まない）**
🔴 **物理ラベル確認タスク: 店頭在庫の `Clinet / Pomerol / 2017` のボトルを実見し、ラベル表記が `Château Clinet` か `Fleur de Clinet` か（あるいは `Château Lecuyer` / `By Clinet` か）を確定する。**
🔍 **価格による示唆（採用しない）**: 蔵出しで 126 € 対 42 € の 3 倍差があり、OBP は $380。🔍 **これはグラン・ヴァンに整合的だが、レストラン係数・熟成・入荷経路を跨いだ推論であって根拠にならない。本書は結論に用いない。**❓
⚠️ **`D-2026-08-06-04` により、分離不能であること自体は被覆を阻まない。**ソムリエは「Pomerol の Clinet」として、下記 Staff Notes の範囲で嘘なく語れる。

---

## Staff Notes

**core 3**

1. **場所と規模**: Pomerol の台地の上。✅ 造り手の記述で **11.5 ha**、樹齢平均 40 年、Pomerol の教会前に **1934 年植樹のメルロー区画「Grand Vigne」**を持つ。🏛 Pomerol は**赤の静止ワインのみ**の AOC。
2. **人と所有**: ✅ **1999 年以来の Laborde 家所有**、**2004 年から Ronan Laborde が指揮**。🏛 登記上は栽培主体 `CHATEAU CLINET`（SIREN 333633311）と販売主体 `GROUPE CLINET`（SIREN 450300884）に分かれ、**同じ 2 名の gérant（Jean-Louis / Ronan Laborde）**が両方を戴く。同グループは Pomerol で **Fleur de Clinet・Château Lecuyer・By Clinet**、AOC Bordeaux で **Ronan by Clinet**、ハンガリー Tokaj で **Pajzos** も扱う。
3. **造り**: ✅ **区画別に小容量ステンレス槽で発酵し、樽熟成中も分離を保ち、最後にだけアッサンブラージュする。**熟成は**平均約 16 か月・フレンチオーク**、複数トヌリエ／森／チョーフ／サイズの使い分け。醸造室は**地下・重力式**。

---

### ⚠️ 必ず言ってはいけないこと（must-not-say）

1. 🔴🔴 **「Pomerol の格付けで〜」と言わない。Pomerol に公的な格付けは存在しない。**
   🏛 在職の cahier des charges（décret n° 2011-1613 du 22 novembre 2011, JORF du 24 novembre 2011）**Pomerol 節を単独に切り出して走査したところ、`classement` 系の語は 3 回だけ現れ、3 回とも `déclassement`（格下げ申告手続）である。crus の classement 条項は存在しない。**🏛 これを homologate した **arrêté du 12 octobre 2021（JORF n°0245 du 20 octobre 2021）**も同様に crus の classement を定めない（同 arrêté 第 2 条が 2011 年 décret を廃止）。**1855 年格付けは Médoc と Sauternes の話であり、Saint-Émilion の classement とも別である。Pomerol は違う。**
2. 🔴 **「グラン・ヴァンです」と断定しない。**メニューは `Pomerol`（アペラシオン）を刷っているだけで、キュヴェを刷っていない（🔍 Bordeaux 69 行すべてが同じ構造）。**同じ造り手が同じ 2017 年に同じ Pomerol AOC で `Fleur de Clinet`（セカンド、造り手明言・2016 年産以降）と `Château Lecuyer`・`By Clinet` を出しており、`Fleur de Clinet` は米国 COLA も多数実在する。ボトルを見るまで言えない。**「Pomerol の Clinet です」までが安全圏。
3. 🔴 **「オーガニック／ビオディナミです」と言わない。**🏛 Agence Bio に登録が無い（陽性対照 4 件通過・`siret` facet 実在証明済み・陰性対照 0）。✅ 造り手自身も**認証名を一つも挙げていない**（`conduites écoresponsables` という自己記述のみ）。**「環境に配慮している」までは造り手の言葉として言えるが、認証の語を足さない。**
4. 🔴 **セパージュの比率を言わない。**✅ 現行サイトは **75% メルロー／25% カベルネ・ソーヴィニヨン**、📄 同一ドメインの 2014 年版は **90%／9%／カベルネ・フラン 1%** と記す。**造り手自身の 2 つの層が矛盾しており、2017 年時点の比率はどちらとも言えない。**「メルロー主体、カベルネ・ソーヴィニヨンを補助的に」までが安全。
5. 🔴 **`L'Église-Clinet`・`Feytit-Clinet` と混同しない。**🏛 いずれも Pomerol の別登記主体（前者 DURANTOU 家、後者 CHASSEUIL）。**ゲストが「Clinet」と言ったときにどれを指しているか確認する。**
6. ⚠️ **2017 年の収穫について何も言わない。**🔍 造り手は 2017 について**何も公表していない**——✅ 現行サイトに 2017 の記述は無く、📄 Archive には `en-primeur-2015-vintage`・`en-primeur-2016-vintage`・`2016-vintage-of-chateau-clinet` の頁が捕捉されている一方、**579 URL の目録に 2017 ヴィンテージの頁は一つも無い**（2018 年の 47 捕捉はすべて WordPress のアセット）。**霜害・減収・格下げについて、この造り手の口から出た数字は存在しない。**⚠️ 商社・雑誌の散文を代替にしない。
7. ⚠️ **住所を言わない。**✅ 公式サイトが刷る `16, Chemin de Feytit` は 🏛 SIRENE のどの Clinet 系 siège とも一致しない（`CHATEAU CLINET` は `16 CHE CHATEAU CLINET`、`GROUPE CLINET` は `4 CHEMIN DE BOURGNEUF`）。
8. ⚠️ **新樽比率・MLF・酵母を言わない。**造り手が公表していない（`Unknown`）。
9. ⚠️ **「1595 年から続く shop／醸造元」と言わない。**✅ 造り手が言うのは「**畑が少なくとも 1595 年から Clinet の名を持つ**」であって、経営の連続ではない。🏛 現法人の設立は 1985 年、家族所有は 1999 年から。

---

## Akio's Insight

---

## Canonical Conflict

**なし。**

🔍 canonical 928 レコードに本生産者のレコードが **0 件**であり、重複も競合も生じていない。これは conflict ではなく **GAP** である（`producer` / `subregion` / `name` / `id` の 4 locus は 928/928 存在するので、0 は欠損由来ではない。`classification` は 856/928 なのでこの locus 単独では弱いが、他 4 locus が支える）。
🔍 参考として、canonical に既に在る Pomerol の生産者レコードは **`bourgneuf-pomerol`（`Château Bourgneuf`）1 件のみ**であり、他の `pomerol` 言及 35 件はすべて `producer: "Bordeaux"` のヴィンテージ参照レコード（`bordeaux-vintage-19xx-guide`）である。**Pomerol は canonical 側で全体的に薄い。**

---

## Sources

**✅ 造り手の署名層**（真正性は手順 0-b で SIRET 一致により閉じた）
- `https://www.chateauclinet.com/fr/mentions-legales.html`（20,362 B・2026-08-09 実測）— 発行主体・SIRET・TVA
- `https://www.chateauclinet.com/fr/histoire.html`（47,529 B／本文 10,285 字）— 面積・セパージュ・樹齢・1595・1934 年区画・所有・醸造・熟成
- `https://www.chateauclinet.com/fr/experience.html`・`/fr/contact.html`
- `https://shop-clinet.com/fr/`・`/fr/content/2-mentions-legales-et-cgu`・`/fr/nos-vins/193-856-fleur-de-clinet.html` ほか商品頁 — **レンジ全体とセカンドの明言**
- ⚠️ **`https://www.chateauclinet.com/assets/dossier-de-presse.zip` は取得できない。**✅ 造り手自身の `contact` 頁が「TÉLÉCHARGER: Dossier de presse」としてリンクしているが、実測は **HTTP 200 / `text/html` / 1,973 B / `<title>Bot Verification</title>`（ALTCHA チャレンジ）**。**zip ではない。**→ 新規欠陥として報告（`CDX-374`）。**造り手のプレスキットは本書では回収できていない。**

**📄 Internet Archive（同一ドメインの旧版）**
- `📄 2001-02-24` `http://www.chateauclinet.com/` — 最古捕捉。テナント同一性の検査に使用
- `📄 2014-12-28` `…/our-vineyard/` — **90/9/1 のセパージュ**・根 2〜3 m・`AN ECO-FRIENDLY APPROACH`・ナビの `Our wines` 3 銘柄
- `📄 2017-07-09` `…/en-primeur-2016-vintage/` — 2016 の造り手記述（**2017 ではない**）

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search`（SIREN 333633311 / 450300884 / 398897546 / 326232766 / 414359885 / 421824608 / 479518326、および `q=laborde&code_postal=33500`）
- **Pomerol cahier des charges**: BO-AGRI 公示 PDF（683,341 B）、文書冒頭に **「homologué par le décret n°2011-1613 du 22 novembre 2011, JORF du 24 novembre 2011」**
  🔴🔴 **この PDF は Pomerol 単独ではない。**実測: 同一ファイルに **5 つの AOC の cahier des charges が連結**されている——`POMEROL`（文字 0〜34,693）・`QUARTS DE CHAUME`・`BOURGOGNE`・`JURANÇON`・`SAINT-JULIEN`（総計 234,630 字）。**全文 grep すると `classement` 20 件・`1855` の記述・`Anjou` の cru 論が混入し、Pomerol に帰属してしまう。**本書は **Pomerol 節（33,312 字、`Chaume`/`Anjou`/`Saint-Julien`/`1855` の出現 0 回を確認）だけを切り出して**引用した。→ 新規欠陥（`CDX-375`）
  ✅ **PNO ではないことの確認**: 冒頭が `homologué par le décret` を明記し、Pomerol 節の「裸の整数 2 個の隣接」は `8 000` / `35 000` / `5 500` / `4 000` の桁区切り 6 件のみで、**取り消し線の連結痕（例 `37 45`）は無い。**よって数値は引用可能と判断した。
- **Légifrance** `JORFTEXT000044223580` — **arrêté du 12 octobre 2021 homologuant le cahier des charges de l'AOC « Pomerol »**、JORF n°0245 du 20 octobre 2021、第 2 条で décret n° 2011-1613 を廃止。**crus の classement への言及なし。**
  ⚠️ **本行のヴィンテージは 2017 であり、2017 年収穫時に在職していたのは 2011 年 décret の側である。**本書の条項引用はすべて 2011 年テキストから採った。
- **Agence Bio opendata** `/api/gouv/operateurs/`（陽性対照 4・facet 実在証明・陰性対照込み）
- **TTB COLA** `publicSearchColasBasicProcess.do?action=search`（`productOrFancifulName` × `productNameSearchType` B/F/E、期間 2011-01-01〜2025-12-31。⚠️ `brandName` は使っていない＝偽 facet）
- **RDAP** `rdap.verisign.com/com/v1/domain/{chateauclinet,shop-clinet}.com`

**🔍 THÉSEUS 内部**
- `migration/out/export/db_wine_canonical.json`（928 レコード、Python で明示 decode。grep は使っていない）
- `obp_intake_normalized_20260804.json`（704 行）

⚠️ **`research/producers/chateau-figeac.md` と `coverage.py` は手順の参照のみに用い、事実の典拠としては用いていない。**Bordeaux ブロックの 69/69 と 292/704 は本書が自分で数え直した。

---

## Confidence

reached_70: YES

概算 **80%**。

**満たしている**: Identity（🏛 登記で 6 主体を列挙し、除外軸を人的支配と état で明示）／Overview／Location（🏛 cahier des charges の地理条項）／**Farming**（面積・セパージュ・樹齢・区画・**認証不在を陽性対照 4 件と facet 実在証明つきで確定**）／Important Cuvées（**セカンドを造り手の明言で特定し、2017 に既存であることまで確定。THÉSEUS 両層での不在も実測**）／Staff Notes core 3 ＋ **must-not-say 9 項**。

**満たしていない／意図的に落とした**: 新樽比率・MLF・酵母・バトナージュ（造り手沈黙）／区画別 ha ／第三者スコア（deferrable かつ trade prose 禁止）／**2017 年の造り手記述（存在しないことを 579 URL の目録で確定した）**。

🔴 **未確定の中核は 1 点のみ: OBP 行がグラン・ヴァンかセカンドか。**これはメニュー情報では原理的に決まらず、`D-2026-08-06-04` により被覆を阻まない。物理ラベル確認タスクを §Important Cuvées ⑤ に起こした。

---

## Open Questions

1. ❓🔴 **`Clinet / Pomerol / 2017 / $380` の実体は `Château Clinet` か `Fleur de Clinet` か（あるいは `Château Lecuyer` / `By Clinet` か）。**→ 物理ラベル確認タスク。
2. ❓🔴 **「造り手」として canonical に昇格させるべき主体はどれか。**🏛 栽培は `CHATEAU CLINET`（SIREN 333633311, `01.21Z`）、2 つの公式ドメインを刷るのは `GROUPE CLINET`（SIREN 450300884, `46.34Z`）。**同一 gérant・後者は前者の associé indéfiniment responsable。**本書は列挙のみで選ばない（ブリーフの指示に従う）。
3. ❓ **`By Clinet`（Pomerol, 32 €）の位置づけ。**造り手は商品頁に「second vin」等の位置づけを書いていない（`second vin` の出現 0）。セカンドが `Fleur de Clinet` である以上、これは第三の Pomerol 銘柄だが、自社畑由来か買い葡萄／買いワインかを判別できていない（🏛 `GROUPE CLINET` が `46.34Z` である以上、後者もありうる）。
4. ❓ **`Château Lecuyer` と `SCEA PETIT LECUYER`（SIREN 479518326, `16 CHEMIN DE FEYTIT`）の資本関係。**住所の符合はあるが、登記上の関係を確認していない。
5. ❓ **`Fleur de Clinet` は 2016 年産より前に何であったか。**📄 2014 年のナビと 🏛 2011 年以降の COLA が示すとおり銘柄自体は先行するが、造り手は「depuis le millésime 2016」としか書かない。**2016 年以前の位置づけ（別ブランド／négoce キュヴェ）は未確定。**
6. ❓ **過去の別 SIRET 下での有機認証の有無。**現行 siège SIRET 2 件と `?nom=` で 0 を得たが、siège drift を跨いだ探索は尽くしていない。
7. ❓ **`chateauclinet.com` が刷る `16, Chemin de Feytit` がどの登記主体の住所か。**🏛 SIRENE の Clinet 系 siège のいずれとも一致せず、同番地には `SCEA PETIT LECUYER` が在る。
8. ❓ **造り手のプレスキット（`dossier-de-presse.zip`）の中身。**ALTCHA チャレンジで回収できていない（`CDX-374`）。**回収できれば 2017 の記述・認証・区画データが得られる可能性がある。**
9. ❓ **canonical が Pomerol 全体で薄い**（生産者レコードは `bourgneuf-pomerol` 1 件のみ、他の Pomerol 言及 35 件はすべてヴィンテージ参照）。**OBP は Pomerol を 3 行持つ**（本行・`Evangile` 2018・`La Conseillante` 2017）。構造的な GAP であり、本行だけの問題ではない。
