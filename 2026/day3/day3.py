def main():
    lines = [list(line) for line in open("input.txt").read().splitlines()]
    print("Part 1 answer: " + part1(lines.copy()))
    print("Part 2 answer: " + part2(lines.copy()))


def part1(lines):
    TREE = "#"
    acc = 0

    for i in range(len(lines) - 1):
        for j in range(len(lines[i]) - 1):
            if lines[i][j] == TREE:
                for k in range(j + 1, len(lines[i])):
                    if lines[i][k] == TREE:
                        length = k - j

                        try:
                            if (
                                lines[i + length][j] == TREE
                                and lines[i + length][k] == TREE
                            ):
                                acc += 1
                        except:
                            pass

    return str(acc)


def part2(lines):
    acc = 0
    TREE = "#"
    for y1 in range(len(lines) - 1):
        for x1 in range(len(lines[y1]) - 1):
            if lines[y1][x1] == TREE:
                for y2 in range(y1 + 1, len(lines)):
                    for x2 in range(len(lines[y2])):
                        if lines[y2][x2] == TREE:
                            rise = y2 - y1
                            run = x2 - x1

                            x3 = x1 + rise
                            y3 = y1 - run
                            x4 = x2 + rise
                            y4 = y2 - run

                            if (
                                y3 in range(0, len(lines))
                                and y4 in range(0, len(lines))
                                and x3 in range(0, len(lines[y3]))
                                and x4 in range(0, len(lines[y4]))
                            ):
                                a = lines[y3][x3]
                                b = lines[y4][x4]
                                if a == TREE and b == TREE:
                                    acc += 1
                                    lines[y1][x1] = "."

    return str(acc)


if __name__ == "__main__":
    main()
