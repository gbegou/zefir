# Tests for GUI Components

```bash
pytest zefir/gui/potential/tests -v
```

- `test_main_window.py` - imports, and creation of the main window

The tests run without a display, through the Qt `offscreen` platform set in
`conftest.py`. Continuous integration: see `TESTING.md`.
