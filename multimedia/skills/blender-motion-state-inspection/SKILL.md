---
name: blender-motion-state-inspection
description: Inspect an existing Blender rig or animation for foot sliding, retargeting errors, orientation, clipping or scale drift using evaluated scene data and frame evidence. Use for motion diagnosis before repair.
---

# Inspect motion in Blender

Work on a copy. Keep automatic execution of embedded scripts disabled for unfamiliar files. Record any disabled drivers that could affect the result. Preserve the original rig, rest pose and skin weights. If only images are available, identify visible symptoms and state which geometric measurements remain unavailable.

## Establish a baseline

Record scene units, frame rate, camera, animated meshes, helper objects, modifiers, armature hierarchy, constraints and action range. Confirm the rig's forward and up directions from the pelvis, torso and feet. Compare rest pose and evaluated bounds before attributing a defect to retargeting.

Select the start, middle, extremes, contacts, turns and landings. Increase sampling around suspected faults. Compare the same landmarks in a common coordinate system and inspect at least two camera angles when possible.

## Sample a bone in Blender Python

Use the verified armature name, bone and actual frames. This example reports the selected bone’s head in world-space scene units and restores the initial frame and subframe. Convert to physical units only when scale is known. Run it only in an appropriate Blender environment.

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

A foot bone can move during a heel-to-toe roll. Check the actual planted sole vertices in the evaluated mesh before concluding that the foot slides. For moving ground, express positions relative to the support. For a tilted plane, measure signed distance along its unit normal. Compare change in tangential location across planted frames and report units and chosen tolerance.

| Frame interval | Rig and landmark | Measured evidence | Interpretation | Next check |
|---|---|---|---|---|
| Start and end of contact | Sole or toe | Clearance and tangential displacement | Confirmed issue or hypothesis | Floor motion, IK target or rest axes |

For unexpected facing, compare heading, intended travel and root displacement. For twisted limbs, check bone roll and parent axes separately. Report the smallest justified correction and the frames to recheck. Apply edits only when requested.
