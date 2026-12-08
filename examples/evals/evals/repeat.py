"""Extra probe (not part of the score): how often do ids come back as strings, and are the fails repeatable?"""
import json, sys, runpy, pathlib, collections
from concurrent.futures import ThreadPoolExecutor
here = pathlib.Path(__file__).parent
sys.argv = ["run.py", "--grade"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(str(here/'run.py'))
C = {c["id"]: c for c in g["cases"]}
jobs = [i for i in (5, 11, 12, 15, 16, 17, 18, 19) for _ in range(5)]
with ThreadPoolExecutor(4) as ex: res = list(ex.map(lambda i: g["run"](C[i]), jobs))
(here/'repeat_results.jsonl').write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in res))
n = collections.Counter(); s = collections.Counter(); other = collections.Counter()
for r in res:
    f = g["grade"](C[r["id"]], r); n[r["id"]] += bool(f)
    s[r["id"]] += any(x.startswith("ids ['") for x in f)
    other[r["id"]] += any(not x.startswith("ids ['") for x in f)
for i in sorted(n): print(f"case {i}: failed {n[i]}/5, string ids {s[i]}/5, other fault {other[i]}/5")
