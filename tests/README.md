# Testing Guide

## Running Tests

### Install test dependencies
```bash
pip install pytest pytest-cov
```

### Run all tests
```bash
pytest tests/
```

### Run with coverage
```bash
pytest --cov=. --cov-report=html tests/
```

### Run specific test file
```bash
pytest tests/test_utils.py -v
```

## Test Structure

- `test_utils.py` - Tests for utility functions
- More test files to be added as features expand

## Coverage Goals

- Minimum 80% code coverage
- Critical calculation functions: 100% coverage
- Input validation: 100% coverage

## Writing Tests

Follow pytest conventions:
- Test files: `test_*.py`
- Test functions: `test_*`
- Use descriptive names
- Include docstrings
- Test edge cases

## CI/CD Integration

Tests run automatically on:
- Every push to main branch
- Every pull request
- Manual workflow dispatch