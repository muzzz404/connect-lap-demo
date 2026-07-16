# Connect Lap Demo 🎯

A **practice sandbox** for the Progbiz Connect team workflow. Nothing here is real
infrastructure — "staging" and "production" are simulated as web pages — but the
**workflow is exactly the real one**: branch → PR → checks → merge to `dev` →
staging deploys itself → QA PASS → promote to `main` → production.

**The two environments (open these):**
- 🟡 Staging: https://muzzz404.github.io/connect-lap-demo/staging/
- 🟢 Production: https://muzzz404.github.io/connect-lap-demo/production/

Each page shows the environment name + the git SHA it was "deployed" from — the
same build-badge idea we use on the real platform.

## The lap

1. **Claim it** — post in the war room: `Taking: <task> → <yourname>/<task>`
2. **Claude session** — one task = one branch = one session
3. **Create PR** — when the session ends, click Create PR (base = `dev`)
4. **Checks green** — red ❌? Tell Claude: "checks failed: <link> — fix, same branch"
5. **Merge to dev** — staging deploys itself (~1–2 min). Check the staging URL!
6. **QA PASS** — post the verify steps; Vismaya replies PASS/FAIL with evidence
7. **Evening promote** — Release Captain merges `dev → main` → production deploys
8. **Badge check** — the production page shows the new SHA. Live == GitHub.

## Your first lap — practice tasks (one per person)

| # | Task | Good first branch name |
|---|------|------------------------|
| 1 | Add your row to `TEAM.md` | `yourname/team-row` |
| 2 | Fix the typo on the admin page ("Progbzi" → "Progbiz") | `yourname/fix-typo` |
| 3 | Add a `/health/ping` endpoint returning `{"ping": "pong"}` + a test | `yourname/ping` |
| 4 | Show today's date on the admin page footer | `yourname/footer-date` |
| 5 | Add a test asserting the admin page contains the badge | `yourname/badge-test` |
| 6 | Change the staging badge color to amber in `render_site.py` | `yourname/amber-staging` |

Every task: one sentence outcome + one provable check. That's the sizing rule.

## Vismaya's corner — how to verify

1. Open the **staging URL**. 2. Follow the PR's "How to verify" steps *exactly*.
3. Compare what you see against the claim. 4. Capture evidence (screenshot).

Reply in the war room, one of:
- ✅ **PASS — <task> — evidence:** screenshot, staging shows SHA `abc1234` + <the thing>
- ❌ **FAIL — <task> — expected** <X>, **saw** <Y>. **Evidence:** screenshot

PASS → the promote list. FAIL → back to the author, same branch.

## Failure drills (practice these on purpose!)

- **Break the checks:** push a failing test in a PR → watch it go red → tell Claude to fix it on the same branch.
- **Freeze:** set the repo variable `DEPLOY_FREEZE` to `true` → merge something to dev → watch the deploy job skip. Set it back to `false`.
- **Revert:** merge a bad change to dev → use GitHub's **Revert** button on the PR → staging redeploys the previous state.
- **Rollback production:** run the `rollback-prod` workflow with an older SHA → the production page shows that SHA with a ROLLED BACK note.

## Rules

The team rules live in [CLAUDE.md](CLAUDE.md) — every Claude Code session in this
repo reads them automatically. They are the same rules as the real repo.
