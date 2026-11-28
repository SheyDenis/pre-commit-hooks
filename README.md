## pre-commit hooks

Git hooks for personal use based on https://github.com/pre-commit/pre-commit .

### Hooks

- `dev-marker-hook` - Prevent committing "dev markers".
- `symbolic-links-hook` - Prevent committing symbolic links.

### Development

The project is managed with [uv](https://docs.astral.sh/uv/). Install the dependencies with `uv sync`, then run the
tasks with `uv run poe <task>`:

- `check` - Run the lint, format, type and complexity checks, without changing anything.
- `fix` - Apply the lint fixes (including imports), then format.
- `lint`, `typecheck`, `complexity` - Run a single check.
- `format`, `fix-imports` - Only format, or only sort and fix the imports.
- `pre-commit` - Run all the pre-commit hooks on all files. Some hooks modify files.

Run `uv run poe` to list all the tasks.
