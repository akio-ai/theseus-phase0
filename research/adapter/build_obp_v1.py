#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_obp_v1.py — the V1 product adapter.

Turns the completed Producer Research Layer (181 markdown dossiers) plus the OBP
intake (704 rows) into ONE file the THÉSEUS front end can read at runtime:

    Theseus_Project/data/obp_research.v1.json      contract: "obp.research.v1"

What this is NOT
----------------
It is not a canonical migration. It does not write to canonical, to REGISTER.md,
to intake/, migration/, research/store/ or research/out/. It reads, and it emits
one new file. Nothing it produces is authoritative; the dossiers stay the record.

Why an adapter and not a migration
----------------------------------
Measured, not assumed:
  * `proposed_canonical_cuvee_id` hits canonical 0 times out of 704 — the two id
    namespaces do not intersect at all.
  * only 157 / 704 OBP rows join to canonical on producer+cuvée+vintage.
So a canonical-first route cannot show the OBP list at any coverage worth
launching. The dossiers can, because they were written against OBP rows.

Resolution tiers (a row is never resolved by guessing)
------------------------------------------------------
  row_id       the dossier prints this exact `obp-beverage-2026-08:*` id in its
               header table. The researcher asserted the link by hand.
  name_exact   the row's producer string, normalized, equals the dossier's title,
               Canonical Name, a declared alias, or the `**OBP 印字**` string the
               dossier records — and exactly one dossier matches.
  name_suffix  the menu prints the name without its corporate form: "Abreu" for
               "Abreu Vineyards". Only a suffix drawn from the closed CORPORATE_FORMS
               list is droppable, and only when exactly one dossier is reachable.
  conflicted   more than one dossier claims the row, or more than one answers to the
               name. Identity is genuinely ambiguous; the row says so and shows nothing.
  unresolved   no dossier. Not an error, and not hidden.

There is no fuzzy tier. No substring, prefix or edit-distance matching, because each
would buy coverage by inventing a resolution. The three rows that stay unresolved are
the proof the line holds: the menu prints "Drouhin" and "Drouhin-Vaudon", a dossier
exists for "Joseph Drouhin", and none of them is allowed to absorb the others — a
prefix rule would have swallowed all three and been wrong about at least two.

Contradicted canonical prose
----------------------------
Measured and rejected: scanning each dossier's `## Canonical Conflict` section for
backticked canonical ids marks 335 of 928 records. It is counting citations, not
contradictions — dossiers cite canonical ids there both when disputing a record
and when confirming one (a-margaine cites `margaine-special-club-2014` precisely
because canonical is RIGHT and the matcher misses it). There is no machine-readable
contradiction→record link in the dossiers, in REGISTER.md, or anywhere else.

So V1 does not infer contradiction from prose. It consumes `register_conflicts.json`,
a transcription of the twenty hand-adjudicated entries in REGISTER.md, and resolves
them to canonical records and OBP rows by producer name. Where the register asserts
a record is attached to the wrong entity, the front end WITHHOLDS that record's free
text; where identity is merely under review, it flags and keeps it. Records the
register has not reached are untouched — and that gap is reported as a blocker
rather than papered over with a guess.

Output
------
    Theseus_Project/data/obp_research.v1.json       index — rows, producer list, flags
    Theseus_Project/data/research/<slug>.json       one dossier's prose, fetched on open

The prose is 11 MB across 181 dossiers, which is not something to hand a phone on
first paint. The index is small and loads once; a dossier arrives only when a user
opens a bottle that leads to it.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE0 = HERE.parent.parent
DOSSIER_DIR = PHASE0 / "research" / "producers"
INTAKE = HERE / "input" / "obp_intake_normalized_20260804.json"
CANONICAL = PHASE0 / "migration" / "out" / "export" / "db_wine_canonical.json"
REGISTER = HERE / "register_conflicts.json"
DEFAULT_OUT = PHASE0.parent / "Theseus_Project" / "data" / "obp_research.v1.json"

CONTRACT = "obp.research.v1"

# Sections that may reach a THÉSEUS user. Every dossier has all thirteen H2s;
# these are the ones written as description of the producer rather than as
# working notes about our own database.
PUBLIC_SECTIONS = [
    ("Overview", "overview"),
    ("History", "history"),
    ("Location", "location"),
    ("Farming", "farming"),
    ("Winemaking", "winemaking"),
    ("Style", "style"),
    ("Important Cuvées", "cuvees"),
    ("Staff Notes", "staff_notes"),
]

# Shown, but as research status rather than as description.
STATUS_SECTIONS = [
    ("Confidence", "confidence"),
    ("Open Questions", "open_questions"),
    ("Sources", "sources"),
]

# Never shipped. Identity carries registry data including a named person's year of
# birth; Akio's Insight is 🖋-marked as his alone; Canonical Conflict is an
# architecture ticket about our own schema, not a fact about the wine.
PRIVATE_SECTIONS = ["Identity", "Akio's Insight", "Canonical Conflict"]

ROW_ID_RE = re.compile(r"obp-beverage-2026-08:[0-9a-f]{10}")
BACKTICK_RE = re.compile(r"`([^`]+)`")

# 🖋 marks a line as Akio's private annotation. It can appear inside an otherwise
# public section, so it is filtered line by line, not section by section.
AKIO_MARK = "\U0001f58b"


# ─────────────────────────────────────────────────────────────────────────────
#  normalization
# ─────────────────────────────────────────────────────────────────────────────

# Stripped only from the front, only when something follows. "Clos" alone is a
# producer name; "Clos de Tart" is a producer whose name begins with it — both
# survive, because the bare form never matches the empty string.
LEADING_NOISE = (
    "domaine", "domaines", "chateau", "ch", "maison", "champagne", "weingut",
    "bodegas", "bodega", "azienda agricola", "tenuta", "cantina", "the", "les", "la", "le",
)


def fold(s: str | None) -> str:
    """Accent-, case- and punctuation-insensitive key. Ø→O, œ→oe, ’→'."""
    if not s:
        return ""
    s = s.replace("ø", "o").replace("Ø", "O").replace("œ", "oe").replace("Œ", "OE")
    s = s.replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return s


# "&" folds to a space, so "Pierre Gimonnet & Fils" and "Pierre Gimonnet et Fils"
# differ by one conjunction token. Dropping conjunctions is orthography, not matching.
CONJUNCTIONS = {"et", "and", "e", "y"}

# The closed list for the suffix tier below. A corporate form only — nothing here
# can be a distinguishing part of a name. "Vaudon" is not on it, which is why
# Drouhin-Vaudon stays unresolved rather than collapsing into Joseph Drouhin.
CORPORATE_FORMS = {
    "vineyards", "vineyard", "wines", "winery", "estate", "estates",
    "cellars", "cellar",
}


def name_key(s: str | None) -> str:
    k = fold(s)
    if not k:
        return ""
    for w in LEADING_NOISE:
        if k.startswith(w + " ") and len(k) > len(w) + 1:
            k = k[len(w) + 1:]
            break
    toks = [t for t in k.split() if t not in CONJUNCTIONS]
    return "".join(toks) if toks else k.replace(" ", "")


def suffix_key(s: str | None) -> str:
    """
    The key a name would have if a trailing corporate form were dropped.
    `Abreu Vineyards` → `abreu`. Returns '' when the last token is part of the name.
    """
    k = fold(s)
    if not k:
        return ""
    for w in LEADING_NOISE:
        if k.startswith(w + " ") and len(k) > len(w) + 1:
            k = k[len(w) + 1:]
            break
    toks = [t for t in k.split() if t not in CONJUNCTIONS]
    if len(toks) >= 2 and toks[-1] in CORPORATE_FORMS:
        return "".join(toks[:-1])
    return ""


# ─────────────────────────────────────────────────────────────────────────────
#  markdown → html (small, deliberate, escape-first)
# ─────────────────────────────────────────────────────────────────────────────

def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def inline(s: str) -> str:
    """Escape everything, then re-admit only bold, code and links we built."""
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_to_html(md: str) -> str:
    """
    Handles what the dossiers actually use: H3/H4, pipe tables, bullet and
    numbered lists, blockquotes, horizontal rules, paragraphs. Anything else
    degrades to a paragraph rather than to markup we did not intend.
    """
    lines = [ln for ln in md.split("\n") if AKIO_MARK not in ln]
    out: list[str] = []
    i = 0
    para: list[str] = []

    def flush_para():
        if para:
            out.append("<p>" + inline(" ".join(para).strip()) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        st = ln.strip()

        if not st:
            flush_para()
            i += 1
            continue

        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", st):
            flush_para()
            out.append("<hr>")
            i += 1
            continue

        m = re.match(r"^(#{3,6})\s+(.*)$", st)
        if m:
            flush_para()
            lvl = min(len(m.group(1)) + 1, 6)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue

        # table: a pipe row followed by a separator row
        if st.startswith("|") and i + 1 < len(lines) and re.match(
            r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]
        ):
            flush_para()
            def cells(row: str) -> list[str]:
                return [c.strip() for c in row.strip().strip("|").split("|")]
            head = cells(st)
            i += 2
            body = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                body.append(cells(lines[i]))
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tr = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                for r in body
            )
            out.append(
                f'<div class="rl-tablewrap"><table class="rl-table">'
                f"<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>"
            )
            continue

        if st.startswith(">"):
            flush_para()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>")
            continue

        m = re.match(r"^[-*+]\s+(.*)$", st)
        if m:
            flush_para()
            buf = []
            while i < len(lines):
                mm = re.match(r"^\s*[-*+]\s+(.*)$", lines[i])
                if not mm:
                    break
                buf.append(mm.group(1))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ul>")
            continue

        m = re.match(r"^\d+[.)]\s+(.*)$", st)
        if m:
            flush_para()
            buf = []
            while i < len(lines):
                mm = re.match(r"^\s*\d+[.)]\s+(.*)$", lines[i])
                if not mm:
                    break
                buf.append(mm.group(1))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(b)}</li>" for b in buf) + "</ol>")
            continue

        para.append(st)
        i += 1

    flush_para()
    return "".join(out)


# ─────────────────────────────────────────────────────────────────────────────
#  dossier parsing
# ─────────────────────────────────────────────────────────────────────────────

def split_sections(text: str) -> dict[str, str]:
    """H2 → body. Preamble (everything above the first H2) is kept under ''."""
    parts: dict[str, str] = {}
    marks = [(m.start(), m.end(), m.group(1).strip())
             for m in re.finditer(r"^##\s+(.+?)\s*$", text, re.M)]
    if not marks:
        return {"": text}
    parts[""] = text[: marks[0][0]]
    for idx, (_s, e, title) in enumerate(marks):
        end = marks[idx + 1][0] if idx + 1 < len(marks) else len(text)
        parts[title] = text[e:end]
    return parts


def parse_dossier(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    slug = path.stem
    secs = split_sections(text)

    # Naming is the one place the dossiers are not uniform, so it is resolved by a
    # chain rather than by one pattern:
    #   `**Canonical Name**:`   4 dossiers
    #   `**OBP 印字**` table row 62 dossiers
    #   H1                      96 dossiers carry a real name; 85 still say "Producer"
    #   slug                    always
    # The row-derived name (assigned after matching, in main) overrides a placeholder.
    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    raw_h1 = h1.group(1).strip() if h1 else ""
    # "Anne-Claude Leflaive（メニュー印字）／ 実体 = …" → the name, not the gloss
    title = re.split(r"[（(／/]", raw_h1)[0].strip() if raw_h1 else ""
    if title.lower() in ("producer", "生産者", ""):
        title = slug.replace("-", " ").title()

    identity = secs.get("Identity", "")
    canonical_name = ""
    m = re.search(r"\*\*Canonical Name\*\*\s*[:：]\s*`([^`]+)`", identity)
    if m:
        canonical_name = m.group(1).strip()
    if not canonical_name:
        m = re.search(r"^\|[^|\n]*\*\*OBP\s*印字\*\*[^|\n]*\|(.+?)\|\s*$", text, re.M)
        if m:
            cell = m.group(1)
            # the cell is decorated: 🔍 **`Krug`**（source_producer_raw…）
            v = re.search(r"`([^`]+)`", cell) or re.search(r"\*\*(.+?)\*\*", cell)
            if v:
                canonical_name = re.split(r"[（(／/]", v.group(1).strip())[0].strip()
    if not canonical_name:
        canonical_name = title

    aliases: list[str] = []
    am = re.search(r"\*\*Aliases\*\*\s*[:：](.*)$", identity, re.M)
    if am:
        aliases = [a.strip() for a in BACKTICK_RE.findall(am.group(1))]

    # Only the header table claims rows. Proximity is not enough: domaine-marc-roy.md
    # prints `…:f92114c5cf` inside a warning that the Leroy Fixin on the same menu is
    # a DIFFERENT producer and must not be confused with it. Harvesting by line number
    # read that warning as a claim and made the row look contested by the one dossier
    # that went out of its way to disown it. So: find tables whose header names a row
    # id column (`row_id` / `source_row_id` / `OBP 行`) and harvest their body. The
    # id's column position varies between dossiers, so every cell of those rows is
    # read — it is the table that scopes the claim, not the column.
    claimed_rows: list[str] = []
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        head_cell = ln.lstrip()
        if not head_cell.startswith("|"):
            continue
        if not re.search(r"row_id|OBP\s*行", head_cell):
            continue
        if i + 1 >= len(lines) or not re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            continue
        j = i + 2
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            claimed_rows += ROW_ID_RE.findall(lines[j])
            j += 1
    claimed_rows = sorted(set(claimed_rows))

    conflict = secs.get("Canonical Conflict", "")

    sections = {}
    for h2, key in PUBLIC_SECTIONS:
        body = secs.get(h2, "").strip()
        if body:
            sections[key] = md_to_html(body)

    status = {}
    for h2, key in STATUS_SECTIONS:
        body = secs.get(h2, "").strip()
        if body:
            status[key] = md_to_html(body)

    # `^reached_70: (YES|NO)$` was never applied uniformly (50/181). Read the
    # loose forms too, and report null rather than false when nothing says.
    reached = None
    cm = re.search(r"reached_70`?\s*[:：]\s*\*{0,2}\s*(YES|NO|true|false)",
                   secs.get("Confidence", ""), re.I)
    if cm:
        reached = cm.group(1).lower() in ("yes", "true")

    # The `**OBP 印字**` row is the researcher writing down which menu string this
    # dossier was opened for. Treated as a declared key, on the same footing as an
    # alias — it is an assertion in the dossier, not a similarity we computed.
    # Only the FIRST value in the cell. The rest of it is the researcher's gloss and
    # cites intake field names — `producer_heading`, `classification_text`,
    # `ignored_trailing_numeric` — which are not names anyone printed on a menu.
    obp_printed = []
    for m in re.finditer(r"^\|[^|\n]*\*\*OBP\s*印字\*\*[^|\n]*\|(.+?)\|\s*$", text, re.M):
        v = re.search(r"`([^`]+)`", m.group(1)) or re.search(r"\*\*(.+?)\*\*", m.group(1))
        if v:
            obp_printed.append(re.split(r"[（(／/]", v.group(1).strip())[0].strip())

    all_names = [title, canonical_name, slug.replace("-", " ")] + aliases + obp_printed
    keys = {name_key(n) for n in all_names}
    keys.discard("")
    skeys = {suffix_key(n) for n in all_names}
    skeys.discard("")
    skeys -= keys

    return {
        "slug": slug,
        "name": canonical_name,
        "title": title,
        "aliases": aliases,
        "keys": sorted(keys),
        "suffix_keys": sorted(skeys),
        "claimed_rows": claimed_rows,
        "sections": sections,
        "status": status,
        "reached_70": reached,
        "has_confidence_section": "Confidence" in secs,
        "conflict_text": conflict,
    }


# ─────────────────────────────────────────────────────────────────────────────
#  build
# ─────────────────────────────────────────────────────────────────────────────

def parse_section_path(sec: str) -> tuple[str, str, str, str]:
    """'FRANCE | RED > BURGUNDY' → (country, colour, region, subsection)."""
    country, _, rest = sec.partition("|")
    colour, _, tail = rest.partition(">")
    region, _, sub = tail.partition("|")
    title = lambda s: " ".join(w.capitalize() if w.isupper() else w
                               for w in s.strip().split())
    return title(country), title(colour), title(region), title(sub)


COLOUR_INDICATOR = {
    "Red": "#7a2230", "White": "#c9a54a", "Sparkling": "#b8a06a",
    "Rosé": "#c97a86", "White & Red": "#9a8a5a",
}


def main(argv: list[str]) -> int:
    out_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUT

    for p in (DOSSIER_DIR, INTAKE, CANONICAL):
        if not p.exists():
            print(f"missing input: {p}", file=sys.stderr)
            return 2

    rows = json.loads(INTAKE.read_text(encoding="utf-8"))
    canon = json.loads(CANONICAL.read_text(encoding="utf-8"))
    register = json.loads(REGISTER.read_text(encoding="utf-8"))

    dossiers = [parse_dossier(p) for p in sorted(DOSSIER_DIR.glob("*.md"))]

    # index: row_id → dossiers, name key → dossiers
    by_row: dict[str, list[dict]] = defaultdict(list)
    by_key: dict[str, list[dict]] = defaultdict(list)
    by_suffix: dict[str, list[dict]] = defaultdict(list)
    for d in dossiers:
        for r in d["claimed_rows"]:
            by_row[r].append(d)
        for k in d["keys"]:
            by_key[k].append(d)
        for k in d["suffix_keys"]:
            by_suffix[k].append(d)

    # ── register-driven conflict flags ────────────────────────────────────────
    # Resolved mechanically from producer names. A canonical record inherits the
    # entry for its producer; an OBP row inherits it too, so the same warning
    # appears wherever the disputed identity does.
    reg_by_key: dict[str, dict] = {}
    for e in register["entries"]:
        for p in e["producers"]:
            reg_by_key[name_key(p)] = e

    canonical_flags: dict[str, dict] = {}
    for c in canon:
        e = reg_by_key.get(name_key(c.get("producer")))
        if e:
            canonical_flags[c["id"]] = {
                "register_id": e["id"], "action": e["action"],
                "notice_ja": e["notice_ja"], "notice_en": e["notice_en"],
            }
    withheld = [i for i, f in canonical_flags.items() if f["action"] == "withhold_prose"]

    out_rows = []
    tally = defaultdict(int)
    for r in rows:
        rid = r["source_row_id"]
        country, colour, region, sub = parse_section_path(r.get("source_section", ""))

        claimants = by_row.get(rid, [])
        if len(claimants) == 1:
            d, basis = claimants[0], "row_id"
        elif len(claimants) > 1:
            d, basis = None, "conflicted"
        else:
            cands: list[dict] = []
            seen = set()
            for fld in ("proposed_canonical_producer", "source_producer_raw",
                        "normalized_producer"):
                for c in by_key.get(name_key(r.get(fld)), []):
                    if c["slug"] not in seen:
                        seen.add(c["slug"])
                        cands.append(c)
            if len(cands) == 1:
                d, basis = cands[0], "name_exact"
            elif len(cands) > 1:
                d, basis = None, "conflicted"
            else:
                # Third and last tier: the menu prints the name without its corporate
                # form ("Abreu" for "Abreu Vineyards"). Only a suffix from the closed
                # CORPORATE_FORMS list counts, and only when exactly one dossier is
                # reachable that way. No substring, prefix or edit-distance matching.
                scands: list[dict] = []
                sseen = set()
                for fld in ("proposed_canonical_producer", "source_producer_raw",
                            "normalized_producer"):
                    for c in by_suffix.get(name_key(r.get(fld)), []):
                        if c["slug"] not in sseen:
                            sseen.add(c["slug"])
                            scands.append(c)
                if len(scands) == 1:
                    d, basis = scands[0], "name_suffix"
                elif len(scands) > 1:
                    d, basis = None, "conflicted"
                else:
                    d, basis = None, "unresolved"

        tally[basis] += 1
        out_rows.append({
            "id": rid,
            "producer": r.get("proposed_canonical_producer") or r.get("source_producer_raw"),
            "producer_raw": r.get("source_producer_raw"),
            "name": r.get("source_wine_raw") or r.get("proposed_canonical_cuvee") or "",
            "vintage": r.get("source_vintage_raw") or r.get("normalized_vintage") or "",
            "price": r.get("source_price_raw"),
            "country": country,
            "region": region,
            "subregion": sub or None,
            "colour": colour,
            "indicator": COLOUR_INDICATOR.get(colour, "#b8a06a"),
            "menu_section": r.get("source_section"),
            "match_state": r.get("match_state"),
            "confidence": r.get("confidence"),
            "producer_slug": d["slug"] if d else None,
            "research_basis": basis,
            "conflict_candidates": (
                sorted({c["slug"] for c in claimants}) if basis == "conflicted" and claimants
                else sorted({c["slug"] for c in cands}) if basis == "conflicted"
                else []
            ),
            "register_flag": reg_by_key.get(
                name_key(r.get("proposed_canonical_producer") or r.get("source_producer_raw")),
                {},
            ).get("id"),
        })

    # A dossier whose heading is still the template's "Producer" takes its display
    # name from the rows that resolved to it — the name the menu prints, which is
    # also the name the user just tapped. Only a placeholder is overridden; a name
    # the researcher actually wrote always wins.
    rows_by_slug: dict[str, list[str]] = defaultdict(list)
    for r in out_rows:
        if r["producer_slug"] and r["producer"]:
            rows_by_slug[r["producer_slug"]].append(r["producer"])
    for d in dossiers:
        if d["name"] == d["slug"].replace("-", " ").title():
            names = rows_by_slug.get(d["slug"])
            if names:
                d["name"] = max(set(names), key=names.count)

    # ── per-producer chunks ───────────────────────────────────────────────────
    chunk_dir = out_path.parent / "research"
    chunk_dir.mkdir(parents=True, exist_ok=True)
    for stale in chunk_dir.glob("*.json"):
        stale.unlink()

    chunk_bytes = 0
    for d in dossiers:
        body = {
            "contract": "obp.research.producer.v1",
            "slug": d["slug"],
            "name": d["name"],
            "aliases": d["aliases"],
            "sections": d["sections"],
            "status": d["status"],
            "reached_70": d["reached_70"],
            "has_confidence_section": d["has_confidence_section"],
            "dossier": f"research/producers/{d['slug']}.md",
        }
        p = chunk_dir / f"{d['slug']}.json"
        p.write_text(json.dumps(body, ensure_ascii=False, separators=(",", ":")),
                     encoding="utf-8")
        chunk_bytes += p.stat().st_size

    # index carries names only — enough to label a row and to know a dossier exists
    used = {r["producer_slug"] for r in out_rows if r["producer_slug"]}
    payload = {
        "contract": CONTRACT,
        "generated_by": "research/adapter/build_obp_v1.py",
        "chunk_path": "data/research/",
        "inputs": {
            "dossiers": len(dossiers),
            "obp_rows": len(rows),
            "canonical_records": len(canon),
            "register_revision": register["source_revision"],
            "intake_sha256": hashlib.sha256(INTAKE.read_bytes()).hexdigest()[:16],
        },
        "stats": {
            "rows_total": len(out_rows),
            "resolved_row_id": tally["row_id"],
            "resolved_name_exact": tally["name_exact"],
            "resolved_name_suffix": tally["name_suffix"],
            "conflicted": tally["conflicted"],
            "unresolved": tally["unresolved"],
            "resolved_total": tally["row_id"] + tally["name_exact"] + tally["name_suffix"],
            "producers_reached": len(used),
            "producers_unused": len(dossiers) - len(used),
            "canonical_flagged": len(canonical_flags),
            "canonical_withheld": len(withheld),
        },
        "producers": {
            d["slug"]: {
                "name": d["name"],
                "reached_70": d["reached_70"],
                "sections": sorted(d["sections"].keys()),
            }
            for d in dossiers
        },
        # name key → slug, so the front end never has to reimplement the folding
        # rules. Keys claimed by more than one dossier are dropped rather than
        # arbitrated — an ambiguous name resolves to nothing, not to a coin flip.
        "producer_keys": {
            k: v[0]["slug"] for k, v in sorted(by_key.items()) if len(v) == 1
        },
        # The register's own text, so an OBP row can show the same warning as the
        # canonical record it disputes. A row is customer-facing too — the disputed
        # identity has to be visible wherever the bottle is.
        "register_notices": {
            e["id"]: {"action": e["action"],
                      "notice_ja": e["notice_ja"], "notice_en": e["notice_en"]}
            for e in register["entries"]
        },
        "rows": out_rows,
        "canonical_flags": canonical_flags,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    s = payload["stats"]
    pct = 100.0 * s["resolved_total"] / s["rows_total"]
    print(f"wrote {out_path}  ({out_path.stat().st_size/1024:.0f} KB index)")
    print(f"      {chunk_dir}/  ({len(dossiers)} chunks, {chunk_bytes/1024:.0f} KB total)")
    print(f"  rows             {s['rows_total']}")
    print(f"  by row_id        {s['resolved_row_id']}")
    print(f"  by name (exact)  {s['resolved_name_exact']}")
    print(f"  by name (suffix) {s['resolved_name_suffix']}")
    print(f"  resolved         {s['resolved_total']}  ({pct:.1f}%)")
    print(f"  conflicted       {s['conflicted']}")
    print(f"  unresolved       {s['unresolved']}")
    print(f"  dossiers reached {s['producers_reached']} / {len(dossiers)}")
    print(f"  canonical flagged {s['canonical_flagged']}  (withheld {s['canonical_withheld']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
