"""Build the public page as a standalone site in docs/: python3 dashboard/static.py

Readable without sign-in (GitHub Pages: deploy from a branch, folder /docs). It is a snapshot:
run it again after the results change."""
import csv, json, shutil, subprocess, sys, tempfile
from pathlib import Path

DOCS = Path("docs")
DATASETS = ("zistenia", "harky", "korpus", "postup", "posudenie")

# the few parts of the dashboard runtime that page.html uses, plus its theme variables
RUNTIME = """<script>
(() => {
  const data = JSON.parse(document.getElementById('sk-data').textContent), draws = {}, calcs = {};
  window.dash = {
    colors: ['#c96442'],
    data: (id) => ({status: 'ok', data: calcs[id] ? calcs[id].fn(...calcs[id].inputs.map((i) => dash.data(i).data)) : data[id]}),
    calc: (id, def) => { calcs[id] = def; },
    draw: (name, fn) => {
      if (fn) draws[name] = fn;
      for (const el of document.querySelectorAll(`[data-draw="${name}"]`)) draws[name](el);
    },
  };
})();
</script>
"""
THEME = """<style>
:root { --font-anthropic-sans: system-ui, sans-serif; --font-anthropic-serif: Georgia, serif;
  --color-fg: #1f1e1d; --color-fg-muted: #66645f; --color-bg: #faf9f7; --color-panel: #fff; --color-border-line: #dedcd6;
  --color-bad: #b3261e; --color-warn: #8a5d00; --color-ok: #2e7d32; --cds-chart-grid: #eceae4; --cds-chart-muted: #999;
  --cds-gap-xs: 4px; --cds-gap-sm: 8px; --cds-gap-md: 14px; --cds-gap-xl: 28px; --cds-pad-xs: 4px; --cds-pad-sm: 8px;
  --cds-pad-md: 12px; --cds-pad-lg: 16px; --cds-radius: 8px; --cds-font-size-caption: 13px; --cds-font-size-body: 15px;
  --cds-font-size-heading: 19px; --cds-font-size-title: 30px; --cds-font-weight-medium: 600; color-scheme: light dark; }
@media (prefers-color-scheme: dark) { :root { --color-fg: #ecebe6; --color-fg-muted: #aaa79f; --color-bg: #1c1b19;
  --color-panel: #262522; --color-border-line: #403e39; --color-bad: #f2918a; --color-warn: #e0b457; --color-ok: #86c98a;
  --cds-chart-grid: #37352f; } }
body { margin: 0; padding: 20px 16px 60px; background: var(--color-bg); }
.sk { margin: 0 auto; }
.dash-select { font: inherit; }
</style>
"""

def rows(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))

def replace(text, old, new):
    assert text.count(old) == 1, f"page.html changed, not found once: {old[:60]}"
    return text.replace(old, new)

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, "dashboard/export.py", tmp], check=True, stdout=subprocess.DEVNULL)
    data = {name: rows(Path(tmp) / f"{name}.csv") for name in DATASETS}
    DOCS.mkdir(exist_ok=True)
    shutil.copy(Path(tmp) / "zistenia.xml", DOCS / "zistenia.xml")

page = Path("dashboard/page.html").read_text(encoding="utf-8")
page = replace(page, '<div data-draw="stiahnut" data-source="xml"></div>',
               '<p><a href="zistenia.xml" download>Stiahnuť XML so všetkými zisteniami</a></p>')
page = replace(page, '      <p class="sk-muted">Ak nevidíte údaje alebo tlačidlo, prihláste sa do claude.ai.</p>\n', "")
blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
(DOCS / "index.html").write_text(
    '<!doctype html>\n<html lang="sk">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    "<title>Medzery v zákonnom základe slovenských vykonávacích predpisov</title>\n"
    + THEME + "</head>\n<body>\n"
    + f'<script type="application/json" id="sk-data">{blob}</script>\n' + RUNTIME + page + "\n</body>\n</html>\n",
    encoding="utf-8")
(DOCS / ".nojekyll").touch()
print({name: len(r) for name, r in data.items()})
