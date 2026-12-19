#!/usr/bin/env python3
"""Open every outside link in the README, and look for the words we expect.

data/sources.json holds one short phrase per page. Quotes in systems.json are
checked too. Each page ends up as one of these:

ok       the page opened, and has the phrase and any quote
manual   a PDF or a page that needs a browser. It opened, but a person has to
         look for the phrase
blocked  a site we already know refuses scripts. Open it yourself
failed   the page is gone, cut off, a block, CAPTCHA or sign-in page, or lost
         the words

A failed check does not mean the vendor changed its policy. Read the page
before you edit the data. This script never tries to get around a block.

Usage: python3 scripts/check_sources.py
"""
import html
import http.client
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT = "Mozilla/5.0 (compatible; ehr-data-access-directory source check)"
REFUSED = (401, 403, 429)

# Words that only a block page uses.
BLOCK_TEXT = ("verify you are human", "verifying you are human", "confirm you are human",
              "are you a robot", "you are not a robot", "checking your browser before",
              "enable javascript and cookies to continue", "pardon our interruption",
              "unusual traffic from your", "attention required! | cloudflare",
              "incapsula incident id", "complete the captcha", "solve the captcha",
              "due to aggressive automated scraping")
# Words a normal page may also use, so these only count in a title or a very short page.
SHORT_BLOCK_TEXT = ("access denied", "403 forbidden", "request blocked", "just a moment",
                    "request access", "captcha", "too many requests")
SHORT_PAGE = 1500
# Titles of missing pages and sign-in pages, such as "Page not found | Acme".
WRONG_TITLE = re.compile(r"(error )?404\b.*|(.* )?(page|file) (was |could |can )?not (be )?found.*|not found|"
                         r"page (doesn.t|does not) exist|"
                         r"(please )?(sign|log) ?-?in( to .*| required| page)?")


def squash(text):
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def visible(raw):
    raw = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw)).split())


def page_title(raw):
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", raw)
    return visible(title[1]).lower() if title else ""


def wrong_title(raw):
    """Return the title if this is a missing page or a sign-in page."""
    title = page_title(raw)
    parts = re.split(r"\s+[^\w\s]+\s+|[|:]\s*", title)
    return title if any(WRONG_TITLE.fullmatch(part.strip(" .!")) for part in parts) else ""


def block_words(raw):
    """Return the words that show this is a block page, or an empty string."""
    text = visible(raw).lower()
    short = page_title(raw) + " " + (text if len(text) < SHORT_PAGE else "")
    return next((words for words in BLOCK_TEXT if words in text), "") or next(
        (words for words in SHORT_BLOCK_TEXT if words in short), "")


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=45) as response:
        return response.read()


def links(readme):
    """Every web page the README links to."""
    found = re.findall(r"\]\((https?://[^)\s]+)\)", readme)
    return set(found) | set(re.findall(r'href="(https?://[^"]+)"', readme))


def check(url, entry, quotes=(), read=fetch):
    """Return (state, reason) for one page."""
    known_block = entry["check"] == "blocked"
    try:
        body = read(url)
    except urllib.error.HTTPError as error:
        if error.code in REFUSED:
            return ("blocked" if known_block else "failed"), f"refused this script, HTTP {error.code}"
        return "failed", f"HTTP {error.code}"
    except (OSError, http.client.HTTPException) as error:
        return "failed", f"{type(error).__name__}: {error}"

    if url.lower().endswith(".pdf"):
        if b"%PDF" not in body[:1024]:
            return "failed", "expected a PDF and got something else"
        return "manual", f"look for \"{entry['expect']}\""
    raw = body.decode("utf-8", "ignore")
    words = block_words(raw)
    if words:
        return ("blocked" if known_block else "failed"), f"block page: \"{words}\""
    title = wrong_title(raw)
    if title:
        return "failed", f"missing or sign-in page: \"{title}\""
    if known_block:
        return "manual", "this used to be blocked and now opens. Read it and add a phrase"
    if entry["check"] == "manual":
        return "manual", f"look for \"{entry['expect']}\""
    text = squash(visible(raw))
    for phrase in (entry["expect"], *quotes):
        if squash(phrase) not in text:
            return "failed", f"not on the page: \"{phrase}\""
    return "ok", ""


def main():
    sources = json.loads((ROOT / "data/sources.json").read_text())
    systems = json.loads((ROOT / "data/systems.json").read_text())
    missing = links((ROOT / "README.md").read_text()) - set(sources)
    if missing:
        sys.exit("Add these to data/sources.json: " + ", ".join(sorted(missing)))
    quotes = {}
    for system in systems:
        if system["quote"]:
            quotes.setdefault(system["quote_source"], []).append(system["quote"])

    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(
            lambda item: (*check(item[0], item[1], quotes.get(item[0], ())), item[0]),
            sources.items()))
    for wanted in ("failed", "blocked", "manual"):
        for state, why, url in results:
            if state == wanted:
                print(f"{state.upper():8} {url}\n         {why}")
    counts = {s: sum(r[0] == s for r in results) for s in ("ok", "manual", "blocked", "failed")}
    print(counts)
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
