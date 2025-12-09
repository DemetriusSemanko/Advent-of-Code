import numpy as np

def main():
    lines = []
    with open("test_input.txt") as f:
        for line in f:
            lines.append(line.strip())
    print("Part 1 answer: " + part1(lines.copy()))
    print("Part 2 answer: " + part2(lines.copy()))

def part1(lines):
    acc = 0
    coords = []
    for line in lines:
        coords.append(tuple([int(x) for x in line.split(",")]))

    # print(coords)
    max_area = 0
    for x in range(0, len(coords) - 1):
        for y in range(x + 1, len(coords)):
            pair_a = coords[x]
            pair_b = coords[y]
            x_diff = abs(pair_a[0] - pair_b[0]) + 1
            y_diff = abs(pair_a[1] - pair_b[1]) + 1
            area = (x_diff) * (y_diff)
            max_area = max(max_area, area)

    acc += max_area
    return str(acc)

def part2(lines):
    acc = 0
    coords = []
    for line in lines:
        coords.append(tuple([int(x) for x in line.split(",")]))
    
    coords.sort(key=lambda val : val[0])
    lowest_x = coords[0][0]
    highest_x = coords[-1][0]
    coords.sort(key=lambda val : val[1])
    lowest_y = coords[0][1]
    highest_y = coords[-1][0]
    
    x_diff = highest_x - lowest_x + 1
    y_diff = highest_y - lowest_y + 1

    mat = np.array([1,2]).fill(0)

    print(mat)



    return str(acc)

if __name__=="__main__":
    main()
