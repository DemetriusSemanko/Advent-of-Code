from collections import Counter


def main():
    lines = open("input.txt").read().splitlines()

    print("Part 1 answer: " + part1(lines.copy()))
    print("Part 2 answer: " + part2(lines.copy()))


def part1(lines):
    dist = 0

    # start at 'r'
    # pattern goes 'roygbv'

    mapping = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    current = "r"
    for instruction in lines[0]:
        curr_val = mapping[current]
        instr_val = mapping[instruction]
        if curr_val < instr_val:
            dist += instr_val - curr_val
        elif curr_val > instr_val:
            dist += 6 - (curr_val - instr_val)
        else:
            dist += 6
        current = instruction

    return str(dist)


def part2(lines):
    colors = Counter(lines[0])
    reint = ""

    # r -> v -> b -> g -> y -> o

    reint += "r" * colors["r"]
    reint += "v" * colors["v"]
    reint += "b" * colors["b"]
    reint += "g" * colors["g"]
    reint += "y" * colors["y"]
    reint += "o" * colors["o"]

    return str(part1([reint]))


if __name__ == "__main__":
    main()
