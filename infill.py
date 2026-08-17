import numpy as np
from shapely.geometry import Point


def radial_infill(
        region,
        center,
        spacing
):

    paths = []

    print("Region bounds:", region.bounds)
    print("Region type:", region.geom_type)

    minx, miny, maxx, maxy = region.bounds

    max_radius = max(
        abs(maxx-minx),
        abs(maxy-miny)
    )

    print("Max radius:", max_radius)

    bounds = region.bounds

    max_radius = max(
        bounds[2] - bounds[0],
        bounds[3] - bounds[1]
    )


    radii = np.arange(
        spacing,
        max_radius,
        spacing
    )


    for r in radii:

        circle = Point(center).buffer(
            r,
            resolution=256
        )


        clipped = circle.intersection(
            region
        )


        if not clipped.is_empty:
            paths.append(
                clipped
            )


    return paths