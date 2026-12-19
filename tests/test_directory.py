"""Run with: python3 -m unittest discover -s tests"""
import copy
import datetime
import http.client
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
SOURCES = json.loads((ROOT / "data/sources.json").read_text())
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


class SourceListTest(unittest.TestCase):
    def test_every_link_is_checked(self):
        used = check_sources.links(README)
        for system in SYSTEMS:
            for fact in system["facts"].values():
                used.update(fact["sources"])
        self.assertEqual(used, set(SOURCES), "README links and data/sources.json differ")

    def test_every_page_has_a_phrase(self):
        for url, entry in SOURCES.items():
            self.assertIn(entry["check"], ("auto", "manual", "blocked"), url)
            if entry["check"] != "blocked":
                self.assertTrue(check_sources.squash(entry["expect"]), url)

    def test_no_claim_rests_on_a_blocked_page(self):
        for system in SYSTEMS:
            for fact in system["facts"].values():
                for url in fact["sources"]:
                    self.assertNotEqual(SOURCES[url]["check"], "blocked", url)

    def test_the_number_of_systems_is_right(self):
        counts = re.findall(r"(\d+) EHR and dental systems", README)
        self.assertTrue(counts)
        self.assertEqual(set(counts), {str(len(SYSTEMS))})


class SourceCheckTest(unittest.TestCase):
    url = "https://example.com"
    auto = {"expect": "SOAP-based service", "check": "auto"}
    known_block = {"expect": "", "check": "blocked"}
    real = "<title>API help</title><p>Yes. It\u2019s a SOAP\u2011based service.</p>" + "<p>More text.</p>" * 200

    def run_check(self, page, entry=None, quotes=(), url=None):
        return check_sources.check(url or self.url, entry or self.auto, quotes,
                                   lambda _: page.encode())[0]

    def refuse(self, code, entry):
        def read(url):
            raise urllib.error.HTTPError(url, code, "", None, io.BytesIO())
        return check_sources.check(self.url, entry, (), read)[0]

    def test_finds_the_phrase_and_quote(self):
        self.assertEqual(self.run_check(self.real, quotes=["It's a SOAP-based service."]), "ok")

    def test_a_missing_phrase_or_quote_fails(self):
        self.assertEqual(self.run_check("<p>Something else</p>"), "failed")
        self.assertEqual(self.run_check(self.real, quotes=["It is free."]), "failed")

    def test_block_pages_fail_even_with_the_phrase(self):
        for page in ("<title>Just a moment...</title><p>SOAP-based service</p>",
                     "<title>Access Denied</title><p>SOAP-based service</p>",
                     "<p>SOAP-based service. Verify you are human by completing the action below.</p>",
                     "<p>SOAP-based service. Please complete the CAPTCHA.</p>",
                     self.real + "<p>Pardon our interruption</p>"):
            self.assertEqual(self.run_check(page), "failed", page[:60])

    def test_block_pages_fail_for_manual_pages_too(self):
        manual = {"expect": "SOAP-based service", "check": "manual"}
        self.assertEqual(self.run_check(self.real, manual), "manual")
        self.assertEqual(self.run_check("<title>Attention Required! | Cloudflare</title>", manual), "failed")

    def test_normal_pages_may_mention_captcha(self):
        page = self.real + "<p>This site is protected by reCAPTCHA. Error 403 Forbidden means no key.</p>"
        self.assertEqual(self.run_check(page), "ok")

    def test_a_web_page_in_place_of_a_pdf_fails(self):
        url = self.url + "/guide.pdf"
        self.assertEqual(self.run_check("<p>SOAP-based service</p>", url=url), "failed")
        self.assertEqual(self.run_check("%PDF-1.7", url=url), "manual")

    def test_missing_and_sign_in_pages_fail(self):
        for title in ("Page not found", "Page Not Found | Acme", "404 - Acme", "Acme - 404 Not Found",
                      "Sign in", "Acme | Log In", "Login", "Sign in to your account"):
            page = self.real.replace("API help", title)
            for check in ("auto", "manual", "blocked"):
                self.assertEqual(self.run_check(page, {**self.auto, "check": check}), "failed", title)

    def test_normal_titles_pass(self):
        for title in ("API help", "How to set up patient sign in", "Login options for developers | Acme",
                      "Fix a 404 error"):
            self.assertEqual(self.run_check(self.real.replace("API help", title)), "ok", title)

    def test_a_cut_off_page_fails_without_a_crash(self):
        for error in (http.client.IncompleteRead(b"half"), http.client.BadStatusLine("x"),
                      ConnectionResetError("reset"), TimeoutError("slow")):
            def read(url, error=error):
                raise error
            self.assertEqual(check_sources.check(self.url, self.auto, (), read)[0], "failed")

    def test_only_known_blocks_are_allowed(self):
        self.assertEqual(self.refuse(403, self.auto), "failed")
        self.assertEqual(self.refuse(403, self.known_block), "blocked")
        self.assertEqual(self.refuse(404, self.known_block), "failed")


if __name__ == "__main__":
    unittest.main()
