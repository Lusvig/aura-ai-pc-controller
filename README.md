# Aura AI Controller

Privacy-first, safety-focused AI PC controller (alpha scaffold).

## Development

```bash
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\\Scripts\\activate)
pip install -e .[dev]
pytest
```

## Run

CLI (safe/dry-run by default):

```bash
aura-ai
```

GUI (requires `customtkinter` and a Tk-capable environment):

```bash
pip install -e .[ui]
aura-ai --gui
```

## License

GNU Affero General Public License v3.0 (AGPL-3.0). See `LICENSE`.
