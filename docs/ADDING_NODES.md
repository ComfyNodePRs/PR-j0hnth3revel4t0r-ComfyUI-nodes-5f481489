# Adding nodes to this pack

The pack has one ComfyUI entry point (`../__init__.py`) and one central node registry (`../nodes/__init__.py`). Each node should live in its own module, grouped by function.

Example for a future node named `ExampleUtility`:

1. Create `nodes/utilities/example_utility.py` and implement the node class.
2. Export it from `nodes/utilities/__init__.py`.
3. Import it in `nodes/__init__.py`.
4. Add a stable mapping key and display label to the two mapping dictionaries.
5. Restart ComfyUI and test the node in a new workflow.

Keep mapping keys stable once workflows use them. Additive additions should normally be a MINOR version bump (for example `1.0.0` to `1.1.0`); bug fixes should be PATCH bumps.
