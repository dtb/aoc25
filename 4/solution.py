import fileinput

checks = [
    (-1, -1),
    (0, -1),
    (1, -1),
    (-1, 0),
    (1, 0),
    (-1, 1),
    (0, 1),
    (1, 1)
]

def solve_it(map):
    total_removed = 0
    while True:
        print("".join(map))
        removed, new_map = map_it(map)
        total_removed += removed
        if "".join(map) == "".join(new_map):
            break
        map = new_map
    print(total_removed)

        

def map_it(lines):
    out_lines = []
    accessible = 0
    for y, line in enumerate(lines):
        out_line = ""
        for x, char in enumerate(list(line)):
            if char != "@":
                out_line += char
                continue

            noGoodskies = 0
            for xOff,yOff in checks:
                xCheck = (x + xOff)
                yCheck = (y + yOff)

                if xCheck < 0 or xCheck >= len(line) or yCheck < 0 or yCheck >= len(lines):
                    continue

                if lines[yCheck][xCheck] == "@":
                    noGoodskies += 1

            if noGoodskies >= 4:
                out_line += "@"
            else:
                accessible += 1
                out_line += "."

        out_lines.append(out_line)

    return (accessible, out_lines)


if __name__ == "__main__":
    lines = []
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            break
        
        lines.append(line)
    
    solve_it(lines)
