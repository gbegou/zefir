"""
Update the translation files after a change in the documentation.

Usage, from the root of the repository:

    python docs/update_translations.py

Each page is written once: the courses in French, the other pages in English.
Its translation is in ``docs/locales/<language>/LC_MESSAGES/<page>.po``, one
paragraph after the other: ``msgid`` is the text of the page, ``msgstr`` its
translation. A paragraph without translation is shown in its original language.

When a paragraph changes, this script keeps its old translation and marks it
``fuzzy``: it is no longer shown. Correct it, then delete the ``fuzzy`` line.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from babel.messages.catalog import Catalog
from babel.messages.pofile import read_po, write_po

DOCS = Path(__file__).resolve().parent
LOCALES = DOCS / "locales"
ENGLISH_ONLY = {"api", "gui"}
"""Pages taken from the code."""


def target_language(page):
    """Language into which a page is translated."""
    return "en" if page.parts[0] == "courses" else "fr"


def update(page, template):
    """Merge the text of a page in its translation; return what is missing."""
    language = target_language(page)
    path = LOCALES / language / "LC_MESSAGES" / page.with_suffix(".po")
    if path.exists():
        with path.open("rb") as file:
            catalog = read_po(file, locale=language)
    else:
        catalog = Catalog(locale=language)
    catalog.update(template)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as file:
        # Without its header, which holds dates, a file changes only with its text
        write_po(file, catalog, width=100, omit_header=True, ignore_obsolete=True)
    return [message.id for message in catalog
            if message.id and (message.fuzzy or not message.string)]


def main():
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run([sys.executable, "-m", "sphinx", "-q", "-b", "gettext",
                        str(DOCS / "source"), folder], check=True)
        for path in sorted(Path(folder).rglob("*.pot")):
            page = path.relative_to(folder)
            if page.stem in ENGLISH_ONLY:
                continue
            with path.open("rb") as file:
                missing = update(page, read_po(file))
            if missing:
                print(f"{page.with_suffix('')}: {len(missing)} paragraphs to translate")


if __name__ == "__main__":
    main()
