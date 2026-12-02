"""Temporary-file helpers that avoid Calibre 9 safe-atexit IPC cleanup."""

import os
import tempfile


def create_temp_file_path(suffix=""):
    """Create a temporary file path and close its descriptor immediately.

    Calibre 9 temporary-file cleanup can raise BrokenPipeError during
    shutdown in some environments. The plugin only needs a filesystem path,
    so close the descriptor here and let the caller write to the path.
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
    return path
