import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def get_bmesh(obj):
    bm = bmesh.from_edit_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.verts.ensure_lookup_table()
    bm.normal_update()
    return bm


def get_ngon_faces(obj):
    bm = get_bmesh(obj)
    return [face.index for face in bm.faces if len(face.verts) > 4]


def check_ngons(obj):
    return len(get_ngon_faces(obj))


def get_inverted_faces(obj):
    bm = get_bmesh(obj)

    if not bm.verts:
        return []

    obj_center = Vector((0.0, 0.0, 0.0))
    for v in bm.verts:
        obj_center += v.co
    obj_center /= len(bm.verts)

    result = []
    for face in bm.faces:
        direction = face.calc_center_median() - obj_center
        if face.normal.dot(direction) < 0:
            result.append(face.index)

    return result


def check_inverted_normals(obj):
    return len(get_inverted_faces(obj))


def get_duplicate_verts(obj, epsilon):
    bm = get_bmesh(obj)

    verts = list(bm.verts)
    result = set()

    for i, v1 in enumerate(verts):
        for j in range(i + 1, len(verts)):
            v2 = verts[j]
            if (v1.co - v2.co).length <= epsilon:
                result.add(v1.index)
                result.add(v2.index)

    return list(result)


def check_duplicate_vertices(obj):
    return len(get_duplicate_verts(obj))


def get_non_manifold_edges(obj):
    bm = get_bmesh(obj)
    return [edge.index for edge in bm.edges if len(edge.link_faces) >= 3]


def check_non_manifold(obj):
    return len(get_non_manifold_edges(obj))


def get_self_intersection_faces(obj):
    bm = get_bmesh(obj)

    if len(bm.faces) < 2:
        return []

    verts = [v.co.copy() for v in bm.verts]
    polys = [[v.index for v in face.verts] for face in bm.faces]

    tree = BVHTree.FromPolygons(verts, polys)
    overlaps = tree.overlap(tree)

    result = set()
    seen = set()

    for f1, f2 in overlaps:
        if f1 == f2:
            continue

        key = tuple(sorted((f1, f2)))
        if key in seen:
            continue
        seen.add(key)

        face1 = bm.faces[f1]
        face2 = bm.faces[f2]

        verts1 = {v.index for v in face1.verts}
        verts2 = {v.index for v in face2.verts}

        if verts1.isdisjoint(verts2):
            result.add(f1)
            result.add(f2)

    return list(result)


def check_self_intersections(obj):
    return len(get_self_intersection_faces(obj))