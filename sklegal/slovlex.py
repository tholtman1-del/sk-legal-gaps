"""Polite, cached client for the static version of Slov-Lex (https://static.slov-lex.sk).

The static portal serves the Collection of Laws (Zbierka zákonov, "ZZ") as plain HTML:

    /static/SK/ZZ/{year}/                  year index (number + title of every item)
    /static/SK/ZZ/{year}/{num}/            version history of one item
    /static/SK/ZZ/{year}/{num}/vyhlasene_znenie.html   text as published
    /static/SK/ZZ/{year}/{num}/{YYYYMMDD}.html         consolidated text effective from that date

robots.txt on slov-lex.sk allows crawling. We still rate-limit and cache every response on
disk, so a full run hits each URL once.
"""

from __future__ import annotations

import hashlib
import time
from pathlib import Path

import requests

BASE = "https://static.slov-lex.sk"
USER_AGENT = "sk-legal-gaps/0.1 (legal research; cached, rate-limited)"


class SlovLex:
    def __init__(self, cache_dir: str | Path = "data/cache", delay: float = 1.0, timeout: float = 60.0):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.delay = delay
        self.timeout = timeout
        self._last = 0.0
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self.network_requests = 0

    def _cache_path(self, path: str) -> Path:
        safe = path.strip("/").replace("/", "__") or "root"
        if len(safe) > 150:
            safe = safe[:100] + "_" + hashlib.sha1(safe.encode()).hexdigest()
        return self.cache_dir / f"{safe}.html"

    def get(self, path: str) -> str | None:
        """Return the HTML at `path` (relative to BASE), or None on 404."""
        cp = self._cache_path(path)
        if cp.exists():
            text = cp.read_text(encoding="utf-8")
            return None if text == "__404__" else text
        wait = self.delay - (time.monotonic() - self._last)
        if wait > 0:
            time.sleep(wait)
        url = BASE + path
        for attempt in range(4):
            try:
                r = self.session.get(url, timeout=self.timeout)
                break
            except requests.RequestException:
                if attempt == 3:
                    raise
                time.sleep(2 ** attempt * 2)
        self._last = time.monotonic()
        self.network_requests += 1
        if r.status_code == 404:
            cp.write_text("__404__", encoding="utf-8")
            return None
        r.raise_for_status()
        r.encoding = "utf-8"
        cp.write_text(r.text, encoding="utf-8")
        return r.text

    # Convenience wrappers -------------------------------------------------------------

    def year_index(self, year: int) -> str | None:
        return self.get(f"/static/SK/ZZ/{year}/")

    def history(self, year: int, num: int) -> str | None:
        return self.get(f"/static/SK/ZZ/{year}/{num}/")

    def version(self, year: int, num: int, version: str = "vyhlasene_znenie") -> str | None:
        return self.get(f"/static/SK/ZZ/{year}/{num}/{version}.html")
