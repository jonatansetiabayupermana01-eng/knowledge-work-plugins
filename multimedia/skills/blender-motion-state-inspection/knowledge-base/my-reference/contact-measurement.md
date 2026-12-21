# Measuring foot contact

Read when checking foot contact, sliding or ground penetration.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Measure the sole, not the foot bone

**Type:** example

**Rule:** A foot bone moves during a heel-to-toe roll, so check the planted sole vertices of the evaluated mesh before calling it sliding. Measure relative to the support when the ground moves, and as signed distance along the unit normal on a tilted plane. Report units and the tolerance used. This samples a bone head in world space and restores the frame:

```python
import bpy

scene = bpy.context.scene
rig = bpy.data.objects["Armature"]
if rig.type != "ARMATURE" or "foot.L" not in rig.pose.bones:
    raise ValueError("Select an armature and a valid foot bone")
original = scene.frame_current, scene.frame_subframe
try:
    for frame in (1, 8, 16):
        scene.frame_set(frame)
        obj = rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
        head = obj.matrix_world @ obj.pose.bones["foot.L"].head
        print(frame, tuple(round(v, 5) for v in head))
finally:
    scene.frame_set(original[0], subframe=original[1])
```

**Reason:** SKILL.md > Inspection Workflow compares foot world positions across planted frames, which flags a normal roll as sliding.

**Trigger case:** none yet.

**Evidence:** none yet.
