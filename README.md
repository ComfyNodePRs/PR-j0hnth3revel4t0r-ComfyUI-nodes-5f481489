# j0hnth3revel4t0r ComfyUI Nodes

**Author:** `j0hnth3revel4t0r`  
**Pack / Registry ID:** `j0hnth3revel4t0r-nodes`  
**Version:** `1.0.0`

An expandable ComfyUI custom-node pack. This repository is intended to hold multiple related utility nodes under one stable installation, rather than creating a separate custom-node repository for every node.

## Included nodes

### Cleanup RIFE Temp Tensors

Deletes regular files matching:

```text
%LOCALAPPDATA%\\Temp\\comfy-rife-*.tensor
```

The node:

- Only checks the current user's Windows Temp directory (not subdirectories).
- Only removes files matching `comfy-rife-*.tensor`.
- Does not follow or delete symbolic links.
- Passes the input `IMAGE` batch through unchanged.
- Uses `IS_CHANGED` to force cleanup to execute on each workflow run, including when upstream image outputs are cached.

Place it after the RIFE interpolation node and before the next consumer (for example Video Combine or Save Image).

## Installation

### Manual installation

1. Open a terminal in `ComfyUI/custom_nodes/`.
2. Run `git clone https://github.com/Scout064/j0hnth3revel4t0r-ComfyUI-nodes.git`.
3. Confirm the resulting path is `ComfyUI/custom_nodes/j0hnth3revel4t0r-ComfyUI-nodes/`.
4. Restart ComfyUI.
5. Find **Cleanup RIFE Temp Tensors** under `utils/cleanup`.

### ComfyUI-Manager

For Manager-managed updates, install this pack through a supported Manager source (the Comfy Registry, or a Git repository installation where supported by your Manager version). A ZIP extracted manually does not contain Git history or Manager's `.tracking` install metadata, so current Manager versions may report it as an invalid/unmanaged installation. Do not add a fabricated `.tracking` file to work around that warning.

## Adding more nodes later

Keep the pack identity and installation folder stable. Add node implementations to a category folder under `nodes/`, then register each class in `nodes/__init__.py`.

Suggested layout:

```text
j0hnth3revel4t0r-ComfyUI-nodes/
├── __init__.py                 # ComfyUI entry point
├── pyproject.toml              # one stable pack / Registry identity
├── nodes/
│   ├── __init__.py             # central node mappings
│   ├── cleanup/
│   │   ├── __init__.py
│   │   └── rife_temp_tensors.py
│   ├── image/                  # future image nodes
│   ├── video/                  # future video nodes
│   └── utilities/              # future general utility nodes
├── docs/
└── templates/
```

For each new node:

1. Create a Python module under the appropriate category in `nodes/`.
2. Import the class in `nodes/__init__.py`.
3. Add a unique, permanent class key to `NODE_CLASS_MAPPINGS`.
4. Add the user-facing label to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Update this README and `CHANGELOG.md`.

Do not change existing node mapping keys after users have saved workflows using them. Add new nodes with new keys instead.

## Dependencies

No additional Python packages are required.

## Comfy Registry publishing

The package metadata is configured for the supplied publisher and this GitHub repository:

- **Publisher ID:** `j0hnth3revel4t0r`
- **Registry package ID:** `j0hnth3revel4t0r-nodes`
- **Repository:** https://github.com/Scout064/j0hnth3revel4t0r-ComfyUI-nodes

The package has not yet been published. After the repository is pushed, publish it through GitHub Actions:

1. Create a Registry API key for the `j0hnth3revel4t0r` publisher in the Comfy Registry.
2. Add it to this GitHub repository as an Actions secret named `REGISTRY_ACCESS_TOKEN`.
3. Open **Actions → Publish to Comfy Registry → Run workflow**.

After the first successful publication, users can install the pack with `comfy node install j0hnth3revel4t0r-nodes`. Increment `version` in `pyproject.toml` for each subsequent release. The workflow is manual-triggered so the initial repository commit does not fail before the Registry secret is configured.
