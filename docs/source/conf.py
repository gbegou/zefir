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

language = 'en'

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
    "header_links_before_dropdown": 7,
    "footer_start": ["copyright", "sphinx-version"],
    "show_prev_next": True,
    "logo": {
        "image_light": "_static/zefir-logo.svg",
        "image_dark": "_static/zefir-logo-dark.svg",
        "alt_text": "zefir",
    },
}

# -- Languages ---------------------------------------------------------------
# A page and its translation are two files: FR/page.rst and EN/page.rst in the
# courses, otherwise page.rst and page_fr.rst or page_en.rst.
def translation(page, pages):
    """Name of the same page in the other language, or None."""
    names = [page.replace("/FR/", "/EN/"), page.replace("/EN/", "/FR/"),
             page + "_fr", page + "_en", page.removesuffix("_fr"), page.removesuffix("_en")]
    return next((name for name in names if name != page and name in pages), None)


def add_language(app, page, template, context, doctree):
    """Language of the page, and link to the other one, for the templates."""
    in_french = (page.endswith("_fr") or "/FR/" in page
                 or page.startswith("courses/") and "/EN/" not in page
                 and not page.endswith("_en"))
    context["language"] = "fr" if in_french else "en"
    context["other_language"] = "en" if in_french else "fr"
    default = "index_fr"
    if page.startswith("courses/"):
        default = "courses/index_en" if in_french else "courses/index"
    context["other_page"] = translation(page, app.env.found_docs) or default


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
    app.connect("html-page-context", add_language)

# -- Options for todo --------------------------------------------------------
todo_include_todos = True