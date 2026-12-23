"""
List the pages that do not agree with their translation.

Usage: python docs/check_translations.py

Two signs are looked for in each pair of pages, in both directions: one was changed
and the other did not follow, or they do not have the same number of titles, equations...
It is only a warning: a typo corrected in one language needs no change in the other.
"""

import re
import subprocess
from pathlib import Path

SOURCE = Path(__file__).parent / "source"

COUNTED = {
    "titles": r"^([=\-~])\1{2,}$",
    "equations": r"\.\. math::",
    "numbered equations": r":label:",
    "figures": r"\.\. figure::",
    "boxes": r"\.\. (?:admonition|note|warning)::",
    "table rows": r"^ *\* - ",
}


def pairs():
    """(page, translation) for each translated page."""
    for page in sorted(SOURCE.rglob("FR/*.rst")):
        yield page, page.parent.parent / "EN" / page.name
    for translation in sorted(SOURCE.rglob("*_??.rst")):
        yield translation.with_name(translation.name[:-7] + ".rst"), translation


def changes(*paths):
    """Commits that changed these files, from the first to the last."""
    def git(*command):
        return subprocess.run(["git", *command, "--", *map(str, paths)], cwd=SOURCE,
                              capture_output=True, text=True, check=True).stdout.split()

    # A merge changes nothing by itself: its commits are already in the list
    commits = git("log", "--reverse", "--no-merges", "--full-history", "--format=%H")
    if git("status", "--porcelain"):
        commits.append("not committed yet")
    return commits


def changed_alone(page, translation):
    """The file that was changed without the other one, or None."""
    in_page, in_translation = changes(page), changes(translation)
    alone = None
    for commit in changes(page, translation):
        created = commit in (in_page[0], in_translation[0])
        if created or (commit in in_page and commit in in_translation):
            alone = None
        else:
            changed = page if commit in in_page else translation
            # If the other file was waiting for this one, they agree again
            alone = changed if alone in (None, changed) else None
    return alone


def differences(page, translation):
    """What to check in a pair of pages, as sentences."""
    alone = changed_alone(page, translation)
    if alone:
        other = translation if alone == page else page
        yield f"{alone.relative_to(SOURCE)} was changed, but not {other.relative_to(SOURCE)}"
    texts = page.read_text("utf-8"), translation.read_text("utf-8")
    for name, pattern in COUNTED.items():
        counts = [len(re.findall(pattern, text, re.MULTILINE)) for text in texts]
        if counts[0] != counts[1]:
            yield f"{translation.relative_to(SOURCE)}: {counts[1]} {name} instead of {counts[0]}"


def main():
    late = 0
    for page, translation in pairs():
        if translation.exists():
            for sentence in differences(page, translation):
                print(f"::warning::{sentence}")
                late += 1
    print(f"{late} differences between the pages and their translations")


if __name__ == "__main__":
    main()
