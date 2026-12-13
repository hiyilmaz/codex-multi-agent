#!/usr/bin/env python3
"""Serialize create-only CMA publication into a runtime home."""

import fcntl
import os
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
# Reuse the existing descriptor-based, create-only publication and rollback.
io = runpy.run_path(str(ROOT / "bin/grok-native-activate"), run_name="cma_publish")


def activate(home, install_assets):
    runtime = io["normalize_path"](home)
    if ".." in runtime.parts:
        raise ValueError("parent traversal in runtime home")
    io["validate_path"](runtime, directory=True)
    # Two installers can discover the same missing home at the same instant.
    # Create one component at a time and reopen concurrently created components
    # through the descriptor-based directory walker.
    missing = []
    current = runtime
    while not current.exists():
        missing.append(current)
        current = current.parent
    for directory in reversed(missing):
        parent, _ = io["open_directory"](directory.parent, create=False)
        try:
            try:
                os.mkdir(directory.name, 0o700, dir_fd=parent)
            except FileExistsError:
                pass
        finally:
            os.close(parent)
    directory_fd, _ = io["open_directory"](runtime, create=False)
    try:
        fcntl.flock(directory_fd, fcntl.LOCK_EX)
        install_assets(runtime)
    finally:
        os.close(directory_fd)
