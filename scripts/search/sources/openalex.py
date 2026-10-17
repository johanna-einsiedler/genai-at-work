#!/usr/bin/env python3
"""OpenAlex adapter. Broadest free index; also the backbone of snowballing.

Boolean support verified empirically: `("generative AI" OR ChatGPT) AND
(worker OR employee) AND (productivity OR performance)` returns a sensible
narrowed count, so nested groups work and we do not need to decompose.

Abstracts arrive as an inverted index and are reconstructed here.
"""

import urllib.parse

from .base import Source, fetch, hit, with_contact

API = "https://api.openalex.org/works"


def _abstract(inv):
    if not inv:
        return None
    positions = []
    for word, idxs in inv.items():
        positions.extend((i, word) for i in idxs)
    return " ".join(w for _, w in sorted(positions)) or None


def _filter(query, date_from, date_to):
    parts = [f"title_and_abstract.search:{query}"]
    if date_from:
        parts.append(f"from_publication_date:{date_from}")
    if date_to:
        parts.append(f"to_publication_date:{date_to}")
    return ",".join(parts)


class OpenAlex(Source):
    name = "openalex"
    rate_limit_s = 0.3   # bursts trip a 429 even inside the polite pool
    supports_boolean = True

    def _url(self, query, date_from, date_to, per_page=1, cursor=None):
        params = with_contact(openalex=True, params={
            "filter": _filter(query, date_from, date_to),
            "per-page": per_page,
        })
        if cursor:
            params["cursor"] = cursor
        return f"{API}?{urllib.parse.urlencode(params)}"

    def count(self, query, date_from=None, date_to=None):
        self._throttle()      # count() is what probe hammers; must throttle here too
        d = fetch(self._url(query, date_from, date_to, per_page=1))
        return d["meta"]["count"]

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        cursor, seen = "*", 0
        while cursor:
            d = fetch(self._url(query, date_from, date_to, per_page=200, cursor=cursor))
            for w in d.get("results", []):
                loc = (w.get("primary_location") or {}).get("source") or {}
                ids = w.get("ids") or {}
                yield hit(
                    self.name, w.get("id"),
                    title=w.get("display_name") or "",
                    abstract=_abstract(w.get("abstract_inverted_index")),
                    authors=[
                        (a.get("author") or {}).get("display_name")
                        for a in (w.get("authorships") or [])
                    ],
                    year=w.get("publication_year"),
                    date=w.get("publication_date"),
                    venue=loc.get("display_name"),
                    doi=w.get("doi"),
                    arxiv_id=(ids.get("arxiv") or None),
                    type_=w.get("type"),
                    url=w.get("doi") or w.get("id"),
                    query_id=query_id,
                )
                seen += 1
                if limit and seen >= limit:
                    return
            cursor = (d.get("meta") or {}).get("next_cursor")
            self._throttle()
