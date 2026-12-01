from collections import Counter
from math import prod


def main():
    lines = open("input.txt").read().splitlines()

    c = Counter([int(x) for x in lines])
    print("Part 1 answer: " + part1(c))
    print("Part 2 answer: " + part2(c))


def part1(c):
    acc = prod(x for (x, _) in c.most_common(3))

    return str(acc)


def part2(c):
    acc = prod(x for (x, _) in c.most_common()[: -3 - 1 : -1])

    return str(acc)


if __name__ == "__main__":
    main()
