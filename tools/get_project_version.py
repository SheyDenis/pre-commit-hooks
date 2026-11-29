"""Print the project version from pyproject.toml."""

import tomllib
from pathlib import Path
from typing import Any


def get_project_root() -> Path:
    """Get the root directory of the project."""
    return Path(__file__).resolve().parent.parent


def print_project_version() -> None:
    """Print the project version."""
    project_root = get_project_root()
    data: dict[str, Any]
    with (project_root / 'pyproject.toml').open('rb') as fh:
        data = tomllib.load(fh)
    print(data['project']['version'])


if __name__ == '__main__':
    print_project_version()
