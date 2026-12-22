def constellation_mapper(stars: list[tuple[int, int]], dim: int) ->  list[str]:
    my_grid: list[str] = []

    for i in range(dim):
        row = ""
        for j in range(dim):
            if (i, j) in stars:
                row += "*"
            else:
                row += "."
        my_grid.append(row)

    print(my_grid)


if __name__ == "__main__":
    try:
        constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3)
    except Exception as e:
        print(e)
