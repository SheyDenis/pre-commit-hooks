"""Hook preventing symbolic links from being committed."""

import pathlib
import sys
from argparse import Namespace
from typing import Final

from personal_pre_commit_hooks.utilities.argparse import get_base_parser, is_excluded
from personal_pre_commit_hooks.utilities.git import get_index_mode
from personal_pre_commit_hooks.utilities.models import FileCheckResult
from personal_pre_commit_hooks.utilities.output_utils import output_hook_error

HOOK_NAME: Final[str] = 'symbolic-links'
GIT_SYMLINK_MODE: Final[str] = '120000'


def parse_arguments() -> Namespace:
    """Parse the command line arguments."""
    base_parse = get_base_parser()
    base_parse.add_argument(
        '--required-symlink',
        action='append',
        default=[],
        type=pathlib.Path,
        dest='required_symlinks',
        metavar='PATH',
        help='Path, relative to the repository root, that must be a symbolic link. Can be repeated',
    )
    return base_parse.parse_args()


def check_symbolic_link(filename: str) -> FileCheckResult:
    """Check whether a file is a symbolic link."""
    path = pathlib.Path(filename)
    if not path.is_symlink():
        return FileCheckResult(file_name=filename, failed=False, cmd='-')

    return FileCheckResult(
        file_name=filename, failed=True, cmd='-', hook_output=f'File [{filename}] is a symbolic link to [{path.readlink()}]'
    )


def get_required_symlink_error(path: pathlib.Path) -> str | None:
    """Get why a path is not a symbolic link, both on disk and in the git index, or None if it is one."""
    if not path.is_symlink():
        return 'is not a symbolic link' if path.exists() else 'does not exist'

    index_mode: str | None = get_index_mode(path.as_posix())
    if index_mode is None:
        return 'is not in the git index'
    if index_mode != GIT_SYMLINK_MODE:
        return 'is not a symbolic link in the git index'
    return None


def check_required_symlink(path: pathlib.Path) -> FileCheckResult:
    """Check that a file which must be a symbolic link is one. Its target is not checked."""
    reason: str | None = get_required_symlink_error(path)
    if reason is None:
        return FileCheckResult(file_name=str(path), failed=False, cmd='-')

    return FileCheckResult(file_name=str(path), failed=True, cmd='-', hook_output=f'File [{path}] must be a symbolic link, but {reason}')


def main() -> int:
    """Run the hook on the given files."""
    args: Namespace = parse_arguments()

    # Required symlinks are checked even if not passed as filenames, as they may have been deleted or replaced by regular files.
    required_symlinks: dict[pathlib.Path, None] = dict.fromkeys(args.required_symlinks)
    results: list[FileCheckResult] = [check_required_symlink(path) for path in required_symlinks]
    results += [
        check_symbolic_link(filename)
        for filename in args.filenames
        if pathlib.Path(filename) not in required_symlinks and not is_excluded(filename, args.excludes)
    ]

    rc: int = 0
    for res in results:
        if not res.failed:
            continue
        rc = 1
        output_hook_error(hook_name=HOOK_NAME, hook_result=res, hook_args=args)

    return rc


if __name__ == '__main__':
    sys.exit(main())
