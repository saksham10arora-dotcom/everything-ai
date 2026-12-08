"""Build docs/data.json, the compact dataset the website reads, from data/."""
import collections, json, os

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


def build():
    labels = [json.loads(l) for l in open(os.path.join(DATA, "labels.jsonl"))]
    keys = {json.loads(l)["id"]: json.loads(l)["key"] for l in open(os.path.join(DATA, "jobs.jsonl"))}
    jobs = {j["key"]: j["job"] for j in json.load(open(os.path.join(DATA, "jobs_summary.json")))}
    rows = [[x["name"], x["slug"], x["batch"], x["one_liner"], keys[x["id"]], x["solo"][0]]
            for x in labels]
    rows.sort(key=lambda r: r[0].lower())
    per_skill = collections.Counter(SKILLS[r[4]] for r in rows if r[4] in SKILLS)
    solo = collections.Counter(r[5] for r in rows)
    return {
        "fields": ["name", "slug", "batch", "one_liner", "job", "verdict"],
        "rows": rows,
        "jobs": jobs,
        "skills": SKILLS,
        "native": sorted(NATIVE),
        "counts": {"total": len(rows), "yes": solo["y"], "partly": solo["p"], "no": solo["n"],
                   "per_skill": dict(per_skill),
                   "native": sum(1 for r in rows if r[4] in NATIVE)},
    }


if __name__ == "__main__":
    out = build()
    path = os.path.join(ROOT, "docs", "data.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(path, out["counts"])
