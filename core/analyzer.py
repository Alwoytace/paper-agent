"""Ask an LLM to review a paper for a specific reader."""
from openai import OpenAI

from config.settings import API_BASE_URL, API_KEY, MODEL_NAME
from templates.supervisor_prompt import get_supervisor_prompt

_client = None


def _get_client():
    global _client
    if _client is None:
        if not API_KEY:
            raise RuntimeError("LLM_API_KEY is not set (see .env.example)")
        _client = OpenAI(api_key=API_KEY, base_url=API_BASE_URL)
    return _client


def analyze_paper(paper_info, user_context, language="zh"):
    """Return an HTML review of one paper, tailored to the reader's context."""
    system_prompt = get_supervisor_prompt(user_context, language)
    user_input = (
        f"Paper Title: {paper_info['title']}\n"
        f"Abstract: {paper_info['abstract']}\n"
        f"Venue: {paper_info['venue']}\n"
        f"Date: {paper_info['date']}\n"
    )
    try:
        response = _get_client().chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input},
            ],
            temperature=0.3,  # a strict supervisor should be consistent
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"❌ LLM error: {e}")
        return "<p>⚠️ 分析失败 / Analysis failed.</p>"
