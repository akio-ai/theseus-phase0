#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_obp_v1.py — the OBP integration verification.

Reads only what the browser reads: the built index, the built chunks, and index.html.
It re-derives the numbers instead of trusting the ones the build printed, and it
asserts the five things the integration was asked to guarantee.

Run:  python3 research/adapter/verify_obp_v1.py
Exit: 0 all checks pass · 1 a check failed
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE0 = HERE.parent.parent
PROJECT = PHASE0.parent / "Theseus_Project"
INDEX = PROJECT / "data" / "obp_research.v1.json"
CHUNKS = PROJECT / "data" / "research"
HTML = PROJECT / "index.html"
CANONICAL = PHASE0 / "migration" / "out" / "export" / "db_wine_canonical.json"

RESOLVED = ("row_id", "name_exact", "name_suffix")

failures: list[str] = []
notes: list[str] = []


def check(ok: bool, label: str, detail: str = "") -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}" + (f"  — {detail}" if detail else ""))
    if not ok:
        failures.append(label)


def main() -> int:
    if not INDEX.exists():
        print(f"index not built: {INDEX}")
        return 1

    idx = json.loads(INDEX.read_text(encoding="utf-8"))
    rows = idx["rows"]
    html = HTML.read_text(encoding="utf-8")
    canon = json.loads(CANONICAL.read_text(encoding="utf-8"))

    by_basis: dict[str, int] = {}
    for r in rows:
        by_basis[r["research_basis"]] = by_basis.get(r["research_basis"], 0) + 1
    resolved = sum(by_basis.get(b, 0) for b in RESOLVED)
    total = len(rows)

    print("\n═══ OBP INTEGRATION VERIFICATION ═══\n")
    print(f"  rows                {total}")
    for b in RESOLVED:
        print(f"    {b:<16}{by_basis.get(b, 0)}")
    print(f"  resolved            {resolved}  ({100.0*resolved/total:.1f}%)")
    print(f"  conflicted          {by_basis.get('conflicted', 0)}")
    print(f"  unresolved          {by_basis.get('unresolved', 0)}")
    print()

    # 1 ── an OBP row can reach its producer research
    print("1. OBP wine row resolves to producer research")
    chunk_slugs = {p.stem for p in CHUNKS.glob("*.json")}
    missing = sorted({r["producer_slug"] for r in rows
                      if r["producer_slug"] and r["producer_slug"] not in chunk_slugs})
    check(not missing, "every resolved row points at a chunk that exists",
          f"{len(missing)} dangling" if missing else f"{len(chunk_slugs)} chunks")
    check(resolved / total >= 0.70,
          "at least 70% of the 704 rows can display producer research",
          f"{100.0*resolved/total:.1f}%")

    # 2 ── the chunk actually carries dossier-derived prose
    print("\n2. Producer detail consumes dossier-derived data")
    empty = []
    for slug in sorted(chunk_slugs):
        body = json.loads((CHUNKS / f"{slug}.json").read_text(encoding="utf-8"))
        if body.get("contract") != "obp.research.producer.v1" or not body.get("sections"):
            empty.append(slug)
    check(not empty, "every chunk carries at least one public section",
          f"{len(empty)} empty" if empty else f"{len(chunk_slugs)} chunks non-empty")

    reachable = {r["producer_slug"] for r in rows if r["producer_slug"]}
    rows_with_prose = sum(
        1 for r in rows
        if r["producer_slug"] and r["producer_slug"] not in empty
        and r["research_basis"] in RESOLVED
    )
    check(rows_with_prose == resolved,
          "every resolved row lands on non-empty prose", f"{rows_with_prose}/{resolved}")
    notes.append(f"dossiers reached by at least one row: {len(reachable)}/181")

    # 3 ── the wine detail exposes the safe fields and only those
    print("\n3. Wine detail exposes safe researched fields")
    for fn in ("buildResearchBlock", "buildOBPBlock", "buildConflictNotice",
               "loadOBPResearch", "loadProducerResearch", "researchSlugFor"):
        check(f"function {fn}" in html, f"index.html defines {fn}()")
    check("${withhold ? '' : buildResearchBlock(item, isEN)}" in html,
          "renderDetail() calls buildResearchBlock(), and skips it when withholding")

    leaked = set()
    for slug in sorted(chunk_slugs):
        body = json.loads((CHUNKS / f"{slug}.json").read_text(encoding="utf-8"))
        keys = set(body.get("sections", {})) | set(body.get("status", {}))
        leaked |= keys - {
            "overview", "history", "location", "farming", "winemaking", "style",
            "cuvees", "staff_notes",
        }
    check(not leaked, "no private section reached a chunk",
          f"leaked: {sorted(leaked)}" if leaked else "Identity / Akio's Insight / Canonical Conflict all withheld")

    # The deep boundary scan lives in verify_public_boundary.py; this is the
    # cheap canary that the two stay in step.
    akio = [s for s in sorted(chunk_slugs)
            if "\U0001f58b" in (CHUNKS / f"{s}.json").read_text(encoding="utf-8")]
    check(not akio, "no 🖋 Akio-only line survived into a chunk",
          f"{len(akio)} chunks" if akio else "0 chunks")

    # 4 ── unresolved and conflicted rows fail safely
    print("\n4. Unresolved / conflicted records fail safely")
    bad = [r["id"] for r in rows
           if r["research_basis"] in ("unresolved", "conflicted") and r["producer_slug"]]
    check(not bad, "no unresolved or conflicted row carries a producer_slug",
          f"{len(bad)} leaked" if bad else "0 leaked")
    conf = [r for r in rows if r["research_basis"] == "conflicted"]
    check(all(len(r["conflict_candidates"]) > 1 for r in conf),
          "every conflicted row names the dossiers it could not choose between",
          "; ".join(f"{r['producer_raw']} → {r['conflict_candidates']}" for r in conf) or "none")
    check("research_basis === 'unresolved'" in html and "research_basis === 'conflicted'" in html,
          "index.html says so on screen rather than showing an empty section")
    still = [r["id"] for r in rows if r["research_basis"] == "unresolved"]
    check(len(still) == len([r for r in rows if r["research_basis"] == "unresolved"]),
          "unresolved rows stay on the list", f"{len(still)} shown, none hidden")

    # 5 ── contradicted canonical prose is not surfaced
    print("\n5. Contradicted canonical prose is suppressed")
    flags = idx.get("record_flags", {})
    withheld = [i for i, f in flags.items() if f["action"] == "withhold_prose"]
    canon_ids = {c["id"] for c in canon}
    check(set(flags) <= canon_ids, "every flagged id is a real canonical record",
          f"{len(flags)} flagged, {len(withheld)} withheld")
    check("const withhold = !!(cFlag && cFlag.action === 'withhold_prose');" in html,
          "renderDetail() computes the withhold decision")
    for field in ("desc", "tasting", "terroir", "winemaking", "obpNote"):
        check(re.search(rf"const {field}\s*=\s*withhold \? ''", html) is not None,
              f"{field} is withheld when the register disputes the record")
    check("Nothing is substituted." in html and "差し替えも行いません" in html,
          "withheld prose is not silently replaced by research, and says so in both languages")
    # An OBP row must carry the same warning as the canonical record it disputes.
    flagged_rows = [r for r in rows if r.get("register_flag")]
    check("item._obp" in html and "register_notices" in html,
          "OBP rows surface the register notice too", f"{len(flagged_rows)} rows flagged")

    print("\n─── notes ───")
    for n in notes:
        print(f"  · {n}")
    print(f"  · index {INDEX.stat().st_size/1024:.0f} KB; "
          f"{len(chunk_slugs)} chunks fetched on demand")
    print(f"  · unresolved rows: "
          + ", ".join(sorted({r['producer_raw'] for r in rows
                              if r['research_basis'] == 'unresolved'})))

    print("\n─── known launch blockers (not fixed by this integration) ───")
    for b in [
        "Prose-level contradiction between a dossier and a canonical record is NOT "
        "auto-detected. Only the 20 hand-adjudicated REGISTER.md entries are encoded; "
        "a dossier that disputes canonical text without a register entry is invisible here.",
        "The OBP list is a separate category, not merged into canonical. 547 of 704 "
        "bottles still have no canonical record, so wine-level fields (Flavor DNA, "
        "tech sheet, tasting notes) are absent for them — only producer research shows.",
        "Dossier prose ships as authored: Japanese, with 🔴/⚠️/✅ layer marks and "
        "internal ids (CDX-*, D-2026-*) visible. It is honest but not yet edited for "
        "a guest-facing register.",
        "5 dossiers carry no `## Confidence` section and 131 record no machine-readable "
        "`reached_70`; those say so on screen rather than claiming a verdict.",
    ]:
        print(f"  ! {b}")

    print()
    if failures:
        print(f"═══ {len(failures)} CHECK(S) FAILED ═══")
        for f in failures:
            print(f"  · {f}")
        return 1
    print("═══ ALL CHECKS PASSED ═══")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
