import fileinput

def solution(input):
    ranges = input.split(",")
    sum = 0
    for rang in ranges:
        [left, right] = rang.split("-")
        for number in range(int(left), int(right) + 1):
            numberStr = str(number)

            for patternLength in range(1, int(len(numberStr) / 2) + 1):
                if len(numberStr) % patternLength != 0:
                    continue

                chunks = [numberStr[i:i + patternLength] for i in range(0, len(numberStr), patternLength)]
                isBad = all(chunk == chunks[0] for chunk in chunks)

                if isBad:
                    sum += number
                    break


    print(sum)



if __name__ == "__main__":
    lines = []
    for line in fileinput.input():
        if (line =="\n"):
            break

        lines.append(line.strip())

    solution("".join(lines))
