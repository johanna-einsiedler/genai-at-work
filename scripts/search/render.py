#!/usr/bin/env python3
"""Render a variant from blocks.json into each source's query syntax.

A variant is a conjunction of OR-groups. Sources differ in how much of that
they can express, so each gets one of two renderings:

  boolean   — the whole variant as one nested string. OpenAlex and Semantic
              Scholar both handle `(a OR b) AND (c OR d) AND (e OR f)`;
              verified empirically, not assumed. arXiv handles it with
              field prefixes.

  decomposed — sources with no boolean support (Crossref, NBER) get the
              cartesian product of the first group's terms against a small
              set of anchor terms, run as separate logged queries and
              unioned. This is *more* reproducible than a mega-string, since
              every query is a row with its own hit count.

Nothing here talks to the network; see sources/ for that.
"""

import hashlib
import json
from pathlib import Path

BLOCKS_PATH = Path(__file__).resolve().parent / "blocks.json"


def load_blocks(path=None):
    return json.loads(Path(path or BLOCKS_PATH).read_text())


def group_terms(spec, blocks):
    """Resolve one group spec ('A1_generic|A2_systems') to a flat term list."""
    terms = []
    for block_id in spec.split("|"):
        block_id = block_id.strip()
        if block_id not in blocks["blocks"]:
            raise KeyError(f"unknown block {block_id!r} (have: {sorted(blocks['blocks'])})")
        for t in blocks["blocks"][block_id]["terms"]:
            if t not in terms:
                terms.append(t)
    return terms


def terms_fingerprint(groups):
    """Stable hash of a variant's resolved terms: what a freeze pins."""
    return hashlib.sha1(json.dumps(groups, ensure_ascii=False).encode()).hexdigest()[:16]


def frozen_entry(variant_id, blocks):
    """The freeze record covering this variant, or None.

    blocks.json `frozen_tiers` pins one variant per tier: its resolved terms
    (by fingerprint) and its search window. T2 and T3 can keep changing while
    T1 is locked; shared blocks (A1, A2) are covered because the fingerprint is
    taken over the resolved terms, not over block names.
    """
    tier = blocks["variants"][variant_id].get("tier")
    fz = (blocks.get("frozen_tiers") or {}).get(tier)
    return fz if fz and fz.get("variant") == variant_id else None


def variant_groups(variant_id, blocks):
    """Resolve a variant to a list of term lists, one per AND-group.

    If the variant is frozen and its terms no longer match the fingerprint
    recorded at the freeze, stop: a frozen search must not drift silently.
    """
    if variant_id not in blocks["variants"]:
        raise KeyError(f"unknown variant {variant_id!r} (have: {sorted(blocks['variants'])})")
    v = blocks["variants"][variant_id]
    groups = [group_terms(g, blocks) for g in v["groups"]]
    fz = frozen_entry(variant_id, blocks)
    if fz and terms_fingerprint(groups) != fz["terms_fingerprint"]:
        raise SystemExit(
            f"{variant_id} was frozen on {fz['frozen_on']} but its terms have changed since "
            f"(fingerprint {terms_fingerprint(groups)} != {fz['terms_fingerprint']}). "
            "Restore the terms, or record a new freeze deliberately.")
    return groups


def manual_key(variant_id):
    """Folder and kit name of a variant's hand-searched exports: the tier for a tier's primary variant (T1, T2, T3, as
    before), otherwise the variant itself (T1.wide -> T1_wide), so that a second string for a tier never reads or
    overwrites the first one's exports."""
    tier, _, rest = variant_id.partition(".")
    return tier if rest == "primary" else variant_id.replace(".", "_")


def frozen_window(variant_id, blocks):
    """(date_from, date_to) of a frozen variant's search window, or None."""
    fz = frozen_entry(variant_id, blocks)
    return (fz["window"][0], fz["window"][1]) if fz else None


# --- per-source renderers -------------------------------------------------
# Each takes the resolved groups and returns a list of query strings. A list
# of one means the source expressed the whole variant; more than one means it
# was decomposed and the results must be unioned.


def _quote(term):
    """Quote any multiword term. Single words are left bare so the engine can stem."""
    return f'"{term}"' if " " in term or "-" in term else term


# Characters each engine treats as operators. blocks.json stays source-agnostic
# and terms are sanitized here: "O*NET" is a legitimate thing to want to search
# for, but OpenAlex reads the * as a wildcard and answers HTTP 400.
RESERVED = {
    "openalex": "*?:\\/^~",
    "semanticscholar": "*?:\\/^~+|()",
    "arxiv": "*?:\\/^~",
    "crossref": "",
    "nber": "",
}


def _sanitize(term, source):
    # Replace, don't delete: O*NET -> "O NET" (58 arXiv abstracts), whereas
    # deleting gives ONET (12). The space also makes _quote treat it as a phrase.
    out = "".join(" " if c in RESERVED.get(source, "") else c for c in term)
    return " ".join(out.split())


def _stem_unsafe(blocks):
    """{source: {lowercased terms to drop}} from blocks.json's stem_unsafe list.

    Engines stem, and some of our terms collapse onto a stem so common the term
    stops discriminating. Measured on arXiv abstracts, 2022+:

        developer   198,005  ==  develop     198,005   ("we develop a protocol")
        performance 334,278  ==  perform     334,278
        efficiency  192,845  ==  efficient   192,845
        quality      89,583  ==  qualities    89,583
        randomized   63,186  ==  random       63,186   ("random access")
        productivity 63,531  ==  productive   63,531

    Quoting does not suppress it — "randomized" returns the identical 63,186.
    But stemming applies per word INSIDE a phrase, so "random assignment" is
    safe where bare randomized is not. Hence: drop the bare term for the
    affected engine and carry the meaning in a phrase instead.

    Source-specific because engines differ: Semantic Scholar keeps developer
    (63,268) distinct from develop (3,279,051), but stems randomized to random
    just as arXiv does.
    """
    out = {}
    for spec in blocks.get("stem_unsafe", []):
        for src in spec["sources"]:
            out.setdefault(src, set()).update(t.lower() for t in spec["terms"])
    return out


def _clause(group, source, quote=_quote, joiner=" OR ", drop=frozenset()):
    terms = [t for t in (_sanitize(x, source) for x in group)
             if t and t.lower() not in drop]
    seen, uniq = set(), []
    for t in terms:                       # sanitizing can collide, e.g. O*NET -> ONET
        if t.lower() not in seen:
            seen.add(t.lower())
            uniq.append(t)
    rendered = [quote(t) for t in uniq]
    return "(" + joiner.join(rendered) + ")" if len(rendered) > 1 else rendered[0]


def render_openalex(groups, drop=frozenset()):
    return [" AND ".join(_clause(g, "openalex", drop=drop) for g in groups)]


def render_semanticscholar(groups, drop=frozenset()):
    # S2 bulk syntax: + is AND, | is OR, "..." is a phrase, () groups.
    out = []
    for i, g in enumerate(groups):
        clause = _clause(g, "semanticscholar", joiner=" | ", drop=drop)
        out.append(clause if i == 0 else f"+{clause}")
    return [" ".join(out)]


def render_arxiv(groups, drop=frozenset()):
    # arXiv needs a field prefix on every term, and does honour quoted phrases:
    # all:"generative artificial intelligence" returns ~1.6k where the three
    # words ANDed return ~98k.
    return [" AND ".join(
        _clause(g, "arxiv", quote=lambda t: f"all:{_quote(t)}", drop=drop)
        for g in groups
    )]


def _decompose(groups, anchors_from=1, max_queries=60):
    """Cartesian product of group[0] terms x anchor terms, for boolean-less sources.

    Keeps the technology term (group 0) in every query — it is the one term
    that must always be present — and pairs it with terms from a later group
    so the query is not hopelessly broad.
    """
    tech = groups[0]
    anchors = groups[anchors_from] if len(groups) > anchors_from else [""]
    queries = []
    for t in tech:
        for a in anchors:
            q = f"{t} {a}".strip()
            if q not in queries:
                queries.append(q)
            if len(queries) >= max_queries:
                return queries
    return queries


def render_crossref(groups, drop=frozenset()):
    return _decompose(groups)


def render_nber(groups, drop=frozenset()):
    return _decompose(groups)


RENDERERS = {
    "openalex": render_openalex,
    "semanticscholar": render_semanticscholar,
    "arxiv": render_arxiv,
    "crossref": render_crossref,
    "nber": render_nber,
}

BOOLEAN_SOURCES = {"openalex", "semanticscholar", "arxiv"}


def render(variant_id, source, blocks=None):
    """Return (queries, is_decomposed) for a variant against one source."""
    blocks = blocks or load_blocks()
    if source not in RENDERERS:
        raise KeyError(f"no renderer for {source!r} (have: {sorted(RENDERERS)})")
    groups = variant_groups(variant_id, blocks)
    drop = _stem_unsafe(blocks).get(source, frozenset())
    queries = RENDERERS[source](groups, drop)
    return queries, source not in BOOLEAN_SOURCES


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="Print the rendered query for a variant.")
    ap.add_argument("variant")
    ap.add_argument("--source", default="openalex", choices=sorted(RENDERERS))
    ap.add_argument("--blocks", help="path to an alternative blocks.json")
    a = ap.parse_args()

    qs, decomposed = render(a.variant, a.source, load_blocks(a.blocks))
    print(f"# {a.variant} -> {a.source}"
          f"{'  (DECOMPOSED into %d queries, union the results)' % len(qs) if decomposed else ''}")
    for q in qs:
        print(q)
