"""
Draw the figures and videos of the courses.

Usage, from the root of the repository:

    python docs/build_figures.py                    # what is missing or out of date
    python docs/build_figures.py --list
    python docs/build_figures.py tube_choc_2        # some of them, by name
    python docs/build_figures.py --output D:/slides # in another folder
    python docs/build_figures.py --language en      # the English ones only
    python docs/build_figures.py --show tube_a_choc # in a window, nothing written

A script of docs/figures defines ``COURSE`` (subfolder of the output) and
``FIGURES`` (file name -> function returning a figure), and may define ``STYLE``
(matplotlib settings, with ``_`` in place of the dot). When its texts are
translated, with ``zefir.plotting.tr``, it defines ``LANGUAGES = ("fr", "en")``:
the English image of ``name`` is ``name.en.png``. A script of
docs/animations defines ``ANIMATIONS`` in the same way, each function returning
a ``zefir.plotting.Animation``. A new script is found automatically.

Sphinx runs this file before building the documentation (see source/conf.py).
"""

import argparse
import runpy
from pathlib import Path

DOCS = Path(__file__).resolve().parent
OUTPUT = DOCS / "source" / "_static" / "figures"


def catalogue():
    """(name, course, script, function, style, is_animation, languages) for every figure."""
    entries = []
    for folder, table in (("figures", "FIGURES"), ("animations", "ANIMATIONS")):
        for script in sorted((DOCS / folder).glob("*.py")):
            module = runpy.run_path(str(script))
            for name, function in module.get(table, {}).items():
                entries.append((name, module["COURSE"], script, function,
                                module.get("STYLE", {}), table == "ANIMATIONS",
                                module.get("LANGUAGES", ("fr",))))
    names = [entry[0] for entry in entries]
    repeated = {name for name in names if names.count(name) > 1}
    if repeated:
        raise SystemExit(f"several figures have the same name: {sorted(repeated)}")
    return entries


def build(names=(), output=OUTPUT, force=False, log=print, languages=("fr", "en")):
    """Draw the figures that are missing, or older than their script."""
    import matplotlib.pyplot as plt

    from zefir.plotting import course_style, figure_language

    entries = catalogue()
    unknown = set(names) - {entry[0] for entry in entries}
    if unknown:
        raise SystemExit(f"unknown figures: {sorted(unknown)} (see --list)")
    for name, course, script, function, style, is_animation, translated in entries:
        if names and name not in names:
            continue
        for language in translated:
            if language not in languages:
                continue
            # The image of a video is written last: it stands for both files
            suffix = "" if language == "fr" else f".{language}"
            target = Path(output) / course / f"{name}{suffix}.png"
            if not (force or names) and target.exists() \
                    and target.stat().st_mtime > script.stat().st_mtime:
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            log(f"{course}/{name}{suffix}")
            with course_style(**style), figure_language(language):
                if is_animation:
                    animation = function()
                    animation.save(target)
                    plt.close(animation.figure)
                else:
                    figure = function()
                    figure.savefig(target)
                    plt.close(figure)


def show(names):
    """Open figures and animations in windows."""
    import matplotlib.pyplot as plt

    from zefir.plotting import course_style

    with course_style():
        running = [function().play() if is_animation else function()
                   for name, _, _, function, _, is_animation, _ in catalogue() if name in names]
        plt.show()
    return running


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="figures to draw (default: all)")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--force", action="store_true", help="redraw everything")
    parser.add_argument("--list", action="store_true", help="names of the figures")
    parser.add_argument("--show", action="store_true", help="open in a window")
    parser.add_argument("--language", choices=("fr", "en"), help="default: both")
    args = parser.parse_args()
    if args.list:
        for name, course, script, _, _, is_animation, _ in catalogue():
            print(f"{course}/{name:28} {'video' if is_animation else 'image'}  {script.name}")
    elif args.show:
        show(args.names)
    else:
        if not args.output.is_dir() or args.names or args.force:
            args.output.mkdir(parents=True, exist_ok=True)
        import matplotlib

        matplotlib.use("Agg")
        build(args.names, args.output, args.force,
              languages=(args.language,) if args.language else ("fr", "en"))
