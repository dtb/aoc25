import fileinput

def solution(lines):
    total_jolts = 0
    for line in lines:
        nums = list(map(int, line))
        print(nums)
        batteries = []
        cursor = 0
        jolts = 0
        for battery_num in range(11, -1, -1):
            print(battery_num)
            subset = nums[cursor:len(nums) - battery_num]
            print(subset)
            nextDigit = max(subset)
            cursor += subset.index(nextDigit) + 1
            batteries.append(nextDigit)
            jolts += 10 ** (battery_num) * nextDigit

        print(jolts)
        total_jolts += jolts
    print(total_jolts)


if __name__ == "__main__":
    lines = []
    for line in fileinput.input():
        if (line =="\n"):
            break

        lines.append(line.strip())

    solution(lines)
