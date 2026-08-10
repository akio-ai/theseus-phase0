#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_public_boundary.py — prove the deployed webroot contains nothing internal.

This scans FILES, not screens. The threat model is a URL: anything under
Theseus_Project/data/ is fetchable by anyone who can reach the host, whether or not
the UI links to it. "The sidebar is hidden" is not a control and is not tested here.

It re-derives its own patterns rather than importing the builder's, so a mistake in
the sanitizer cannot also silence the test that checks the sanitizer.

Run:  python3 research/adapter/verify_public_boundary.py
Exit: 0 clean · 1 something internal reached a public asset
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE0 = HERE.parent.parent
PROJECT = PHASE0.parent / "Theseus_Project"
PUBLIC_DATA = PROJECT / "data"
INTERNAL_OUT = HERE / "out"

# Deliberately written out again, not imported. Named groups so a hit reports what
# kind of thing leaked, not just that something did.
BANNED = {
    "CDX identifier":      r"CDX-\d+",
    "decision id":         r"D-20\d\d-\d\d-\d\d(?:-\d+)?",
    "conflict id":         r"CC-[A-Z0-9\-]{3,}",
    "REGISTER.md":         r"REGISTER\.md",
    "repo path":           r"\b(?:research|migration|intake|tenant|core|docs)/[\w/.\-]+",
    "canonical export":    r"db_wine_canonical\.json",
    "the word canonical":  r"[Cc]anonical|カノニカル",
    "OBP row id":          r"obp-beverage-2026-08:[0-9a-f]{10}",
    "intake field name":   r"\b(?:source_row_id|match_state|_parts|normalized_cuvee|"
                           r"normalized_producer|matcher|shell_id|source_section|"
                           r"source_line_no|_collision_risk|reached_70|"
                           r"estimated_completeness|proposed_canonical\w*)\b",
    "md5 digest":          r"\b[0-9a-f]{32}\b",
    "internal register":   r"本書|本ドシエ|登録簿|昇格|escalat",
    "layer marker":        "[\U0001F534\U0001F7E2⚠✅\U0001F4C4\U0001F3DB\U0001F3E2"
                           "\U0001F50D❓\U0001F58B\U0001F512]",
}

# Structural keys the public projection is allowed to carry. Anything else in a
# public chunk is a field we forgot to strip.
ALLOWED_CHUNK_KEYS = {
    "contract", "slug", "name", "provenance", "sections", "sections_withheld",
    "content_sha256",
}
ALLOWED_SECTIONS = {"overview", "history", "location", "farming",
                    "winemaking", "style", "cuvees", "staff_notes"}

failures: list[str] = []


def check(ok: bool, label: str, detail: str = "") -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}" + (f"  — {detail}" if detail else ""))
    if not ok:
        failures.append(label)


def scan(text: str) -> Counter:
    found = Counter()
    for name, pat in BANNED.items():
        n = len(re.findall(pat, text))
        if n:
            found[name] += n
    return found


def main() -> int:
    print("\n═══ PUBLIC BOUNDARY SCAN ═══\n")
    print(f"  webroot under test: {PUBLIC_DATA}")

    index_path = PUBLIC_DATA / "obp_research.v1.json"
    chunk_dir = PUBLIC_DATA / "research"
    if not index_path.exists():
        print("  index not built")
        return 1
    chunks = sorted(chunk_dir.glob("*.json"))
    print(f"  files scanned: 1 index + {len(chunks)} chunks\n")

    # ── 1. no banned token anywhere in the public assets ─────────────────────
    print("1. Internal identifiers in public assets")
    total = Counter()
    offenders: list[str] = []
    for p in [index_path] + chunks:
        hits = scan(p.read_text(encoding="utf-8"))
        if hits:
            total.update(hits)
            offenders.append(f"{p.name}: {dict(hits)}")
    check(not total, "zero internal identifiers across every public file",
          "; ".join(offenders[:4]) if offenders else f"{len(chunks)+1} files clean")
    if total:
        print("      breakdown:")
        for k, v in total.most_common():
            print(f"        {v:>6}  {k}")

    # ── 2. no private section survived, by name or by shape ──────────────────
    print("\n2. Section allowlist")
    stray_keys, stray_secs = set(), set()
    withheld_total = 0
    for p in chunks:
        body = json.loads(p.read_text(encoding="utf-8"))
        stray_keys |= set(body) - ALLOWED_CHUNK_KEYS
        stray_secs |= set(body.get("sections", {})) - ALLOWED_SECTIONS
        withheld_total += len(body.get("sections_withheld", []))
    check(not stray_keys, "no unexpected top-level key in any chunk",
          f"stray: {sorted(stray_keys)}" if stray_keys else "; ".join(sorted(ALLOWED_CHUNK_KEYS)))
    check(not stray_secs, "no section outside the public allowlist",
          f"stray: {sorted(stray_secs)}" if stray_secs
          else "Identity / Akio's Insight / Canonical Conflict / Confidence / "
               "Open Questions / Sources all absent")
    print(f"        {withheld_total} sections were dropped for failing the boundary")

    # ── 3. the internal projection stayed out of the deployed tree ───────────
    print("\n3. Internal projection is outside the webroot")
    check(INTERNAL_OUT.exists(), "internal projection was written",
          str(INTERNAL_OUT.relative_to(PHASE0)))
    check(PROJECT not in INTERNAL_OUT.parents and not str(INTERNAL_OUT).startswith(str(PROJECT)),
          "internal projection is not inside Theseus_Project")
    leaked_internal = [p.name for p in chunk_dir.glob("*.json")
                       if json.loads(p.read_text(encoding="utf-8")).get("contract", "")
                       .endswith("internal.v1")]
    check(not leaked_internal, "no internal-contract file in the webroot",
          f"{len(leaked_internal)} leaked" if leaked_internal else "0")

    # ── 4. provenance is present and complete ────────────────────────────────
    print("\n4. Provenance")
    idx = json.loads(index_path.read_text(encoding="utf-8"))
    prov = idx.get("provenance", {})
    required = ["schema_version", "research_commit", "adapter_commit",
                "dossier_corpus_sha256", "intake_sha256", "catalogue_sha256",
                "register_sha256", "register_source_sha256", "register_entry_ids"]
    missing = [k for k in required if not prov.get(k)]
    check(not missing, "index carries full provenance",
          f"missing: {missing}" if missing else
          f"{prov.get('schema_version')} · research@{prov.get('research_commit')}")
    no_prov = [p.name for p in chunks
               if not json.loads(p.read_text(encoding="utf-8")).get("provenance")]
    check(not no_prov, "every chunk carries provenance",
          f"{len(no_prov)} without" if no_prov else f"{len(chunks)} chunks")
    no_hash = [p.name for p in chunks
               if not json.loads(p.read_text(encoding="utf-8")).get("content_sha256")]
    check(not no_hash, "every chunk carries a content hash",
          f"{len(no_hash)} without" if no_hash else f"{len(chunks)} chunks")
    check(bool(prov.get("register_entry_ids")),
          "register entry ids are recorded", ", ".join(prov.get("register_entry_ids", [])))
    # Informational, not a gate: a build made while iterating is legitimately dirty,
    # and recording that is the point of provenance. What would be a real failure is
    # not knowing which tree it came from.
    check(prov.get("research_commit", "unknown") != "unknown",
          "the build records which tree it came from",
          f"research_commit = {prov.get('research_commit')}"
          + ("   [note: built from a dirty tree]"
             if "dirty" in str(prov.get("research_commit", "")) else ""))

    # ── 5. the canonical-wine overlay is off ─────────────────────────────────
    print("\n5. Canonical-wine overlay")
    check(idx.get("catalogue_overlay_enabled") is False,
          "381-wine canonical overlay is disabled in the index",
          f"catalogue_overlay_enabled = {idx.get('catalogue_overlay_enabled')}")
    html = (PROJECT / "index.html").read_text(encoding="utf-8")
    check("catalogue_overlay_enabled" in html,
          "index.html honours the flag rather than hard-coding the behaviour")

    # ── 6. the four unresolved rows are still unresolved ─────────────────────
    print("\n6. Abstentions preserved")
    unresolved = [r for r in idx["rows"] if r["research_basis"] == "unresolved"]
    check(len(unresolved) == 4, "four rows still abstain",
          ", ".join(sorted({r["producer_raw"] for r in unresolved})))
    check(all(not r["producer_slug"] for r in unresolved),
          "no abstaining row acquired a producer")

    print()
    if failures:
        print(f"═══ BOUNDARY NOT CLEAN — {len(failures)} CHECK(S) FAILED ═══")
        for f in failures:
            print(f"  · {f}")
        return 1
    print("═══ PUBLIC BOUNDARY CLEAN ═══")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
