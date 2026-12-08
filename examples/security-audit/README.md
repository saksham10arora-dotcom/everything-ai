# /security-audit: a real run

**Input:** a clone of [everything-claude-codex](https://github.com/saksham10arora-dotcom/everything-claude-codex), a public repo by the same author.

**Result:** `critical 0 · high 5 · medium 3 · low 6`, each with a file:line and a fix. It reproduced two of the high findings harmlessly in a temporary folder before reporting them. It also listed the checks it could not run (no dependency auditor or secret scanner was installed) instead of calling those areas safe.

**The full report is withheld until the fixes ship in that repo,** because it explains how to exploit them. It will be added here afterwards.
