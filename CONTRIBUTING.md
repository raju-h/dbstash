# Contributing to dbstash

Thank you for your interest in contributing to dbstash.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/dbstash.git
   cd dbstash
   ```
3. Create a feature branch:
   ```bash
   git checkout -b feat/your-feature
   ```
4. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```

## Development

### Running Tests

```bash
pytest
pytest --cov=src/dbstash --cov-report=term-missing
```

### Linting and Formatting

```bash
ruff check src/ tests/
ruff format src/ tests/
```

### Type Checking

```bash
mypy src/
```

## Commit Messages

Use conventional commit format:

```
<type>: <short description>
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`

Examples:
- `feat: add dbstash diff command`
- `fix: handle WAL mode during snapshot`
- `docs: add Django quickstart guide`
- `test: add StashService restore tests`

## Pull Request Process

1. Ensure all tests pass and linting is clean
2. Update documentation if your change affects user-facing behavior
3. Add tests for new functionality
4. Keep PRs focused on a single change
5. Reference any related issues in the PR description

## Code of Conduct

Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.
