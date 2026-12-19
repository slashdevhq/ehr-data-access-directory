#!/usr/bin/env python3
"""Rebuild the tables and system sections in README.md from data/systems.json.

Usage:
  python3 scripts/build_readme.py           write them
  python3 scripts/build_readme.py --check   fail if README.md is out of date
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FACTS = {
    "fhir_api": "FHIR API",
    "other_api": "Other API",
    "appointments": "Appointments",
    "billing": "Billing",
    "bulk_export": "Bulk export",
    "ehi_export": "EHI export",
    "scheduled_reports": "Scheduled reports",
    "access_approval": "How you get access",
    "published_fees": "Published fees",
    "developer_portal": "Developer pages",
}
STATUS = {
    "documented": ("🟢", "Documented"),
    "limited": ("🟡", "Limited"),
    "not_found": ("⚪", "Not found"),
    "not_checked": ("➖", "Not checked"),
}
QUICK = ("fhir_api", "other_api", "appointments", "billing", "bulk_export",
         "ehi_export", "scheduled_reports", "published_fees")


def cell(text):
    return text.replace("|", "\\|")


def badge(status):
    icon, word = STATUS[status]
    return f"{icon}&nbsp;{word.replace(' ', '&nbsp;')}"


def anchor(system):
    """The link GitHub makes from the section heading."""
    return re.sub(r"[^a-z0-9 -]", "", system["question"].lower()).replace(" ", "-")


def quick_table(systems, kind):
    lines = ["| System | " + " | ".join(FACTS[key] for key in QUICK) + " |",
             "|---|" + ":---:|" * len(QUICK)]
    for system in systems:
        if system["kind"] != kind:
            continue
        icons = [STATUS[system["facts"][key]["status"]][0] for key in QUICK]
        lines.append(f"| **[{system['name']}](#{anchor(system)})** | " + " | ".join(icons) + " |")
    return "\n".join(lines)


def section(system):
    facts = system["facts"]
    parts = [f"### {system['question']}", system["summary"]]
    if system["start_with"]:
        parts.append(f"**For reports, look first at:** {system['start_with']}.")
    checked = [key for key in FACTS if facts[key]["status"] != "not_checked"]
    if checked:
        lines = ["| What | Public? | What we found | Source |", "|---|---|---|---|"]
        for key in checked:
            fact = facts[key]
            links = ", ".join(f"[{n}]({url})" for n, url in enumerate(fact["sources"], 1)) or "None"
            lines.append(f"| **{FACTS[key]}** | {badge(fact['status'])} | {cell(fact['note'])} | {links} |")
        parts.append("\n".join(lines))
        skipped = [key for key in FACTS if key not in checked]
        if skipped:
            items = [FACTS[key] if facts[key]["note"].startswith("We didn't")
                     else f"{FACTS[key]} ({facts[key]['note']})" for key in skipped]
            parts.append("**Not checked:** " + "; ".join(items) + ".")
    if system["quote"]:
        parts.append(f"> \"{system['quote']}\" ([source]({system['quote_source']}))")
    if system["look_here"]:
        links = ", ".join(f"[{name}]({url})" for name, url in system["look_here"])
        parts.append(f"**Look here yourself:** {links}.")
    if not system["slashdev_page"].endswith("/ehr-integrations"):
        name = system["name"].split(" (")[0]
        parts.append(f"**Want help with it?** See [{name} data access]({system['slashdev_page']}).")
    return "\n\n".join(parts)


def render(readme, systems):
    blocks = {"quick:EHR": quick_table(systems, "EHR"),
              "quick:Dental": quick_table(systems, "Dental")}
    blocks.update({f"system:{system['id']}": section(system) for system in systems})
    for name, body in blocks.items():
        start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
        if start not in readme or end not in readme:
            sys.exit(f"README.md has no markers for {name}")
        readme = re.sub(re.escape(start) + r".*?" + re.escape(end),
                        lambda _: f"{start}\n{body}\n{end}", readme, flags=re.S)
    return readme


def main():
    systems = json.loads((ROOT / "data/systems.json").read_text())
    path = ROOT / "README.md"
    old = path.read_text()
    new = render(old, systems)
    if "--check" in sys.argv:
        sys.exit("README.md is out of date" if new != old else 0)
    path.write_text(new)
    print(f"{len(systems)} systems written")


if __name__ == "__main__":
    main()
