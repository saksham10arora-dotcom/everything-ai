---
name: security-audit
description: Use when the user says "/security-audit", "security review", "audit this repo", "find vulnerabilities", "check for leaked secrets", "is this safe to open source", or before making a repo public
---

# /security-audit: a security review of a repo, before someone else does it

The job 44 YC startups (2024-2026) sell: find vulnerabilities, leaked secrets and risky code.

## 1. Scope
Default scope is the current git repo. Read the README and entry points first so findings are about how the code is actually used.

## 2. Check, in this order
1. **Secrets:** search the working tree AND git history (`git log -p` / `git grep` over all revisions) for keys, tokens, passwords, private keys, `.env` files. A secret in history counts even if deleted later.
2. **Dependencies:** run the ecosystem's own auditor if installed (`npm audit`, `pip-audit`, `cargo audit`, `govulncheck`). If none is installed, list the pinned versions and say the check was not run. Never claim a dependency is safe without a tool result.
3. **Dangerous code:** shell/command injection (`subprocess` with `shell=True`, `os.system`, `exec`, `eval`), SQL built by string concat, path traversal on user input, unsafe deserialization (`pickle`, `yaml.load`), SSRF (fetching user-supplied URLs), missing auth on endpoints, CORS `*` with credentials.
4. **CI and supply chain:** GitHub Actions not pinned to a commit SHA, `pull_request_target` with checkout of PR code, secrets exposed to forks, `curl | sh` installs.
5. **AI-specific:** prompts that include untrusted text with tool access (prompt injection), agents allowed to run shell or send data without a confirmation step.

## 3. Report
Save to `SECURITY_AUDIT.md` and print:

```
SECURITY AUDIT  <repo>  <commit sha>  <date>
critical 0 · high 2 · medium 3 · low 4 · checks not run: <list>
[HIGH] <title>
  where: path/file.py:42
  why: <one line: what an attacker could do>
  fix: <the concrete change>
...
```
Severity: critical = exploitable now with real impact (live secret, RCE); high = exploitable with a plausible input; medium = needs unusual conditions; low = hardening.

## Rules
- Never print a secret's value. Show the file, line and the first 4 characters.
- Never rotate, revoke, push or rewrite history yourself. Tell the user the exact steps.
- Every finding has a file:line. No generic advice without a location.

## What the startups add that this doesn't
Continuous scanning on every commit, live pentesting of running services, and compliance evidence for auditors.
