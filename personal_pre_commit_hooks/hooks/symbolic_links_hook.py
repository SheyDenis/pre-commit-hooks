"""Hook preventing symbolic links from being committed."""

import pathlib
import sys
from argparse import Namespace
from typing import Final

from personal_pre_commit_hooks.utilities.argparse import get_base_parser
from personal_pre_commit_hooks.utilities.models import FileCheckResult
from personal_pre_commit_hooks.utilities.output_utils import output_hook_error

HOOK_NAME: Final[str] = 'symbolic-links'


def parse_arguments() -> Namespace:
    """Parse the command line arguments."""
    base_parse = get_base_parser()
    return base_parse.parse_args()


def check_symbolic_link(filename: str) -> FileCheckResult:
    """Check whether a file is a symbolic link."""
    path = pathlib.Path(filename)
    if not path.is_symlink():
        return FileCheckResult(file_name=filename, failed=False, cmd='-')

    return FileCheckResult(
        file_name=filename, failed=True, cmd='-', hook_output=f'File [{filename}] is a symbolic link to [{path.readlink()}]'
    )


def main() -> int:
    """Run the hook on the given files."""
    args: Namespace = parse_arguments()

    rc: int = 0
    for filename in args.filenames:
        res: FileCheckResult = check_symbolic_link(filename)
        if not res.failed:
            continue
        rc = 1
        output_hook_error(hook_name=HOOK_NAME, hook_result=res, hook_args=args)

    return rc


if __name__ == '__main__':
    sys.exit(main())
