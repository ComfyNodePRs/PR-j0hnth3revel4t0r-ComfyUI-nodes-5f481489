"""Remove stale RIFE tensor files from the current user's Windows Temp folder."""

from __future__ import annotations

import logging
import os
import uuid
from pathlib import Path
from typing import Any

_LOGGER = logging.getLogger("j0hnth3revel4t0r-nodes.cleanup.rife")


class CleanupRifeTempTensors:
    """Delete ``comfy-rife-*.tensor`` files and pass the image batch through."""

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"images": ("IMAGE",)}}

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("images",)
    FUNCTION = "cleanup_and_forward"
    CATEGORY = "utils/cleanup"

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        # A fresh value prevents ComfyUI's execution cache from skipping cleanup.
        return uuid.uuid4().hex

    def cleanup_and_forward(self, images: Any):
        # LOCALAPPDATA normally resolves to C:\\Users\\<user>\\AppData\\Local.
        local_app_data = os.environ.get("LOCALAPPDATA")
        if local_app_data:
            temp_dir = Path(local_app_data) / "Temp"
        else:
            temp_dir = Path.home() / "AppData" / "Local" / "Temp"

        if not temp_dir.is_dir():
            _LOGGER.warning("Temp directory does not exist: %s", temp_dir)
            return (images,)

        deleted = 0
        failed = 0

        # Deliberately non-recursive and restricted to the exact RIFE pattern.
        for file_path in temp_dir.glob("comfy-rife-*.tensor"):
            try:
                if file_path.is_file() and not file_path.is_symlink():
                    file_path.unlink()
                    deleted += 1
            except OSError:
                failed += 1
                _LOGGER.exception("Could not delete RIFE temp file: %s", file_path)

        _LOGGER.info(
            "RIFE temp cleanup complete: deleted %d file(s), failed %d, directory=%s",
            deleted,
            failed,
            temp_dir,
        )
        print(
            f"[j0hnth3revel4t0r Nodes] RIFE cleanup deleted {deleted} file(s)"
            + (f"; {failed} could not be deleted" if failed else "")
        )

        # Return the original IMAGE object without copying or modifying it.
        return (images,)
