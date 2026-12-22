def ft_strlen(lists: list[int]) -> int:
    counter = 0
    for _ in lists:
        counter += 1
    
    return counter


def buble_sort(lists: list[int]) -> list[int]:
    if not lists:
        return []

    n = ft_strlen(lists)

    for i in range(n - 1):
        swap: bool = False
        for j in range(n - 1 - i):
            if lists[j] > lists[j + 1]:
                lists[j], lists[j + 1] = lists[j + 1], lists[j]
                swap = True
        if not swap:
            break

    return lists


def py_merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    my_sorted_list: list[int] = []

    for list_int in lists:
        for int_i in list_int:
            my_sorted_list.append(int_i)
    return buble_sort(my_sorted_list)


if __name__ == "__main__":
    try:
        value: list[int] = py_merge_sorted_lists([[1, 3, 5], [2, 4, 6]])
        print(value)
    except Exception as e:
        print(e)
