#!/usr/bin/env python3
"""Crossref adapter.

Crossref has no real boolean support, so render.py decomposes variants for it.
Its value here is not discovery — it is DOI resolution and, via the `reference`
array publishers deposit, backward snowballing. Treat its hit counts as
indicative only and say so in the protocol.
"""

import urllib.parse

from .base import CONTACT, Source, fetch, hit

API = "https://api.crossref.org/works"


class Crossref(Source):
    name = "crossref"
    rate_limit_s = 0.2
    supports_boolean = False

    def _url(self, query, date_from, date_to, rows=0, cursor=None):
        params = {"query.bibliographic": query, "rows": rows, "mailto": CONTACT}
        filters = []
        if date_from:
            filters.append(f"from-pub-date:{date_from}")
        if date_to:
            filters.append(f"until-pub-date:{date_to}")
        if filters:
            params["filter"] = ",".join(filters)
        if cursor:
            params["cursor"] = cursor
        return f"{API}?{urllib.parse.urlencode(params)}"

    def count(self, query, date_from=None, date_to=None):
        self._throttle()
        d = fetch(self._url(query, date_from, date_to, rows=0))
        return d["message"]["total-results"]

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        cursor, seen = "*", 0
        while cursor:
            self._throttle()
            d = fetch(self._url(query, date_from, date_to, rows=100, cursor=cursor))
            msg = d.get("message") or {}
            items = msg.get("items") or []
            if not items:
                return
            for it in items:
                titles = it.get("title") or []
                issued = ((it.get("issued") or {}).get("date-parts") or [[None]])[0]
                containers = it.get("container-title") or []
                yield hit(
                    self.name, it.get("DOI"),
                    title=titles[0] if titles else "",
                    abstract=it.get("abstract"),
                    authors=[
                        " ".join(x for x in (a.get("given"), a.get("family")) if x)
                        for a in (it.get("author") or [])
                    ],
                    year=issued[0] if issued else None,
                    date="-".join(str(p).zfill(2) for p in issued) if issued and issued[0] else None,
                    venue=containers[0] if containers else None,
                    doi=it.get("DOI"),
                    arxiv_id=None,
                    type_=it.get("type"),
                    url=it.get("URL"),
                    query_id=query_id,
                )
                seen += 1
                if limit and seen >= limit:
                    return
            cursor = msg.get("next-cursor")
