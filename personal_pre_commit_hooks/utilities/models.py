"""Data models."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CmdOutput:
    """Command output data class."""

    rc: int
    stdout: str | None = None
    stderr: str | None = None


@dataclass(frozen=True)
class FileCheckResult:
    """Result class for file check."""

    file_name: str
    failed: bool
    cmd: str | list[str]
    hook_output: str | list[str] | None = None
