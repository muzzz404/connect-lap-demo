"""Render the simulated environment page for the demo deploys.

Usage: python3 render_site.py <ENV_NAME> <GIT_SHA> <OUT_PATH> [note]
"""
import pathlib
import sys
from datetime import datetime, timezone

COLORS = {"STAGING": "#9A6A00", "PRODUCTION": "#0B7A5C"}


def main() -> None:
    env, sha, out = sys.argv[1], sys.argv[2], sys.argv[3]
    note = sys.argv[4] if len(sys.argv) > 4 else ""
    color = COLORS.get(env, "#2B5D8F")
    when = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<title>{env} — Connect Lap Demo</title></head>
<body style="font-family:sans-serif;background:#F7F9F7;color:#1C2522;
             display:flex;min-height:90vh;align-items:center;justify-content:center;">
  <div style="text-align:center;">
    <div style="font-size:.9rem;letter-spacing:.14em;color:{color};font-weight:700;">
      CONNECT LAP DEMO</div>
    <h1 style="font-size:3.2rem;margin:.3em 0;color:{color};">{env}</h1>
    <p style="font-size:1.3rem;">deployed from <code>{sha[:7]}</code></p>
    <p style="color:#5A6963;">at {when}{' — ' + note if note else ''}</p>
    <p style="color:#5A6963;font-size:.85rem;margin-top:2rem;">
      This page is the "deployment". The SHA above must match the merge you shipped.</p>
  </div>
</body></html>"""
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out).write_text(html)
    print(f"rendered {env} page for {sha[:7]} -> {out}")


if __name__ == "__main__":
    main()
