def main():
    lines = []
    with open("input.txt") as f:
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

    edges = []
    for x in range(0, len(coords) - 1):
        edges.append( (coords[x], coords[x + 1]) )
    wrap_around_edge = (coords[-1], coords[0])
    edges.append(wrap_around_edge)

    max_area = 0
    for x in range(0, len(coords) - 1):
        for y in range(x + 1, len(coords)):
            pair_a = coords[x]
            pair_b = coords[y]
            x_diff = abs(pair_a[0] - pair_b[0]) + 1
            y_diff = abs(pair_a[1] - pair_b[1]) + 1
            area = (x_diff) * (y_diff) # Make a rectangle
            if (area > max_area): 
                rect_left = min(pair_a[0], pair_b[0])
                rect_right = max(pair_a[0], pair_b[0])

                rect_top = min(pair_a[1], pair_b[1])
                rect_bottom = max(pair_a[1], pair_b[1])
                # Check if any edges fall within the bounds of the rect

                valid = True
                for ( (x1, y1), (x2, y2) ) in edges:
                    if (x1 in range(rect_left + 1, rect_right)): # Rect contains edge excluding rect's edges
                        if (x2 in range(rect_left + 1, rect_right)):
                            if (y1 in range(rect_top + 1, rect_bottom)):
                                if (y2 in range(rect_top + 1, rect_bottom)):
                                    valid = False
                                    break
                    if (x1 == x2): # Vertical edge check
                        edge_top = min(y1, y2)
                        edge_bottom = max(y1, y2)
                        if (x1 in range(rect_left + 1, rect_right)):
                            if (edge_top in range(rect_top, rect_bottom + 1) or edge_top < rect_top):
                                if (edge_bottom in range(rect_top, rect_bottom) or edge_bottom >= rect_bottom):
                                    valid = False
                                    break
                        elif (x1 == rect_left or x1 == rect_right): # Edge on rect edge1525973456
                            if (edge_top in range(rect_top + 1, rect_bottom) or edge_bottom in range(rect_top + 1, rect_bottom)):
                                valid = False
                                break
                    else: # Horizontal edge check
                        edge_left = min(x1, x2)
                        edge_right = max(x1, x2)
                        if (y1 in range(rect_top + 1, rect_bottom)):
                            if (edge_left in range(rect_left, rect_right + 1) or edge_left < rect_left):
                                if (edge_right in range(rect_left, rect_right) or edge_right >= rect_right):
                                    valid = False
                                    break
                        elif (y1 == rect_top or y1 == rect_bottom):
                            if (edge_left in range(rect_left + 1, rect_right) or edge_right in range(rect_left + 1, rect_right)):
                                valid = False
                                break
                if (valid):
                    max_area = area
    acc += max_area
    # 190920160 too low
    # 1525973456 wrong
    # 1713126874 wrong
    # 4542343256 too high
    # 4743645488 too high
    

    return str(acc)

if __name__=="__main__":
    main()
