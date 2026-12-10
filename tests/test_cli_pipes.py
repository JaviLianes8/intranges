"""Exercise the CLI against closed streams."""

from __future__ import annotations

import errno
import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

from intranges._cli import main

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("flags", [[], ["-u"]])
@pytest.mark.parametrize(
    "arguments",
    [["--help"], ["--version"], ["expand", "--help"], ["count", "1"], ["expand", "1-10000"]],
)
def test_closed_stdout_exits_quietly(flags: list[str], arguments: list[str]) -> None:
    reader, writer = os.pipe()
    os.close(reader)
    try:
        result = subprocess.run(
            [sys.executable, "-B", *flags, "-m", "intranges._cli", *arguments],
            stdout=writer,
            stderr=subprocess.PIPE,
            cwd=ROOT,
            env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
            check=False,
            timeout=30,
        )
    finally:
        os.close(writer)
    assert (result.returncode, result.stderr) == (1, b"")


def test_closed_stdin_is_not_treated_as_closed_stdout(monkeypatch: pytest.MonkeyPatch) -> None:
    class ClosedInput(io.StringIO):
        def read(self, size: int | None = -1, /) -> str:
            raise BrokenPipeError("stdin is closed")

    output = sys.stdout
    monkeypatch.setattr("sys.stdin", ClosedInput())
    with pytest.raises(BrokenPipeError, match="stdin is closed"):
        main(["count", "-"])
    assert sys.stdout is output


def test_closed_stderr_is_not_treated_as_closed_stdout(monkeypatch: pytest.MonkeyPatch) -> None:
    class ClosedError(io.StringIO):
        def write(self, text: str, /) -> int:
            raise BrokenPipeError("stderr is closed")

    output = sys.stdout
    monkeypatch.setattr("sys.stderr", ClosedError())
    with pytest.raises(BrokenPipeError, match="stderr is closed"):
        main(["bogus"])
    assert sys.stdout is output


def test_invalid_stdout_argument_outside_a_pipe_propagates(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class InvalidOutput(io.StringIO):
        def write(self, text: str, /) -> int:
            raise OSError(errno.EINVAL, "invalid stdout argument")

    output = InvalidOutput()
    monkeypatch.setattr("sys.stdout", output)
    with pytest.raises(OSError, match="invalid stdout argument"):
        main(["count", "1"])
    assert sys.stdout is output
