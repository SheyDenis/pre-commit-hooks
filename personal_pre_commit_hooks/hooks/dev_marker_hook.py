"""Hook preventing dev markers from being committed."""

import pathlib
import re
import sys
from argparse import Namespace
from typing import Final

from personal_pre_commit_hooks.utilities.argparse import get_base_parser, is_excluded
from personal_pre_commit_hooks.utilities.git import get_staged_diff, get_staged_files
from personal_pre_commit_hooks.utilities.models import FileCheckResult
from personal_pre_commit_hooks.utilities.output_utils import output_hook_error

HOOK_NAME: Final[str] = 'dev-marker'

DEV_MARKER_EXPRS: Final[dict[bool, tuple[re.Pattern, ...]]] = {
    False: (re.compile(r'^.*([^\s]+ DEV MARKER.*$)'),),
    True: (re.compile(r'^\+.*([^\s]+ DEV MARKER.*$)'),),
}


def parse_arguments() -> Namespace:
    """Parse the command line arguments."""
    base_parse = get_base_parser()
    return base_parse.parse_args()


def check_containing_dev_marker(filename: str, check_staged: bool = True) -> FileCheckResult:
    """Check a file, or only its staged added lines, for dev markers."""
    dev_marker_lines: list[str] = []
    res: bool = False

    lines_to_check: list[str]
    if not check_staged:
        with pathlib.Path(filename).open('r', encoding='utf8') as fh:
            lines_to_check = fh.readlines()
    else:
        lines_to_check = get_staged_diff(filename)

    for line in lines_to_check:
        for ptrn in DEV_MARKER_EXPRS[check_staged]:
            match_res = re.match(ptrn, line)
            if match_res is not None:
                dev_marker_lines.append(match_res.group(0))
                res = True
                break

    return FileCheckResult(
        file_name=filename, failed=res, cmd='-', hook_output=f'Found [{len(dev_marker_lines)}] dev markers in file [{filename}]'
    )


def main() -> int:
    """Run the hook on the given files."""
    args: Namespace = parse_arguments()

    rc: int = 0
    staged_files = get_staged_files()
    for staged_file in args.filenames:
        if is_excluded(staged_file, args.excludes):
            continue
        staged: bool = staged_file in staged_files  # If hook is running on all files and not as a pre-commit.
        res: FileCheckResult = check_containing_dev_marker(staged_file, staged)
        if not res.failed:
            continue
        rc = 1
        output_hook_error(hook_name=HOOK_NAME, hook_result=res, hook_args=args)

    return rc


if __name__ == '__main__':
    sys.exit(main())
