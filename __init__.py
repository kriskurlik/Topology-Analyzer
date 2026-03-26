bl_info = {
    "name": "Topology Analyzer",
    "author": "Kristina Goncharova",
    "version": (2, 1, 1),
    "blender": (4, 3, 2),
    "location": "View3D > Sidebar > Topology",
    "description": "Topology analysis tool for game-ready 3D assets",
    "category": "Mesh",
}

import bpy
from bpy.props import IntProperty, BoolProperty, StringProperty, FloatProperty

from . import ui
from . import operators


classes = (
    operators.TOPOLOGY_OT_analyze,
    operators.TOPOLOGY_OT_fix_duplicate_vertices,
    operators.TOPOLOGY_OT_fix_inverted_normals,
    ui.VIEW3D_PT_topology_analyzer,
)


def register_properties():
    bpy.types.Scene.ta_last_object = StringProperty(
        name="Last analyzed object",
        default="None"
    )

    bpy.types.Scene.ta_check_ngons = BoolProperty(
        name="Check N-gons",
        default=True
    )
    bpy.types.Scene.ta_check_inverted_normals = BoolProperty(
        name="Check Inverted Normals",
        default=True
    )
    bpy.types.Scene.ta_check_duplicate_vertices = BoolProperty(
        name="Check Duplicate Vertices",
        default=True
    )
    bpy.types.Scene.ta_check_non_manifold = BoolProperty(
        name="Check Non-Manifold",
        default=True
    )
    bpy.types.Scene.ta_check_self_intersections = BoolProperty(
        name="Check Self Intersections",
        default=True
    )
    bpy.types.Scene.ta_duplicate_threshold = FloatProperty(
        name="Duplicate Threshold",
        description="Distance threshold for detecting duplicate vertices",
        default=0.0001,
        min=0.0,
        precision=6
    )
    bpy.types.Scene.ta_show_settings = BoolProperty(
        name="Settings",
        default=False
    )

    bpy.types.Scene.ta_show_autofix = BoolProperty(
        name="Auto Fix",
        default=False
    )

    bpy.types.Scene.ta_ngons = IntProperty(name="N-gons", default=-1)
    bpy.types.Scene.ta_inverted_normals = IntProperty(name="Inverted Normals", default=-1)
    bpy.types.Scene.ta_duplicate_vertices = IntProperty(name="Duplicate Vertices", default=-1)
    bpy.types.Scene.ta_non_manifold = IntProperty(name="Non-Manifold Elements", default=-1)
    bpy.types.Scene.ta_self_intersections = IntProperty(name="Self Intersections", default=-1)


def unregister_properties():
    del bpy.types.Scene.ta_last_object

    del bpy.types.Scene.ta_check_ngons
    del bpy.types.Scene.ta_check_inverted_normals
    del bpy.types.Scene.ta_check_duplicate_vertices
    del bpy.types.Scene.ta_check_non_manifold
    del bpy.types.Scene.ta_check_self_intersections

    del bpy.types.Scene.ta_ngons
    del bpy.types.Scene.ta_inverted_normals
    del bpy.types.Scene.ta_duplicate_vertices
    del bpy.types.Scene.ta_non_manifold
    del bpy.types.Scene.ta_self_intersections
    del bpy.types.Scene.ta_duplicate_threshold
    del bpy.types.Scene.ta_show_settings
    del bpy.types.Scene.ta_show_autofix


def register():
    register_properties()

    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    unregister_properties()


if __name__ == "__main__":
    register()