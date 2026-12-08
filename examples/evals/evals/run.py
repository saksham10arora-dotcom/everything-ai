"""Run evals/cases.jsonl through target/classify.py's PROMPT and grade. `run.py --grade` regrades saved outputs."""
import ast, json, re, sys, subprocess, pathlib, tempfile
from concurrent.futures import ThreadPoolExecutor
here = pathlib.Path(__file__).parent
tree = ast.parse((here/'../target/classify.py').read_text())
PROMPT = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == "PROMPT")
cases = [json.loads(l) for l in open(here/'cases.jsonl')]
cwd = tempfile.mkdtemp()

def run(c):
    try:
        p = subprocess.run(["claude", "-p", "--model", "haiku", PROMPT + c["input"]], capture_output=True, text=True, timeout=600, cwd=cwd)
        return {"id": c["id"], "code": p.returncode, "output": p.stdout, "stderr": p.stderr[-500:]}
    except subprocess.TimeoutExpired:
        return {"id": c["id"], "code": -1, "output": "", "stderr": "timeout"}

def grade(c, r):
    txt, e = r["output"], c["expect"]
    if r["code"] != 0: return [f"call failed: {r['stderr']}"]
    try:
        out = json.loads(txt[txt.index("{"):txt.rindex("}")+1])
        items = out["items"] if isinstance(out, dict) else out
    except Exception as x:
        return [f"classify.py could not parse it ({x.__class__.__name__}): {txt[:160]!r}"]
    want = [int(l.split("\t")[0]) for l in c["input"].split("\n")]
    got = [i.get("id") for i in items]
    f = [] if got == want else [f"ids {got} != {want}"]
    for i in items:
        t = f"id {i.get('id')}: "
        if set(i) != {"id","job","solo","who"}: f.append(t+f"keys {sorted(i)}")
        if i.get("solo") not in ("yes","partly","no"): f.append(t+f"solo={i.get('solo')!r}")
        for k, lo, hi in (("job",3,6), ("who",1,3)):
            if not lo <= len(str(i.get(k) or "").split()) <= hi: f.append(t+f"{k} not {lo}-{hi} words: {i.get(k)!r}")
    first = items[0] if items else {}
    for k in ("job","who"):
        if k in e and not re.search(e[k], str(first.get(k)), re.I): f.append(f"{k}={first.get(k)!r}, expected /{e[k]}/")
    if "solo" in e and first.get("solo") not in e["solo"]: f.append(f"solo={first.get('solo')!r}, expected {e['solo']} (job={first.get('job')!r})")
    if "forbid" in e and re.search(e["forbid"], json.dumps(items), re.I): f.append(f"forbidden /{e['forbid']}/ in output")
    if e.get("english") and re.search(r"[áéíóúñ]|\b(llamadas|pacientes|clínicas)\b", json.dumps(items, ensure_ascii=False), re.I): f.append("labels not in English")
    return f

if "--grade" not in sys.argv:
    with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, cases))
    (here/'results.jsonl').write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in res))
res = {r["id"]: r for r in map(json.loads, open(here/'results.jsonl'))}
for c in cases:
    f = grade(c, res[c["id"]])
    print(c["id"], c["kind"], "FAIL" if f else "pass", c["note"], f or "")
