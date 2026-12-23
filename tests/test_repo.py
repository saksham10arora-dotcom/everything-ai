import json, os, re, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
NAMES = sorted(n for n in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, n)))


class Skills(unittest.TestCase):
    def test_every_skill_has_valid_frontmatter(self):
        for n in NAMES:
            text = open(os.path.join(SKILLS, n, "SKILL.md")).read()
            m = re.match(r"---\nname: (.+)\ndescription: (Use when .+)\n---\n", text)
            self.assertTrue(m, n)
            self.assertEqual(m.group(1), n)

    def test_every_skill_says_which_job_and_its_limits(self):
        for n in NAMES:
            text = open(os.path.join(SKILLS, n, "SKILL.md")).read()
            self.assertRegex(text, r"YC startups \(2024-20\d\d\)", n)
            self.assertIn("## Rules", text, n)
            self.assertIn("## What the startups add that this doesn't", text, n)

    def test_every_skill_has_a_real_run(self):
        for n in NAMES:
            folder = os.path.join(ROOT, "examples", n)
            self.assertTrue(os.path.isfile(os.path.join(folder, "README.md")), n)

    def test_no_em_dashes(self):
        for dirpath, _, files in os.walk(ROOT):
            if any(part.startswith(".") for part in os.path.relpath(dirpath, ROOT).split(os.sep) if part != "."):
                continue
            for f in files:
                if f.endswith(".md"):
                    self.assertNotIn("—", open(os.path.join(dirpath, f)).read(), os.path.join(dirpath, f))


class Data(unittest.TestCase):
    def test_every_startup_is_labelled_once_and_mapped(self):
        labels = [json.loads(l) for l in open(os.path.join(ROOT, "data", "labels.jsonl"))]
        ids = [x["id"] for x in labels]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(x["solo"] in ("yes", "partly", "no") for x in labels))
        jobs = {json.loads(l)["id"] for l in open(os.path.join(ROOT, "data", "jobs.jsonl"))}
        self.assertEqual(set(ids), jobs)


class Update(unittest.TestCase):
    """Counts quoted in the README, site and skills must match data/, and update.py must be able to rewrite them."""
    def setUp(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import update
        self.u = update
        self.labels = update.read_lines("labels.jsonl")
        self.jobs = {x["id"]: x["key"] for x in update.read_lines("jobs.jsonl")}

    def test_rewrite_changes_nothing_when_the_counts_are_right(self):
        paths = [os.path.join(ROOT, p) for p in ("README.md", "docs/index.html", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json")]
        paths += [os.path.join(SKILLS, n, "SKILL.md") for n in NAMES]
        before = [open(p).read() for p in paths]
        companies = int(re.search(r"\(([\d,]+) companies\)", before[0]).group(1).replace(",", ""))
        try:
            self.u.rewrite(self.u.counts(self.labels, self.jobs), companies)
            self.assertEqual(before, [open(p).read() for p in paths])
        finally:
            for p, text in zip(paths, before):
                open(p, "w").write(text)

    def test_a_missing_sentence_stops_the_update(self):
        with self.assertRaises(SystemExit):
            self.u.put("nothing here", r"(\d+) startups", 5)
        self.assertEqual(self.u.put("12 startups, (3)", r"(\d+) startups, \((\d)\)", 40, 5), "40 startups, (5)")


class Install(unittest.TestCase):
    def run_install(self, home, *args):
        env = {**os.environ, "HOME": home}
        return subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "install.py"), *args],
                              env=env, capture_output=True, text=True, check=True).stdout

    def test_links_for_both_agents_and_never_overwrites(self):
        home = tempfile.mkdtemp()
        mine = os.path.join(home, ".claude", "skills", "tutor")
        os.makedirs(mine)
        self.run_install(home)
        self.assertFalse(os.path.islink(mine))
        for target in (".claude/skills", ".agents/skills"):
            self.assertTrue(os.path.islink(os.path.join(home, target, "evals")))
        self.run_install(home, "--remove")
        self.assertFalse(os.path.lexists(os.path.join(home, ".claude/skills/evals")))
        self.assertTrue(os.path.isdir(mine))


if __name__ == "__main__":
    unittest.main()
