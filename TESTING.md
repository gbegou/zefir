# ZEFIR Testing Guide

This document describes the testing setup and how to run tests for the ZEFIR project.

## Overview

ZEFIR uses **pytest** as its testing framework. Tests are organized in subpackages close to the code they test, following the "tests close to code" principle.

## Test Structure

```
zefir/
├── zefir/
│   └── potential/
│       ├── flows/
│       │   └── tests/
│       │       ├── __init__.py
│       │       ├── test_base.py
│       │       ├── test_uniform.py
│       │       ├── test_source.py
│       │       ├── test_doublet.py
│       │       ├── test_vortex.py
│       │       ├── test_power.py
│       │       ├── test_superposition.py
│       │       └── README.md
│       └── gui/
│           └── tests/
│               ├── __init__.py
│               ├── test_main_window.py
│               └── README.md
```

## Running Tests

### Run All Tests
```bash
# From project root
pytest zefir/potential -v
```

### Run Specific Test Suite
```bash
# Flow tests only
pytest zefir/potential/flows/tests -v

# GUI tests only (non-visual)
pytest zefir/potential/gui/tests -v -k "not test_gui_creation"
```

### Run Specific Test File
```bash
pytest zefir/potential/flows/tests/test_uniform.py -v
```

### Run Specific Test
```bash
pytest zefir/potential/flows/tests/test_uniform.py::TestUniformFlow::test_creation -v
```

### Run with Coverage
```bash
pytest zefir/potential/flows/tests --cov=zefir.potential.complex --cov-report=html
```

Then open `htmlcov/index.html` in your browser.

### Run with Verbose Output
```bash
pytest zefir/potential -v --tb=short
```

### Run with Test Time Measurement
```bash
pytest zefir/potential --durations=10
```

## Test Configuration

Tests are configured in `pyproject.toml`:

```toml
[tool.pytest.ini_options]
testpaths = ["zefir"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --tb=short"
filterwarnings = [
    "ignore::RuntimeWarning:zefir.potential.complex"
]
```

## Test Categories

### Flow Tests (`zefir/potential/flows/tests/`)

Tests for potential flow implementations:

- **test_base.py**: Base classes (`ComplexPotential`, `FlowMetadata`)
- **test_uniform.py**: Uniform flow with constant velocity
- **test_source.py**: Source/sink flows with radial flow
- **test_doublet.py**: Doublet flows (dipole)
- **test_vortex.py**: Singular vortex flows
- **test_power.py**: Power law flows (corner flows)
- **test_superposition.py**: Flow superposition
- **test_joukowski.py**: Joukowski transformation for airfoil generation

Each test file covers:
- ✅ Object creation with various parameters
- ✅ Potential calculation (deriv=0)
- ✅ Velocity calculation (deriv=1)
- ✅ Parameter get/set operations
- ✅ Edge cases and error handling
- ✅ Invalid derivative levels
- ✅ Transform methods (for JoukowskiTransform)

### GUI Tests (`zefir/potential/gui/tests/`)

Tests for GUI components (non-visual):

- **test_main_window.py**: GUI initialization, imports, and logic

**Note**: Qt-dependent visual tests are skipped in CI/CD and marked with `@pytest.mark.skip`.

## Continuous Integration

Tests are automatically run on every push to the main branch via GitLab CI/CD.

### CI/CD Pipeline

See `.gitlab-ci.yml` for the complete configuration:

1. **Test Stage**: Runs all pytest tests
2. **Docs Stage**: Builds Sphinx documentation
3. **Deploy Stage**: Deploys documentation to GitLab Pages

### CI/CD Commands

```yaml
# Install dependencies
pip install -e .[dev]

# Run tests
python -m pytest zefir/potential/flows/tests -v --tb=short --cov=zefir.potential.complex

# Run GUI tests (skip Qt tests)
python -m pytest zefir/potential/gui/tests -v -k "not test_gui_creation"
```

## Writing New Tests

### Test File Naming
- Files: `test_*.py`
- Classes: `Test*`
- Functions: `test_*`

### Example Test
```python
import numpy as np
import pytest
from zefir.potential import UniformFlow


class TestUniformFlow:
    """Tests for UniformFlow class."""
    
    def test_creation(self):
        """Test UniformFlow creation."""
        flow = UniformFlow(infinite_velocity=(1.0, 0.0))
        assert flow._vinf == complex(1.0, 0.0)
    
    def test_potential(self):
        """Test potential calculation."""
        flow = UniformFlow(infinite_velocity=(2.0, 0.0))
        z = np.array([1+0j, 2+0j])
        
        potential = flow(z, deriv=0)
        expected = 2.0 * z
        
        np.testing.assert_array_almost_equal(potential, expected)
```

### Best Practices

1. **Test one thing per test function**
2. **Use descriptive test names**
3. **Include docstrings explaining what's tested**
4. **Use pytest fixtures for common setup**
5. **Test edge cases and error conditions**
6. **Use `np.testing.assert_*` for numerical comparisons**
7. **Mark Qt tests with `@pytest.mark.skip`**

## Coverage

Run coverage reports:

```bash
# HTML coverage
pytest zefir/potential/flows/tests --cov=zefir.potential.complex --cov-report=html

# Terminal coverage
pytest zefir/potential/flows/tests --cov=zefir.potential.complex --cov-report=term-missing

# XML coverage (for CI/CD)
pytest zefir/potential/flows/tests --cov=zefir.potential.complex --cov-report=xml:coverage.xml
```

## Troubleshooting

### Import Errors
If you get import errors, ensure the package is installed in development mode:
```bash
pip install -e .
```

### Qt Test Failures
GUI tests that require Qt will be skipped in headless environments. Use:
```bash
pytest -k "not test_gui_creation"
```

### Coverage Warnings
Runtime warnings from singularities (divide by zero) are expected and filtered in the configuration.

## Contributing

When adding new flow classes or features:
1. Create corresponding test file in the appropriate `tests/` directory
2. Write tests for all public methods
3. Test edge cases and error conditions
4. Run all tests: `pytest zefir/potential -v`
5. Check coverage: `pytest --cov=zefir.potential`

Ensure all tests pass before committing!