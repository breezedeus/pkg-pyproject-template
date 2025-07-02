# Configuration file for the Sphinx documentation builder.

project = 'pkg_pyproject_template'
copyright = '2024, Breezedeus'
author = 'Breezedeus'
release = '0.1.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'sphinx_rtd_theme' 