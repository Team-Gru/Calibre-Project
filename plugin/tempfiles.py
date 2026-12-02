"""Temporary-file helpers that avoid Calibre 9 safe-atexit IPC cleanup."""

import atexit
import os
import tempfile


def _remove_temp_file(path):
    """Best-effort cleanup for paths created by this module."""
    try:
        os.unlink(path)
    except OSError:
        pass


def create_temp_file_path(suffix=""):
    """Create a temporary path, closing its descriptor immediately.

    Calibre 9 temporary-file cleanup can raise BrokenPipeError during shutdown
    in some environments. The plugin only needs a filesystem path, so close
    the descriptor here and let the caller write to the path. Register ordinary
    interpreter-shutdown cleanup so returned paths do not accumulate in temp.
    """
    fd, path = tempfile.mkstemp(suffix=suffix)
    try:
        os.close(fd)
    except Exception:
        try:
            os.unlink(path)
        except OSError:
            pass
        raise
    atexit.register(_remove_temp_file, path)
    return path
