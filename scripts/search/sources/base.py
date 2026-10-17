#!/usr/bin/env python3
"""Source adapter base: uniform Hit shape, HTTP with backoff, count/harvest API.

Every adapter must implement `count()` cheaply — one request returning the
total number of matches. That is what makes string iteration affordable:
testing a variant costs one request per source, and nothing is downloaded
until a string is frozen.
"""

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

# A contact address is sent to the services we query only if the researcher opts
# in by setting REVIEW_CONTACT. OpenAlex and Crossref ask for one ("polite pool"),
# but it is the researcher's address going to third parties, so it is their call.
def _load_dotenv(path=Path(__file__).resolve().parents[3] / ".env"):
    """Export KEY=value lines of the project's .env (never printed), without overriding the environment."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()
CONTACT = os.environ.get("REVIEW_CONTACT", "").strip()
# OpenAlex meters requests per IP unless a key is sent: a free key from
# https://openalex.org/settings/api carries its own daily budget. Set OPENALEX_API_KEY.
OPENALEX_KEY = os.environ.get("OPENALEX_API_KEY", "").strip()
USER_AGENT = ("49-AI-review-systematic-search"
              + (f" (mailto:{CONTACT})" if CONTACT else ""))


def with_contact(params, openalex=False):
    """Add the opt-in contact address, and for OpenAlex the API key, to a query-parameter dict."""
    out = dict(params, mailto=CONTACT) if CONTACT else dict(params)
    if openalex and OPENALEX_KEY:
        out["api_key"] = OPENALEX_KEY
    return out


class SourceError(RuntimeError):
    """An adapter could not answer. Never swallowed into a zero hit count."""


class RateLimitError(SourceError):
    """Quota exhausted, with a reset far enough out that retrying is pointless.

    OpenAlex moved to a credit model: the anonymous tier carries 1000 credits,
    a search costs 10, so ~100 searches per window — and the window can be
    hours. Observed in practice: `retry-after: 16731` (4.6 h). Backing off
    exponentially against that just burns the run silently, so we surface it.
    """

    def __init__(self, source, retry_after=None, detail=""):
        self.source = source
        self.retry_after = retry_after
        human = ""
        if retry_after:
            h, m = divmod(int(retry_after) // 60, 60)
            human = f" Resets in ~{h}h{m:02d}m." if h else f" Resets in ~{m}m."
        super().__init__(f"{source}: quota exhausted.{human} {detail}".strip())


# Longest 429 wait we will sit through before giving up and reporting.
MAX_RETRY_AFTER_S = 180


def utcnow():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _rate_headers(h):
    """Pull whatever quota information a response carries. All optional."""
    def num(key):
        v = h.get(key)
        try:
            return int(float(v))
        except (TypeError, ValueError):
            return None
    return {k: v for k, v in {
        "retry_after": num("retry-after") or num("x-ratelimit-reset"),
        "limit": num("x-ratelimit-limit"),
        "remaining": num("x-ratelimit-remaining"),
        "cost": num("x-ratelimit-credits-required"),
    }.items() if v is not None}


def fetch(url, *, headers=None, timeout=45, retries=5, backoff=3.0, parse="json",
          budget=None):
    """GET with exponential backoff on 429/5xx. Raises SourceError on give-up.

    A failed request must never be mistaken for an empty result set, so this
    raises rather than returning a default.
    """
    hdrs = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    hdrs.update(headers or {})
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if budget is not None:
                    budget.update(_rate_headers(r.headers))
                raw = r.read().decode("utf-8", errors="replace")
            return json.loads(raw) if parse == "json" else raw
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code == 429:
                info = _rate_headers(e.headers)
                if budget is not None:
                    budget.update(info)
                wait = info.get("retry_after")
                # A multi-hour reset is a quota, not congestion. Retrying it
                # just burns the run quietly; say so instead.
                if wait and wait > MAX_RETRY_AFTER_S:
                    raise RateLimitError(
                        urllib.parse.urlsplit(url).netloc, wait,
                        f"limit={info.get('limit')} remaining={info.get('remaining')}"
                    ) from e
                time.sleep(wait or backoff * (2 ** attempt))
                continue
            if e.code in (500, 502, 503, 504):
                time.sleep(backoff * (2 ** attempt))
                continue
            raise SourceError(f"{url[:100]}... -> HTTP {e.code}") from e
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            last = f"{type(e).__name__}: {e}"
            time.sleep(backoff * (2 ** attempt))
    raise SourceError(f"{url[:100]}... gave up after {retries} attempts ({last})")


def hit(source, source_id, *, title, abstract=None, authors=None, year=None,
        date=None, venue=None, doi=None, arxiv_id=None, type_=None, url=None,
        query_id=None):
    """The uniform record every adapter emits, so dedup sees one shape."""
    return {
        "source": source,
        "source_id": source_id,
        "doi": _norm_doi(doi),
        "arxiv_id": _norm_arxiv(arxiv_id),
        "title": (title or "").strip(),
        "abstract": abstract,
        "authors": authors or [],
        "year": year,
        "date": date,
        "venue": venue,
        "type": type_,
        "url": url,
        "query_id": query_id,
        "retrieved_at": utcnow(),
    }


def _norm_doi(doi):
    if not doi:
        return None
    d = doi.strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(prefix):
            d = d[len(prefix):]
    return d.rstrip(".") or None


def _norm_arxiv(aid):
    """Strip the version suffix so 2301.12345v3 and 2301.12345 are one paper."""
    if not aid:
        return None
    a = aid.strip().lower()
    a = a.split("/abs/")[-1]
    if a.startswith("arxiv:"):
        a = a[6:]
    if "v" in a:
        head, _, tail = a.rpartition("v")
        if tail.isdigit():
            a = head
    return a or None


class Source:
    """Adapter interface. `name` is the key used everywhere downstream."""

    name = None
    rate_limit_s = 0.0          # minimum gap between requests
    supports_boolean = False
    or_semantics = False        # True if counts are OR-matches, not precision signals

    # Both in this source's NATIVE syntax. A generic string is not good enough:
    # arXiv needs its `all:` prefix, and passing a bare phrase made an early
    # version of this selftest report 1,094,455 hits for what should have been
    # ~1,600 — passing the check while proving nothing.
    selftest_query = '"GitHub Copilot"'      # specific; must return > 0
    selftest_nonsense = '"qzxvnonsenseterm"'  # must return exactly 0

    def selftest(self):
        """Assert the API both finds a known paper and respects the query.

        Two halves, because there are two silent failures and neither raises:

        1. A well-formed response saying zero. NBER's `page` is 1-indexed and
           page=0 returned totalResults=0 with no error — a search that
           quietly finds nothing is the worst outcome in a systematic review.
        2. A response that ignores the query and returns everything. Checking
           only for non-zero cannot detect this; a nonsense term must come
           back empty.
        """
        n = self.count(self.selftest_query)
        if n <= 0:
            raise SourceError(
                f"{self.name} selftest failed: {self.selftest_query!r} returned {n}. "
                "The API or its contract has changed — do not trust these counts."
            )
        junk = self.count(self.selftest_nonsense)
        if junk > 0:
            raise SourceError(
                f"{self.name} selftest failed: nonsense query "
                f"{self.selftest_nonsense!r} returned {junk} hits, so the query is "
                "being ignored or loosely matched. Counts are meaningless."
            )
        return n

    def count(self, query, date_from=None, date_to=None):
        """Total matches. One request. Raises SourceError rather than returning 0."""
        raise NotImplementedError

    def harvest(self, query, date_from=None, date_to=None, limit=None, query_id=None):
        """Yield hit() dicts, paging as needed."""
        raise NotImplementedError

    def _throttle(self):
        if self.rate_limit_s:
            time.sleep(self.rate_limit_s)
