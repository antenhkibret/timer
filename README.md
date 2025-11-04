# Timer

A tiny Python package providing a simple Timer utility.

Usage (as context manager):

```python
from timer import Timer
with Timer() as t:
    # do work
    pass
print(t.elapsed)
```

CLI demo:

```
python -m timer --sleep 0.2
# or after installation
timer --sleep 0.2
```

Installation
------------

Create a virtual environment and install the package in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

Running tests
-------------

```bash
python -m pip install pytest
python -m pytest -q
```

Contributing / Issues
-------------------------
Feel free to open issues or PRs.
