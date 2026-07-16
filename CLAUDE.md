# Connect Lap Demo — agent guide

This is a PRACTICE repo. "Staging" and "production" are simulated GitHub Pages
sites — but the workflow rules below are the real team rules. Follow them
exactly as you would on the production platform repo.

## TEAM OPERATING RULES

R1. Never commit directly to `dev` or `main`. Work on a branch named
    `<person>/<task>`. One branch = one task = one Claude session.
R2. Work reaches `dev` only via Pull Request. Small PRs, merged the same day.
    Always pull the latest `dev` before starting a task.
R3. `dev` deploys ONLY to staging (automatic on merge). Announce staging deploys
    in the war room before and after.
R4. `main` deploys ONLY to production, and only the Release Captain merges
    `dev → main`, in the evening window. Never propose bypassing this.
R5. Any change to the app's data shapes is coordinated with the Release Captain
    before merging (on the real repo this is the database-migration rule).
R6. When the repo variable `DEPLOY_FREEZE` is `true`, no deploys happen — the
    workflow enforces it. Do not work around it.
R7. Nothing is "done" without a QA PASS recorded with evidence. PASS on staging
    is required before any promote to main.

## What Claude sessions must do here

- Start every task by creating the branch and stating the one-sentence outcome
  and its provable check.
- Run `pytest -q` locally before finishing.
- End the session by summarizing: what changed, how to verify it on staging
  (exact steps for QA), and the risk/rollback in one line each.
- If PR checks fail, fix on the SAME branch — never open a second branch for
  the same task.

## Layout

- `app/main.py` — tiny FastAPI app (health endpoints + admin page with the badge)
- `tests/` — pytest suite (the PR gate)
- `render_site.py` — renders the simulated staging/production pages
- `.github/workflows/` — tests, staging-deploy, prod-deploy, rollback-prod
