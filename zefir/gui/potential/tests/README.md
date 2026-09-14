# Tests for GUI Components

This directory contains unit tests for the GUI components.

## Running Tests

### Run all GUI tests (non-visual)
```bash
pytest zefir/potential/gui/tests -v
```

### Skip Qt-dependent tests
```bash
pytest zefir/potential/gui/tests -v -k "not test_gui_creation"
```

## Test Structure

- `test_main_window.py` - Tests for main window and GUI initialization (non-visual)

## Notes

- Qt-based visual tests are marked with `@pytest.mark.skip` or filtered with `-k "not test_gui_creation"`
- GUI tests require a Qt platform to run and are typically skipped in CI/CD
- Focus on testing logic, not visual rendering

## CI/CD

GUI tests are run in CI/CD but Qt-dependent tests are skipped.
See `.gitlab-ci.yml` for configuration.