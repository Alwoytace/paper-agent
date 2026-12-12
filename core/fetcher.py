"""Fetch recent papers from arXiv."""
import datetime

import arxiv

from config.settings import LOOKBACK_DAYS

DEFAULT_CATEGORIES = ["cs.RO", "cs.CV", "cs.AI", "eess.SP"]


def construct_query(keywords, categories=None):
    """Build an arXiv query, e.g. (all:"EEG" OR all:"Robot") AND (cat:cs.RO OR ...)."""
    categories = categories or DEFAULT_CATEGORIES
    cat_query = " OR ".join(f"cat:{c}" for c in categories)
    if not keywords:
        return cat_query
    kw_query = " OR ".join(f'all:"{k}"' for k in keywords)
    return f"({kw_query}) AND ({cat_query})"


def fetch_papers(keywords, limit=5, categories=None):
    """Return up to `limit` papers submitted within the last LOOKBACK_DAYS days."""
    query = construct_query(keywords, categories)
    print(f"🔍 arXiv search: {query[:80]}...")

    search = arxiv.Search(
        query=query,
        max_results=limit * 3,  # fetch extra, then filter by date
        sort_by=arxiv.SortCriterion.SubmittedDate,
    )

    now = datetime.datetime.now(datetime.timezone.utc)
    papers = []
    for result in arxiv.Client().results(search):
        if (now - result.published).days > LOOKBACK_DAYS:
            continue
        papers.append({
            "id": result.entry_id.split("/")[-1],
            "title": result.title.replace("\n", " "),
            "abstract": result.summary.replace("\n", " "),
            "url": result.entry_id,
            "date": result.published.strftime("%Y-%m-%d"),
            "venue": result.comment or "Preprint (arXiv)",
            "authors": ", ".join(a.name for a in result.authors[:3]),
        })
        if len(papers) >= limit:
            break
    return papers
