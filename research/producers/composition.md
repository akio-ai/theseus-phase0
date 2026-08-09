# Composition

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない**（実測 **928 records / 383 distinct producers**・`CDX-69`。**384 とは書かない**）。
> 🔴 **それどころか canonical にはオレゴン州のレコードが 1 件も無い**（後述・`Willamette` / `Eola` / `Chehalem` / `Oregon`（州として）の全文一致 0）。
> 本書は昇格前の研究記録であり、**canonical も OBP も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身が現に公開している一次資料** —— 🔴 **本ドシエでは 1 件も存在しない。**
>    **ドメインを導出する 3 経路（機関ディレクトリの外部リンク／機関フィシュの記載メール／登記住所と RDAP の突合）が全部閉じたため**（→ §Step 0）。
> `📄` **Internet Archive による同一生産者ドメインの復元** —— 🔴 **同上の理由で空。**
>    **`CDX-93` / brief 規則 3「名前の順列によるドメイン推測は通算 0/33」に従い、推測ドメインは 1 つも叩いていない。**
> `🏛` **公的登記・法令・統計** —— 本書では
>    **TTB FOIA List of Permittees（`FRL_Wine_Producer_and_Blender_Permit_List.csv`）**／
>    **eCFR 27 CFR § 9.205（Chehalem Mountains AVA）**・**§ 9.202（Eola-Amity Hills AVA）**・**§ 9.90（Willamette Valley AVA）**・**§ 4.23**・**§ 4.25**／
>    **Federal Register（T.D. TTB-56 / E6-20018・federalregister.gov）**／
>    **Oregon Secretary of State 事業登記（data.oregon.gov `tckn-sxa6`）**／
>    **OLCC 酒類免許（data.oregon.gov `srxe-qkm2`）**／
>    **OAR 845-010-0915 / -0920 / -0923**（⚠️ 官定ホストが到達不能・後述）／
>    **recherche-entreprises（INSEE-RNE）**
> `🏢` **業界団体・機関出版** —— **Chehalem Mountains Winegrowers**・**Eola-Amity Hills Winegrowers**（いずれも会員名簿の全数列挙）
> `⚠️` 出典間の食い違い／出典の沈黙 ・ `🔍` THÉSEUS 内部から機械的に導出
> `❓` 未解決 ／ `🖋` Akio 専用。**他者は書かない・書き換えない**
>
> 更新: 2026-08-09 ／ 生産者ドメイン: 🔴 **未確定（導出経路が全閉鎖）**
>
> ### OBP 該当行（2 行・両方 2023・両方 $280）
>
> | source_row_id | section | 印字 | vintage | match_state | producer_state | confidence |
> |---|---|---|---|---|---|---|
> | `obp-beverage-2026-08:641f5939d2` | `UNITED STATES \| WHITE > WILLAMETTE` | **Eola-Amity Hills Chardonnay** | 2023 | `unresolved` | 🔴 `unresolved` | 0.0 |
> | `obp-beverage-2026-08:e25ed25391` | `UNITED STATES \| RED > WILLAMETTE` | **Chehalem Mountains Pinot Noir** | 2023 | `unresolved` | 🔴 `unresolved` | 0.0 |
>
> ⚠️ **両行の `evidence` は「canonical 384 生産者に一致・別名・近似いずれも無し」と書く。384 は誤り（実測 383・`CDX-69`）。本書はこの数字を再掲しない。**
>
> ---
>
> ### 🔴 Step 0 —— アーカイブ・プローブと、**叩くべきドメインが 1 つも導出できなかったこと**
>
> **brief 規則 1（`D-2026-08-08-14` / `-18`）**: プローブは仕事を順序づけるが、拒否はしない。走らせ、記録し、結果に関わらず調査を続ける。
> 🔴 **本件では、走らせる対象そのものが導出できなかった。**
>
> | 導出経路（brief 規則 3 が許す 3 つ） | 結果 |
> |---|---|
> | ① 機関ディレクトリの外部リンク | 🔴 **閉鎖。**🏢 Chehalem Mountains Winegrowers 会員 **55 件全数**・🏢 Eola-Amity Hills Winegrowers 掲載 **44 件全数**を sitemap から列挙し、`composition` の一致 **0**。<br>🏢 Willamette Valley Wineries Association の REST は **HTTP 403 `Invalid credentials`**（Batch 23 時点では列挙できた経路・後述）。🏢 Oregon Wine Board（`oregonwine.org`）は **Cloudflare interstitial**。 |
> | ② 機関フィシュに印字されたメールドメイン | 🔴 **閉鎖。**そもそも掲載が無いため、フィシュが存在しない。 |
> | ③ RDAP registrant × 登記住所の突合 | 🔴 **閉鎖。**突合すべき登記住所が存在しない（→ §Identity）。 |
>
> → 🔴 **したがって `✅` と `📄` の両層は空。これは「声が無かった」の証明ではなく、「本書の許された経路では声に到達できなかった」という記録である。**
>
> **プローブ装置自体は生きている（陽性・陰性対照つき）**:
>
> | 照会 | 返り値 |
> |---|---|
> | 📄 **陽性対照** `anticaterra.com`・`matchType=domain`・`collapse=urlkey` | **1,364 URL**（103,559 bytes） |
> | 📄 **陰性対照** `zzzqqnope-notarealdomain-xyz.com`・`matchType=domain` | **HTTP 200・0 bytes・0 行** |
>
> 🔴 **`CDX-176`（`matchType=prefix` の空は不在ではない）に従い、対照は両方 `matchType=domain` で取った。**
>
> ---
>
> ### 🔴🔴 本ドシエ最大の収穫 —— **US の登記スタックは、この生産者を 1 行も持っていない。そしてそれは欠陥ではなく設計である。**
>
> **`Composition` は、US の生産者を同定するために Batch 23 が地図化した 5 系統すべてに、1 行も現れない。**
> **しかも 5 系統すべてで陽性対照が生きていた。**「経路が死んでいたから見えなかった」ではない。
>
> | 系統 | `Composition` | 🔴 **陽性対照（経路が生きていた証明）** |
> |---|---|---|
> | 🏛 **TTB Wine Producer & Blender Permit List**（18,054 permit） | 🔴 **0**（`COMPOSIT` 部分一致でも 0） | `MAKK` 2 ／ `BERGSTROM` 1 ／ `CRISTOM` 1 ／ `CHEHALEM` 3 |
> | 🏛 **Oregon SoS 事業登記**（1,570,523 行） | ⚠️ **5 法人が名前に `COMPOSITION` を含むが、1 つもワイン事業でない**（→ §Identity の罠） | 陰性対照 `ZZZQQNOPE` → 0 |
> | 🏛 **OLCC 酒類免許**（22,417 免許） | 🔴 **`trade_name` 0 ／ `licensee_name` 0** | `ANTICA` 2 ／ `WINE` 2,291 ／ `A` 17,878 ／ `ZZZQQNOPE` 0 |
> | 🏢 **AVA 生産者組合 2 つ**（会員 55 + 掲載 44） | 🔴 **0** | Eola-Amity 側に `antica-terra` が実在 |
> | 🏛 **INSEE-RNE（recherche-entreprises）** | 🔴 **0** | `ROMANEE CONTI` → 4 ／ `ZZZQQNOPEXYZ` → 0 |
>
> 🔴🔴 **理由は明快で、そして US 固有である: これらの登記はすべて「法人」か「premises」を鍵にしており、「ブランド」を鍵にしていない。**
> **フランスでは生産者名がほぼそのまま登記名になるため、`recherche-entreprises` にブランド文字列を投げれば当たる。**
> **US では、ブランドは法人名でも免許名でもなく、他人の permit の下で流通しうる。**
> 🔴 **ブランド → 法人を機械的に解ける US の公的経路は、実質 2 つしかない: TTB COLA と USPTO 商標。**
> 🔴 **本セッションでは前者が画像 CAPTCHA、後者が API キー必須で、両方とも通らなかった。**（→ `CDX-215` / `CDX-218`）
>
> ---
>
> ### 🔴 本ドシエ第 2 の収穫 —— **ブリーフの前提が、実測と食い違った（brief 規則 12 の発火）**
>
> **ブリーフは「COLA is reachable this batch」と述べ、`?action=search` を含む完全なレシピを与えている。**
> 🔴 **本セッションの実測では、COLA は `Total Matching Records:` にも `No results were found` にも到達しない。**
> 🔴 **`publicSearchColasBasic.do?action=search`（GET）も `publicSearchColasBasicProcess.do?action=search`（POST）も、
> `Your support ID is:` を含む F5 Shape の *画像 CAPTCHA*（`What code is in the image?`）を返した。**
> 🔴🔴 **陽性対照 `BOLLINGER` も同一の CAPTCHA を返した。**
> → **brief 規則 4 / `CDX-111` により、本書は COLA について「不在」を一切主張しない。**
> → **CAPTCHA の突破は行っていない**（THÉSEUS の運用制約上も、bot 検出の回避は禁止）。（→ `CDX-215`）

---

## Identity

### 生産者名 —— canonical に何と書くべきか

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Composition`**（2 行とも同一・`source_producer_raw`） |
| **正規化キー** | 🔍 `composition` |
| 🔴 **法人名（登記）** | 🔴 **未確定。**US・仏いずれの登記にも該当が無い |
| 🔴 **TTB Basic Permit** | 🔴 **無し**（operating name にも owner name にも `COMPOSIT` の一致 0） |
| 🔴 **OLCC 免許** | 🔴 **無し** |
| **自ドメイン** | 🔴 **未確定**（導出 3 経路が全閉鎖・§Step 0） |
| **canonical の該当** | 🔴 **0 件**（producer 完全一致・別名・近似すべて 0。全文検索の `composition` 5 件はフランス語散文の一般語） |

🔴 **したがって本ドシエは、Batch 23 の Antica Terra が達成した「US 版・サイト真正性ゲートの 5 点収束」を、1 点も満たせていない。**
**（① 州登記番号 ② registered agent ③ TTB permit の owner ④ RDAP 登録日 ⑤ Archive 初出 capture —— 5 点すべて未取得。）**

### 🔴🔴 名前一致の罠 —— **`COMPOSITION LLC` を法人と書いてはならない**

🏛 Oregon SoS の active 登記に `COMPOSITION` を含む法人は **5 件**ある。**1 つもワイン事業ではない。**

| 登記番号 | 名称 | 種別 | 登記日 | 所在 | 判定 |
|---|---|---|---|---|---|
| `71983283` | `COMPUTER COMPOSITIONS` | ASSUMED BUSINESS NAME | 1999-11-09 | Tigard | 無関係 |
| `178676293` | `LAKE COMPOSITION AND EDITING` | ASSUMED BUSINESS NAME | 2021-02-23 | Lake Oswego | 無関係 |
| `187391090` | `COMPOSITION WEALTH, LLC` | FOREIGN LLC（CA 法人） | 2021-09-24 | 登記代理人 Portland／本店 Los Angeles | 無関係（資産運用） |
| `234679595` | `DAVEY COMPOSITION ROOFING` | ASSUMED BUSINESS NAME | 2024-12-31 | Dorena | 無関係（屋根工事） |
| 🔴 `260558391` | 🔴 **`COMPOSITION LLC`** | DOMESTIC LLC | 🔴 **2026-07-22** | Hillsboro（Washington 郡）／agent `ARLENE RODRIGO-ROSILLO` | 🔴🔴 **最も危険な偽陽性** |

🔴🔴 **`COMPOSITION LLC` は「名前が完全一致する Oregon の domestic LLC」であり、雑に読めば正解に見える。**
**だが ① 登記日が `2026-07-22` ＝ **OBP の 2023 ヴィンテージの収穫から 3 年後**、② 所在が Hillsboro（Chehalem Mountains AVA の北の郊外都市）、
③ OLCC の酒類免許を 1 件も持たない、④ TTB permit を持たない。**
🔴 **`CDX-129`（ヴィンテージを造った法人が今日存在するとは限らない）の *鏡像*: 「今日存在する同名法人が、そのヴィンテージを造った法人とは限らない」。**
**本書はこの登記を `Composition` の法人格として採用しない。**（→ `CDX-219`）

### ⚠️ 人物 —— **本書は誰の名前も書かない**

⚠️ **`Composition` の創業者・醸造責任者について、本書は brief が許す出典クラスから 1 件も事実を取得できなかった。**
🔴 **一般 web 検索は人物名を返すが、返した先はすべて雑誌・輸入元・小売である。**
**brief「Official sources only」により、これらは事実として採用できない。**
🔴 **人物名を「たぶん正しいから」書くことは、本プロジェクトで最も避けるべき捏造の形である。**（→ §Staff Notes must-not-say・§Open Questions 1）

🏛 検証した公的経路と、その結果:

| 照会 | 結果 |
|---|---|
| 🏛 Oregon SoS `last_name` 完全一致 `VILLAINE` / `DE VILLAINE` | **0 行** |
| 🏛 Oregon SoS `last_name` 完全一致 `RANK` | **8 行**（Bend / Lincoln City / Salem / Eagle Creek / Portland。**ワイン事業は 0**） |
| 🏛 Oregon SoS `business_name` 部分一致 `VILLAINE` | **1 法人**（`VILLAINESS GENETICS`・Brownsville・無関係） |
| 🏛 TTB permit list `VILLAINE` | **0** |
| 🏛 INSEE-RNE `nom_personne=VILLAINE` | 3,051 件（`VILLAIN` を含む広域一致）。**ワイン関連の該当を特定できず** |
| 🏛 INSEE-RNE `q=COMPOSITION` + NAF `01.21Z`（ブドウ栽培） | **0** |

---

## Overview

🔍 **OBP は `Composition` を「UNITED STATES > WILLAMETTE」の白・赤 2 セクションに、同一価格 $280 で 1 本ずつ置いている。**
🔍 **2 本は同一ヴィンテージ（2023）で、産地が異なる 2 つの AVA を名乗り、品種が異なる。**

🔴 **公的層から確定できた「この生産者の形」は、次の 1 点に尽きる。**

> 🏛 **`Composition` は TTB の Wine Producer permit を持たない。**
> → **したがって、この 2 本を物理的に醸造した施設は、他者名義の permit の下にある。**
> **US では bonded premises（permit 保有者）とブランド保有者が別人であることが完全に合法かつ一般的で、
> `alternating proprietorship` / `custom crush` の形をとる。**
> ⚠️ **どちらの形態かは本書では確定できない。COLA（ラベル承認）の `Bottled by` / `Produced by` 表記が唯一の公的な決着手段であり、本セッションでは到達できなかった。**

🔴 **規模（面積・生産量・従業員数）は、Antica Terra ドシエが記録したとおり US の公的層に存在しない。**
**さらに本件は登記行が 1 行も無いため、Antica Terra が取れた最低限（登記日・agent・premises 住所）すら取れていない。**

⚠️ **産地統計も届かない**: 🏢 Oregon Wine Board のセンサスは本セッションでは **Cloudflare interstitial** により取得できなかった。
**（Batch 23 が記録したとおり、そもそも同センサスは Eola-Amity Hills も Chehalem Mountains も独立集計せず、「North Willamette Valley」が最小単位である。）**

---

## History

🔴 **本セクションは実質的に空である。**

**brief が許す出典クラス（生産者自身／その旧ドメインの Archive／公的登記・法令／機関出版）から取得できた「日付」は、ゼロ件。**

| 取れなかったもの | 理由 |
|---|---|
| 創業年 | 🔴 登記が無い（州・連邦・仏すべて） |
| 初ヴィンテージ | 🔴 COLA 未到達（`CDX-215`） |
| ドメイン登録日（RDAP） | 🔴 ドメインが未確定（§Step 0） |
| Archive 初出 capture | 🔴 同上 |

⚠️ **一般 web 検索は創業の経緯・初ヴィンテージ年・関係者を返す。すべて雑誌・輸入元・小売であり、本書はそれらを事実として採用しない。**
🔴 **「読んでいない一次資料の要約」も「非公式二次資料の転記」も書かない。**（→ §Open Questions 1）

**参考として、産地側の歴史のみ公的に確定している**（→ §Location）:
🏛 **Chehalem Mountains における最初のブドウ畑取得は 1968 年、`Dick Erath` が Yamhill 郡 Dopp Road に 49 acres を購入したもの。植栽は 1969 年春。**（71 FR 68460）

---

## Location

🔴 **OBP の 2 行は、オレゴンの入れ子 AVA 構造の中で、意図的に対になっている。**
**白＝ Eola-Amity Hills（Polk / Yamhill 郡）、赤＝ Chehalem Mountains（Clackamas / Yamhill / Washington 郡）。両者は Willamette Valley AVA の中の別々の丘陵で、隣接していない。**

### 🏛 Chehalem Mountains AVA —— 法定の定義（**赤の産地**）

| | |
|---|---|
| **根拠条文** | 🏛 **27 CFR § 9.205** |
| **設定 Treasury decision** | 🏛 **T.D. TTB-56**・**71 FR 68462**・**2006-11-27 公示** |
| **公示文書** | 🏛 **E6-20018**「Establishment of the Chehalem Mountains Viticultural Area (2002R-214P)」・**71 FR 68458** |
| **発効日** | 🏛 **2006-12-27** |
| **申請番号** | 🏛 **2002R-214P** |
| **提出者** | 🏛 **`Alex Sokol-Blosser`（North Willamette Valley AVA Group 幹事）**。**申請書の執筆は `David Adelsheim`・`Paul Hart`・`Richard Ponzi` の 3 名** |
| **NPRM** | 🏛 **Notice No. 18・68 FR 57840・2003-10-07**。**寄せられた 8 件のコメントは全件が設定に賛成** |
| **所在** | 🏛 **Clackamas 郡・Yamhill 郡・Washington 郡** |
| **面積** | 🏛 **106.6 平方マイル ＝ 68,265 acres** |
| **申請時（2002）の規模** | 🏛 **ブドウ畑 80 以上・計 1,100 acres 超・商業ワイナリー 12 軒** |
| **内包する AVA** | 🏛 **Ribbon Ridge AVA（27 CFR § 9.182）を南西境界内に内包する** |
| **地図** | 🏛 **USGS 1:24,000 6 葉** —— Newberg / Dundee / Laurelwood / Scholls / Beaverton / Sherwood |
| **境界** | 🏛 **全 45 節。200 ft / 240 ft / 250 ft の 3 本の等高線を継ぎ合わせる**（Eola-Amity Hills が 200 ft 1 本で足りるのと対照的） |
| **位置** | 🏛 **ポートランド南西 約 19 マイル・太平洋から内陸 45 マイル** |

### 🔴🔴 本 AVA の決定的な特徴 —— **申請書自身が「土壌は識別根拠にならない」と明言している**

🏛 **71 FR 68461**:
> 🏛 "The petition **emphasizes that the diverse Chehalem Mountains soils fail to qualify as a distinguishing feature** for this viticultural area petition."
> 🏛 "The Chehalem Mountains soils, with their variety of parent material types, **lack distinction** from the surrounding Willamette Valley floor and hill formations."

🏛 **識別根拠として採用されたのは `terrain`・`elevation`・`climate` の 3 つのみ。**

🔴🔴 **これは Batch 23 が Eola-Amity Hills で記録した構造と正反対である。**
**Eola-Amity Hills では「Nekia / Gelderman の浅さと低い保水力」という土壌の性質こそが、北の Dundee Hills から区別する決定的根拠だった。**
**Chehalem Mountains では、同じ TTB の同じ手続きの中で、土壌が明示的に *棄却* されている。**
🔴 **したがって「オレゴンの AVA は土壌で分かれている」と一般化してはならない。同じ Willamette Valley の中で、根拠の種類が AVA ごとに違う。**（→ §Staff Notes 芯）

🏛 **参考までに、申請書が列挙した（そして識別根拠から外した）土壌**:

| 部位 | 土壌 |
|---|---|
| Ribbon Ridge スパー（南西・赤ブドウが多い） | 🏛 **Willakenzie 系の堆積岩由来土壌** |
| 中央〜南部（白ブドウとピノ・ノワールの大規模植栽） | 🏛 **Jory 系を主とする玄武岩由来土壌** |
| 中央部 | 🏛 **Laurelwood 系を主とするレス（loess）土壌** |
| 山麓 | 🏛 **沖積土壌**（境界線より下・除外される） |

🔴 **申請書の論理は「これらはいずれも境界の外側にも同じものがある」——
Willakenzie は Yamhill 川流域に、玄武岩土壌は Dundee Hills と Eola Hills 東側に、
風成土壌は Tualatin 盆地の Cooper / Bull Mountain に、沖積土壌は谷底に、それぞれ同種のものが存在する。**

### 🏛 地形・標高・気候（＝実際の識別根拠）

| | |
|---|---|
| **地形** | 🏛 **長さ 20 マイル超・幅 5 マイルの単一連続地塊。**Ribbon Ridge と Parrett Mountain の 2 つのスパーを持つ。Tualatin 川流域と Chehalem 谷を隔てる |
| **最高点** | 🏛 **Bald Peak 1,633 ft**（`Oregon Geographic Names`: "These are the highest mountains in the Willamette Valley"） |
| **周囲の谷底** | 🏛 **200 ft 以下** |
| **畑の標高帯** | 🏛 **大多数が 200 ft 〜 1,000 ft 等高線の間** |
| **200 ft 以下を除外する理由** | 🏛 **沖積土壌が深く肥沃で保水力が高く、生育期を延ばして成熟を遅らせる。加えて谷底は霜のリスクが高い** |
| **年降水量** | 🏛 **低標高 37 インチ 〜 Bald Peak 約 60 インチ**（出典: `Atlas of Oregon` 2nd ed., University of Oregon Press, 2001） |
| **周囲との対比** | 🏛 Hillsboro / Beaverton・French Prairie・Portland 空港 いずれも **36 インチ**。海岸山脈は **100 インチ超** |
| **参照値（他 AVA）** | 🏛 **Eola Hills（最高 約 1,160 ft）40–48 インチ ／ Dundee Hills（最高 1,067 ft）40–44 インチ** |
| 🔴 **積算温度の幅** | 🏛 **南麓 2,200 degree days 超 〜 高峰の北面 1,800 degree days 未満**（Oregon Climate Service） |
| 🔴 **その帰結** | 🏛 **年 400 degree-day の差は、ピノ・ノワールの成熟期に典型的に 3 週間の差を生む**（申請書の記述） |

🔴 **「Willamette Valley の中で最も温度差の大きい産地」というのが、この AVA の申請書が主張する核心。**
**単一の性格ではなく、幅そのものが特徴として登録されている。**

### 🏛 Eola-Amity Hills AVA —— 法定の定義（**白の産地**）

| | |
|---|---|
| **根拠条文** | 🏛 **27 CFR § 9.202** |
| **改正履歴（条文末尾）** | 🏛 **T.D. TTB-51・71 FR 40404・2006-07-17** ／ **T.D. TTB-155・83 FR 64279・2018-12-14** |
| **所在** | 🏛 **Polk 郡・Yamhill 郡** |
| 🔴 **上位 AVA との関係** | 🏛 **条文が明示的に "entirely within the Willamette Valley viticultural area" と書く** |
| **地図** | 🏛 **USGS 1:24,000 6 葉** —— Rickreall / Salem West / Mission Bottom / Dayton / McMinnville / Amity |
| **境界** | 🏛 **全 16 節。起点は Rickreall 図葉の State Highway 22 × Rickreall Road**（T.D. TTB-155 による訂正後）。**大半が 200 ft 等高線を辿る** |

🔴🔴 **条文レベルの非対称を 1 つ記録する。**
**§ 9.202(c) は「Willamette Valley AVA に完全に内包される」と *条文本文で* 述べる。**
**§ 9.205(c) には同じ文言が無い**（Willamette Valley との関係は Federal Register の前文が "lies in the northern region of the Willamette Valley viticultural area" と述べるにとどまる）。
⚠️ **したがって「Chehalem Mountains は Willamette Valley に内包される」を § 9.205 から直接引用することはできない。前文（71 FR 68458）を引くこと。**

### 🔴🔴 OBP の 2 行のラベル表示が、法的に何を保証しているか —— **そして 2023 年からもう 1 つ増えた**

| 保証内容 | 🏛 連邦（27 CFR Part 4） | 🏛 **オレゴン州（OAR 845-010）** | 実効値 |
|---|---|---|---|
| **単一品種名（`Chardonnay` / `Pinot Noir`）** | **75%**（§ 4.23(b)。かつ当該 75% 全量が表示産地内産） | 🔴 **90%**（845-010-0915(1)） | 🔴 **90%** |
| **AVA 名（`Eola-Amity Hills` / `Chehalem Mountains`）** | **85%**（§ 4.25(e)(3)(ii)） | 🔴 **全量オレゴン産＋当該 AVA 内 95%**（845-010-0920(2)） | 🔴 **95%** |
| **州内での仕上げ** | AVA 所在州内で fully finished（§ 4.25(e)(3)(iv)） | — | 必須 |
| **品種名を出すのに産地表示が必須か** | **必須**（§ 4.23(a)） | 845-010-0920(1)（class/type と同等の目立ちで併記） | 必須 |
| 🔴 **上位 AVA の併記** | **規定なし** | 🔴🔴 **845-010-0923(2)(6): 2023-01-01 以降、入れ子 AVA を名乗るラベルは brand label に別個の語句 `Willamette Valley` を印字しなければならない**（2 mm 以上・187 mL 超の容器） | 🔴 **必須** |

🏛 **OAR 845-010-0915(2) の 75% 緩和リスト（全 18 品種）** ＝ Cabernet franc / Cabernet Sauvignon / Carmenère / Durif (Petite Sirah) / Grenache (Garnacha) / Malbec / Marsanne / Merlot / Mourvèdre / Petit Verdot / Roussanne / Sangiovese / Sauvignon blanc (Fumé blanc) / Sémillon / Syrah / Tannat / Tempranillo / Zinfandel。
🔴 **`Pinot Noir` も `Chardonnay` も含まれない。オレゴンで最も厳しい 90% の側に置かれている。**

🔴🔴 **`CDX-217` —— OBP の印字は、法定のアペラシオン表示の *一部* でしかない。**
**OAR 845-010-0923(6) により、2023 年産の `Chehalem Mountains` / `Eola-Amity Hills` ラベルは、`Willamette Valley` を brand label に併記していなければならない。**
**OBP の `source_section` は `... > WILLAMETTE` であり、印字は `Chehalem Mountains Pinot Noir` である。**
→ 🔍 **すなわち OBP のメニューは、法定のアペラシオン・スタック（`Willamette Valley` + nested AVA）を、セクション見出しと行本文に分割して保持している。**
🔴 **canonical に `appellation` を 1 フィールドで持たせると、この階層は失われる。**（→ §Canonical Conflict）

### 🔴🔴 brief と先行ドシエの記述に対する訂正 —— **連邦法はオレゴンの 90/95 を AVA 表示に取り込んでいない**

**Batch 23 の Antica Terra ドシエは、`27 CFR § 4.25(b)(1)(iii)` を根拠に「連邦規則が州規則を自らの中に取り込んでいるため、オレゴンの 90%/95% は連邦法上も拘束力を持つ」と記述している。**
🔴 **本書が条文を読み直したところ、この機構は成立しない。**

🏛 **§ 4.25(b)(1) の柱書**:
> 🏛 "An American wine is entitled to an appellation of origin **other than a multicounty or multistate appellation, or a viticultural area**, if: … (iii) it conforms to the laws and regulations of the named appellation area governing the composition, method of manufacture, and designation of wines made in such place."

🔴 **柱書が「viticultural area を *除く*」と明記している。したがって (b)(1)(iii) は AVA 表示には適用されない。**
🏛 **AVA を規律する § 4.25(e)(3) には、米国産ワインについて州法適合を求める号が無い**（(iii) は外国産ワイン限定、(iv) は州内 fully finished のみ）。

→ 🔴 **オレゴンの 90%/95% は依然として拘束力を持つ。ただしそれは *州法として*（OLCC が執行する）であって、連邦規則が取り込んだからではない。**
**実効値の結論（90/95）は変わらないが、機構は変わる。**（→ `CDX-216`）

---

## Farming

🔴 **空である。1 件の事実も取得できていない。**

| 経路 | 結果 |
|---|---|
| ✅ 生産者自身の記述 | 🔴 **不可（ドメイン未確定）** |
| 🏛 **USDA Organic INTEGRITY** | 🔴 **経路自体が死んでいた。**月次 bulk `INTEGRITY_Export_20260801.xlsx`（Batch 23 が実際に使ったのと同じ URL パターン）が **HTTP 404・0 bytes**。20260701 / 20260601 / 20260501 も取得できず。<br>🔴 **同サイトの Blazor SPA は存在しないパスにも HTTP 200 を返すため、探索は無意味**（`CDX-106`・Batch 23 実測）。<br>🔴 **陽性対照を通せなかった以上、brief 規則 4 / `CDX-111` により「認証が無い」とは書かない。**（→ `CDX-220`） |
| 🏢 Demeter USA / LIVE / Salmon-Safe | ⚠️ **未照会。**そもそも照会すべき *法人名* が確定していない（`CDX-85`: US の認証レジストリは安定キーを持たず、法人名の文字列照合しかできない）。ブランド名だけでは引けないことが Batch 23 で実測済み |
| 🏛 AVA 規則 | 🔴 **農法を一切規定しない**（後述） |

🔴🔴 **`27 CFR § 9.205` / `§ 9.202` が定めるのは、名称・承認地図・境界の 3 つだけである。**
**収量上限も、仕立ても、灌漑の可否も、品種の限定も、醸造規定も、一切ない。**
🏛 **TTB 自身が公示文の中で明言している**:
> 🏛 "**Establishment of a viticultural area is neither an approval nor an endorsement by TTB of the wine produced in that area.**"（71 FR 68459）

🔴 **INAO の cahier des charges と AVA 設定規則は、見た目が似ていても法的性質がまったく違う。CDC は「守らねばならない規範」、AVA は「地理的事実の記述」。**
**US 生産者ドシエで最も起きやすい事故はこの混同である。**（→ §Staff Notes must-not-say）

⚠️ **一般 web 検索は栽培について具体的な主張（樹齢・乾地農法・ビオディナミ等）を返す。すべて雑誌・輸入元・小売由来であり、本書は採用しない。**
🔴 **`CDX-76` / `CDX-90` の観点から、認証の主張は「スコープ・日付範囲・保有法人」の 3 点が揃わなければ書けない。本件は 3 点とも無い。**

---

## Winemaking

🔴 **空である。**

- 🏛 **AVA 規則は醸造を規定しない。**
- 🏛 **§ 4.25(e)(3)(iv)** が課す唯一の醸造関連要件は「**AVA が所在する州の内部で fully finished されていること**」のみ。
  → **`Eola-Amity Hills` / `Chehalem Mountains` を名乗る以上、オレゴン州内で仕上げられている。それ以上は連邦法が何も要求しない。**
- 🔴 **`Composition` は TTB permit を持たないため、「どの施設で造られたか」を permit 台帳から特定することもできない。**
  **決着手段は COLA の `Produced and bottled by` 表記だが、本セッションでは CAPTCHA により到達不能。**（→ §Open Questions 2）
- ✅ **生産者自身の記述は、ドメインが未確定のため 1 文字も取得していない。**

---

## Style

⚠️ **空。本書はスタイルについて 1 つも一次的な根拠を持たない。**

🔴 **意図的に空にしている。**
**産地（2 つの AVA）と品種と価格（$280 × 2）から風味を推測して書くことは、本プロジェクトで最も避けるべき捏造の形。**
🔴 **`Composition` は英語の一般名詞であり、`CDX-93` が警告する「最も汚染された検索空間」そのもの。**
**ここで「らしい」文章を書けば、それが後段の全工程に伝播する。**（→ §Staff Notes must-not-say）

---

## Important Cuvées

🔍 **OBP が保持する 2 行が、本書の知る `Composition` のキュヴェ集合の全部である。**
🔴 **キュヴェの全数（現行ラインナップ）は確認できていない。**Antica Terra で使えた `sitemap` 列挙は、ドメインが無いため使えない。

### 🔍 `Eola-Amity Hills Chardonnay` 2023（OBP 白・$280）

| | |
|---|---|
| **OBP 印字** | 🔍 `Eola-Amity Hills Chardonnay` |
| **matcher が抽出した部品** | 🔍 `appellation: eola amity hills` ／ `varietal: chardonnay` ／ `label: null` ／ `rank: null` |
| 🔴 **キュヴェ名の有無** | 🔴 **印字には固有のキュヴェ名が無い。産地名＋品種名のみ。**`_parts.label` が `null` なのはこの構造の反映であって、`CDX-135` 型の「キュヴェ名の `source_section` への繰り上がり」ではない（`source_section` は AVA 名を含まない） |
| 🏛 **法定の保証** | 🏛 **Chardonnay 90% 以上**（OAR 845-010-0915(1)）／ 🏛 **全量オレゴン産かつ Eola-Amity Hills 内 95% 以上**（同 -0920(2)）／ 🏛 **オレゴン州内で fully finished**（27 CFR § 4.25(e)(3)(iv)） |
| 🔴 **ラベル上に必ずあるはずの語** | 🔴 **`Willamette Valley`**（OAR 845-010-0923(6)・2023-01-01 以降） |
| ❓ **畑・組成・élevage** | ❓ **不明** |
| ❓ **COLA 登録の有無** | ❓ **未確認**（CAPTCHA・`CDX-215`） |

### 🔍 `Chehalem Mountains Pinot Noir` 2023（OBP 赤・$280）

| | |
|---|---|
| **OBP 印字** | 🔍 `Chehalem Mountains Pinot Noir` |
| **matcher が抽出した部品** | 🔍 `appellation: chehalem mountains` ／ `varietal: pinot noir` ／ `label: null` ／ `rank: null` |
| 🏛 **法定の保証** | 🏛 **Pinot Noir 90% 以上** ／ 🏛 **全量オレゴン産かつ Chehalem Mountains 内 95% 以上** ／ 🏛 **オレゴン州内で fully finished** |
| 🔴 **ラベル上に必ずあるはずの語** | 🔴 **`Willamette Valley`** |
| 🔴 **産地側の含意** | 🏛 **Chehalem Mountains は積算温度が 1,800〜2,200+ degree days の幅を持ち、ピノ・ノワールの成熟に 3 週間の差が生じる**（71 FR 68461）。**「Chehalem Mountains のピノ」という表示は、単一の性格ではなく幅の中の 1 点を指す** |
| ❓ **畑・組成・élevage** | ❓ **不明** |

🔴 **2 本が同一価格（$280）・同一ヴィンテージ（2023）で、白と赤を別 AVA から出している構造は、OBP のデータ上は明確である。**
⚠️ **その構造が生産者の意図によるものか、単に入手可能性によるものかは、本書には判断材料が無い。**

---

## Staff Notes

### 🔴 言ってよいこと（すべて公的層から出ている）

- **オレゴン州ウィラメット・ヴァレーの、入れ子になった 2 つの AVA から、白と赤を 1 本ずつ。**
- **白の Eola-Amity Hills は、条文（27 CFR § 9.202）が「Willamette Valley AVA に完全に内包される」と明記する丘陵。境界は原則として標高 200 フィートの等高線 1 本。**
- **赤の Chehalem Mountains は、Willamette Valley で最も標高の高い山塊（最高点 Bald Peak 1,633 ft）。畑は 200〜1,000 フィート。**
- 🔴 **この AVA の申請書は、土壌を識別根拠から明示的に外した。採用されたのは地形・標高・気候の 3 つ。**
  **とりわけ「南麓 2,200 degree days 超 ↔ 高峰北面 1,800 degree days 未満」という積算温度の幅が大きく、ピノ・ノワールの成熟に 3 週間の差が出ると申請書自身が書いている。**
- **この産地でブドウが植えられたのは 1968–69 年（Dick Erath が Dopp Road に 49 acres）。オレゴンのワイン産業とほぼ同い年。**
- 🔴 **オレゴンの表示規則は連邦より厳しい。品種 90%（連邦 75%）・AVA 95%（連邦 85%）。ピノ・ノワールもシャルドネも緩和リストに入っていない。**
- 🔴 **2023 年ヴィンテージ以降、入れ子 AVA を名乗るオレゴンのラベルは `Willamette Valley` を併記する義務がある。**

### 🔴🔴 言ってはならないこと（must-not-say）

- 🔴 **造り手の名前を出さない。**本書は誰の名前も公的層から確認していない。雑誌・輸入元・小売が挙げる人物名を口頭で補ってはならない。
- 🔴 **創業年・初ヴィンテージを言わない。**1 つも公的に確定していない。
- 🔴 **「AVA だからこういう規定がある」と言わない。**AVA は農法も収量も醸造も一切規定しない。TTB 自身が "neither an approval nor an endorsement" と明言している。
- 🔴 **「オレゴンの AVA は土壌で分かれている」と一般化しない。**Chehalem Mountains では土壌が識別根拠として *棄却* されている（Eola-Amity Hills では逆に採用されている）。
- 🔴 **栽培・醸造・スタイルを語らない。**本書は 1 件も根拠を持たない。価格と産地からの推測は禁止。
- 🔴 **`COMPOSITION LLC`（Oregon 登記 260558391）をこの生産者だと言わない。**2026-07-22 登記の Hillsboro の別法人であり、酒類免許も TTB permit も持たない。

---

## Akio's Insight

---

## Canonical Conflict

**🔒 以下は記録のみ。canonical も matcher も一切変更していない。**

### 1. 🔴 生産者が canonical に存在しない —— そして **canonical にオレゴンが 1 件も無い**

🔍 **実測（`migration/out/export/db_wine_canonical.json`・928 records・383 distinct producers・Python `json` で読み込み）**:

| 照会 | 結果 |
|---|---|
| `producer == 'Composition'` | **0** |
| 全文（レコード全体を JSON 直列化して大小無視で `composition`） | **5**（すべてフランス語散文中の一般語。生産者は Cédric Bouchard / Charles Dufour / José Michel / Henri Giraud / Jérôme Prévost） |
| 全文 `Willamette` | 🔴 **0** |
| 全文 `Eola` | 🔴 **0** |
| 全文 `Chehalem` | 🔴 **0** |
| `country` が US 系 | **79 records / 55 producers** —— 🔴 **全件カリフォルニア。オレゴンは 1 件も無い** |

🔴🔴 **したがって本件は「生産者が欠けている」ではなく「産地の系統がまるごと欠けている」。**
**`Composition` を canonical に入れると、それが canonical 初のオレゴン生産者になる。**
⚠️ **appellation / subregion の語彙にオレゴンの AVA が 1 つも無い状態で 1 行だけ足すと、`subregion` が孤立する。**

### 2. 🔍 canonical に **`Hyde de Villaine (HdV)`** が既にある

🔍 **canonical には `Hyde de Villaine (HdV)`（USA / California / Carneros — Hyde Vineyard・1 record・`description` あり）と `Domaine de la Romanée-Conti`（12 records）が併存している。**
⚠️ **本書は `Composition` とこれらの間に人的・資本的関係があるとは *主張しない*。公的層から 1 件も確認できていない。**
🔴 **ただし「US に既存の同型プロジェクトの受け皿が canonical にある」ことは、昇格設計上の事実として記録する。**（→ §Open Questions 3）

### 3. 🔴 evidence 文字列が誤った母数を刻印している

🔍 **両行の `evidence` は `"canonical 384 生産者に一致・別名・近似いずれも無し: 'Composition'"`。**
🔴 **実測は 383（`CDX-69`）。matcher の evidence 生成側にハードコードされた誤りが、`producer_state: unresolved` の全行に伝播している。**
🔒 **記録のみ。修正しない。**

### 4. 🔍 canonical のフィールド実測（brief 規則 14 の検算）

| フィールド | 非空レコード数 |
|---|---|
| `producer` | **928 / 928** |
| `name` | **928 / 928** |
| `subregion` | **928 / 928** |
| `classification` | **856 / 928** |
| 🔴 `source_section` | 🔴 **0 / 928** |

✅ **`CDX-149` を独立に再確認**（`source_section` は canonical 側に存在しない → join は menu-side → canonical の一方向にしか走らない）。
🔴 **本件では `classification` / `subregion` / `name` のいずれにも `Composition` は現れない。**
→ **`CDX-135` / `-136` / `-147` / `-148` 型の「実在するのに matcher が読まないフィールドに隠れている」ケースではない。**
🔴 **`producer_state: unresolved` は、本件については *正しい*。**

### 5. 🔴 appellation の階層が 1 フィールドに潰れる

🔍 **OBP は `source_section` に `WILLAMETTE`、行本文に `Chehalem Mountains` / `Eola-Amity Hills` を持つ。**
🏛 **OAR 845-010-0923(6) により、実ラベルは両方を印字している（2023 年産以降は義務）。**
🔴 **canonical の `subregion` は単一文字列であり、`Willamette Valley` と nested AVA を同時に保持できない。**
🔒 **記録のみ。設計変更は提案しない。**（→ §Open Questions 4）

---

## Sources

### 🏛 到達した公的系統（**すべて陽性対照つき**）

| 出典 | 取得物 / 照会結果 |
|---|---|
| 🏛 **TTB FOIA List of Permittees**<br>`https://www.ttb.gov/system/files/2025-04/FRL_Wine_Producer_and_Blender_Permit_List.csv` | **1,709,096 bytes・NUL 0 個・sha256 `7d31d924e780c74b…`**<br>🔴 **`utf-8-sig` デコード失敗（`0xf1` at position 74521）→ `latin-1` で明示デコード**<br>🔴 **`csv.reader` で 18,055 行（ヘッダ 1 + データ 18,054）。`grep` は一切使用していない**（brief 規則 5 / `CDX-98`）<br>🔴 **`COMPOSIT` の一致 0（全 8 列を対象）**<br>**陽性対照: `MAKK` 2 ／ `BERGSTROM` 1（`OR-W-544`）／ `CRISTOM` 1（`OR-W-427`）／ `CHEHALEM` 3（`OR-W-442` `CHEHALEM, INC.` ほか）／ `VILLAINE` 0** |
| 🏛 **eCFR versioner API**（`2026-08-01` 版・title-27 XML） | **§ 9.205 Chehalem Mountains 全文**（11,278 B）／**§ 9.202 Eola-Amity Hills 全文**（4,293 B）／**§ 9.90 Willamette Valley**（6,859 B）／**§ 4.23**（3,258 B）／**§ 4.25**（7,236 B）<br>🔴 **§ 番号を推測せず、eCFR search API（`query="Chehalem Mountains"` → `total_count 1` → `§ 9.205`）で特定した**（Batch 23 の「§ 9.150 を推測して 404」を回避） |
| 🏛 **Federal Register API + full text**<br>`E6-20018`・**71 FR 68458**・2006-11-27 | **36,367 bytes。**申請番号 2002R-214P・提出者・執筆者 3 名・NPRM Notice No. 18（68 FR 57840）・面積 68,265 acres・2002 年時点の畑/ワイナリー数・Bald Peak 1,633 ft・降水量・積算温度・**「土壌は識別根拠として失格」**・Dick Erath 1968<br>**抽出健全性の対照（`CDX-132` 対策）**: 文書内出現数 `Chehalem` 98 / `petition` 49 / `elevation` 26 / `soil` 19 / `basalt` 3 / `loess` 2 → **抽出は生きている** |
| 🏛 **Oregon SoS 事業登記**（`data.oregon.gov/resource/tckn-sxa6`・Socrata） | **総行数 1,570,523。**`upper(business_name) like '%COMPOSITION%'` → **12 行 / 5 法人**（→ §Identity）<br>`upper(last_name)='RANK'` → 8 行 ／ `='VILLAINE'`・`='DE VILLAINE'` → 0 行<br>**陰性対照 `%ZZZQQNOPE%` → 0** |
| 🏛 **OLCC 酒類免許**（`data.oregon.gov/resource/srxe-qkm2`） | **総免許数 22,417。**`trade_name` / `licensee_name` の `%COMPOSITION%` → **各 0**<br>🔴 **ファセット健全性（brief 規則 3b）**: `%A%` → 17,878 ／ `%WINE%` → 2,291 ／ `%ZZZQQNOPE%` → 0 → **フィルタは実際に効いている**<br>**陽性対照 `%ANTICA%` → 2**（`383064` / `385687`） |
| 🏛 **recherche-entreprises（INSEE-RNE）** | `q=COMPOSITION` + `activite_principale=01.21Z` → **0** ／ `q="COMPOSITION VIN"` → **0**<br>**陽性対照 `q=ROMANEE CONTI` → 4 ／ 陰性対照 `q=ZZZQQNOPEXYZ` → 0** |
| 🏛 **OAR 845-010-0915 / -0920 / -0923** | **品種 90%（+18 品種の 75% 緩和リスト全文）／全量オレゴン産＋AVA 95%／入れ子 AVA の `Willamette Valley` 併記義務（2023-01-01 施行・2 mm 以上）**<br>⚠️ **重要な限界は下記** |

### ⚠️ OAR の出典について —— **官定ホストが到達不能だった**

🔴 **オレゴン州の公式規則データベース `secure.sos.state.or.us/oard/view.action?ruleNumber=…` は、`ttbonline.gov` と同一の F5 Shape チャレンジ（`window["bobcmn"]`）を返す。**
**2 つの規則番号（`845-010-0910` / `845-010-0923`）で試し、いずれも HTTP 200・5,265 bytes・md5 相異（`5f60ecde…` / `13c586d7…`）——本文はチャレンジページ。**
⚠️ **本書が引用した OAR 本文は、`oregon.public.law`（民間の再刊行者）から取得したものである。**
🔴 **これは brief の「official sources only」の縁にある。条文番号・条文本文は官定ページの URL（`secure.sos.state.or.us/oard/view.action?ruleNumber=845-010-0915` 等）を出典として明記しているが、
本書が実際に読んだのは再刊行者のテキストである。両者が一致することを本書は確認していない。**（→ §Open Questions 5・`CDX-219`）

### 🔴 到達できなかった系統（**not retrieved ≠ not registered**）

| 系統 | 結果 |
|---|---|
| 🔴🔴 **TTB COLA 公開レジストリ** | 🔴 **GET `publicSearchColasBasic.do?action=search` → HTTP 200・46,528 B・`Your support ID is:` あり・`What code is in the image?` あり ＝ F5 Shape の *画像 CAPTCHA*。**<br>🔴 **POST `publicSearchColasBasicProcess.do?action=search`（brief 規則 7 の完全レシピ: `searchCriteria.productOrFancifulName` + `productNameSearchType=B` + 日付窓）→ 同じ CAPTCHA。**<br>🔴 **クッキージャーを捨てて 2 セッション試行。4 レスポンスすべてで `Total Matching Records:` **0 回**・`No results were found` **0 回**。**<br>🔴🔴 **陽性対照 `BOLLINGER` も同一の CAPTCHA。→ brief 規則 4 / `CDX-111` により、COLA について不在を一切主張しない。**<br>🔴 **CAPTCHA の突破は行っていない。**（→ `CDX-215`） |
| 🔴 **USPTO 商標レジストリ** | 🔴 **`tmsearch.uspto.gov` の API パスは 404 / 405（S3 の `NoSuchKey` を返す）。`tsdrapi.uspto.gov` は HTTP 401 で「2026-10-02 以降は API キー必須」と明示。**<br>🔴 **US で「ブランド → 法人」を解ける 2 経路のうち、もう 1 つもクレデンシャル・ゲート。**（→ `CDX-218`） |
| 🔴 **USDA Organic INTEGRITY** | 🔴 **月次 bulk `INTEGRITY_Export_20260801.xlsx` が HTTP 404・0 bytes**（Batch 23 が同名で 38.6 MB を取得した URL）。20260701 / 20260601 / 20260501 も取得できず。<br>🔴 **陽性対照を通せなかったため、認証について何も書かない。**（→ `CDX-220`） |
| 🔴 **Willamette Valley Wineries Association** | 🔴 **REST `plugins_listings_listings/find/` が HTTP 403・19 bytes・`Invalid credentials`。**Batch 23 では同一エンドポイントが会員 214 名を列挙していた。**経路が閉じた。** |
| 🔴 **Oregon Wine Board（`oregonwine.org`）** | 🔴 **`sitemap_index.xml` が Cloudflare interstitial（`Just a moment...`・`challenges.cloudflare.com`）。**<br>⚠️ `robots.txt` 自体は正規（`User-agent:` を含む・`Disallow:` 空）だが、本文は取れない。 |
| 🔴 **生産者自身のドメイン** | 🔴 **導出 3 経路が全閉鎖（§Step 0）。推測は行っていない（brief 規則 3・通算 0/33）。** |

### 🏢 機関出版（会員名簿・**全数列挙であって検索ではない**）

| 出典 | 取得物 |
|---|---|
| 🏢 **Chehalem Mountains Winegrowers**（`chehalemmountains.org`） | ✅ `robots.txt` は正規（`User-agent:` を含む・当該領域を Disallow していない）。`sitemap_index.xml` → `members_dir_ltg-sitemap.xml` → **会員 55 件を全数列挙**<br>🔴 **`composition` の一致 0。**<br>⚠️ 名簿には `chehalem-winery` は在るが `Chehalem Mountain Vineyard` は無い（**任意加入団体であり、不掲載は不在を意味しない**） |
| 🏢 **Eola-Amity Hills Winegrowers**（`eolaamityhills.com`） | ✅ `robots.txt` 正規（`Crawl-delay: 10` を尊重）。`portfolio-sitemap.xml` → **掲載 44 件を全数列挙**<br>🔴 **`composition` の一致 0。陽性対照として `antica-terra` が実在** |

### 🔴 レジストリファイルの読み取り作法（`CDX-78` as corrected by `D-2026-08-08-10`・`CDX-98`）

- **TTB CSV は `grep` を一切使わず、`latin-1` 明示デコード + `csv.reader` で 18,055 行。行数を引用する本書はパーサ名を明記した。**
- **Socrata の件数はすべて `$select=count(...)` で取得し、ファセットを変えて件数が動くことを確認してから使用した**（brief 規則 3b）。

---

## Confidence

```
reached_70: NO
estimated_completeness: 41%
confidence: Low-Medium
```

| セクション | 完成度 | 信頼度 | 根拠と限界 |
|---|---|---|---|
| `Identity` | **45%** | **Medium** | 🔴 **法人格が確定できなかった**（本ドシエ最大の失敗）。ただし「5 系統すべてで不在・全系統で陽性対照が生きている」ことは高い確度で確定し、偽陽性の罠（`COMPOSITION LLC`）も特定した |
| `Overview` | **20%** | Low | 🔴 確定したのは「TTB permit を持たない＝他者の premises で造られている」の 1 点のみ |
| `History` | **3%** | **Low** | 🔴 **公的層から日付が 1 つも取れなかった。**産地側の 1968 年のみ |
| `Location` | **92%** | **High** | 🏛 2 AVA の条文全文・設定 TD・官報前文（地形/標高/気候/土壌の扱い）・連邦とオレゴンのラベル規則を一次資料から。**入れ子 AVA 併記義務（OAR -0923）と、連邦の州法取込み機構の誤りも訂正した** |
| `Farming` | **2%** | **Low** | 🔴 **USDA INTEGRITY の bulk が 404 で陽性対照が落ちたため、認証について何も書けない。**AVA が農法を規定しないことのみ確定 |
| `Winemaking` | **2%** | **Low** | 🔴 州内 fully finished 要件のみ。permit が無いため施設も特定できない |
| `Style` | **0%** | — | 🔴 意図的に空 |
| `Important Cuvées` | **35%** | Medium | 🔍 2 行の構造と、その 2 行が *法的に* 保証している内容（90/95/州内仕上げ/`Willamette Valley` 併記）は確定。組成・畑・ヴィンテージの COLA 裏付けは無い |
| `Canonical Conflict` | **92%** | **High** | 🔍 canonical を実測。生産者不在に加え **オレゴンが 1 件も無い**ことと、フィールド 5 種の非空数を計上。`CDX-149` を独立に再確認 |
| `Sources` | **90%** | **High** | 到達・不到達・陽性/陰性対照・パーサ・バイト数・md5 をすべて計上。OAR の出典が再刊行者であることも自己申告した |
| **総合** | 🔴 **41%** | **Low-Medium** | 🔴 **bar 未達（70% 未満）。** |

### 🔴 bar 未達の理由と、それが「正しい結果」である理由

🔴 **未達の原因は 1 つではなく、**「ブランド → 法人」の解決経路が **2 つとも同時に塞がっていた**ことに集約される。

| 原因 | 影響したセクション |
|---|---|
| 🔴 **TTB COLA が画像 CAPTCHA**（陽性対照も同様） | `Identity` `History` `Winemaking` `Important Cuvées` |
| 🔴 **USPTO がクレデンシャル・ゲート** | `Identity` |
| 🔴 **ドメイン導出 3 経路が全閉鎖 → `✅` `📄` が両方空** | `History` `Farming` `Winemaking` `Style` |
| 🔴 **USDA INTEGRITY の bulk が 404（陽性対照失敗）** | `Farming` |

🔴🔴 **一方で、本ドシエは「不在を陽性対照で証明する」という点では満額に近い。**
- **TTB permit の不在を、Oregon の既知ワイナリー 4 軒 + `CHEHALEM` 3 件の陽性ヒットで裏づけた**
- **OLCC の不在を、`ANTICA` 2 件と、`A`→17,878 / `WINE`→2,291 / `ZZZQQNOPE`→0 のファセット健全性で裏づけた**
- **Oregon SoS の 5 件を全部読み、1 つも該当しないことを示した（件数だけで済ませなかった）**
- **AVA 組合 2 つの名簿を全数列挙し、片方に `antica-terra` が実在することで経路の生存を示した**
- **COLA と USDA については、陽性対照が落ちたので *何も主張しなかった***
- **Internet Archive の CDX を、陽性（1,364 URL）と陰性（0 bytes）の両対照で健全性確認した**

🔴 **`D-2026-08-08-12` の 3 項予測子（声が発されたか × 回収可能か × 回収が許されるか）に、本件は第 4 項を要求する:**
🔴🔴 **「その声を、生産者に *結びつけられる* か」。**
**`Composition` の場合、声は（非公式層に）確かに存在する。回収も許されている。だが公的層に錨が 1 つも無いため、
回収した声が本当にこの生産者のものかを *証明する手段が無い*。**
🔴 **`CDX-93`（捏造 AI 公式サイト）が最も危険なのは、まさにこの状態の生産者である。**

---

## Open Questions

### 1. 🔴🔴 **`Composition` の法人格は何か。誰が造っているのか。**
🔴 **本セッションでは US 5 系統・仏 1 系統すべてで不在。**
→ **決着させる最短ルートは 2 つ、いずれも本セッションでは通らなかった:**
  - 🏛 **TTB COLA**（`Produced and bottled by` に permit 保有者名が印字される）—— **画像 CAPTCHA**
  - 🏛 **USPTO 商標**（`COMPOSITION` の Class 33 登録の owner）—— **API キー必須**
⚠️ **一般 web は人物名と提携関係を返すが、出典クラスが雑誌・輸入元・小売であり、本書は採用していない。**
🔴 **別セッションで COLA を再試行する価値が最も高い（`CDX-46` は action-scoped であり、時間帯を変えれば通る可能性がある）。**

### 2. ❓ **この 2 本はどの bonded premises で造られたか。**
🏛 **`Composition` は TTB permit を持たないため、alternating proprietorship か custom crush のいずれか。**
🔴 **どちらであるかで「誰が造ったか」の答えが変わる**（前者はブランド側が醸造責任者、後者はホスト側）。
→ **COLA の `Produced by` / `Vinted and bottled by` の *文言の違い* が公的な決着手段。**

### 3. ❓ **canonical の `Hyde de Villaine (HdV)` および `Domaine de la Romanée-Conti` との関係はあるか。**
🔍 **canonical には既に両者が存在する。**
🔴 **本書は関係の有無について公的な証拠を 1 件も持たない。**「関係がある」とも「無い」とも書けない。
🔴 **昇格時に producer を新規作成するか既存 producer の別ラベルとするかは、この問いの答えに依存する。先に答えを出すこと。**

### 4. ⚠️ **canonical は入れ子 AVA をどう保持するか。**
🏛 **OAR 845-010-0923(6) により、2023 年産以降のオレゴンの入れ子 AVA ラベルは `Willamette Valley` を必ず併記している。**
🔴 **canonical の `subregion` は単一文字列。`Willamette Valley` と `Chehalem Mountains` を同時に持てない。**
⚠️ **これは `Composition` 固有の問題ではなく、canonical が初めてオレゴンを持つときに必ず出る設計問題。**（記録のみ・設計提案はしない）

### 5. ⚠️ **本書が引用した OAR 本文は、官定テキストと一致するか。**
🔴 **官定ホスト `secure.sos.state.or.us` は F5 Shape チャレンジで到達不能。**
**引用は `oregon.public.law`（再刊行者・"accessed May 26, 2025" と自己申告）から取得した。**
→ **別経路（Oregon Bulletin の PDF、または OLCC 自身の刊行物）で照合すべき。**

### 6. ❓ **Eola-Amity Hills のシャルドネ、Chehalem Mountains のピノ・ノワールは、それぞれどの畑か。**
🔴 **本書は畑名を 1 つも公的に確認していない。**
⚠️ **一般 web は特定の畑名を返すが、出典クラスが採用不可。**
🔴 **`CDX-93` の観点から、この生産者は「薄いドシエ × 汚染された検索空間」の典型であり、畑名の推定は最も危険な領域。**

### 7. 🔴 **`INTEGRITY_Export_YYYYMM01.xlsx` の正しい現行 URL は何か。**
🔴 **Batch 23 が成功した URL パターンが本セッションで 404。**
→ **USDA INTEGRITY の bulk 経路は、先行ドシエに書かれた URL を再利用するのではなく、毎回ダウンロード頁から実 URL を取り直す必要がある。**（`CDX-220`）
