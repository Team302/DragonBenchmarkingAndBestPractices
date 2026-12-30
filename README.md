# DragonBenchmarking

# Dragon Benchmarking and Best Practices

A collection of benchmarking information, judge materials, robot handouts, and technical binders from FIRST Robotics teams.

## Read the Docs site

The documentation source is in the `docs/` directory. It is configured for deployment with Read the Docs using Sphinx and MyST Markdown.

To build it locally on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r docs/requirements.txt
python -m sphinx -b html docs docs/_build/html
```

Open `docs/_build/html/index.html` to view the site.