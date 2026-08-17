import trimesh
import pyvista as pv
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import (
    LineString,
    MultiLineString,
    Polygon
)
# INPUT PARAMETERS
input_file = "example.STL"  # Input STL file
layerheight = 1.5  # Layer height for slicing




# Convert trimesh -> PyVista
mesh = pv.read(input_file)

transform = pv.Transform().rotate_x(-90)  # Rotate mesh to align with PyVista's coordinate system
transformed_mesh = mesh.transform(transform, inplace=False)

# Create plotter
plotter = pv.Plotter()

vector = np.array([0, 0, 1])  # Normal vector for slicing plane
a = transformed_mesh.center
transformedmesh_size = transformed_mesh.bounds[5] - transformed_mesh.bounds[4]
n_slices = transformedmesh_size // layerheight  # Number of slices based on mesh height
slices = transformed_mesh.slice_along_axis(n_slices, vector)  # Number of slices

# Show mesh
plotter.add_mesh(
    transformed_mesh,
    color="lightgray",
    opacity=0.7,
    label="STL"
)

plotter.show_bounds(
    grid='front',
    location='outer',
    all_edges=True,
)

# Axes
plotter.add_axes()

# Legend
plotter.add_legend()

# Show everything
plotter.show()