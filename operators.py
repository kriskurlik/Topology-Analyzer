import bpy
import bmesh
from . import checks


class TOPOLOGY_OT_analyze(bpy.types.Operator):
    bl_idname = "topology.analyze"
    bl_label = "Analyze Topology"
    bl_description = "Analyze selected mesh for topology issues in Edit Mode"

    def execute(self, context):
        obj = context.active_object

        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, "Please select a mesh object")
            return {'CANCELLED'}

        if obj.mode != 'EDIT':
            self.report({'WARNING'}, "Switch to Edit Mode before analysis")
            return {'CANCELLED'}

        scene = context.scene
        scene.ta_last_object = obj.name

        bm = bmesh.from_edit_mesh(obj.data)
        bm.verts.ensure_lookup_table()
        bm.edges.ensure_lookup_table()
        bm.faces.ensure_lookup_table()

        for v in bm.verts:
            v.select = False
        for e in bm.edges:
            e.select = False
        for f in bm.faces:
            f.select = False

        if scene.ta_check_ngons:
            ngon_faces = checks.get_ngon_faces(obj)
            scene.ta_ngons = len(ngon_faces)
            for index in ngon_faces:
                bm.faces[index].select = True
        else:
            scene.ta_ngons = -1

        if scene.ta_check_inverted_normals:
            inverted_faces = checks.get_inverted_faces(obj)
            scene.ta_inverted_normals = len(inverted_faces)
            for index in inverted_faces:
                bm.faces[index].select = True
        else:
            scene.ta_inverted_normals = -1

        if scene.ta_check_duplicate_vertices:
            duplicate_verts = checks.get_duplicate_verts(obj, scene.ta_duplicate_threshold)
            scene.ta_duplicate_vertices = len(duplicate_verts)
            for index in duplicate_verts:
                bm.verts[index].select = True
        else:
            scene.ta_duplicate_vertices = -1

        if scene.ta_check_non_manifold:
            non_manifold_edges = checks.get_non_manifold_edges(obj)
            scene.ta_non_manifold = len(non_manifold_edges)
            for index in non_manifold_edges:
                bm.edges[index].select = True
        else:
            scene.ta_non_manifold = -1

        if scene.ta_check_self_intersections:
            self_intersection_faces = checks.get_self_intersection_faces(obj)
            scene.ta_self_intersections = len(self_intersection_faces)
            for index in self_intersection_faces:
                bm.faces[index].select = True
        else:
            scene.ta_self_intersections = -1

        bmesh.update_edit_mesh(obj.data)

        self.report({'INFO'}, f"Topology analysis completed for: {obj.name}")
        return {'FINISHED'}
    
class TOPOLOGY_OT_fix_duplicate_vertices(bpy.types.Operator):
    bl_idname = "topology.fix_duplicate_vertices"
    bl_label = "Fix Duplicate Vertices"
    bl_description = "Merge duplicate vertices using the selected threshold"

    def execute(self, context):
        obj = context.active_object

        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, "Please select a mesh object")
            return {'CANCELLED'}

        if obj.mode != 'EDIT':
            self.report({'WARNING'}, "Switch to Edit Mode before fixing")
            return {'CANCELLED'}

        scene = context.scene

        bpy.ops.mesh.remove_doubles(threshold=scene.ta_duplicate_threshold)

        self.report({'INFO'}, "Duplicate vertices merged")
        return {'FINISHED'}

class TOPOLOGY_OT_fix_inverted_normals(bpy.types.Operator):
    bl_idname = "topology.fix_inverted_normals"
    bl_label = "Fix Inverted Normals"
    bl_description = "Recalculate normals outside"

    def execute(self, context):
        obj = context.active_object

        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, "Please select a mesh object")
            return {'CANCELLED'}

        if obj.mode != 'EDIT':
            self.report({'WARNING'}, "Switch to Edit Mode before fixing")
            return {'CANCELLED'}

        bpy.ops.mesh.normals_make_consistent(inside=False)

        self.report({'INFO'}, "Normals recalculated")
        return {'FINISHED'}