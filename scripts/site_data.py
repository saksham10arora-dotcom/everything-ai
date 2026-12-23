"""Build docs/data.json, the compact dataset the website reads, from data/."""
import collections, datetime, html, json, os, shutil

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "data")

# job key -> the skill in this repo that does that job's core workflow
SKILLS = {
    "agent-evals": "evals",
    "market-research": "due-diligence", "investing": "due-diligence",
    "sales-outreach": "outbound", "lead-research": "outbound",
    "security-review": "security-audit",
    "bookkeeping": "bookkeeper",
    "legal-research": "contract-review", "contract-review": "contract-review",
    "data-analysis": "data-analyst",
    "compliance-monitoring": "reg-watch",
    "tutoring": "tutor",
    "doc-extraction": "doc-extract",
}
# jobs Claude Code and Codex already do out of the box
NATIVE = {"coding-agents", "app-builder", "test-writing", "incident-debugging",
          "codebase-understanding", "code-review"}


def build(updated=None):
    labels = [json.loads(l) for l in open(os.path.join(DATA, "labels.jsonl"))]
    keys = {json.loads(l)["id"]: json.loads(l)["key"] for l in open(os.path.join(DATA, "jobs.jsonl"))}
    jobs = {j["key"]: j["job"] for j in json.load(open(os.path.join(DATA, "jobs_summary.json")))}
    rows = [[x["name"], x["slug"], x["batch"], x["one_liner"], keys[x["id"]], x["solo"][0]]
            for x in labels]
    rows.sort(key=lambda r: r[0].lower())
    per_skill = collections.Counter(SKILLS[r[4]] for r in rows if r[4] in SKILLS)
    solo = collections.Counter(r[5] for r in rows)
    path = os.path.join(ROOT, "docs", "data.json")
    before = json.load(open(path)) if os.path.exists(path) else {}
    updated = updated or before.get("updated") or datetime.date.today().isoformat()
    since = (datetime.date.fromisoformat(updated) - datetime.timedelta(days=14)).isoformat()
    added = sorted((x for x in labels if x.get("added", "") > since), key=lambda x: (x["added"], x["id"]), reverse=True)
    return {
        "updated": updated,
        "added": [x["slug"] for x in added],
        "fields": ["name", "slug", "batch", "one_liner", "job", "verdict"],
        "rows": rows,
        "jobs": jobs,
        "skills": SKILLS,
        "native": sorted(NATIVE),
        # per job: what one person's agent can do vs what the product adds (labels by Claude Haiku)
        "teardown": json.load(open(os.path.join(DATA, "teardown.json"))),
        "counts": {"total": len(rows), "yes": solo["y"], "partly": solo["p"], "no": solo["n"],
                   "per_skill": dict(per_skill),
                   "native": sum(1 for r in rows if r[4] in NATIVE)},
    }


VERDICT = {
    "y": "One person can rebuild this with an AI agent.",
    "p": "Your agent can run the core workflow. The product adds integrations, data and support.",
    "n": "Can't be rebuilt this way. The value is usually in hardware, data, licences or contracts.",
}
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://yc-fyi.vercel.app/og.png">
<meta property="og:url" content="https://yc-fyi.vercel.app/s/{slug}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://yc-fyi.vercel.app/og.png">
<link rel="canonical" href="https://yc-fyi.vercel.app/#{slug}">
<meta http-equiv="refresh" content="0; url=../../#{slug}">
</head><body><script>location.replace("../../#{slug}")</script>
<a href="../../#{slug}">{name} on everything-ai</a></body></html>
"""


def share_pages(rows, out_dir):
    """One tiny page per startup, so a shared link previews with its name and verdict."""
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    for name, slug, _, _, _, v in rows:
        os.makedirs(os.path.join(out_dir, slug))
        e = html.escape
        page = PAGE.format(title=e(f"{name}: can your agent already run its core workflow?"),
                           desc=e(VERDICT[v] + " YC's AI startups, taken apart."),
                           slug=slug, name=e(name))
        with open(os.path.join(out_dir, slug, "index.html"), "w") as f:
            f.write(page)


def main(updated=None):
    out = build(updated)
    path = os.path.join(ROOT, "docs", "data.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    share_pages(out["rows"], os.path.join(ROOT, "docs", "s"))
    print(path, out["counts"])


if __name__ == "__main__":
    main()
