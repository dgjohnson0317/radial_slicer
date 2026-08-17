from shapely.geometry import Polygon
from shapely.geometry.polygon import orient


def section_to_polygon(section):

    planar, transform = section

    paths = planar.discrete
    print("number of paths:,", len(paths))
    polygons = []

    for path in paths:
        print("path points:", len(path))
        if len(path) < 3:
            continue

        poly = Polygon(path)

        if poly.is_valid:
            polygons.append(poly)


    if len(polygons) == 0:
        return None


    polygons.sort(
        key=lambda p: p.area,
        reverse=True
    )


    outer = polygons[0]

    holes = []

    for p in polygons[1:]:

        if p.within(outer):
            holes.append(
                p.exterior.coords
            )


    result = Polygon(
        outer.exterior.coords,
        holes
    )


    return orient(
        result,
        sign=1.0
    )