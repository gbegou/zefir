# ZEFIR

![ZEFIR Logo](docs/source/_static/zefir-logo-stacked.svg)

**ZEFIR provides Engineering students in Fluid mechanics with Instructional
Resources and tools.**

Welcome to the ZEFIR project — a collection of educational
materials, Python scripts, and practical tools designed to support learning
and teaching in fluid mechanics and aerodynamics.  

Whether you are an engineering student exploring fundamental concepts or an
instructor preparing classroom demonstrations, ZEFIR aims at offering
accessible resources to deepen your understanding of fluid mechanics and aerodynamics.

## Features
- Interactive Python examples and simulations  
- Step-by-step tutorials on key fluid mechanics principles  
- Visualization scripts to illustrate flow behavior  

## License
The code is licensed under the **MIT License** — you are free to use, modify,
and share it, provided the license notice is included. See the
[LICENSE](./LICENSE) file for details.

The course texts in `docs/source/courses`, and the figures and videos drawn for them, are licensed under
**CC BY-NC-ND 4.0** (attribution, no commercial use, no modified versions).
See their [LICENSE](./docs/source/courses/LICENSE) file.


## Installation
```bash
pip install -e ".[gui]"   # with the interactive windows
pip install -e .          # computations and figures only
```

## Course figures and videos
The figures and videos of the courses are drawn by the scripts in `docs/figures`
and `docs/animations`:
```bash
python docs/build_figures.py --list               # what exists
python docs/build_figures.py tube_choc_2          # one figure, by name
python docs/build_figures.py --show tube_a_choc   # a video, in a window
python docs/build_figures.py --output my_slides   # everything, in another folder
```
Videos need ffmpeg, or `pip install imageio-ffmpeg`. Building the documentation
draws what is missing.

## For students
`docs/examples` contains one short script per topic (advection, shock tube, boundary
layer...). Most of them only need `numpy` and `matplotlib`: change the parameters at
the top of the file and run it again.

## Languages
A page and its translation are two complete files:
- course chapters: `FR/page.rst` and `EN/page.rst`, with the same name
- other pages: `page.rst` and `page_fr.rst` or `page_en.rst`

The language link at the top of the site finds the other file by its name. After a
change in one of them:
```bash
python docs/check_translations.py
```
lists the pages changed in one language only, in either direction, and those that do
not have the same number of equations.
The texts of the figures are translated in their scripts, with `zefir.plotting.tr`.

## Notebooks
The [marimo](https://marimo.io) notebooks of `docs/notebooks` become pages with
sliders in the documentation. To work on one:
```bash
marimo edit docs/notebooks/shock_tube.py
```

## Project organization
- `zefir/potential`: potential flows
- `zefir/compressible`: exact Riemann solution, 1D finite volume schemes, air at equilibrium
- `zefir/mesh`: structured, unstructured and Cartesian meshes, skewness
- `zefir/numerics`: 1D advection, time schemes, steady residual
- `zefir/boundary_layer`: Falkner-Skan, Levy-Lees, turbulent profile, compressibility
- `zefir/viscous`: first Stokes problem, annular Poiseuille flow and its limits
- `zefir/plotting`: style of the course figures, videos
- `zefir/gui`: interactive windows
- `docs/figures`, `docs/animations`: scripts of the course figures and videos
- `docs/notebooks`: notebooks published as pages with sliders
- `docs/source/_static/interactive`: interactive pages (JavaScript), readable without Internet
- `docs/source`: documentation and courses

---

**ZEFIR — turning flow into insight.**
