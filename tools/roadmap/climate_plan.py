#!/usr/bin/env python3
"""Build the Climate team's sprint page data: roadmap/climate-plan.json.

Run from the repository root:

  python3 tools/roadmap/climate_plan.py [--sprint ID] [--preview FILE]

Includes every epic and user story labelled `ch-sprint-plan` that is in the sprint
(default: the active sprint on CLIM board 686), or is the epic of an item in it,
unless it is Done or Closed. The Jira title is shown as is. Items are grouped by
primary objective, in Jira rank order.

--preview FILE also writes a single HTML file with the data built in, to open
directly in a browser.

Standard library only. Needs JIRA_EMAIL and JIRA_API_TOKEN in the environment.
"""

import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

OUTPUT = Path("roadmap/climate-plan.json")
RESOURCES = Path("roadmap/resources")
JIRA = "https://dhis2.atlassian.net"
BOARD = 686
LABEL = "ch-sprint-plan"
SKIP_STATUSES = ("Done", "Closed")  # finished or dropped: not shown
OBJECTIVES_PAGE = 2064220168  # Confluence: Objectives Oct 2026 - March 2027; update for a new period
TZ = ZoneInfo("Europe/Oslo")

CHAP_COMPONENTS = {"Modeling App", "Modeling", "ChapKit", "Chap Modeling Platform"}
GEO_COMPONENT = "Geo Service"

# Short public names, and the epic label for each objective.
OBJECTIVES = {
    1: ("A working early warning system", "ch-obj-early-warning"),
    2: ("Open GeoService 1.0", "ch-obj-open-geo-service"),
    3: ("Countries own their data, models and tools", "ch-obj-capacity-in-countries"),
    4: ("Knowing when a model is good enough", "ch-obj-model-quality"),
    5: ("A secure platform, easy to install and contribute to", "ch-obj-platform-maturity"),
    6: ("Evidence and scientific credibility", "ch-obj-scientific-evidence"),
    7: ("Open, visible and easy to work with", "ch-obj-open-and-visible"),
    8: ("Better predictions and new kinds of analysis", "ch-obj-better-predictions"),
}
LABEL_TO_OBJ = {label: n for n, (_, label) in OBJECTIVES.items()}
SECONDARY = "ch-obj-platform-maturity"  # counts only when it is an item's only objective
PUBLIC = range(1, 8)  # objectives with a fixed anchor on the public objectives page
FIELDS = "summary,issuetype,labels,components,parent,status"


def anchor(n):
    return OBJECTIVES[n][1].removeprefix("ch-obj-") if n in PUBLIC else None


JIRA_HOST = urllib.parse.urlparse(JIRA).netloc
ALLOWED_PATH_PREFIXES = (
    "/rest/agile/1.0/board/",
    "/rest/agile/1.0/sprint/",
    "/rest/api/2/search/jql",
    "/wiki/api/v2/pages/",
)


def get(path, **params):
    if not any(path.startswith(p) for p in ALLOWED_PATH_PREFIXES):
        sys.exit(f"Refusing to call non-allowlisted path: {path}")
    parsed = urllib.parse.urlparse(JIRA + path)
    if parsed.scheme != "https" or parsed.netloc != JIRA_HOST:
        sys.exit(f"Refusing to call unexpected host: {parsed.netloc}")
    url = urllib.parse.urlunparse(
        (parsed.scheme, parsed.netloc, parsed.path, parsed.params, urllib.parse.urlencode(params), parsed.fragment)
    )
    auth = base64.b64encode(f"{os.environ['JIRA_EMAIL']}:{os.environ['JIRA_API_TOKEN']}".encode()).decode()
    req = urllib.request.Request(url, headers={"Authorization": "Basic " + auth, "Accept": "application/json"})
    with urllib.request.urlopen(req) as resp:  # noqa: S310  # host + path allowlisted above
        return json.load(resp)


def sprint_issues(sprint_id):
    issues, start = [], 0
    while True:
        page = get(f"/rest/agile/1.0/sprint/{sprint_id}/issue", startAt=start, maxResults=100, fields=FIELDS)
        issues += page["issues"]
        start += len(page["issues"])
        if not page["issues"] or start >= page["total"]:
            return issues


def labelled_parents(keys):
    if not keys:
        return []
    statuses = ", ".join(SKIP_STATUSES)
    jql = f"key in ({','.join(sorted(keys))}) AND labels = {LABEL} AND status NOT IN ({statuses})"
    return get("/rest/api/2/search/jql", jql=jql, fields=FIELDS, maxResults=100)["issues"]


def page_objective_map(warnings):
    """Key -> objective number, from the first objective section of the page that mentions it.

    Falls back to labels only if the page can't be read (e.g. no Confluence access).
    """
    try:
        page = get(f"/wiki/api/v2/pages/{OBJECTIVES_PAGE}", **{"body-format": "storage"})
    except urllib.error.HTTPError as e:
        warnings.append(f"objectives page not readable (HTTP {e.code}); used labels only")
        return {}
    body = page["body"]["storage"]["value"]
    found = {}
    parts = re.split(r"<h[1-3][^>]*>(?:<[^>]+>)*Objective (\d)", body)
    for n, text in zip(parts[1::2], parts[2::2]):
        for key in re.findall(r"CLIM-\d+", text):
            found.setdefault(key, int(n))
    return found


def group_of(issue):
    comps = {c["name"] for c in issue["fields"]["components"]}
    chap = bool(comps & CHAP_COMPONENTS)
    geo = GEO_COMPONENT in comps
    if chap and geo:
        return "Chap + GeoService"
    if chap:
        return "Chap"
    if geo:
        return "GeoService"
    return None


def primary_objective(issue, page_map):
    if issue["key"] in page_map:
        return page_map[issue["key"]]
    labels = [l for l in issue["fields"]["labels"] if l in LABEL_TO_OBJ]
    for label in labels:
        if label != SECONDARY:
            return LABEL_TO_OBJ[label]
    return 5 if labels else None


def local_date(iso):
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(TZ).date().isoformat()


def select(sprint_id):
    issues = sprint_issues(sprint_id)
    chosen = {
        i["key"]: i
        for i in issues
        if LABEL in i["fields"]["labels"] and i["fields"]["status"]["name"] not in SKIP_STATUSES
    }
    parents = {i["fields"]["parent"]["key"] for i in issues if i["fields"].get("parent")}
    for p in labelled_parents(parents - set(chosen)):
        chosen[p["key"]] = p
    return list(chosen.values())


def build(sprint, warnings):
    page_map = page_objective_map(warnings)
    groups = {}
    for issue in select(sprint["id"]):
        key, title = issue["key"], issue["fields"]["summary"].strip()
        n = primary_objective(issue, page_map)
        if n is None:
            warnings.append(f"{key}: no ch-obj-* label, left out ({title})")
            continue
        labelled = [LABEL_TO_OBJ[l] for l in issue["fields"]["labels"] if l in LABEL_TO_OBJ]
        item = {"key": key, "title": title, "objectives": [anchor(m) for m in dict.fromkeys([n] + labelled) if anchor(m)]}
        group = group_of(issue)
        if group:
            item["group"] = group
        else:
            warnings.append(f"{key}: no Chap or Geo Service component, shown without a group")
        groups.setdefault(n, []).append(item)

    def objective_block(n):
        block = {"number": n, "name": OBJECTIVES[n][0]}
        a = anchor(n)
        if a:
            block["anchor"] = a
        block["items"] = groups[n]
        return block

    return {
        "metadata": {"team": "Climate team", "updated": dt.date.today().isoformat()},
        "sprint": {"name": sprint["name"], "start": local_date(sprint["startDate"]), "end": local_date(sprint["endDate"])},
        "objectives": [objective_block(n) for n in sorted(groups)],
    }


def preview_html(data_text):
    css = "".join((RESOURCES / f).read_text() for f in ("styles.css", "climate-plan.css") if (RESOURCES / f).exists())
    js, n = re.subn(
        r"const response = await fetch\([^)]*\);\s*const data = await response\.json\(\);",
        "const data = DATA;",
        (RESOURCES / "climate-plan.js").read_text(),
    )
    if not n:
        sys.exit("climate-plan.js has changed; update preview_html().")
    return (
        '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        f"<title>DHIS2 Climate - Current Sprint (preview)</title><style>{css}</style></head><body>"
        '<div class="container"><h1>What the Climate team is working on</h1>'
        '<p id="sprintInfo" class="sprint-info"></p><div id="objectives" class="objectives"></div></div>'
        f"<script type=\"module\">const DATA = {data_text};\n{js}</script></body></html>"
    )


def sprint_id(value):
    if not value.isdigit():
        raise argparse.ArgumentTypeError("sprint id must be a positive integer")
    return value


def resolve_sprint(sprint_arg):
    if sprint_arg:
        return get(f"/rest/agile/1.0/sprint/{sprint_arg}")
    active = get(f"/rest/agile/1.0/board/{BOARD}/sprint", state="active")["values"]
    if not active:
        sys.exit(f"No active sprint on board {BOARD}; pass --sprint ID.")
    return active[0]


def write_preview(preview_arg, text):
    cwd = Path.cwd().resolve()
    preview = (cwd / preview_arg).resolve()
    if preview.suffix != ".html" or not preview.is_relative_to(cwd):
        sys.exit("--preview must be a .html path inside the current directory")
    preview.write_text(preview_html(text), encoding="utf-8")


def print_summary(data, warnings, preview_arg):
    s = data["sprint"]
    print(f"Sprint {s['name']} ({s['start']} – {s['end']}), label {LABEL}\n")
    for o in data["objectives"]:
        print(f"Objective {o['number']} · {o['name']}")
        for i in o["items"]:
            print(f"  {i['key']:<10} {i['title']}  [{i.get('group', '-')}]")
    if not data["objectives"]:
        print(f"No items labelled {LABEL} in this sprint.")
    for w in warnings:
        print("! " + w)
    extra = f" and {preview_arg}" if preview_arg else ""
    print(f"\nWrote {OUTPUT}{extra}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sprint", type=sprint_id, help=f"sprint id (default: active sprint on board {BOARD})")
    p.add_argument("--preview", metavar="FILE", help="also write a single-file HTML preview")
    args = p.parse_args()

    if not (os.getenv("JIRA_EMAIL") and os.getenv("JIRA_API_TOKEN")):
        raise ValueError("Please set JIRA_EMAIL and JIRA_API_TOKEN environment variables")

    sprint = resolve_sprint(args.sprint)
    warnings = []
    data = build(sprint, warnings)
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    if args.preview:
        write_preview(args.preview, text)
    print_summary(data, warnings, args.preview)


if __name__ == "__main__":
    main()
