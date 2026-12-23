"""
List the pages whose translation is late.

Usage: python docs/check_translations.py

Two signs are looked for in each pair of pages: the original was changed after
its translation, or they do not have the same number of titles, equations...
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


def last_change(path):
    """Date of the last commit of a file, or now if it is being changed."""
    def git(*command):
        return subprocess.run(["git", *command, "--", str(path)], cwd=SOURCE,
                              capture_output=True, text=True).stdout.strip()

    if git("status", "--porcelain"):
        return float("inf")
    return int(git("log", "-1", "--format=%ct") or 0)


def differences(page, translation):
    """What to check in a pair of pages, as sentences."""
    if last_change(page) > last_change(translation):
        yield f"{page.relative_to(SOURCE)} was changed after {translation.relative_to(SOURCE)}"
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
