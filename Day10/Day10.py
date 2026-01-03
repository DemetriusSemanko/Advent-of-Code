import re

def main():
    lines = []
    with open("test_input.txt") as f:
        for line in f:
            lines.append(line.strip())
    print("Part 1 answer: " + part1(lines.copy()))
    print("Part 2 answer: " + part2(lines.copy()))

def part1(lines):
    acc = 0
    machines = []
    for line in lines:
        machine_profile = line.split(" ")
        machine_profile[0] = [x for x in machine_profile[0] if x not in "[]"]
        machines.append(machine_profile)

    for line in machines:
        print(line)

    return str(acc)

def parse_light(light):
    if (light == "."):
        return 0
    elif (light == "#"):
        return 1
    else:
        return TypeError

def part2(lines):
    acc = 0
    return str(acc)

if __name__=="__main__":
    main()
