# Tests for Potential Flows

This directory contains unit tests for the potential flow implementations.

## Running Tests

### Run all flow tests
```bash
pytest zefir/potential/flows/tests -v
```

### Run with coverage
```bash
pytest zefir/potential/flows/tests --cov=zefir.potential.complex --cov-report=html
```

### Run specific test file
```bash
pytest zefir/potential/flows/tests/test_uniform.py -v
```

### Run specific test
```bash
pytest zefir/potential/flows/tests/test_uniform.py::TestUniformFlow::test_creation -v
```

## Test Structure

- `test_base.py` - Tests for base classes (ComplexPotential, FlowMetadata)
- `test_uniform.py` - Tests for UniformFlow
- `test_source.py` - Tests for SingularSourceFlow
- `test_doublet.py` - Tests for DoubletFlow
- `test_vortex.py` - Tests for SingularVortexFlow
- `test_power.py` - Tests for PowerFlow
- `test_superposition.py` - Tests for PotentialSuperposition

## Test Coverage

All tests verify:
- ✅ Correct potential calculation
- ✅ Correct velocity calculation
- ✅ Parameter get/set operations
- ✅ Edge cases (singularities, invalid inputs)
- ✅ Derivative levels (0 and 1)

## CI/CD

Tests are automatically run on every push to the main branch via GitLab CI/CD.
See `.gitlab-ci.yml` for configuration.