# day_01.py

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


def main():
    instructions = read_input()

    result = solve_part1(instructions)

    print(f"Santa最终到达的楼层是: {result}")


if __name__ == "__main__":
    main()