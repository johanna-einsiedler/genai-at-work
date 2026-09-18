#!/usr/bin/env python3
"""Semantic Scholar adapter (bulk search).

The only free source that takes our full boolean string verbatim: `+` is AND,
`|` is OR, `"..."` is a phrase, `()` groups. Verified empirically.

Unkeyed access rate-limits aggressively (HTTP 429 within a couple of requests
per second), hence the deliberately slow rate limit. Set S2_API_KEY in the
environment for a free key and it speeds up considerably.
"""

import os
import urllib.parse

from .base import Source, fetch, hit

API = "https://api.semanticscholar.org/graph/v1/paper/search/bulk"
FIELDS = "title,abstract,year,publicationDate,venue,externalIds,authors,publicationTypes,openAccessPdf"


class SemanticScholar(Source):
    name = "semanticscholar"
    rate_limit_s = 1.2          # unkeyed; drops to ~0.1 with a key
    supports_boolean = True

    def __init__(self):
        self.api_key = os.environ.get("S2_API_KEY")
        if self.api_key:
            self.rate_limit_s = 0.15

    def _headers(self):
        return {"x-api-key": self.api_key} if self.api_key else {}

    def _url(self, query, date_from, date_to, token=None, fields=False):
        params = {"query": query}
        if date_from or date_to:
            y0 = date_from[:4] if date_from else ""
            y1 = date_to[:4] if date_to else ""
            params["year"] = f"{y0}-{y1}" if y1 else f"{y0}-"
        if fields:
            params["fields"] = FIELDS
        if token:
            params["token"] = token
        return f"{API}?{urllib.parse.urlencode(params)}"

    def count(self, query, date_from=None, date_to=None):
        self._throttle()
        d = fetch(self._url(query, date_from, date_to), headers=self._headers())
        return d.get("total", 0)

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        token, seen = None, 0
        while True:
            self._throttle()
            d = fetch(self._url(query, date_from, date_to, token=token, fields=True),
                      headers=self._headers())
            for p in d.get("data") or []:
                ext = p.get("externalIds") or {}
                types = p.get("publicationTypes") or []
                yield hit(
                    self.name, p.get("paperId"),
                    title=p.get("title") or "",
                    abstract=p.get("abstract"),
                    authors=[a.get("name") for a in (p.get("authors") or [])],
                    year=p.get("year"),
                    date=p.get("publicationDate"),
                    venue=p.get("venue"),
                    doi=ext.get("DOI"),
                    arxiv_id=ext.get("ArXiv"),
                    type_=types[0] if types else None,
                    url=f"https://www.semanticscholar.org/paper/{p.get('paperId')}",
                    query_id=query_id,
                )
                seen += 1
                if limit and seen >= limit:
                    return
            token = d.get("token")
            if not token:
                return
