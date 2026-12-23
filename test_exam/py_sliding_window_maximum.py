def ft_max(lists: list[int]) -> int:
    max: int = lists[0]

    for i in lists:
        if i > max:
            max = i

    return max


def ft_strlen(lists: list[int]) -> int:
    count = 0
    for _ in lists:
        count += 1

    return count


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    chunks: list[int] = []
    lists_max: list[int] = []

    if not nums:
        return []
    
    if (ft_strlen(nums) < k) or (k == 0):
        return []

    for i in range(k):
        chunks.append(nums[i])

    lists_max = [ft_max(chunks)]
    for j in range(i + 1 , ft_strlen(nums)):
        chunks.pop(0)
        chunks.append(nums[j])
        lists_max.append(ft_max(chunks))

    return lists_max


if __name__ == "__main__":
    try:
        value: list[int] = sliding_window_maximum([8, 8 ], 8)
        print(value)
    except Exception as e:
        print(e)
