import matplotlib.pyplot as plt
from shapely.geometry import (
    LineString,
    MultiLineString,
    Polygon
)


def plot_polygon(polygon, paths=[]):

    plt.figure(figsize=(8,8))


    # Outer boundary
    x, y = polygon.exterior.xy

    plt.plot(
        x,
        y,
        color="black",
        linewidth=2,
        label="Boundary"
    )


    # Holes
    for interior in polygon.interiors:

        x, y = interior.xy

        plt.plot(
            x,
            y,
            color="black"
        )


    # Infill
    for path in paths:

        if isinstance(path, Polygon):

            x, y = path.exterior.xy

            plt.plot(
                x,
                y,
                color="red",
                linewidth=1
            )


        elif isinstance(path, LineString):

            x, y = path.xy

            plt.plot(
                x,
                y,
                color="red"
            )


        elif isinstance(path, MultiLineString):

            for segment in path.geoms:

                x, y = segment.xy

                plt.plot(
                    x,
                    y,
                    color="red"
                )


    plt.axis("equal")
    plt.grid(True)
    plt.show()