"""Share of yes/partly/no, top jobs by yes+partly, and share by batch year."""
from pathlib import Path
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
l = pd.read_json(here.parent / "labels.jsonl", lines=True)
j = pd.read_json(here.parent / "jobs.jsonl", lines=True)
d = l.merge(j, on="id", how="left", validate="one_to_one")
d["year"] = d.batch.str.split().str[-1].astype(int)
order = ["yes", "partly", "no"]

def table(col):
    n = pd.crosstab(d[col], d.solo)[order]
    pct = (n.div(n.sum(axis=1), axis=0) * 100).round(1)
    return n.assign(n=n.sum(axis=1)).join(pct.add_suffix("_%"))

print("rows", len(d), "| no job key:", d[d.key.isna()][["id", "name", "batch", "solo"]].to_dict("records"))
c = d.solo.value_counts()[order]
print("\n(1) OVERALL"); print(pd.DataFrame({"n": c, "%": (c / len(d) * 100).round(1)}))

t = table("key")
t["yes+partly"] = t.yes + t.partly
t["yes+partly_%"] = (t["yes+partly"] / t.n * 100).round(1)
cols = ["yes+partly", "yes", "partly", "n", "yes+partly_%"]
print("\n(2) TOP 15 JOBS by yes+partly count"); print(t.sort_values(["yes+partly", "yes"], ascending=False)[cols].head(15).to_string())
print("\nTOP 10 JOBS by yes count"); print(t.sort_values(["yes", "n"], ascending=False)[cols].head(10).to_string())

y = table("year"); print("\n(3) BY YEAR"); print(y.to_string())
b = table("batch")
season = {"Winter": 1, "Spring": 2, "Summer": 3, "Fall": 4}
b = b.loc[sorted(b.index, key=lambda s: (int(s.split()[1]), season[s.split()[0]]))]
print("\nBY BATCH"); print(b.to_string())

try:
    from scipy.stats import chi2_contingency
    m = d[d.year <= 2026]
    for name, tab in [("year x yes/partly/no", pd.crosstab(m.year, m.solo)),
                      ("year x yes vs rest", pd.crosstab(m.year, m.solo == "yes")),
                      ("year x no vs rest", pd.crosstab(m.year, m.solo == "no")),
                      ("year x yes/partly/no, without Fall 2026", pd.crosstab(m[m.batch != "Fall 2026"].year, m[m.batch != "Fall 2026"].solo))]:
        print(f"chi-square 2024-2026, {name}: p={chi2_contingency(tab)[1]:.2g}")
except ImportError:
    print("scipy missing: no significance test")
x = table("year")
rest = d[(d.year == 2026) & (d.batch != "Fall 2026")].solo.value_counts(normalize=True)[order] * 100
print("\n2026 without Fall 2026 (%):", rest.round(1).to_dict())

p = x.loc[[2024, 2025, 2026], ["yes_%", "partly_%", "no_%"]]
ax = p.plot.bar(stacked=True, figsize=(7, 5), color=["#2a78d6", "#9ec5f4", "#c9c8c3"], rot=0, width=.65)
for cont in ax.containers:
    ax.bar_label(cont, fmt="%.1f%%", label_type="center")
ax.set_xticklabels([f"{i}\n(n={x.n[i]})" for i in p.index])
ax.set_xlabel("Batch year"); ax.set_ylabel("Share of startups (%)")
ax.set_title(f"'Yes' share: {p['yes_%'][2024]}% in 2024, {p['yes_%'][2026]}% in 2026")
ax.legend(["yes", "partly", "no"], loc="center left", bbox_to_anchor=(1, .5))
plt.tight_layout(); plt.savefig(here / "solo-rebuild-share.png", dpi=150)
