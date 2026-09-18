"""Source adapters. Register new ones in SOURCES so probe/harvest can find them."""

from .arxiv import ArXiv
from .base import Source, SourceError, hit  # noqa: F401  (re-exported)
from .crossref import Crossref
from .nber import NBER
from .openalex import OpenAlex
from .semanticscholar import SemanticScholar

SOURCES = {
    "openalex": OpenAlex,
    "semanticscholar": SemanticScholar,
    "arxiv": ArXiv,
    "nber": NBER,
    "crossref": Crossref,
}

# Sources that are blocked to scripts (403 / ToS) and are covered by proxy or
# handled manually. Recorded here so the protocol and the PRISMA "other
# methods" arm can cite a single list rather than scattered comments.
MANUAL_SOURCES = {
    "ssrn": "HTTP 403 (Cloudflare). Indexed in OpenAlex/Crossref; manual completeness check.",
    "imf": "HTTP 403. Covered via RePEc/OpenAlex; manual completeness check.",
    "openai": "HTTP 403. Papers are overwhelmingly on arXiv.",
    "google_scholar": "ToS-prohibited and unstable counts. Manual via Publish-or-Perish, "
                      "capped at 200 hits/query, dated, marginal unique yield reported.",
    "acm_dl": "No API. Manual export. The only route to the CHI/CSCW cluster.",
    "ebsco_proquest": "No API. Manual export. The only route to the IS cluster.",
}


def get(name):
    if name not in SOURCES:
        raise KeyError(
            f"unknown source {name!r}. Scriptable: {sorted(SOURCES)}. "
            f"Manual-only: {sorted(MANUAL_SOURCES)}"
        )
    return SOURCES[name]()
