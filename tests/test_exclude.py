"""Tests for the exclude option."""

import pytest

from personal_pre_commit_hooks.utilities.argparse import get_base_parser, is_excluded


@pytest.mark.parametrize(
    ('exclude', 'filename', 'expected'),
    [
        ('src/a.py', 'src/a.py', True),
        ('src/a.py', 'lib/src/a.py', False),
        ('src', 'src/sub/a.py', True),
        ('./src/', 'src/a.py', True),
        ('src', 'src_old/a.py', False),
        (r'.*\.md', 'docs/a.md', True),
        (r'.*\.md', 'docs/a.mdx', False),
        ('app/[id]', 'app/[id]/page.py', True),
        ('a(b', 'a(b/c.py', True),
        ('a(b', 'other.py', False),
    ],
)
def test_is_excluded(exclude: str, filename: str, expected: bool) -> None:
    """Files are excluded by path, directory or regex."""
    args = get_base_parser().parse_args([f'--exclude={exclude}'])
    assert is_excluded(filename, args.excludes) is expected


def test_empty_exclude_is_rejected() -> None:
    """An empty value would exclude everything."""
    with pytest.raises(SystemExit):
        get_base_parser().parse_args(['--exclude='])
