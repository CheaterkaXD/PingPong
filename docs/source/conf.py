# Configuration file for the Sphinx documentation builder.

project = 'Ping_Pong'
copyright = '2026, Egor,Alexandr,Nikita'
author = 'Egor,Alexandr,Nikita'
release = '1.0'

extensions = ['sphinx.ext.autodoc']

templates_path = ['_templates']
exclude_patterns = []

language = 'ru'

html_theme = 'alabaster'
html_static_path = ['_static']

import os
import sys
sys.path.insert(0, os.path.abspath('../..'))