# zefir logo files

The streamlines are contours of the streamfunction for uniform flow past a
circular cylinder,

    psi = U y (1 - a^2 / r^2)

computed on a grid and traced. The solid disc is the cylinder. Nothing in the
mark is drawn freehand — it is the first result the package teaches.

## Files

| File | Use |
|---|---|
| `zefir-logo.svg` | horizontal lockup, light backgrounds — docs navbar |
| `zefir-logo-dark.svg` | horizontal lockup, dark backgrounds |
| `zefir-logo-stacked.svg` | mark over wordmark and tagline — README, title slide |
| `zefir-logo-stacked-dark.svg` | stacked lockup, dark backgrounds |
| `zefir-mark.svg` | mark only, 200x200 — avatars, social cards |
| `zefir-mark-dark.svg` | mark only, dark backgrounds |
| `zefir-mark-mono.svg` | mark in `currentColor` — inherits surrounding text colour |
| `zefir-favicon.svg` | simplified to four streamlines, legible at 16px |

## Colours

Teal ramp. Light: `#0F6E56` body and inner streamlines, `#1D9E75` mid,
`#5DCAA5` outer and ring. Dark: `#9FE1CB` / `#5DCAA5` / `#1D9E75`.
Swap the hex values in `build_logo.py` to try another hue — blue reads more
conventionally as "fluid", indigo more academic.

## Sphinx

Put the files in `docs/_static/` and add to `conf.py`:

```python
html_static_path = ["_static"]
html_favicon = "_static/zefir-favicon.svg"
html_theme_options = {
    "logo": {
        "image_light": "_static/zefir-logo.svg",
        "image_dark": "_static/zefir-logo-dark.svg",
        "alt_text": "zefir",
    },
}
```

Do not set `html_logo` as well — with the PyData theme the `logo` dict wins and
having both is a source of confusion.

## Before wider use

The wordmark is live text with a font stack (Poppins, Jost, Work Sans, then
generic fallbacks). If none is installed it falls back to the system sans and
the spacing shifts. For anything you do not control — PyPI, social cards, a
printed poster — convert the text to outlines:

```
inkscape zefir-logo.svg --export-type=svg --export-text-to-path \
    --export-filename=zefir-logo-outlined.svg
```

PNG export for places that will not take SVG:

```
inkscape zefir-logo.svg --export-type=png --export-width=1200
```

## Regenerating

`build_logo.py` rebuilds every file from the equations. Edit `LEVELS_FULL` to
change which streamlines appear, or the palette dicts to change colour.
Requires numpy and matplotlib.
