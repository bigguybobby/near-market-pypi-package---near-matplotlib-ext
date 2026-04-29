# Validation

Minimal checks used for this marketplace submission:

```bash
python3 -m compileall near_matplotlib_ext tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

Publishing checklist:

```bash
python3 -m build
twine upload dist/*
```
