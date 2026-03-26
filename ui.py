import bpy


class VIEW3D_PT_topology_analyzer(bpy.types.Panel):
    bl_label = "Topology Analyzer"
    bl_idname = "VIEW3D_PT_topology_analyzer"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Topology"

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.label(text="Works in Edit Mode only")
        layout.label(text=f"Last analyzed: {scene.ta_last_object}")

        layout.separator()
        layout.label(text="Checks:")

        box_checks = layout.box()
        box_checks.prop(scene, "ta_check_ngons")
        box_checks.prop(scene, "ta_check_inverted_normals")
        box_checks.prop(scene, "ta_check_duplicate_vertices")
        box_checks.prop(scene, "ta_check_non_manifold")
        box_checks.prop(scene, "ta_check_self_intersections")

        layout.separator()
        layout.operator("topology.analyze", text="Analyze Mesh")

        layout.separator()
        layout.label(text="Results:")

        box_results = layout.box()
        box_results.label(
            text=f"N-gons: {scene.ta_ngons if scene.ta_ngons != -1 else 'Not selected'}"
        )
        box_results.label(
            text=f"Inverted Normals: {scene.ta_inverted_normals if scene.ta_inverted_normals != -1 else 'Not selected'}"
        )
        box_results.label(
            text=f"Duplicate Vertices: {scene.ta_duplicate_vertices if scene.ta_duplicate_vertices != -1 else 'Not selected'}"
        )
        box_results.label(
            text=f"Non-Manifold Elements: {scene.ta_non_manifold if scene.ta_non_manifold != -1 else 'Not selected'}"
        )
        box_results.label(
            text=f"Self Intersections: {scene.ta_self_intersections if scene.ta_self_intersections != -1 else 'Not selected'}"
        )

        layout.separator()

        row = layout.row()
        icon = 'TRIA_DOWN' if scene.ta_show_settings else 'TRIA_RIGHT'
        row.prop(scene, "ta_show_settings", text="Settings", emboss=False, icon=icon)

        if scene.ta_show_settings:
            box_settings = layout.box()
            box_settings.prop(scene, "ta_duplicate_threshold")

        layout.separator()

        row = layout.row()
        icon = 'TRIA_DOWN' if scene.ta_show_autofix else 'TRIA_RIGHT'
        row.prop(scene, "ta_show_autofix", text="Auto Fix", emboss=False, icon=icon)

        if scene.ta_show_autofix:
            box_fix = layout.box()
            col = box_fix.column(align=True)
            col.operator("topology.fix_duplicate_vertices", text="Fix Duplicate Vertices")
            col.operator("topology.fix_inverted_normals", text="Fix Inverted Normals")