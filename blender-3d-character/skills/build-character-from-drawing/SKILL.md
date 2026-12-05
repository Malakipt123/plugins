---
name: build-character-from-drawing
description: >-
  Use when the user wants a 3D character, creature or costumed figure made in
  Blender from a sketch, concept art or single reference image, or asks to
  drive Blender from the agent (Blender MCP). Plans the build, writes Blender
  Python step by step, adds cloth, cleans topology, renders several angles and
  iterates until the silhouette score against the drawing is high enough.
---

# Build Character From Drawing

The agent writes Blender Python; nothing is sculpted by hand. Loop: **block out → render → score → fix**, until the front silhouette matches the drawing.

## Tools (all open source; ask before installing any)

| Tool | Role |
| --- | --- |
| Blender MCP server (`blender-mcp`, Blender add-on + MCP server) | Lets the agent create objects and materials, run Python, render, export and save inside a running Blender |
| GarmentCode | Sewing patterns written in Python; a simulator drapes them so robes and capes hang like cloth |
| QRemeshify | Clean quad retopology inside Blender |
| BlenderProc | Scripted renders from any camera angle |
| `score-silhouette` (this plugin) | Scores the render against the drawing (the source workflow used OpenCV for this) |

Blender runs on the user's computer, not in a cloud container. Check that Blender is running with the MCP add-on connected before starting; if it is not, give the user the setup steps and stop.

## Workflow

1. **Read the drawing.** List body proportions in head-heights, pose, clothing layers, props, and which views exist (front, side). Ask for a side view if the drawing is ambiguous.
2. **Plan** the parts as named collections: `body`, `head`, `clothing`, `props`. Agree the plan with the user before writing code.
3. **Block out** with primitives and modifiers (Subdivision, Mirror, Skin, Solidify), one part per Python call. Keep every script in a file (`build/01_body.py`, …) so the build can be rerun from scratch.
4. **Clothing.** Simple capes/robes: a Blender cloth simulation on a pinned mesh. Fitted garments: GarmentCode pattern → drape → import.
5. **Topology.** Apply modifiers, run QRemeshify on organic parts, check for non-manifold geometry.
6. **Render views.** Orthographic front and side cameras matching the drawing, transparent background, plus a 3/4 view for the user (BlenderProc or a plain Python loop over cameras).
7. **Score** front (and side, if drawn) with `score-silhouette`. Fix the biggest red/blue region, re-render, re-score. Stop at IoU ≥ 0.90 or when the user is happy; show the score history.
8. **Materials and export.** Simple PBR materials, then save `.blend` and export `.glb`/`.fbx` as asked.

## Rules

- One small step per Blender call; read Blender's reply (errors, object names) before the next step.
- Never delete or overwrite the user's existing scene objects or files without asking; work in a new `.blend` or collection.
- Don't claim a time or score before you have measured it. Report real numbers from this build.
- Respect the drawing's artist: use only drawings the user has rights to.
