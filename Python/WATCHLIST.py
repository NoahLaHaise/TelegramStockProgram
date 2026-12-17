"""Watchlist shared with the stock-MCP server, which persists it as a JSON array.

Set WATCHLIST_PATH in .env to point elsewhere. If the file is missing or unreadable
(stock-MCP has not written it yet), fall back to the defaults below.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DEFAULT_PATH = Path.home() / "Code/stock-MCP/Python/watchlist.json"
DEFAULT_TICKERS = ["GOOGL", "BABA", "CEG", "CCJ", "NOW", "NTR", "RIO", "NVDA", "MU", "META"]


def load_watchlist() -> list[str]:
    path = Path(os.getenv("WATCHLIST_PATH", DEFAULT_PATH)).expanduser()
    try:
        tickers = json.loads(path.read_text())
    except (OSError, ValueError) as e:
        print(f"Could not read watchlist at {path} ({e}); using defaults")
        return list(DEFAULT_TICKERS)
    return [str(ticker).strip().upper() for ticker in tickers if str(ticker).strip()]


WATCHLIST = load_watchlist()
