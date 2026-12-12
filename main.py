"""Entry point: fetch, review and push a daily paper report for every subscriber."""
import html

from config.settings import PAPERS_PER_USER, get_users_config, resolve_secret
from core.analyzer import analyze_paper
from core.fetcher import fetch_papers
from core.notifier import send_push


def build_report(user):
    papers = fetch_papers(
        keywords=user.get("research_keywords", []),
        limit=PAPERS_PER_USER,
        categories=user.get("arxiv_categories"),
    )
    language = user.get("language", "zh")
    report = f"<h1>🎓 {html.escape(user['name'])} 的科研日报</h1>"
    if not papers:
        return report + "<p>No new papers in the lookback window.</p>"
    for paper in papers:
        analysis = analyze_paper(paper, user.get("context_prompt", ""), language)
        report += (
            f"<hr><h2><a href=\"{paper['url']}\">{html.escape(paper['title'])}</a></h2>"
            f"<p><i>{html.escape(paper['authors'])} · {paper['date']}</i></p>{analysis}"
        )
    return report


def job():
    users = get_users_config()
    print(f"📋 {len(users)} subscriber(s) found")
    for user in users:
        if not user.get("is_active", True):
            continue
        print(f"🚀 Building report for [{user['name']}]...")
        report = build_report(user)
        send_push(token=resolve_secret(user.get("push_token")), content=report)
        print(f"✅ Done: {user['name']}")


if __name__ == "__main__":
    job()
