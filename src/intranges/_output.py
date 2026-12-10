"""Write CLI stdout without a traceback when its pipe is closed."""

from __future__ import annotations

import errno
import os
import stat
import sys


class ClosedStdout(Exception):
    pass


def _windows_pipe(error: OSError) -> bool:
    # The Windows C runtime can report EINVAL after a pipe reader closes.
    if sys.platform != "win32" or error.errno != errno.EINVAL:
        return False
    try:
        return stat.S_ISFIFO(os.fstat(sys.stdout.fileno()).st_mode)
    except (OSError, ValueError):
        return False


def write_stdout(text: str | None = None) -> None:
    try:
        if text is None:
            sys.stdout.flush()
        else:
            sys.stdout.write(text)
    except OSError as error:
        if isinstance(error, BrokenPipeError) or _windows_pipe(error):
            raise ClosedStdout from None
        raise
