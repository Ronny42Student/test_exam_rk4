def list_intersection_finder(lists: list[list[int]]) -> list[int]:

    if not lists:
        return []

    list_intersection: list[int] = lists[0]

    for my_list in range(len(lists) - 1):
        temp: list[int] = []
        for i in list_intersection:
            if i in lists[my_list + 1] and i not in temp:
                temp.append(i)
        list_intersection = temp

    return list_intersection


if __name__ == "__main__":
    try:
        value: list[int] = list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]])
        print(value)
    except Exception as e:
        print(e)
