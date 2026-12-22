def array_rotation_detector(arr1: list, arr2: list) -> bool:
    counter = len(arr2)

    if (len(arr1) != len(arr2)):
        return False

    if (not arr1 and not arr2):
        return True

    while (arr1 != arr2) and counter > 0:
        arr2 = arr2[1:] + arr2[:1]
        counter -= 1

    return arr1 == arr2


if __name__ == "__main__":
    try:
        value: bool = array_rotation_detector([1, 2, 3], [3, 2, 1])
        print(value)
    except Exception as e:
        print(e)
