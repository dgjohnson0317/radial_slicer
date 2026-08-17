import numpy as np


def generate_layers(mesh, layer_height):

    z_min = mesh.bounds[0][2]
    z_max = mesh.bounds[1][2]

    layers = np.arange(
        z_min + layer_height/2,
        z_max,
        layer_height
    )

    return layers


def slice_layer(mesh, z):

    section = mesh.section(
        plane_origin=[0,0,z],
        plane_normal=[0,0,1]
    )

    if section is None:
        return None

    return section.to_planar()