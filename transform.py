import numpy as np
import trimesh


def rotate_mesh(mesh, x_deg=0, y_deg=0, z_deg=0):
    """
    Rotate mesh about global X,Y,Z axes
    """

    transform = np.eye(4)

    if x_deg != 0:
        rx = trimesh.transformations.rotation_matrix(
            np.radians(x_deg),
            [1, 0, 0]
        )
        transform = rx @ transform

    if y_deg != 0:
        ry = trimesh.transformations.rotation_matrix(
            np.radians(y_deg),
            [0, 1, 0]
        )
        transform = ry @ transform

    if z_deg != 0:
        rz = trimesh.transformations.rotation_matrix(
            np.radians(z_deg),
            [0, 0, 1]
        )
        transform = rz @ transform

    mesh.apply_transform(transform)

    return mesh


def center_mesh(mesh):
    """
    Move mesh centroid to origin
    """

    mesh.apply_translation(
        -mesh.centroid
    )

    return mesh