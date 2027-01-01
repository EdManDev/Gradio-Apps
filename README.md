# Gradio App

## Setup (virtual environment)

A virtual environment has been created in `.venv/` and dependencies are pinned in `requirements.txt`.

Using `uv` (recommended):

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

Or with standard `venv` + `pip`:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
source .venv/bin/activate
python app.py
```
