def generate_walls(
        polygon,
        nozzle_width,
        count
):

    walls = []

    current = polygon


    for i in range(count):

        current = current.buffer(
            -nozzle_width
        )

        walls.append(current)


    return walls



def interior_after_walls(
        polygon,
        nozzle_width,
        count
):

    return polygon.buffer(
        -nozzle_width*count
    )