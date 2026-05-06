import logging
import os

from dotenv import load_dotenv

load_dotenv()

REQUIRED_VARS = [
    "SUPABASE_URL",
    "SUPABASE_ANON_KEY",
    "SLACK_WEBHOOK_CUSTOMERS",
    "SLACK_WEBHOOK_EXPERTS",
    "SLACK_WEBHOOK_PARTICIPANTS",
    "WEBHOOK_SHARED_SECRET",
]

_missing = [name for name in REQUIRED_VARS if not os.getenv(name)]
if _missing:
    raise RuntimeError(
        "Missing required environment variables: "
        + ", ".join(_missing)
        + ". Check your .env file."
    )

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_ANON_KEY = os.environ["SUPABASE_ANON_KEY"]
SLACK_WEBHOOK_CUSTOMERS = os.environ["SLACK_WEBHOOK_CUSTOMERS"]
SLACK_WEBHOOK_EXPERTS = os.environ["SLACK_WEBHOOK_EXPERTS"]
SLACK_WEBHOOK_PARTICIPANTS = os.environ["SLACK_WEBHOOK_PARTICIPANTS"]
WEBHOOK_SHARED_SECRET = os.environ["WEBHOOK_SHARED_SECRET"]
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
