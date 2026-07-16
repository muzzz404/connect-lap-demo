"""Connect Lap Demo — a deliberately tiny app.

Just enough surface for practice tasks: two health endpoints and an
admin page carrying the environment badge (the same live-equals-git
idea as the real platform).
"""
import os
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Connect Lap Demo")

GIT_SHA = os.environ.get("GIT_SHA", "dev-local")
APP_ENV = os.environ.get("APP_ENV", "LOCAL")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/health/version")
def version() -> dict:
    return {"git_sha": GIT_SHA, "env": APP_ENV}


@app.get("/admin", response_class=HTMLResponse)
def admin() -> str:
    # NOTE: the brand name below is a seeded practice task — leave the
    # typo in place until someone fixes it through a full lap.
    return f"""
    <html><body style="font-family: sans-serif; padding: 2rem;">
      <h1>Progbzi Connect — admin (demo)</h1>
      <p>Pretend this is the admin console.</p>
      <footer style="margin-top:2rem;color:#5A6963;font-size:0.85rem;">
        <span class="badge">{APP_ENV} · {GIT_SHA[:7]}</span>
      </footer>
    </body></html>
    """
