"""Refresh the dataset from YC's directory, then rewrite every count the repo and website quote.

  EAI_PROVIDER=claude python3 scripts/update.py [--report out.json] [--source all.json]

New startups are labelled (classify.py) and mapped to a job (cluster.py); startups that left the list are
dropped; existing labels are never touched. Stops without writing counts if a sentence it expects is gone.
"""
import argparse, collections, datetime, json, os, re, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import classify, cluster, site_data  # noqa: E402

ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
SOURCE = "https://yc-oss.github.io/api/companies/all.json"
NATIVE_ORDER = ["coding-agents", "app-builder", "test-writing", "incident-debugging", "codebase-understanding", "code-review"]


def read_lines(name):
    with open(os.path.join(DATA, name)) as f:
        return [json.loads(l) for l in f]


def write_lines(name, rows):
    with open(os.path.join(DATA, name), "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)


def put(text, pattern, *values):
    """Replace the groups of every match with values, in order. The sentence must exist."""
    def one(m):
        out, at = "", m.start()
        for i, v in enumerate(values, 1):
            out += text[at:m.start(i)] + str(v)
            at = m.end(i)
        return out + text[at:m.end()]
    new, n = re.subn(pattern, one, text)
    if not n:
        raise SystemExit(f"count not found, nothing published: {pattern}")
    return new


def counts(labels, jobs):
    solo = collections.Counter(x["solo"] for x in labels)
    per = collections.Counter(jobs[x["id"]] for x in labels)
    skills = collections.Counter()
    for job, skill in site_data.SKILLS.items():
        skills[skill] += per[job]
    last = max(int(re.search(r"\d{4}", x["batch"]).group(0)) for x in labels)
    return {"total": len(labels), "yes": solo["yes"], "partly": solo["partly"], "no": solo["no"],
            "skills": dict(skills), "in_skills": sum(skills.values()),
            "native": {k: per[k] for k in NATIVE_ORDER}, "last_year": last}


def rewrite(c, companies):
    """All the numbers written into prose, one place each."""
    total, num = f'{c["total"]:,}', r"(\d{1,3}(?:,\d{3})*)"
    pct = {k: round(100 * c[k] / c["total"]) for k in ("yes", "partly", "no")}
    if not 0.62 <= (c["yes"] + c["partly"]) / c["total"] <= 0.71:
        raise SystemExit("'2 in 3' is no longer true, the wording needs a person")
    native, nat = sum(c["native"].values()), list(c["native"].values())
    files = {}

    def edit(path, *rules):
        full = os.path.join(ROOT, path)
        with open(full) as f:
            text = f.read()
        for pattern, *values in rules:
            text = put(text, pattern, *values)
        files[full] = text

    nat_rule = (r"oding agents \((\d+)\), app builders \((\d+)\), test writing \((\d+)\), incident debugging \((\d+)\), "
                r"codebase explanations \((\d+)\) and code review \((\d+)\)", *nat)
    edit("README.md",
         (num + r" AI startups, taken apart", total), (num + r" AI startups in YC batches", total),
         (r"agents: " + num + r"\.\n", total), (num + r" products", total),
         (r"core job of (\d+) of those", c["in_skills"]),
         (r"\n +(\d+)  +\((\d+)%\) +one person can rebuild", c["yes"], pct["yes"]),
         (r"\n +(\d+)  +\((\d+)%\) +one person can run", c["partly"], pct["partly"]),
         (r"\n +(\d+)  +\((\d+)%\) +can't be rebuilt", c["no"], pct["no"]),
         (r'The (\d+) "no" startups', c["no"]), (r"\n(\d+) of the startups sell c", native), nat_rule,
         (r"\(" + num + r" companies\)", f"{companies:,}"),
         *[(rf"\[`/{s}`\]\([^)]*\) \| [^|]* \| (\d+) \|", n) for s, n in c["skills"].items()])
    edit("docs/index.html",
         (num + r"(?= (?:YC )?AI startups)", total), (r"All " + num + r", one dot", total), (num + r" products", total),
         (r'"pct">(\d+)%</span><span class="what">(\d+) one person', pct["yes"], c["yes"]),
         (r'"pct">(\d+)%</span><span class="what">(\d+) where', pct["partly"], c["partly"]),
         (r'"pct">(\d+)%</span><span class="what">(\d+) that can', pct["no"], c["no"]),
         (r'aria-label="(\d+) startups one', c["yes"]), (r'aria-label="(\d+) startups whose', c["partly"]),
         (r'aria-label="(\d+) startups that', c["no"]), (r"10 jobs, (\d+) startups", c["in_skills"]),
         (r"<em>(\d+)</em> you already", native), nat_rule, (r'<em class="dim">(\d+)</em>', c["no"]),
         (r"All " + num + r" companies", f"{companies:,}"),
         *[(rf'<span class="n">(\d+)<small>startups</small></span><span><span class="cmd">/{s}<', n) for s, n in c["skills"].items()])
    edit(".claude-plugin/marketplace.json", (num + r" AI startups, taken", total), (r"core jobs of (\d+) YC", c["in_skills"]))
    edit(".claude-plugin/plugin.json", (r"core jobs of (\d+) YC", c["in_skills"]))
    for s, n in c["skills"].items():
        edit(f"skills/{s}/SKILL.md", (r"The job (\d+) YC startups \(2024-(\d{4})\)", n, c["last_year"]))
    for full, text in files.items():
        with open(full, "w") as f:
            f.write(text)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--report"); p.add_argument("--source")
    a = p.parse_args()
    if a.source:
        companies = json.load(open(a.source))
    else:
        req = urllib.request.Request(SOURCE, headers={"User-Agent": "everything-ai"})
        with urllib.request.urlopen(req, timeout=60) as r:
            companies = json.load(r)
    today = datetime.date.today().isoformat()
    old = read_lines("labels.jsonl")
    known = {x["id"] for x in old}
    current = {c["id"] for c in companies if classify.year(c.get("batch")) >= 2024 and classify.is_ai(c)}
    if len(current) < 0.95 * len(known):
        raise SystemExit(f"YC's list shrank from {len(known)} to {len(current)}: looks like a bad download, stopping")
    gone = [x for x in old if x["id"] not in current]
    if gone or current - known:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(companies, f)
        write_lines("labels.jsonl", [x for x in old if x["id"] in current])
        write_lines("jobs.jsonl", [x for x in read_lines("jobs.jsonl") if x["id"] in current])
        classify.main(f.name)
        os.unlink(f.name)
        labels = read_lines("labels.jsonl")
        for x in labels:
            if x["id"] not in known:
                x["added"] = today
        write_lines("labels.jsonl", labels)
        cluster.main()
    labels = read_lines("labels.jsonl")
    jobs = {x["id"]: x["key"] for x in read_lines("jobs.jsonl")}
    if {x["id"] for x in labels} != set(jobs):
        raise SystemExit("some startups have no job yet; run again")
    c = counts(labels, jobs)
    new = [{**x, "key": jobs[x["id"]]} for x in labels if x["id"] not in known]
    if new or gone:
        rewrite(c, len(companies))
        site_data.main(today)
    if a.report:
        with open(a.report, "w") as f:
            json.dump({"date": today, "new": new, "gone": gone, "counts": c, "companies": len(companies),
                       "unlabelled": len(current) - len(labels)}, f, indent=1)
    print(f"+{len(new)} -{len(gone)}, {c['total']} startups")


if __name__ == "__main__":
    main()
