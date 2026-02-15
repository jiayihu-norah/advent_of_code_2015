def read_input():
    with open('input/day_01.txt', 'r') as file_object:
        return file_object.read()


def solve_part1(instructions):
    floor = 0
    for char in instructions:
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
    return floor


def solve_part2(instructions):
    floor = 0
    for position, char in enumerate(instructions, start=1):
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
        if floor == -1:
            return position
    return None


def main():
    instructions = read_input()

    result1 = solve_part1(instructions)
    print(f"Part 1 - 最终楼层: {result1}")

    result2 = solve_part2(instructions)
    if result2:
        print(f"Part 2 - 第一次进入地下室位置: {result2}")
    else:
        print("Part 2 - 从未进入地下室")


if __name__ == "__main__":
    main()