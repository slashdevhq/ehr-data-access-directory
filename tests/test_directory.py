"""Run with: python3 -m unittest discover -s tests"""
import copy
import datetime
import io
import json
import pathlib
import re
import sys
import unittest
import urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_readme  # noqa: E402
import check_sources  # noqa: E402

SYSTEMS = json.loads((ROOT / "data/systems.json").read_text())
README = (ROOT / "README.md").read_text()
CLAIMS = ("documented", "limited")  # these two say something about the vendor


def problems(systems):
    """Every rule the data has to follow. Returns a list of what is wrong."""
    found = []
    for system in systems:
        name = system["name"]
        if set(system["facts"]) != set(build_readme.FACTS):
            found.append(f"{name}: wrong set of facts")
        for key, fact in system["facts"].items():
            if fact["status"] not in build_readme.STATUS:
                found.append(f"{name} {key}: status not allowed")
            if not fact["note"].strip():
                found.append(f"{name} {key}: no note")
            if fact["status"] in CLAIMS and not fact["sources"]:
                found.append(f"{name} {key}: claim without a source")
            if fact["status"] not in CLAIMS and re.match(r"(no|none|never)\b", fact["note"], re.I):
                found.append(f"{name} {key}: silence written up as a no")
            if any(not url.startswith("https://") for url in fact["sources"]):
                found.append(f"{name} {key}: bad source link")
        if system["quote"] and not system["quote_source"].startswith("https://"):
            found.append(f"{name}: quote without a link")
        if system["quote"] and system["check"] not in ("auto", "manual"):
            found.append(f"{name}: quote is never checked")
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", system["last_checked"]):
            found.append(f"{name}: bad date")
    return found


class DataTest(unittest.TestCase):
    def test_data_follows_the_rules(self):
        self.assertEqual(problems(SYSTEMS), [])

    def test_ids_are_unique_and_dates_are_real(self):
        ids = [system["id"] for system in SYSTEMS]
        self.assertEqual(len(ids), len(set(ids)))
        for system in SYSTEMS:
            datetime.date.fromisoformat(system["last_checked"])

    def test_the_rules_catch_mistakes(self):
        def broken(change):
            systems = copy.deepcopy(SYSTEMS)
            change(next(s for s in systems if s["id"] == "tebra"))
            return problems(systems)

        self.assertTrue(broken(lambda s: s["facts"]["billing"].update(status="no")))
        self.assertTrue(broken(lambda s: s["facts"]["billing"].update(sources=[])))
        self.assertTrue(broken(lambda s: s["facts"].pop("billing")))
        self.assertTrue(broken(lambda s: s.update(quote_source="")))
        self.assertTrue(broken(lambda s: s["facts"]["billing"].update(
            status="not_found", note="No billing access")))


class ReadmeTest(unittest.TestCase):
    def test_readme_matches_the_data(self):
        self.assertEqual(build_readme.render(README, SYSTEMS), README)

    def test_every_anchor_exists(self):
        headings = re.findall(r"^#+ (.+)$", README, flags=re.M)
        slugs = {re.sub(r"[^a-z0-9 _-]", "", h.lower()).replace(" ", "-") for h in headings}
        for link in re.findall(r"\]\(#([^)]+)\)", README):
            self.assertIn(link, slugs)

    def test_no_long_dashes(self):
        self.assertNotRegex(README, "[\u2013\u2014]")


class SourceCheckTest(unittest.TestCase):
    job = ("https://example.com", [("Demo", "It's a SOAP-based service.", False)])

    def test_finds_the_quote_despite_punctuation(self):
        page = check_sources.squash("Yes. It\u2019s a SOAP\u2011based service. More text.")
        self.assertEqual(check_sources.check(self.job, lambda url: page)[0], "ok")

    def test_reports_a_missing_quote(self):
        self.assertEqual(check_sources.check(self.job, lambda url: "other")[0], "failed")

    def test_separates_blocked_from_gone(self):
        def refuse(code):
            def read(url):
                raise urllib.error.HTTPError(url, code, "", None, io.BytesIO())
            return read
        self.assertEqual(check_sources.check(self.job, refuse(403))[0], "blocked")
        self.assertEqual(check_sources.check(self.job, refuse(404))[0], "failed")


if __name__ == "__main__":
    unittest.main()
