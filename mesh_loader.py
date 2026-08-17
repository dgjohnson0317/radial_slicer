import trimesh


def load_mesh(filename):
    mesh = trimesh.load(filename)

    if not isinstance(mesh, trimesh.Trimesh):
        raise ValueError("Invalid STL")

    return mesh