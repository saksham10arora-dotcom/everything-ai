"""Link every skill in skills/ into Claude Code (~/.claude/skills) and Codex (~/.agents/skills).

Never overwrites a skill you already have with the same name. Run again any time; it is safe.
  python3 scripts/install.py            link all skills
  python3 scripts/install.py --remove   remove only the links that point into this repo
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
TARGETS = [os.path.expanduser("~/.claude/skills"), os.path.expanduser("~/.agents/skills")]


def main(remove=False):
    names = sorted(n for n in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, n, "SKILL.md")))
    for target in TARGETS:
        os.makedirs(target, exist_ok=True)
        done = skipped = 0
        for n in names:
            src, dst = os.path.join(SKILLS, n), os.path.join(target, n)
            ours = os.path.islink(dst) and os.path.realpath(dst) == os.path.realpath(src)
            if remove:
                if ours:
                    os.unlink(dst); done += 1
                continue
            if ours:
                continue
            if os.path.lexists(dst):
                skipped += 1
                print(f"  skip {dst} (you already have a skill with this name)")
                continue
            os.symlink(src, dst); done += 1
        print(f"{'removed' if remove else 'linked'} {done} skills in {target}" + (f", skipped {skipped}" if skipped else ""))


if __name__ == "__main__":
    main("--remove" in sys.argv)
