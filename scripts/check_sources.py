#!/usr/bin/env python3
"""Open every source page, and check that each quoted sentence is still there.

ok       the page opened, and the quote (if any) is on it
manual   the quote is on a page that needs a browser, so a person checks it
blocked  the site refused this script (401, 403 or 429). Open it yourself
failed   the page is gone, or the quote is no longer on it

A failed check does not mean the vendor changed its policy. Read the page
before you edit the data. This script never tries to get around a block.

Usage: python3 scripts/check_sources.py
"""
import html
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT = "Mozilla/5.0 (compatible; ehr-data-access-directory source check)"


def squash(text):
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def read_page(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=45) as response:
        raw = response.read().decode("utf-8", "ignore")
    return squash(html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def jobs(systems):
    """One job per page: {url: [(system name, quote, needs a person), ...]}"""
    pages = {}
    for system in systems:
        for fact in system["facts"].values():
            for url in fact["sources"]:
                pages.setdefault(url, [])
        if system["quote"]:
            pages.setdefault(system["quote_source"], []).append(
                (system["name"], system["quote"], system["check"] == "manual"))
    return pages


def check(job, read=read_page):
    url, quotes = job
    try:
        text = read(url)
    except urllib.error.HTTPError as error:
        return ("blocked" if error.code in (401, 403, 429) else "failed"), url, f"HTTP {error.code}"
    except OSError as error:
        return "failed", url, str(error)
    for name, quote, by_hand in quotes:
        if by_hand:
            return "manual", url, f"{name}: look for \"{quote}\""
        if squash(quote) not in text:
            return "failed", url, f"{name}: quote not found"
    return "ok", url, ""


def main():
    systems = json.loads((ROOT / "data/systems.json").read_text())
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(check, jobs(systems).items()))
    for state in ("failed", "blocked", "manual"):
        for result, url, why in results:
            if result == state:
                print(f"{state.upper():8} {url} {why}")
    counts = {s: sum(r[0] == s for r in results) for s in ("ok", "manual", "blocked", "failed")}
    print(counts)
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
