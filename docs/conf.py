"""
:author:     Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:maintainer: Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:date:       Monday, 25th August 2025 9:54:16 am
:modified:   Monday, 25th August 2025 9:54:16 am by Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:copyright:  TrustedGuys © 2025
"""

import sys
import pathlib

sys.path.insert(0, (pathlib.Path(__file__).parent.parent / 'src').absolute().as_posix())

# ============================================================= Imports ============================================================ #

# External imports
from sphinx_pyproject import SphinxConfig
# Local includes
from pypackage_template import __version__

# ======================================================== General doc info ======================================================== #

# You can provide the following variables manually...
#
# project = 'pypackage-template'
# version = '0.1'
# release = '0.1.0'
# author = 'Krzysztof Pierczyk'
# copyright = 'TrustedGuys © 2025'
# license = 'MIT'
#
# But you've already provided them in pyproject.toml, so why not use them?
# `sphinx-pyproject` will read them from there for you.
config = SphinxConfig(

    "../pyproject.toml",

    globalns = globals(),

    config_overrides = {

        # Unfortunatelly, `sphinx-pyproject` is not smart enought to resolve setuptools' dynamic versioning
        # so we need to manually specify the version here. To avoid duplicating the version string, we add
        # the package to the Python Path when the documentation config is loaded and just import current
        # __version__ string
        'version': __version__,

        # This one is not automatically read from pyproject.toml, so we need to provide it manually
        'copyright': 'TrustedGuys © 2025'

    }
)

# ======================================================= Basic sphinx config ====================================================== #

needs_sphinx = '8.2'
language = 'en'
source_suffix = { '.rst': 'restructuredtext' }
source_encoding = 'utf-8'
primary_domain = 'py'
highlight_language = 'py'
html_theme = 'sphinx_rtd_theme' # This is cofig that determines graphical layout of the documentation

# ======================================================== API documentation ======================================================= #

extensions = [

    # Provides docstring parsing capabilities for NumPy and Google-style docstrings
    'sphinx.ext.napoleon',

    # Genertes documentation based on the in-code typehints
    'sphinx.ext.autodoc.typehints',

    # Automatically gathers API documentation from the source files
    'autoapi.extension',

    # Generates source code view right in the HTML output
    'sphinx.ext.viewcode',
]

autoapi_dirs = [ '../src' ]
autoapi_add_toctree_entry = True
autodoc_typehints = 'description'
autoapi_options = [

    'members',
    'undoc-members',
    # 'private-members', # Private members are not documented by default
    'show-inheritance',
    'show-module-summary',
    'special-members',
    # 'imported-members', # Imported entities should not be documented in importing modules

]

# ================================================================================================================================== #
