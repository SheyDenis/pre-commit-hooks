"""Git helpers."""

import shlex
from typing import cast

from personal_pre_commit_hooks.utilities.models import CmdOutput
from personal_pre_commit_hooks.utilities.proc import run_cmd, wait_to_finish


def get_staged_files() -> list[str]:
    """Get the names of the staged files."""
    proc = run_cmd('git diff --cached --name-only', dry_run=False)
    cmd_output: CmdOutput = wait_to_finish(proc)

    if cmd_output.rc != 0:
        raise RuntimeError('Something went wrong', (cmd_output.rc, cmd_output.stdout, cmd_output.stderr))

    return cast(str, cmd_output.stdout).split('\n')


def get_index_mode(file_name: str) -> str | None:
    """Get the mode of a file in the git index, or None if it is not in the index."""
    # Literal pathspecs, so characters such as `*` in the name are not treated as patterns.
    proc = run_cmd(shlex.join(['git', '--literal-pathspecs', 'ls-files', '--stage', '-z', '--', file_name]), dry_run=False)
    cmd_output: CmdOutput = wait_to_finish(proc)

    if cmd_output.rc != 0:
        raise RuntimeError('Something went wrong', (cmd_output.rc, cmd_output.stdout, cmd_output.stderr))

    # Each entry is `<mode> <object> <stage>\t<name>`. A directory name also matches the files under it, so compare the names.
    for entry in cast(str, cmd_output.stdout).split('\0'):
        info, _, name = entry.partition('\t')
        if name == file_name:
            return info.split(' ')[0]
    return None


def get_staged_diff(staged_file: str) -> list[str]:
    """Get the lines of the staged diff of a file."""
    proc = run_cmd(f'git diff --cached "{staged_file}"', dry_run=False)
    cmd_output: CmdOutput = wait_to_finish(proc)

    if cmd_output.rc != 0:
        raise RuntimeError('Something went wrong', (cmd_output.rc, cmd_output.stdout, cmd_output.stderr))

    return cast(str, cmd_output.stdout).split('\n')
