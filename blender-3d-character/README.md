# Blender 3D Character

Build a 3D character in Blender from a single drawing, with the agent writing all the Blender Python.

| Skill | Use it for |
| --- | --- |
| `build-character-from-drawing` | Plan → block out → cloth → retopology → multi-angle renders → iterate, via a Blender MCP server. |
| `score-silhouette` | `scripts/silhouette_score.py`: IoU between a render and the drawing, plus a diff image of what to add or remove. |

Tools used by the workflow (install only with the user's approval): Blender MCP server, GarmentCode, QRemeshify, BlenderProc. The silhouette scorer needs only `numpy` and `Pillow`.

Based on a public creator demo of an agent building a cloaked character from a drawing (front silhouette match 0.49 → 0.92). Those numbers are the creator's; measure your own.
