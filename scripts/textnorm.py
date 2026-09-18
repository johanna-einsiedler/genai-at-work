#!/usr/bin/env python3
"""Canonical text normalization for comparing quotes against pypdf output.

This is the single source of truth. `audit.py` and `diagnose_misses.py` both
import from here — they previously carried divergent copies, and because
diagnose_misses.py's copy was the weaker one (no glyph strip, no ligature
erase) it could label a quote ABSENT that audit.py's normalizer would in fact
find. The two scripts should differ in *where they look*, never in how they
compare.
"""

import re
import unicodedata

LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}
GLYPH = re.compile(r"/C\d+|/[A-Za-z]\d+")


def norm(s: str) -> str:
    """Fold a string down to comparable [a-z0-9], repairing PDF text-layer damage."""
    for lig, rep in LIGATURES.items():
        s = s.replace(lig, rep)
    s = GLYPH.sub("", s)
    s = s.replace("\x00", "")
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    # Some PDFs drop ff/fi/fl ligatures from the text layer entirely
    # ("different" -> "di erent"). Erase them from both sides so a quote
    # that restored them still matches the source.
    for lig in ("ffi", "ffl", "ff", "fi", "fl"):
        s = s.replace(lig, "")
    return s


def page_map(paper_txt: str) -> dict:
    """Parse a build_workspaces.py text dump into {page_number: normalized_body}.

    Page numbers are PDF-sequential, matching the Read tool's `pages` argument.
    """
    pages = {}
    for blk in paper_txt.split("=== PAGE ")[1:]:
        num, _, body = blk.partition("===")
        try:
            pages[int(num.strip())] = norm(body)
        except ValueError:
            continue
    return pages
