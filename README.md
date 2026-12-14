## pre-commit hooks

Git hooks for personal use based on https://github.com/pre-commit/pre-commit .

### Hooks

Both hooks accept:

- `--exclude=PATTERN` - Optional, can be repeated. Files not to check. `PATTERN` is relative to the repository root, and
  is a file, a directory (everything under it is excluded), or a
  [Python regex](https://docs.python.org/3/library/re.html#regular-expression-syntax) which must match the whole path of a
  file.

  ```yaml
  - id: dev-marker-hook
    args: [ --exclude=path/to/file, --exclude=path/to/directory, '--exclude=.*\.md' ]
  ```

- `dev-marker-hook` - Prevent committing "dev markers".
- `symbolic-links-hook` - Prevent committing symbolic links.
    - `--required-symlink=PATH` - Optional, can be repeated. `PATH`, relative to the repository root, must be a symbolic
      link, both on disk and in the git index: the hook allows it, and fails if it is missing or not a symbolic link. Its
      target is not checked. `--exclude` does not apply to it.

      ```yaml
      - id: symbolic-links-hook
        args: [ --required-symlink=path/to/first_link, --required-symlink=path/to/second_link ]
      ```

### Development

The project is managed with [uv](https://docs.astral.sh/uv/). Install the dependencies with `uv sync`, then run the
tasks with `uv run poe <task>`:

- `check` - Run the lint, format, type and complexity checks, without changing anything.
- `fix` - Apply the lint fixes (including imports), then format.
- `lint`, `typecheck`, `complexity` - Run a single check.
- `format`, `fix-imports` - Only format, or only sort and fix the imports.
- `pre-commit` - Run all the pre-commit hooks on all files. Some hooks modify files.

Run `uv run poe` to list all the tasks.
