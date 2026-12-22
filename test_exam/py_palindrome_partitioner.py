def is_palindrome(s: str) -> bool:
    return s == s[::-1]

def palindrome_partitioner(s: str) -> int:
    cuts: int = 0
    min_cuts: int = len(s) - 1

    if is_palindrome(s):
        return 0

    for i in range(1, len(s)):
        if is_palindrome(s[:i]):
            cuts = 1 + palindrome_partitioner(s[i:])
            if cuts < min_cuts:
                min_cuts = cuts

    return min_cuts


if __name__ == "__main__":
    try:
        print(palindrome_partitioner("abc"))
    except Exception as e:
        print(e)
