from datetime import date

project = "Dragon Benchmarking and Best Practices"
copyright = f"{date.today().year}, FIRST Robotics Competition Team 3647"
author = "FRC Team 3647"

extensions = [
    "myst_parser",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

exclude_patterns = [
    "_build",
    "TeamDocuments/judgematerial/*.md",
    "TeamDocuments/robothandouts/*.md",
    "TeamDocuments/techbinders/*.md",
    "Thumbs.db",
    "*.DS_Store",
]

html_theme = "sphinx_rtd_theme"
html_title = project

myst_enable_extensions = [
    "colon_fence",
]
