import fileinput

def doLines(lines):
    password = 0
    dial = 50
    for line in lines:
        print(line)
        direction = 1 if line.startswith("R") else -1
        number = int(line.replace("R", "").replace("L", ""))

        password += abs(number) // 100
        remainder = number % 100
        dialAtZero = dial == 0
        dial += direction * remainder
        if not dialAtZero and (dial >= 100 or dial <= 0):
            password += 1

        dial %= 100
        print(dial)
        print("p: " + str(password))
        print()
        #if dial == 0:
            #password += 1

    print(dial)
    print("p: " + str(password))


if __name__ == "__main__":
    lines = []
    for line in fileinput.input():
        if (line =="\n"):
            break

        lines.append(line.strip())

    doLines(lines)
