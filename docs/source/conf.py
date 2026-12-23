# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in Sphinx configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
sys.path.insert(0, os.path.abspath('../..'))

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'ZEFIR'
copyright = '2026, Guillaume Bégou'
author = 'Guillaume Bégou'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx.ext.todo',
    'sphinx_autodoc_typehints',
]

templates_path = ['_templates']
exclude_patterns = []

# Two sites are built from the same pages: this one, and the English one with
# `sphinx-build -D language=en docs/source <output>/en`. The courses are written
# in French and the other pages in English; see docs/update_translations.py.
language = 'fr'
locale_dirs = ['../locales']
gettext_compact = False
gettext_location = False
gettext_uuid = False

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_static_path = ['_static']
html_favicon = '_static/zefir-favicon.svg'

# PyData theme options
html_theme_options = {
    "navigation_with_keys": True,
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["navbar-icon-links"],
    "navbar_persistent": ["language-switch", "search-button"],
    "footer_start": ["copyright", "sphinx-version"],
    "show_prev_next": True,
    "logo": {
        "image_light": "_static/zefir-logo.svg",
        "image_dark": "_static/zefir-logo-dark.svg",
        "alt_text": "zefir",
    },
}

# HTML context
html_context = {
    "default_mode": "auto",
}

# -- Options for autodoc -----------------------------------------------------
autodoc_default_options = {
    'members': True,
    'member-order': 'bysource',
    'special-members': '__init__',
    'undoc-members': True,
    'exclude-members': '__weakref__',
}

autodoc_typehints = 'description'
autodoc_typehints_description_target = 'documented'

# -- Options for Napoleon ----------------------------------------------------
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = False
napoleon_use_admonition_for_notes = False
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_preprocess_types = False
napoleon_type_aliases = None
napoleon_attr_annotations = True

# -- Course figures ----------------------------------------------------------
def draw_figures(app):
    """Draw the missing figures and videos of the courses."""
    import matplotlib
    from sphinx.util import logging

    matplotlib.use("Agg")
    sys.path.insert(0, os.path.join(app.confdir, ".."))
    from build_figures import build

    build(log=logging.getLogger(__name__).info)


def export_notebooks(app):
    """Export the notebooks as pages with sliders."""
    from sphinx.util import logging

    sys.path.insert(0, os.path.join(app.confdir, ".."))
    from build_notebooks import build

    build(log=logging.getLogger(__name__).info)


def setup(app):
    app.connect("builder-inited", draw_figures)
    app.connect("builder-inited", export_notebooks)

# -- Options for todo --------------------------------------------------------
todo_include_todos = True