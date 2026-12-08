"""Print the numbers the README quotes, straight from data/."""
import collections, json, os, re

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
labels = [json.loads(l) for l in open(os.path.join(DATA, "labels.jsonl"))]
jobs = {json.loads(l)["id"]: json.loads(l)["key"] for l in open(os.path.join(DATA, "jobs.jsonl"))}
solo = collections.Counter(x["solo"] for x in labels)
print(f"startups: {len(labels)}   yes {solo['yes']}  partly {solo['partly']}  no {solo['no']}")
by_year = collections.defaultdict(collections.Counter)
for x in labels:
    y = re.search(r"\d{4}", x["batch"]).group(0)
    by_year[y][x["solo"]] += 1
for y in sorted(by_year):
    c = by_year[y]; n = sum(c.values())
    print(f"  {y}: n={n}  yes+partly {100 * (c['yes'] + c['partly']) / n:.0f}%")
per = collections.Counter(jobs.values())
print("per job:", ", ".join(f"{k} {v}" for k, v in per.most_common()))
