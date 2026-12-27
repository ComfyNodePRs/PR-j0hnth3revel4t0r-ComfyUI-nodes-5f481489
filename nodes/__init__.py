"""Central registry for every node included in this node pack.

When adding a node:
1. Implement it in a suitable category subpackage under ``nodes/``.
2. Import its class here.
3. Add a stable key to NODE_CLASS_MAPPINGS.
4. Add a readable label to NODE_DISPLAY_NAME_MAPPINGS.
"""

from .cleanup import CleanupRifeTempTensors

NODE_CLASS_MAPPINGS = {
    "CleanupRifeTempTensors": CleanupRifeTempTensors,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CleanupRifeTempTensors": "Cleanup RIFE Temp Tensors",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
