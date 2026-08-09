# Marcel Juge

> **status**: 未完了（bar 未達）／ **更新日**: 2026-08-08（JST 環境の `date` 実測: Sat Aug 8 19:53 EDT 2026）
> **canonical 実測**: `migration/out/export/db_wine_canonical.json` = **928 要素**、`producer` 異なり数 **383**（自前で数えた実測値）。
> 🔴 **383 disavowal**: intake が刷る「384 生産者」は誤り。本ドシエは 384 を引用しない（`CDX-69`）。
> **canonical 内 `juge` ヒット = 2 件**（`juge-cornas-2015` / `juge-cornas-2014`。いずれも `producer: "Marcel Juge"`）。
>
> **レイヤー記号**: `✅` 造り手の署名層 ／ `📄` Internet Archive 復元 ／ `🏛` 公的登記・法令 ／ `🏢` 機関発行者 ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> **担当 OBP 行（intake から verbatim）**
>
> | row_id | section | 生産者表記 | ワイン表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|---|
> | `obp-beverage-2026-08:9b7637cf20` | `FRANCE \| RED > RHÔNE` | `Marcel Juge` | `Cornas` | 2015 | $1,520 | `exact` / 1.0 |
> | `obp-beverage-2026-08:dfa7ff7ad6` | 同上 | `Marcel Juge` | `Cornas` | 2014 | $1,760 | `exact` / 1.0 |
>
> 両行とも `_parts.label` = `null`、`appellation` = `cornas`、`rank` = null、`_collision_risk` = `LOW`。
>
> **手順 0 — Internet Archive probe（メニューのヴィンテージ 2014 / 2015 に当てた）**
>
> | probe 対象 | URL 数 | 日付幅 | PDF | キュヴェ頁 | 2014/2015 を挟むか | 現況（body 実読） |
> |---|---|---|---|---|---|---|
> | **生産者ドメイン** | **—** | — | — | — | — | 🔴 **候補ドメインが 1 つも得られず probe 不能**。`CDX-125` に従い名前の順列からドメインを作らなかった。🏢 syndicat（aoc-cornas.fr）現行・2019 版いずれの生産者ディレクトリにも Juge の項が無く、外部リンクもメールアドレスも存在しない ＝ **発見経路そのものが存在しない**。 |
> | 🏢 `aoc-cornas.fr`（AOC Cornas syndicat） | **181** | 2019-07-23 → 2025-12-31 | 2 | 生産者一覧 13 snapshot | 🔴 **挟まない**（archive 開始が 2019） | live 200・本文実在（`cornas-producteurs.html` textlen 21,573）。**Juge の記載 0 件**（現行・2019-08-19 archive とも `[Jj]uge` 0 hit） |
> | 🏢 `vins-rhone.com`（Inter Rhône） | 1,000（上限） | 1998-01-31 → 2026-07-30 | — | — | ✅ **挟む** | 収集した 1,000 URL のうち `juge` を含む URL **0 件** |
>
> 🔴 **probe の結論: Marcel Juge には「一次発信」が archive 層にも存在しない。**`D-2026-08-08-12` の第 3 項（回収が許されるか）以前に、第 1 項（声が発されたか）が満たされていない。したがって本件の主要層は 🏛 登記・🏛 INAO・🏢 syndicat であり、天井はそこで決まる。
>
> **本文に入る前の 🔴 主要論点**
> 1. 🏛 **2014 / 2015 収穫時、法人は存在していた。** `MARCEL JUGE`（SIREN 324296920・個人事業主）は **1982-04-08 開業 → 2017-12-31 閉鎖**。**両ヴィンテージは法人の存続期間内に完全に収まる。**「ドメーヌは 2010 年代前半に解散した」という巷説は、少なくとも登記上は誤り。
> 2. 🔴 **`exact` / `confidence 1.0` の検証結果 = 「参照先は実在するが、その中身は根拠不明」。** canonical に 2014 / 2015 のレコードは**実在する**（`CDX-124` 型の dangling reference ではない）。しかし**レコード本文が出所不明の主張を含む**（`CDX-105` 型）。→ `## Canonical Conflict` に escalate。
> 3. ❓ **`label = null` の意味は確定できなかった。** 「Cuvée SC」「Cuvée C」という呼称は三次資料（競売・小売）に 1984 / 1985 / 1990 / 2011 の各年で現れるが、**一次・機関資料での確認は 0 件**。よって「刷る名が存在しない（Dunn 型）」と断定しない。

## Identity

- **Canonical Name**: `Marcel Juge`
- 🏛 **登記上の商号**: `MARCEL JUGE`（`nom_raison_sociale` = null・`sigle` = null。**屋号・`Domaine` 冠称は登記に存在しない**）
- 🏛 **SIREN** `324296920` ／ **SIRET（唯一）** `32429692000014`
- 🏛 **法形態**: `nature_juridique` = `1000`（個人事業主 / entrepreneur individuel）。`est_entrepreneur_individuel` = true。
- 🏛 **代表者**: `JUGE / MARCEL`（`type_dirigeant` = 個人）
- 🏛 **NAF**: `01.21Z`（Culture de la vigne）
- **Aliases**: `Juge, Marcel`（三次の小売表記）／ `Domaine Marcel Juge`（🔴 **三次資料のみの表記。登記には存在しない**）
- 🔍 **同姓の除外**（`CDX-43`）: `q=juge` × NAF `01.21Z` = **15 社**。うち Cornas は 1 社のみ。除外した同姓ぶどう栽培者 = `THERESE JUGE`（Guilherand-Granges・07・**隣接コミューンだが Cornas ではない**）／`JEAN-CLAUDE JUGE`（Rocher・07）／`CORINNE TARDY (JUGE)`（Apremont・73）ほか 11 社（いずれも Cornas 外）。郵便番号 `07130` × `juge` = 3 社で、残る 2 社は `BEATRICE JUGE`（NAF 86.90D・医療系）と `CO.TA BEACH`（NAF 68.20B・不動産）＝ ぶどう栽培ではない。**Cornas でぶどうを栽培する Juge は SIREN 324296920 ただ 1 者。**
- 🏛 **承継法人・négoce 法人は存在しない**: `q=juge` × NAF `11.02A`（ワイン製造）= **0 件**。× NAF `46.34Z`（飲料卸）= 1 件だが `MOGO (WINES AND CO)`・パリ・2017 創業で Juge とは無関係（商号にも所在にも接点なし）。Cornas 所在の `01.21Z` 全 61 社にも `Juge` を継ぐ商号は無い。

## Overview

🏛 Marcel Juge は仏アルデーシュ県 Cornas 村に **1982 年から 2017 年末まで**登記されていた個人事業のぶどう栽培者である。法人格を持たず、屋号も持たず、単一の事業所（Place de la Salle des Fêtes, 07130 Cornas）だけで完結していた。🔴 **自社サイト・SNS・機関ディレクトリ掲載のいずれも確認できず、造り手自身の署名層（`✅`）は本調査で 1 バイトも回収できなかった。**したがって本ドシエで確度をもって言えることは、🏛 登記が語る「いつ存在し、いつ消えたか」と、🏛 INAO の cahier des charges が語る「その期間、法的に何を強制されていたか」に限られる。⚠️ 三次資料（米国小売・競売）は Juge を Verset / Gentaz / Trollat と同世代の Cornas 伝統派として扱い、2015 年を最終ヴィンテージとするが、これらは事実の根拠にしていない。

## History

- 🏛 **1982-04-08**: `MARCEL JUGE`（SIREN 324296920）事業開始。NAF `01.21Z`。所在 Cornas。
  - ⚠️ これは **INSEE 登記の開始日**であって「ドメーヌの創業年」ではない。SIRENE の遡及登録は 1970 年代以降の整備に依存するため、実際の耕作開始はこれより早い可能性がある。**「1982 年創業」と書いてはならない。**
- 🏛 **2017-12-31**: 事業所 `32429692000014` の `date_fermeture` = `2017-12-31`、`etat_administratif` = `F`。企業レベルでも `date_fermeture` = `2017-12-31`、`etat_administratif` = `C`、`nombre_etablissements_ouverts` = 0。
  - 🔴 **これが本ドシエ最大の実測。2014 年収穫も 2015 年収穫も、この法人が存続していた期間の内側にある。**
  - ⚠️ 仏の農業個人事業では 12/31 付の廃業日は**年度末一括の行政処理**であることが多く、「2017 年 12 月 31 日まで醸造していた」ことを意味しない。**登記の存続 ≠ 実際の耕作・醸造。**この 2 つを言い分けること（ブリーフ §1-8）。
- ⚠️ **三次資料の主張（事実の根拠にしない）**: Crush Wine & Spirits の 2020-10-12 付 offer は `the 2015 Cornas, Juge's last vintage` と書く。**登記の閉鎖（2017 年末）と「最終 2015」は矛盾しない**（2015 年産を 2017 年まで販売して閉じる流れと整合する）が、**独立した確認は取れていない。**
- 🏢 **syndicat のディレクトリからの消失**: `aoc-cornas.fr/cornas-producteurs.html` は 📄 2019-08-19 の最古 snapshot の時点で既に Juge を含まない（現行 2026 版も 0 hit）。🔴 **これは「2019 年以降に居ない」ことしか示さず、2014/2015 に居たかを示さない**（archive が 2019 開始のため）。**不在の証拠として使えるのは 2019 年以降だけ。**
- ❓ **2014 / 2015 の実際の醸造・瓶詰め主体**: 🏛 COLA が本 session で閉じたため未取得。🏛 BODACC にも SIREN 324296920 の告示は 0 件（**ただし農業個人事業は RCS 非登録のため BODACC に載らないのが通常で、この 0 件に signal は無い**）。**「誰が瓶に詰めたか」は未解決のまま残す。**

## Location

- 🏛 **登記住所**: `PLACE DE LA SALLE DES FETES 07130 CORNAS`（緯度 44.961508413 / 経度 4.8485328486、commune code `07070`、département 07 Ardèche）。
- 🏛 **AOC Cornas の地理的範囲**（cahier des charges 本文で AOC 名を実読・`D-2026-08-08-03` 遵守。本文冒頭に `Cahier des charges de l’appellation d’origine protégée « CORNAS »`、`Cornas` 39 回出現）:
  - `La récolte des raisins, la vinification et l’élaboration des vins sont assurées sur le territoire de la commune de Cornas, dans le département de l’Ardèche`
  - 🔴 **単一コミューン AOC。**収穫・醸造・熟成のすべてが Cornas 村内で完結することが原則。
  - `aire parcellaire` は **1971 年 5 月 12 日**の全国委員会で承認された区画界による。
  - 醸造のみ、`aire de proximité immédiate`（Alboussière, Andance, Arras-sur-Rhône, Châteaubourg, Glun, Guilherand-Granges, Mauves ほかアルデーシュ／ドローム多数コミューン）への例外が認められる。
- 🏢 syndicat（`aoc-cornas.fr`）: `l'amphithéâtre que seul possède Cornas dans le vignoble Septentrional` — Cornas がローヌ北部で唯一持つ円形劇場状の急斜面という自己記述。
- ❓ **Juge の区画（lieu-dit）は特定できなかった。** CDC は lieu-dit を列挙しない。機関・一次に区画名の記載は 0 件。🔴 canonical が主張する区画名については `## Canonical Conflict` を参照。

## Farming

🔴 **造り手自身が農法について何かを述べた記録は、live にも archive にも 1 件も見つからなかった。**以下は 🏛 登記の照会結果（＝何が「無い」か）と、🏛 CDC が 2014/2015 の Cornas に**法的に強制していた**栽培規定（＝何が「必ずあった」か）で構成する。

**🏛 認証の照会（機関 × scope × 期間 × 法人の 4 軸で個別判定・`CDX-76`/`-90`）**

| 経路 | クエリ | 結果 | 2014/2015 に届くか |
|---|---|---|---|
| Agence Bio | `?siret=32429692000014`（**établissement SIRET。この法人は事業所 1 つのみで、siège = 唯一の SIRET。`CDX-85` の「siège だけ引く」欠陥は構造上発生しない**） | `nbTotal` = **0** | — |
| Agence Bio | `?nom=juge` | `nbTotal` = 14。**Cornas / 07 県の該当 0 件**（Feugarolles, Albaron, Marsillargues, Châteaudouble, Chabeuil 等） | — |
| Agence Bio 陽性対照 | `?nom=leflaive` | `nbTotal` = **4**（`SCE DOMAINE LEFLAIVE` `datePremierEngagement` 1998-07-16 を含む）→ **経路は生きており、1990 年代の古い engagement も保持される** | — |
| 🏛 INSEE/RNE | SIREN 324296920 の `complements.est_bio` | **false** | — |
| HVE annuaire（2025 年 6 月版 CSV・`csv.reader`、区切り `;`、**25,330 行**） | `juge` | 3 行。すべて `MAS DU JUGE` / Marsillargues（34）＝ 地名由来の別事業者 | 🔴 **届かない**（名簿は 2025 年時点。2017 年に閉じた事業者は原理的に載り得ない） |
| HVE 同 CSV | commune = `CORNAS` | 1 行（`SERRETTE NICOLAS`）＝ 別生産者 | — |
| HVE 陽性対照 | `T.P.A` | **1 行**（`SAS T.P.A.` / BEAUNE / 認証日 29/03/2024）→ 経路は生きている（`LEFLAIVE` は 0 行で落ちるため使わない） |

🔴 **結論の書き方**: Agence Bio に記録が**無い**ことは、有機認証の申請が**取得できなかった（not retrieved）**のではなく、この SIRET で**登録されていない（not registered）**ことを示す（陽性対照が通り、かつ 1998 年の古い engagement が保持されることを確認済み）。ただし **Agence Bio が廃業事業者の履歴をどこまで保持するかは未検証**であり、2017 年閉鎖という事情がこの 0 件を作っている可能性を排除できない。**「有機ではなかった」と断定しない。**

**🏛 CDC が 2014/2015 の Cornas に強制していた栽培規定**（取得したのは 2024-07-04 homologué 版と 2023-11-30 委員会承認版。⚠️ `CDX-119`: **2014/2015 を支配したのは décret n° 2011-1829 du 7 décembre 2011 版**であり、下記は現行版の条文。数値が 2011 年版と同一であることは未検証）:

- `Encépagement` — `Les vins sont issus du cépage syrah N.` 🔴 **補助品種の規定は存在しない。Cornas は単一品種 AOC。**
- 植密度: 最低 **4,400 本/ha**、1 本あたり最大 2.30 m²、畝間 2.50 m 以下
- 剪定: **1 株あたり 8 芽まで**。gobelet / cordon de Royat / Guyot simple ou double。コルドン高さ最大 0.60 m
- 仕立て: **`échalas`（一本杭）または `palissage plan relevé`** の二択 — 🔴 **Cornas の急斜面を象徴する杭仕立てが法定の選択肢として明記されている。**
- 収量: 基準 **40 hl/ha**、butoir **46 hl/ha**、50 hl/ha 超で全収穫が AOC を失う
- 最低自然アルコール **10.5 %**

## Winemaking

🏛 CDC（現行版）が定める醸造上の禁止・制限（2014/2015 版との異同は未検証・`CDX-119`）:

- `Les vins sont vinifiés conformément aux usages locaux.`
- 瓶詰め時のリンゴ酸 **0.4 g/L 以下**（＝ マロラクティック発酵の完了が事実上必須）
- 瓶詰め時の残糖: 自然アルコール 13.5 % 以下なら 3 g/L 以下、13.5 % 超なら 4 g/L 以下
- 🔴 **40 ℃ を超える収穫物の加熱処理は禁止**
- 🔴 **木片（morceaux de bois）の使用は禁止** — オークチップによる味付けが法的に不可能

❓ **Juge 個人の醸造（除梗率・浸漬期間・容器・熟成期間・濾過の有無）は、一次・機関のいずれからも回収できなかった。**
⚠️ 三次（Crush Wine & Spirits, 2020-10-12）は `intuitive, low-tech winemaking that's impossible to replicate today`、`wild elegance and charm`、`rustic delicacy` と記す。**事実の根拠にしない。**

## Style

❓ **一次・機関の官能記述は 0 件。**
🏢 INAO 製品頁の AOC 一般記述（**Juge 個人の記述ではない**）: `Ce vin est généralement puissant et charpenté, et de moyenne à longue garde.` ／ `Les vins présentent une robe très foncée, grenat`。
⚠️ 三次: Vinous が 2015 に 91 点（Thatcher's Wine 掲載）。Crush は `Contrary to Cornas' reputation for being dark and fiercely tannic, Juge's wines have always been known for their wild elegance and charm` と、**Cornas の一般像とは逆方向**の評価を与える。🔴 **この「逆方向」の評価と、canonical が書く「力強さ・凝縮・パワフルなタンニン」は正面から衝突する**（`## Canonical Conflict` 参照）。**どちらも一次で裏が取れていない。**

## Important Cuvées

| OBP row_id | メニュー表記 | vintage | canonical id | 紐付けの実測 |
|---|---|---|---|---|
| `obp-beverage-2026-08:9b7637cf20` | `Marcel Juge / Cornas` | 2015 | `juge-cornas-2015` | ✅ **参照先は実在する**（`producer` = `Marcel Juge`、`name` = `Cornas`、`vintage` = `2015`）。`CDX-124` 型の dangling reference では**ない**。 |
| `obp-beverage-2026-08:dfa7ff7ad6` | `Marcel Juge / Cornas` | 2014 | `juge-cornas-2014` | ✅ 同上（`vintage` = `2014`） |

- 🔍 **canonical のキュヴェ名は両年とも `Cornas`（無印）** ＝ メニューの `label = null` と表記上は整合する。
- ❓ **`label = null` の意味の判定は保留。** 三次資料には `Cuvée SC`（1985 / 1990 / 2011 の出品記録）と `Cuvée C`（1984）が現れる。**もしこの区分が 2014/2015 にも存在したなら、メニューの無印「Cornas」はどちらかを取りこぼしている可能性がある。**一方、区分そのものが後年に消えていたなら「刷る名が存在しない」＝ Dunn 型となり `label = null` は正しい。🔴 **一次・機関で確認できないため、`CDX-62` が測ろうとしている 2 つの意味のどちらかは決められない。推測で断定しない。**
- ⚠️ **同名衝突の注意**: 三次検索で `2015 Franck Balthazar Cornas (100% Purchased Fruit from Marcel Juge)` という別商品が存在する。🏛 `SCEA FRANCK BALTHAZAR`（SIREN 500146063・Cornas・2007-08-15 設立）は現存する別法人。🔴 **「Juge の葡萄で Balthazar が造った 2015」と「Juge 自身の 2015」は別のワインであり、混同すると帰属を誤る。**（当該商品頁は robots.txt で辞退。下記 Sources 参照。）

## Staff Notes

**芯 3 点**

1. **「もう存在しない造り手のワイン」であることを、正確な日付で言える。** 🏛 フランス企業登記上、`MARCEL JUGE`（個人事業・SIREN 324296920）は **1982 年 4 月 8 日から 2017 年 12 月 31 日まで**存在し、現在は閉鎖済み。**2014 年と 2015 年は、その存続期間の内側にある。**——「解散後のワイン」ではなく「幕を閉じる直前のワイン」。$1,520 / $1,760 という価格は、この「補充が二度と来ない」という一点に立っている。
2. **Cornas は単一村・単一品種。逃げ場のないアペラシオン。** 🏛 CDC が定める通り、収穫も醸造もアルデーシュ県 **Cornas 村ただ 1 つ**の中で行われ、品種は `syrah N.` のみ。ブレンドで整えることも、隣村の畑で補うこともできない。急斜面の杭仕立て（`échalas`）が法定の選択肢として条文に書かれている——ローヌ北部でこれが明記される数少ない AOC。
3. **2014 と 2015 は、同じ造り手の連続した 2 年として並べられる。** 🏛 いずれも同一法人の存続期間内。価格は 2014 の方が高い（$1,760 > $1,520）。⚠️ **なぜ 2014 が高いのかを説明する一次資料は無い**（残存本数・入荷経路の違いなど店側の事情の可能性がある）。**「2014 の方が良いヴィンテージだから」とは言わないこと。**

**⚠️ 言ってはいけないことリスト（本ドシエで裏が取れなかったもの）**

- 🔴 **「ドメーヌ・マルセル・ジュジュ」と呼ばない。** 🏛 登記に `Domaine` の冠称も屋号も存在しない。個人事業である。
- 🔴 **「2015 が最後のヴィンテージ」と断定しない。** 三次の小売文にのみ現れる主張で、一次・機関の確認は 0 件。「最終ヴィンテージと言われている」までにとどめる。
- 🔴 **「1982 年創業」と言わない。** これは INSEE 登記の開始日であって創業年ではない。
- 🔴 **「有機」「ビオディナミ」「リュット・レゾネ」と言わない。** 🏛 Agence Bio・HVE・INSEE いずれにも記録が無い。**同時に「慣行農法だった」とも言わない**（不在は不在でしかない）。
- 🔴 **区画名（Chaillot / Chemin de Champs など）を口にしない。** 一次・機関で Juge の区画を特定できていない。**`Chaillot` は Cornas の別の造り手の文脈で流通している名であり、Juge に帰属させる根拠は無い。**
- 🔴 **「力強く、タンニンが厳しく、凝縮したコルナス」と定型で語らない。** 三次の中でも評価は割れており（`wild elegance and charm` と評する側がある）、canonical の記述は出所不明。
- 🔴 **「2014 は涼しく精緻、2015 は凝縮」という年ごとの説明を canonical から引き写さない。**（出所不明。下記 Canonical Conflict 参照）
- 🔴 **樽熟成期間（「18 ヶ月」等）を数値で言わない。** 一次確認 0。
- 🔴 **「Franck Balthazar が造った」と言わない**（別法人・別商品）。
- 🔴 **点数（93 / 91 点）を「評価」として語らない。**canonical の 93/91 は出所不明。Thatcher's 掲載の Vinous 91 は 2015 に対するもので、canonical の数字とは一致しない。

## Akio's Insight

## Canonical Conflict

**衝突 ID**: `CC-MARCEL-JUGE-01`

1. **衝突 ID**: `CC-MARCEL-JUGE-01` — `juge-cornas-2015` / `juge-cornas-2014` の**本文が出所不明の事実主張を含む**（重複ではなく内容の根拠欠如。`CDX-105` 型）。
2. **なぜ問題に見えるか**:
   - `juge-cornas-2015` の `description` は区画を **「コルナスのシュマン・ドゥ・シャン区画」**、`description_en` は **`the "Chaillot" and other parcels`** と書く。**日本語と英語で区画名が食い違っている。**さらに `Chaillot` は同じ canonical 内の `allemand-chaillot-nv` / `allemand-chaillot-2001` / `allemand-chaillot-1999`（`producer` = `Thierry Allemand`）が持つキュヴェ名である。🔴 **別生産者のキュヴェ名が Juge の区画として書かれている疑いが強い。**
   - `aging` = `18 months barrel (old oak)`、`points` = 93 / 91、`drinking_window` = `Now–2035` / `Now–2030` — いずれも出典が記録されていない。🏛 CDC は熟成期間を規定しておらず、一次・機関資料からこれらの数値は回収できなかった。
   - `description` の `フォージュより` は文意が通らない（誤記と見られる）。
   - 三次では `wild elegance and charm` という**逆方向**の評価が存在し、canonical の「力強い」一辺倒の記述と衝突する。
3. **evidence**: `migration/out/export/db_wine_canonical.json` の `juge-cornas-2015` / `juge-cornas-2014`（実測 2 件）／ 同ファイル内 `allemand-chaillot-*` 3 件 ／ 🏛 `cdc_cornas_boagri.pdf`（区画名・熟成期間の規定なし）／ 🏢 `aoc-cornas.fr` に Juge の記載 0 件。
4. **OBP への影響**: 2 行（`9b7637cf20` / `dfa7ff7ad6`、計 $3,280 相当）。**参照自体は正しく解決するため matcher の `exact` / 1.0 は「参照先の実在」という意味では正しい。**しかし OBP の顧客向け表示に canonical 本文をそのまま流すと、**未検証の区画名と点数が接客の場で断定される。**
5. **推奨解決策（実行しない）**: `juge-cornas-*` 2 件の `description` / `description_en` / `terroir` / `winemaking` / `aging` / `points` / `drinking_window` を、出典を持つ記述に置き換えるか、少なくとも**区画名（`シュマン・ドゥ・シャン` / `Chaillot`）の削除**を検討する。🔴 **本ドシエでは canonical を一切変更していない。**
6. **confidence**: 区画名が根拠を欠く点 = **high**（`Chaillot` の他生産者への帰属は canonical 内で自明、かつ日英不一致が独立の証拠になる）。熟成期間・点数が根拠を欠く点 = **medium-high**（不在の証明ではなく「回収できなかった」）。

## Sources

**取得日**: すべて 2026-08-08（環境 `date` = Sat Aug 8 19:45–19:53 EDT 2026）。キャッシュ = `research/producers/_sources/marcel-juge/`（byte 無改変）。

**🏛 公的登記（INSEE / RNE — `recherche-entreprises.api.gouv.fr`）**
- `?q=324296920` → `reg_siren_324296920.json`（3,059 B / md5 `35d033138a30b509656c9efb319ada17`）— **中核証拠**
- `?q=juge&code_postal=07130` → `reg_juge_07130.json`（3 件）
- `?q=juge&activite_principale=01.21Z` → `reg_juge_0121z.json`（15 件・同姓除外の根拠）
- `?q=juge&activite_principale=11.02A` → `reg_juge_1102a.json`（**0 件**）／ `?…=46.34Z` → `reg_juge_4634z.json`（1 件・無関係）
- `?q=cornas&activite_principale=01.21Z` → `reg_cornas_0121z.json`（61 件・承継法人不在の根拠）
- `?q=marcel juge` → `reg_marceljuge.json`（88 件・全国の同姓）
- **陽性対照**: 同一 API で `MARCEL JUGE` 以外に 87 件を返し、`etat_administratif` の A / C が混在 ＝ 経路は生きている。**陰性対照**: NAF `11.02A` × `juge` が 0 件を返した（フィルタが実際に効いている）。
- 🔴 **注意（本調査で実測）**: 検索一覧の `date_cessation` は閉鎖済み法人でも **`None`** を返す。閉鎖日は**個別レコードの `date_fermeture`** にしか現れない。一覧だけを見て「廃業日不明」と書くと誤る。

**🏛 INAO / cahier des charges**
- 製品頁 `https://www.inao.gouv.fr/produit/cornas-20167` → `inao_produit_cornas.html`（421,539 B / md5 `71cfc67ceb3cd59833e35ab30a0c1d32`）
- BO-Agri `https://info.agriculture.gouv.fr/boagri/document_administratif-82bbd754-fa64-4042-a458-948a4465737b/telechargement` → `cdc_cornas_boagri.pdf`（481,344 B / md5 `5895f5f564ea552b3ecfe1b26c63b51a`・**PDF 11 頁**・`arrêté du 4 juillet 2024`）。抽出テキスト `cdc_cornas_boagri.txt`。**本文で AOC 名を実読**（`« CORNAS »`・`Cornas` 39 回）。他 AOC の混入なし（本文に現れる他 AOC 名は `Côtes du Rhône` / `Hermitage` の参照のみ）。
- `https://extranet.inao.gouv.fr/fichier/PNO2023AOPCornas.pdf` → `cdc_cornas_pno2023.pdf`（452,328 B / **13 頁**・2023-11-30 委員会承認・`homologué par l'arrêté du 6 décembre 2019`）
- 🔴 **陰性対照 / 罠の再現**: 製品頁が持つ相対リンク `../../repository/editeur/pdf/PNOVITI2008/CDCCornas.pdf` を絶対化して取得すると **HTTP 404・49,833 B の HTML** が返る（`file` は `HTML document text` と判定）。ブリーフ §7b の「INAO の推測ファイル名は HTTP 200 で HTML を返す」に対応する事象で、**本件では 404 が付いた**。**製品頁経由の BO-Agri 束から取るという原則は有効。**
- ⚠️ `CDX-119`: **2014/2015 を支配したのは `décret n° 2011-1829 du 7 décembre 2011` 版**（🏢 `aoc-cornas.fr/aoc-cornas.html` が明記）。**その版の本文は未取得。**本ドシエの CDC 数値はすべて 2024 年版のものであり、2011 年版との異同は未検証。

**🏢 syndicat AOC Cornas（`www.aoc-cornas.fr`）** — robots.txt は存在せず（サーバの `Objet non trouvé!` ページを返す）＝ 取得制限なし
- `/` `aoc_cornas_home.html`（27,229 B）／ `/histoire.html`（36,100 B・textlen 20,531・**`[Jj]uge` 0 hit**）／ `/aoc-cornas.html`（16,497 B）／ `/cornas-producteurs.html`（78,561 B / md5 `afd44ef8e379108ada9a437c1d0e5c4a`・textlen 21,573・**`[Jj]uge` 0 hit**）／ `/mentions-legales.html`（19,329 B）
- 🔴 **本文抽出は `<!--` / `-->` を空白に置換してから実施**（ブリーフ §7b）。殻化の兆候なし（textlen が実質的な本文量と整合）。
- 生産者ディレクトリから抽出したメールアドレス 66 件・外部リンク 55 件を全数走査したが、**`juge` を含むものは 0 件**（＝ `CDX-125` の「機関ディレクトリの外部リンクからドメインを得る」経路が本件では成立しない）。

**📄 Internet Archive**
- CDX `url=aoc-cornas.fr&matchType=domain&collapse=urlkey&limit=1000` → `cdx_aoccornas.json`（34,591 B / md5 `dea28bf0cd94a43071acd2fc4b9dc7ba`）: **181 URL**・2019-07-23 〜 2025-12-31・PDF 2・status `200` 137 / `404` 19 / `301` 5 / `-` 20
- CDX `url=aoc-cornas.fr/cornas-producteurs.html` → `cdx_producteurs.json`: **13 snapshot**（最古 2019-08-19）
- 本文取得（CDX の `original` を逐語で使用・ブリーフ §7b）: `https://web.archive.org/web/20190819093717/https://www.aoc-cornas.fr/cornas-producteurs.html` → `arch_producteurs_2019.html`（84,326 B / md5 `ed91ab62cca3c16f0f80e40248339956`・textlen 19,031・**`[Jj]uge` 0 hit**）
- CDX `url=vins-rhone.com&matchType=domain` → `cdx_vinsrhone.json`（203,159 B / md5 `6f41b698bed5377c9e785512ecbb0bc6`）: 1,000 URL（上限）・1998-01-31 〜 2026-07-30・**2014/2015 を挟む**・`juge` を含む URL 0 件

**🏛 Agence Bio（`opendata.agencebio.org`）**
- `?siret=32429692000014` → `bio_siret.json`（24 B / md5 `5d8520bb84f57e2157b746e3c8dc0fea`・`nbTotal` = 0）
- `?nom=juge` → `bio_nom_juge.json`（14 件・07 県 0 件）
- **陽性対照** `?nom=leflaive` → `bio_control.json`（4 件・1998 年の `datePremierEngagement` を含む）

**🏛 HVE annuaire**
- `https://static.data.gouv.fr/resources/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/20250730-125900/annuaire-des-exploitations-hve-juin-2025.csv` → `hve_juin2025.csv`（3,240,226 B / md5 `19eb9c2c48978f71f08eee0b1898e5ae`）
- **`csv.reader`（区切り `;`）で 25,330 行**（`CDX-98` 遵守・`grep` 不使用）。**陽性対照 `SAS T.P.A.` = 1 行取得**（`LEFLAIVE` は使わない）。`juge` = 3 行（すべて Hérault の `MAS DU JUGE`）。commune `CORNAS` = 1 行（別生産者）。

**🏛 BODACC（`bodacc-datadila.opendatasoft.com`）**
- `q=324296920` → `bodacc_juge.json`（`nhits` = **0**）
- **陽性対照** `q="CORNAS" juge` → `bodacc_ctrl.json`（`nhits` = 54）＝ データセットは応答している
- ⚠️ 農業個人事業は RCS 非登録のため BODACC に載らないのが通常。**この 0 件に signal は無い**（`CDX-123` 型）。

**🏛 TTB COLA — 🔴 本 session で閉鎖（`CDX-46` に従いバッチ内 1 回再試行済み・計 5 リクエスト）**
- **陽性対照** `https://www.ttb.gov/` → `cola_control_ttb.html`（118,518 B / md5 `5b535e6408fed6c4d77a0a0bbfca2372`・challenge 文字列なし・textlen 15,159）＝ **TTB 本体は開いている**
- ブランド検索 3 クエリを**別々に**実行（`CDX-97`・日付で絞らない・`D-2026-08-08-02`）:

| クエリ | ファイル | byte | md5 | `Your support ID is` | support ID |
|---|---|---|---|---|---|
| `brandName=JUGE` | `cola_JUGE.html` | 46,868 | `7b983c2952960da36f37f9b52c31269f` | **あり** | 5964387807086133929 |
| `brandName=MARCEL+JUGE` | `cola_MARCEL_JUGE.html` | 48,884 | `5457842b8845dfb1bcefeb81540fc2f6` | **あり** | 5964387807083718392 |
| `brandName=DOMAINE+MARCEL+JUGE` | `cola_DOMAINE_MARCEL_JUGE.html` | 48,060 | `d67ce2ab4d1b73394bfb22bf6326248a` | **あり** | 5964387807089212203 |
| 再試行（cookie jar 併用・検索フォーム頁） | `cola_retry_form.html` | 50,552 | `1d81920611ca2ec90395548cbbd898ff` | **あり** | 5964387807086134265 |
| 再試行 `brandName=JUGE` | `cola_retry_JUGE.html` | 48,676 | `0fee206351dc052b053a6b78c33d28af` | **あり** | 5964387807089212283 |

- 🔴 **判別は md5 ではなく body 文字列で行った**（ブリーフ §7b）。5 件すべて md5 が相違し byte も相違するが、5 件すべてに `Your support ID is:` と `Please enable JavaScript` が存在 ＝ **全件 CAPTCHA challenge**。md5 相違を「検索が走った」と読んではならない。
- **label 画像は 1 枚も取得していない**（検索自体が通っていないため。`CDX-86` の 1 session 1 枚ルールに抵触せず）。
- 🔴 **したがって「ボトルに実際に何が刷られているか」「誰が輸入者・申請者か」は未取得（not retrieved）である。未登録（not registered）ではない。**

**辞退した URL（robots.txt / ToS 遵守・`D-2026-08-06-12`）**
- `www.sommpicks.com` — robots.txt に `User-agent: ClaudeBot` / `Disallow: /` を明示。**辞退 URL 数 = 2**（`/products/2015-franck-balthazar-cornas-100-purchased-fruit-from-marcel-juge-750ml`、`/collections/producer-marcel-juge`。加えて `/products/1984-marcel-juge-cornas-cuvee-c-750ml` を含めれば 3）。
- 🔴 **失われた具体的情報**: ① **2015 年に Franck Balthazar が Juge の葡萄を「100% 購入」して造ったとされる商品の説明文**（＝ Juge が晩年に葡萄を売っていたのか、いつからかを示す可能性があった唯一の手掛かり）② **`Cuvée C` の 1984 年ボトルの記述**（＝ キュヴェ区分の実在と表記形を示す可能性があった）。**この 2 点が取れなかったことが `label = null` の意味判定を保留させている直接原因。**

**⚠️ 三次（事実の根拠にしていない。矛盾の記録用）**
- `crushwineco.com/blogs/offers/…`（robots.txt は `/blogs/*+*` のみ Disallow・本 URL は許可）→ `ter_crush.html`（109,930 B / md5 `1cd2155652c1cc5cc5a3594341a88977`）
- `www.thatcherswine.com/products/2015-marcel-juge-cornas-4` → `ter_thatcher2015.html`（409,061 B）／ `…/2014-marcel-juge-cornas-1` → `ter_thatcher2014.html`（398,544 B）

**🔴 本調査で実測した「機関に見える罠」**
- `https://www.vinsrhone.com/robots.txt` は HTTP 200 で `User-agent: * / Allow: / / LLM-Policy: /llms.txt / Sitemap: /sitemap.xml` を返し、**完全に正規のサイトに見える**。しかし `/llms.txt` の本文は `www.vinsrhone.com is a domain name currently listed for sale on GoDaddy's aftermarket` ＝ **売却中のパーキングドメイン**。Inter Rhône の実ドメインは **`vins-rhone.com`（ハイフンあり）**で、これは 🏢 syndicat の外部リンクから得た。→ `vinsrhone_llms.txt`（589 B）。**`CDX-126` の新型: パーキングドメインが robots.txt と LLM 向けポリシーファイルを備えて機関サイトを騙る。**

## Confidence

- `reached_70`: **false**
- `estimated_completeness`: **66%**
- `confidence`: **medium**（🏛 に立脚する部分は high、造り手固有の部分は low）

| 節 | 完成度 | 必須 | 天井を決めた理由 |
|---|---|---|---|
| Identity | 95% | ✅ | 🏛 登記で商号・SIREN/SIRET・法形態・代表者・NAF・同姓除外まで確定 |
| Overview | 78% | ✅ | 骨格は 🏛 で立つが、造り手の性格・規模を語る一次が皆無 |
| History | **35%** | — | 🔴 開業日と閉鎖日の 2 点しか無い。承継・引退の経緯、耕作面積、いつ醸造を止めたかがすべて空白 |
| Location | 88% | ✅ | 🏛 登記住所（座標付き）＋ 🏛 CDC の単一コミューン規定。**区画（lieu-dit）が特定できず -12** |
| **Farming** | **55%** | ✅ | 🔴🔴 **天井を決めた節。**認証 3 経路すべて「記録なし」で、造り手自身の農法言明が 0。法定の栽培規定（密度・剪定・échalas・収量）で埋めたが、これは**Cornas 全体に等しく当てはまる**内容であり Juge 固有ではない |
| Winemaking | 45% | — | CDC の禁止規定（40 ℃ 超加熱・木片）は 🏛 で確実だが、個人の手法は 0 |
| Style | 30% | — | 一次 0。AOC 一般記述と三次のみ。**しかも三次内部で評価が割れている** |
| Important Cuvées | **60%** | ✅ | OBP 2 行 ↔ canonical 2 件の紐付けは実測で確定（＝ 必須要件は満たす）。🔴 **`label = null` の意味判定ができず -40**（sommpicks の robots 辞退と COLA challenge が直接原因） |
| Staff Notes 芯 3 点 | 85% | ✅ | 🏛 に完全に立脚する 3 点を書けた |
| ⚠️ 言ってはいけないことリスト | 92% | ✅ | 10 項目。薄い生産者ほど重要度が上がるという原則通り、本節が実質的な成果物 |
| Canonical Conflict | 90% | — | 区画名の日英不一致 ＋ 他生産者キュヴェ名との一致という独立 2 証拠で escalate |

🔴 **bar に届かなかった理由を数字で言うと**: 必須 5 節のうち **Farming（55%）と Important Cuvées（60%）** の 2 節が天井を作った。**両方とも「造り手の一次発信が存在しない」という同一原因**に帰着する（`D-2026-08-08-12` の第 1 項が不成立）。捏造や一般論での水増しはしていない。

## Open Questions

1. 🔴 **2014 / 2015 の葡萄を実際に栽培・醸造・瓶詰めしたのは誰か。** 🏛 登記は法人の存続（〜2017-12-31）しか語らない。**登記の存続 ≠ 実際の耕作。**解決経路 = 🏛 TTB COLA（申請者・輸入者・ボトル表記）。本 session は challenge で全滅。**次バッチで再試行すべき最優先項目。**
2. ❓ **`label = null` は「刷る名が無い」のか「刷られた名を取りこぼした」のか。** `Cuvée SC` / `Cuvée C` が 2014/2015 にも存在したかを、一次または 🏛 COLA の label 画像で判定する必要がある。
3. ❓ **Juge の区画（lieu-dit）と面積。** canonical は 2 つの異なる区画名を主張するが、どちらも裏が取れない。🏢 syndicat・🏛 INAO のいずれにも lieu-dit の記載がない。
4. ❓ **2011 年版 cahier des charges（décret n° 2011-1829）の本文。** 2014/2015 を法的に支配した版。現行版との数値の異同が未検証（`CDX-119`）。
5. ❓ **Franck Balthazar と Juge の葡萄の関係。** 三次に「2015 年に Juge の葡萄を 100% 購入」とする商品が存在するが、当該頁は robots.txt により辞退。**もし事実なら「Juge は晩年、自分では醸造せず葡萄を売っていた」ことになり、論点 1 の答えを変える。**
6. ❓ **Agence Bio が廃業事業者の履歴をどこまで保持するか。** 保持しないなら、本件の 0 件は「有機でなかった」ことの根拠にならない。陽性対照（Leflaive 1998）は現存法人であり、この問いに答えていない。
