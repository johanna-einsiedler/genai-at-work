#!/usr/bin/env python3
"""NBER working-paper adapter.

Uses an undocumented JSON endpoint on nber.org. Contract established by
probing, and pinned by selftest() because nothing here is guaranteed:

  * `page` is **1-indexed**. page=0 returns a well-formed response with
    totalResults=0 — the silent-zero failure mode a systematic review must
    never hit. count() therefore always sends page=1.
  * `perPage` has a floor of 50; smaller values are ignored. 100 works.
  * `q` is OR-semantics over the query words, relevance-sorted. "generative
    AI" matches 10,913 of 36,237 papers because it matches "generative" OR
    "AI", and an empty q returns the whole corpus.

That last point matters for interpretation: **NBER hit counts are not
comparable to the boolean sources'** and are not a precision signal. What NBER
gives us is good relevance ordering — the first hit for "generative AI" is
Brynjolfsson, Li & Raymond — so it is harvested with a cap and screened, and
its counts are reported as indicative only.
"""

import re
import urllib.parse

from .base import Source, SourceError, fetch, hit

API = "https://www.nber.org/api/v1/working_page_listing/contentType/working_paper/_/_/search"
TAG = re.compile(r"<[^>]+>")
PER_PAGE_FLOOR = 50


def _strip(s):
    return TAG.sub("", s or "").strip()


class NBER(Source):
    name = "nber"
    rate_limit_s = 0.5
    supports_boolean = False
    or_semantics = True          # counts are upper bounds, not precision signals
    selftest_query = "Copilot"
    selftest_nonsense = "qzxvnonsenseterm"

    def _url(self, query, page=1, per_page=PER_PAGE_FLOOR):
        # page is 1-indexed; perPage below 50 is silently ignored by the API.
        params = {"q": query, "page": max(1, page), "perPage": max(PER_PAGE_FLOOR, per_page)}
        return f"{API}?{urllib.parse.urlencode(params)}"

    def _get(self, url):
        d = fetch(url)
        if not isinstance(d, dict) or "totalResults" not in d or "results" not in d:
            raise SourceError(
                "NBER response shape changed — expected keys 'totalResults' and "
                f"'results', got {sorted(d)[:8] if isinstance(d, dict) else type(d)}. "
                "Fix the adapter; do not treat this as zero hits."
            )
        return d

    def count(self, query, date_from=None, date_to=None):
        self._throttle()
        return self._get(self._url(query, page=1))["totalResults"]

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        page, per_page, seen = 1, 100, 0
        y0 = int(date_from[:4]) if date_from else None
        y1 = int(date_to[:4]) if date_to else None
        while True:
            self._throttle()
            rows = self._get(self._url(query, page=page, per_page=per_page)).get("results") or []
            if not rows:
                return
            for r in rows:
                m = re.search(r"(19|20)\d{2}", _strip(r.get("displaydate") or ""))
                year = int(m.group(0)) if m else None
                # The endpoint has no date filter, so apply the window here.
                if year and ((y0 and year < y0) or (y1 and year > y1)):
                    continue
                url = r.get("url") or ""
                yield hit(
                    self.name, url or _strip(r.get("title")),
                    title=_strip(r.get("title")),
                    abstract=_strip(r.get("abstract")) or None,
                    authors=[_strip(a) for a in (r.get("authors") or [])],
                    year=year,
                    date=r.get("publisheddate"),
                    venue="NBER Working Paper",
                    doi=None,
                    arxiv_id=None,
                    type_="working-paper",
                    url=f"https://www.nber.org{url}" if url.startswith("/") else url,
                    query_id=query_id,
                )
                seen += 1
                if limit and seen >= limit:
                    return
            if len(rows) < per_page:
                return
            page += 1
