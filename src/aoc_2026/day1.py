#!/usr/bin/env python
from collections import Counter
from functools import reduce

from .inputs import d1_prod as input

# from .inputs import d1_test as input


def main():
    input_list = input.splitlines()
    input_list = list(map(int, input_list))
    counts = dict(Counter(input_list))
    counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)

    top_three = reduce(lambda x, y: x * y[0], counts[0:3], 1)
    print(f"{top_three=}")

    bottom_three = reduce(lambda x, y: x * y[0], counts[-3:], 1)
    print(f"{bottom_three=}")


if __name__ == "__main__":
    main()
