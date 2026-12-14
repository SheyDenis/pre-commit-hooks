"""Command line argument parsing."""

import re
from argparse import ArgumentParser, ArgumentTypeError
from pathlib import PurePosixPath

from personal_pre_commit_hooks.utilities.constants import LOGGER_DEBUG_ARG


def parse_exclude(value: str) -> tuple[PurePosixPath, re.Pattern[str]]:
    """Parse an exclude value into a path and a regex. A value which is not a valid regex is only used as a path."""
    # An empty path is the repository root, so it would exclude everything.
    if not value:
        raise ArgumentTypeError('must not be empty')
    try:
        regex = re.compile(value)
    except re.error:
        regex = re.compile(re.escape(value))
    return PurePosixPath(value), regex


def is_excluded(filename: str, excludes: list[tuple[PurePosixPath, re.Pattern[str]]]) -> bool:
    """Check whether a file is excluded: by its path, by a directory containing it, or by a regex matching its whole path."""
    path = PurePosixPath(filename)
    paths = (path, *path.parents)
    return any(exclude_path in paths or regex.fullmatch(filename) for exclude_path, regex in excludes)


def get_base_parser(**kwargs) -> ArgumentParser:
    """Get the base parser with the common arguments."""
    parser = ArgumentParser(**kwargs)

    parser.add_argument('filenames', nargs='*', help='Filenames to check')
    parser.add_argument(LOGGER_DEBUG_ARG, action='store_true', help='Set logger to debug level')
    parser.add_argument('--quiet', action='store_true', help='Only output if a hook failed or not without detailed output')

    parser.add_argument(
        '--exclude',
        action='append',
        default=[],
        type=parse_exclude,
        dest='excludes',
        metavar='PATTERN',
        help='File, directory or regex to not check, relative to the repository root. Can be repeated',
    )

    dry_run_group = parser.add_mutually_exclusive_group()
    dry_run_group.add_argument('--dry-run', action='store_true', dest='dry_run', default=True)
    dry_run_group.add_argument('--no-dry-run', action='store_false', dest='dry_run')

    return parser
