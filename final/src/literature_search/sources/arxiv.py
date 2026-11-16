#!/usr/bin/env python3
"""arXiv adapter.

Must use https://export.arxiv.org — plain http 301-redirects and urllib will
not follow it across schemes. The API asks for 3s between requests; honoured.

Deliberately does NOT filter by category. Brynjolfsson posts to econ.GN, the
HCI work to cs.HC, the agent work to cs.AI/cs.SE — restricting categories
would silently drop whole clusters.
"""

import re
import urllib.parse
import xml.etree.ElementTree as ET

from .base import Source, fetch, hit

API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}


def _date_clause(date_from, date_to):
    if not (date_from or date_to):
        return None
    lo = (date_from or "1900-01-01").replace("-", "") + "0000"
    hi = (date_to or "2099-12-31").replace("-", "") + "2359"
    return f"submittedDate:[{lo} TO {hi}]"


class ArXiv(Source):
    name = "arxiv"
    rate_limit_s = 3.0
    supports_boolean = True
    selftest_query = 'all:"GitHub Copilot"'
    selftest_nonsense = 'all:"qzxvnonsenseterm"'

    def _url(self, query, date_from, date_to, start=0, max_results=1):
        dc = _date_clause(date_from, date_to)
        full = f"({query}) AND {dc}" if dc else query
        params = {
            "search_query": full,
            "start": start,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
        return f"{API}?{urllib.parse.urlencode(params)}"

    def count(self, query, date_from=None, date_to=None):
        self._throttle()
        xml = fetch(self._url(query, date_from, date_to, max_results=1), parse="text")
        root = ET.fromstring(xml)
        el = root.find("o:totalResults", NS)
        if el is None or el.text is None:
            raise RuntimeError("arXiv response lacked opensearch:totalResults")
        return int(el.text)

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        start, page, seen = 0, 200, 0
        while True:
            self._throttle()
            xml = fetch(self._url(query, date_from, date_to, start=start, max_results=page),
                        parse="text")
            entries = ET.fromstring(xml).findall("a:entry", NS)
            if not entries:
                return
            for e in entries:
                raw_id = (e.findtext("a:id", "", NS) or "")
                published = e.findtext("a:published", "", NS) or ""
                doi = e.findtext("a:doi", None, NS)
                title = re.sub(r"\s+", " ", e.findtext("a:title", "", NS) or "").strip()
                summary = re.sub(r"\s+", " ", e.findtext("a:summary", "", NS) or "").strip()
                yield hit(
                    self.name, raw_id,
                    title=title,
                    abstract=summary or None,
                    authors=[
                        a.findtext("a:name", "", NS)
                        for a in e.findall("a:author", NS)
                    ],
                    year=int(published[:4]) if published[:4].isdigit() else None,
                    date=published[:10] or None,
                    venue="arXiv",
                    doi=doi,
                    arxiv_id=raw_id,
                    type_="preprint",
                    url=raw_id,
                    query_id=query_id,
                )
                seen += 1
                if limit and seen >= limit:
                    return
            if len(entries) < page:
                return
            start += page
