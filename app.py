import os
import asyncio
from datetime import datetime
from typing import List, Dict, Tuple
import pytz
import requests

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

# ── Config ────────────────────────────────────────────────────────────────────
TOKEN = os.environ.get("BOT_TOKEN")  # your Telegram bot token
BASE_URL = os.environ.get("BASE_URL")  # e.g. https://beans2bettingbot.onrender.com

TZ = pytz.timezone("US/Eastern")  # schedule APIs use US dates most naturally


# ── Helpers ───────────────────────────────────────────────────────────────────
def today_str() -> str:
    """Return today's date string in US/Eastern as YYYY-MM-DD (for MLB) and YYYYMMDD (for ESPN)."""
    now = datetime.now(TZ)
    return now.strftime("%Y-%m-%d"), now.strftime("%Y%m%d")


def safe_pct(wins: int, losses: int) -> float:
    total = wins + losses
    return wins / total if total
