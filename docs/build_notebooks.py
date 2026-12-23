"""
Turn the marimo notebooks into web pages with sliders.

Usage, from the root of the repository:

    python docs/build_notebooks.py

Each ``docs/notebooks/<name>.py`` becomes ``_static/notebooks/<name>/index.html``.
Python runs in the browser of the reader, without a server; the page must be
opened from a web site, not from a file. To see one on this computer:

    python -m http.server --directory docs/source/_static/notebooks

To work on a notebook: ``marimo edit docs/notebooks/<name>.py``.

Sphinx runs this file before building the documentation (see source/conf.py).
"""

import subprocess
import sys
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent
OUTPUT = DOCS / "source" / "_static" / "notebooks"


def build(output=OUTPUT, log=print):
    """Export the notebooks that are missing, or older than zefir."""
    package = max(path.stat().st_mtime for path in (DOCS.parent / "zefir").rglob("*.py"))
    for script in sorted((DOCS / "notebooks").glob("*.py")):
        page = Path(output) / script.stem / "index.html"
        if page.exists() and page.stat().st_mtime > max(package, script.stat().st_mtime):
            continue
        log(f"notebooks/{script.stem}")
        with tempfile.TemporaryDirectory() as folder:
            # marimo publishes the folder "public" next to the notebook: the
            # page takes zefir there
            public = Path(folder) / "public"
            run("pip", "wheel", "--quiet", "--no-deps", "--wheel-dir", public, DOCS.parent)
            wheel, = public.glob("zefir-*.whl")
            notebook = Path(folder) / script.name
            notebook.write_text(script.read_text(encoding="utf-8").replace("@WHEEL@", wheel.name),
                                encoding="utf-8")
            run("marimo", "--quiet", "--yes", "export", "html-wasm", "--no-sandbox", notebook,
                "--output", page.parent, "--mode", "run", "--no-show-code")
            # Instructions for coding assistants, of no use on the site
            (page.parent / "CLAUDE.md").unlink(missing_ok=True)


def run(module, *arguments):
    """Run a Python tool; show what it printed only if it fails."""
    done = subprocess.run([sys.executable, "-m", module, *map(str, arguments)],
                          capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"{module} failed:\n{done.stdout}{done.stderr}")


if __name__ == "__main__":
    build()
