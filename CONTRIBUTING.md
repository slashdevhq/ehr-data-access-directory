# Suggest a change

Corrections and new systems are welcome, including from the vendors themselves.

Open an issue with:

1. The system, the product and the version
2. What should change
3. A link to a **public, official** page that shows it

**Please don't post:**

- Patient data, even with the names removed
- Screenshots of your EHR
- Customer-only manuals, or anything marked confidential
- Logins, API keys, contracts or practice codes

## Editing the data yourself

1. Edit `data/systems.json` and set `last_checked` to today.
2. Run `python3 scripts/build_readme.py`. Don't edit the tables or system sections in the README by hand.
3. Run `python3 scripts/check_sources.py` and `python3 -m unittest discover -s tests`.
4. Open a pull request.

| Status | Use it when |
|---|---|
| `documented` | A public official page describes it. Needs a source |
| `limited` | It exists, but only for some products or cases, or key details aren't public. Needs a source |
| `not_found` | We looked and found nothing public. Never write this up as a "no" |
| `not_checked` | We didn't look, or the site blocked us |

Copy quotes exactly. Set `check` to `manual` if the page needs a browser.

If a site blocks the script, open the page yourself. Please don't add ways around the block.
