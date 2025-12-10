import fileinput

def solve_it3(lines):
    ranges = []
    for line in lines:
        if "-" in line:
            bottom, top = map(int, line.strip().split("-"))
            ranges.append((bottom, top))

    good_ranges = set()
    bad_ranges = set()
    for lidx, line in enumerate(ranges):
        bottom, top = line
        if line in bad_ranges:
            continue

        bad_range = False
        for check_range in ranges[lidx + 1:]:
            check_bot, check_top = check_range
            if check_range in bad_ranges:
                continue

            if bottom <= check_bot and top >= check_top:
                print("Eating")
                print(line, check_range)
                bad_ranges.add((check_bot, check_top))
                continue

            # if range is wholly inside another range, remove it
            if check_bot <= bottom <= check_top and check_bot <= top <= check_top:
                print("bad range")
                bad_range = True
                break

            if check_bot <= bottom <= check_top:
                print("bot overlap")
                print(line, check_range)
                bottom = check_top + 1
            elif check_bot <= top <= check_top:
                print("top overlap")
                print(line, check_range)
                top = check_bot - 1

        if bad_range:
            bad_ranges.add((bottom, top))
        else:
            good_ranges.add((bottom, top))

    good_foods = 0
    for bottom, top in good_ranges:
        good_foods += top - bottom + 1

    print(good_ranges)
    print(good_foods)


def solve_it2(lines):
    ranges = []
    for line in lines:
        if "-" in line:
            bottom, top = map(int, line.strip().split("-"))
            ranges.append((bottom, top))

    good_foods = 0
    good_ranges = []
    bad_ranges = set()
    for lidx, line in enumerate(ranges):
            bad_range = False
            bottom, top = line
            for xidx, exes in enumerate(ranges):
                ex_bot, ex_top = exes
                if xidx == lidx or exes in bad_ranges:
                    print(bad_ranges)
                    continue

                if ex_bot <= bottom <= ex_top:
                    bottom = ex_top + 1
                if ex_bot <= top <= ex_top:
                    top = ex_bot - 1
                if top < bottom:
                    print("invalid range")
                    print(bottom, top)
                    bad_range = True
                    break
            if bad_range:
                bad_ranges.add((bottom, top))
                break
            good_foods += top - bottom + 1
            good_ranges.append((bottom, top))
    print(good_ranges)
    print(good_foods)


def solve_it(lines):
    ranges = []
    for line in lines:
        if "-" in line:
            bottom, top = map(int, line.strip().split("-"))
            ranges.append((bottom, top))
        else:
            break

    print(ranges)
    min_bot = min([bot for bot, top in ranges])
    max_top = max([top for bot, top in ranges])
    print(min_bot, max_top)

    good_food = set()
    for food in range(min_bot, max_top + 1):
        for bottom, top in ranges:
            if food >= bottom and food <= top:
                good_food.add(food)
    print(good_food)
    print(len(good_food))

if __name__ == "__main__":
    lines = []
    should_exit = False
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            if should_exit:
                break
            else:
                should_exit = True
                continue
        
        should_exit = False
        lines.append(line)
    
    solve_it3(lines)
