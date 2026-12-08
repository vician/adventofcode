from math import isqrt


def char_at(seed, index):
    while index >= len(seed):
        q = index - len(seed)
        iteration = (isqrt(1 + 8 * q) - 1) // 2 + 1
        previous_length = len(seed) + (iteration - 1) * iteration // 2
        index = 2 * iteration - 2 - (index - previous_length)
    return seed[index]


def parse(seed, start=60, length=8, result=None):
    target_start = start + 100000000000000 - 1
    password = "".join(
        char_at(seed, target_start + offset) for offset in range(length)
    )
    if result is not None:
        assert password == result
    return password

def main():
    parse("abcde", 60, 8, "edebcaac")
    print(parse("kjfvqbtp", 1506, 16))


if __name__ == "__main__":
    main()

