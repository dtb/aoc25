import fileinput
import re
import math
import copy
from collections import deque, defaultdict

def solution21(lines):
    nodes = deque()
    values = defaultdict(lambda: 0)

    for pipe in re.finditer(re.escape("|"), "".join(lines[-1])):
        x = pipe.start()
        y = len(lines) - 1

        nodes.append((1, (x, len(lines) - 1)))

    while len(nodes) > 0:
        node = nodes.popleft()
        points, (x, y) = node


        if points == "x":
            points = values[(x, y)]


        for xOff in [-1, 1]:
            if x + xOff < 0 or x + xOff >= len(lines[0]):
                continue
            if lines[y - 1][x + xOff] == "^":
                queued = False
                if not (x + xOff, y - 1) in values:
                    nodes.append(("x", (x + xOff, y - 1)))
                    queued = True

                print()
                print((x, y))
                print(points)
                print((x + xOff, y - 1), queued)
                print()
                values[(x + xOff, y - 1)] += points


        if lines[y - 1][x] == "|":
            if y - 1 == 1:
                break
            nodes.append((points, (x, y - 1)))

    for y in range(len(lines)):
        line = lines[y]
        for x in range(len(line)):
            if lines[y][x] == "^":
                lines[y][x] = str(values[(x, y)]).rjust(3, "0")
        print(y,": ", "".join(line))

def solution2(lines):
    startX = lines[0].index("S")

    paths = 0
    
    coords = deque()
    coords.append((startX, 0))
    while len(coords) > 0:
        print(len(coords))
        x,y = coords.popleft()
        if y + 1 == len(lines):
            paths += 1
            continue

        nextChar = lines[y + 1][x] 
        if nextChar == ".":
            coords.append((x, y + 1))
        elif nextChar == "^":
            if x - 1 >= 0:
                coords.append((x - 1, y))
            else:
                paths += 1

            if x + 1 < len(lines[y]):
                coords.append((x + 1, y))
            else:
                paths += 1

    print(paths)


def solution(lines):
    startX = lines[0].index("S")
    lines[1][startX] = "|"

    evolve_map(lines)
    for i, line in enumerate(lines):
        print(i, ": ", "".join(line))
    # print("\n".join(("".join(line) for line in lines)))
    return lines

def evolve_map(lines):
    for y in range(1, len(lines) - 1):
        for pipe in re.finditer(re.escape("|"), "".join(lines[y])):
            x = pipe.start()
            if lines[y + 1][x] == ".":
                lines[y + 1][x] = "|"
            elif lines[y + 1][x] == "^":
                split = False
                for xOff in (-1, 1):
                    if x + xOff < 0 or x + xOff > len(lines[y]):
                        continue
                    elif lines[y + 1][x + xOff] == "|":
                        continue
                    else:
                        lines[y + 1][x + xOff] = "|"



if __name__ == "__main__":
    lines = []
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            break
        
        lines.append(list(line.strip()))
    
    solved_map = solution(lines)
    solution21(solved_map)
