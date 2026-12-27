"""j0hnth3revel4t0r's expandable ComfyUI node pack.

Add node implementations under ``nodes/`` and register them in
``nodes/__init__.py``. ComfyUI discovers nodes through the mappings exported
from this module.

Author: j0hnth3revel4t0r
"""

from .nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__author__ = "j0hnth3revel4t0r"
__version__ = "1.0.0"

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
]
