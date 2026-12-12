"""Configuration: API settings and subscriber loading."""
import json
import os

from dotenv import load_dotenv

# Load a local .env file if present (ignored on GitHub Actions, which uses Secrets).
load_dotenv()

# LLM API (any OpenAI-compatible endpoint works)
API_KEY = os.getenv("LLM_API_KEY") or os.getenv("SILICONFLOW_API_KEY")
API_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.siliconflow.cn/v1")
MODEL_NAME = os.getenv("LLM_MODEL", "deepseek-ai/DeepSeek-V3")

# How many days back to look for new papers
LOOKBACK_DAYS = int(os.getenv("LOOKBACK_DAYS", "7"))

# Papers per subscriber per run
PAPERS_PER_USER = int(os.getenv("PAPERS_PER_USER", "5"))

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USERS_FILE = os.path.join(_ROOT, "data", "users.json")


def get_users_config():
    """Load subscribers.

    Priority: the USERS_DB_SECRET environment variable (a JSON string, used on
    GitHub Actions) -> data/users.json (local development).
    """
    secret_db = os.getenv("USERS_DB_SECRET")
    if secret_db:
        try:
            return json.loads(secret_db)
        except json.JSONDecodeError:
            print("⚠️ USERS_DB_SECRET is not valid JSON")
            return []

    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    print("⚠️ No subscribers found: copy data/users.example.json to data/users.json")
    return []


def resolve_secret(value):
    """If `value` names an environment variable, return that variable's value.

    This lets users.json reference a token by name (e.g. "PUSHPLUS_TOKEN")
    instead of storing the token itself.
    """
    if not value:
        return None
    return os.getenv(value, value)
