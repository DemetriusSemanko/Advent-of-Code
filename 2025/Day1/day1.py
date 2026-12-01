def main():
    part1_and_2("part1.txt")


def part1_and_2(filename):
    hs = dict()
    with open(filename) as f:
        for line in f:
            if line != "\n":
                n = int(line)
                if n not in hs:
                    hs[n] = 1
                else:
                    hs[n] += 1

    hs_sorted = dict(sorted(hs.items(), key=lambda item: item[1], reverse=True))
    i = 0
    acc = 1
    for x, _ in hs_sorted.items():
        if i == 3:
            break
        acc *= x
        i += 1
    print(f"Part 1: {acc}")

    hs_sorted = dict(sorted(hs.items(), key=lambda item: item[1]))
    i = 0
    acc = 1
    for x, _ in hs_sorted.items():
        if i == 3:
            break
        acc *= x
        i += 1

    print(f"Part 2: {acc}")


if __name__ == "__main__":
    main()
