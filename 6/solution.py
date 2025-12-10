import fileinput
import re
import math

def solution2(lines):
    total = 0
    numbers = []
    operand = ""
    for x in range(len(lines[0])):
        column = []
        number = ""
        for y in range(len(lines)):
            char = lines[y][x]
            if char == "\n":
                break
            column.append(char)
            if char == "+" or char == "*":
                operand = char
            elif char == " ":
                pass
            else:
                number += char

        print(column)
        print(number)
        print(operand)

        if number != "":
            numbers.append(int(number))
        
        if all(x == " " for x in column):
            if operand == "+":
                result = sum(numbers)
            elif operand == "*":
                result = math.prod(numbers)
            else:
                print(column)
                print(numbers)
                raise ValueError("No operand!!!!")
            print(result)
            total += result
            numbers = []
            operand = ""
    print(total)





            


def solution(lines):
    columns = []
    for line in lines[:-1]:
        parts = list(filter(lambda s: s != "", re.split("\\s+", line)))
        for idx, numStr in enumerate(parts):
            if len(columns) <= idx:
                columns.append([])

            columns[idx].append(int(numStr))

    print(columns)
    total = 0
    operands = list(filter(lambda s: s != "", re.split("\\s+", lines[-1])))
    print(operands)
    for idx, operand in enumerate(operands):
        print('"', operand, '"')
        if operand == "+":
            result = sum(columns[idx])
        elif operand == "*":
            result = math.prod(columns[idx])
        elif operand == "":
            continue
        else:
            raise ValueError(operand)
        total += result

    print(total)


if __name__ == "__main__":
    lines = []
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            break
        
        lines.append(line)
    
    solution2(lines)
