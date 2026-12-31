# Dragon Benchmarking and Best Practices

A collection of benchmarking information, judge materials, robot handouts, technical binders, and team-specific resource summaries from FIRST Robotics teams.

## Read the Docs site

The documentation source is in the `docs/` directory. It is configured for deployment with Read the Docs using Sphinx and MyST Markdown.

To build it locally on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r docs/requirements.txt
.\.venv\Scripts\python.exe -m sphinx -b html docs docs/_build/html
```

Open `docs/_build/html/index.html` to view the site.