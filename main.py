import trimesh
import pyvista as pv

from slicer import generate_layers, slice_layer
from transform import rotate_mesh
from geometry import section_to_polygon
from walls import interior_after_walls
from infill import radial_infill
from visualization import plot_polygon


# Load
mesh = trimesh.load("example.STL")


# Orient model
mesh = rotate_mesh(
    mesh,
    x_deg=-90
)


# View oriented model
pv_mesh = pv.wrap(mesh)

plotter = pv.Plotter()
plotter.add_mesh(pv_mesh)
plotter.show_axes()
plotter.show()


# Generate layers
# Generate layer heights

layer_heights = generate_layers(
    mesh,
    layer_height=0.5
)

print(f"Total layer count: {len(layer_heights)}")


# Store the actual processed layers here
sliced_layers = []


# Process every layer

for z in layer_heights:

    print(f"\nProcessing layer {z}")

    section = slice_layer(
        mesh,
        z
    )

    if section is None:
        print("  No section")
        continue


    # Convert section to Shapely polygon

    polygon = section_to_polygon(
        section
    )

    if polygon is None or polygon.is_empty:
        print("  No valid polygon")
        continue


    print(f"  Polygon area: {polygon.area:.3f}")


    # Create walls

    interior = interior_after_walls(
        polygon,
        nozzle_width=0.45,
        count=3
    )


    if interior.is_empty:

        print("  No interior volume")

        paths = []

    else:

        # Calculate center for THIS layer
        center = (
            interior.centroid.x,
            interior.centroid.y
        )


        # Generate radial infill

        paths = radial_infill(
            interior,
            center,
            spacing=4.5
        )


        print(
            f"  Generated {len(paths)} infill paths"
        )


    # Store processed layer

    layer = {
        "z": z,
        "boundary": polygon,
        "interior": interior,
        "infill": paths,
        "center": center if not interior.is_empty else None
    }


    sliced_layers.append(layer)


print(
    f"\nGenerated {len(sliced_layers)} processed layers"
)

for i, layer in enumerate(sliced_layers):

    print(
        f"Showing layer {i+1}/{len(sliced_layers)} "
        f"(Z={layer['z']:.3f})"
    )

    plot_polygon(
        layer["boundary"],
        layer["infill"]
    )