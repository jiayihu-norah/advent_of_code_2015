def read_input():
    with open('input/day_06.txt', 'r') as file_object:
        return file_object.readlines()

def parse_instruction(instruction):
    parts = instruction.strip().split()

    if parts[0] == 'toggle':
        cmd = 'toggle'
        first_coord = parts[1].split(',')
        second_coord = parts[3].split(',')
    else:
        cmd = 'on' if parts[1] == 'on' else 'off'
        first_coord = parts[2].split(',')
        second_coord = parts[4].split(',')

    x1 = int(first_coord[0])
    y1 = int(first_coord[1])
    x2 = int(second_coord[0])
    y2 = int(second_coord[1])

    if x1 > x2:
        x1, x2 = x2, x1
    if y1 > y2:
        y1, y2 = y2, y1

    return cmd, x1, y1, x2, y2


def solve_part2(instructions):
    grid = []
    for i in range(1000):
        row = [0] * 1000
        grid.append(row)

    for instruction in instructions:
        cmd, x1, y1, x2, y2 = parse_instruction(instruction)

        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                if cmd == 'on':
                    grid[x][y] += 1
                elif cmd == 'off':
                    if grid[x][y] > 0:
                        grid[x][y] -= 1
                else:
                    grid[x][y] += 2

    total_brightness = 0
    for x in range(1000):
        for y in range(1000):
            total_brightness += grid[x][y]

    return total_brightness


def test_examples():
    print("测试示例：")

    test1 = ["turn on 0,0 through 0,0"]
    result1 = solve_part2(test1)
    print(f"指令 'turn on 0,0 through 0,0' 后总亮度: {result1} (预期: 1)")

    test2 = ["toggle 0,0 through 999,999"]
    result2 = solve_part2(test2)
    print(f"指令 'toggle 0,0 through 999,999' 后总亮度: {result2} (预期: 2,000,000)")

    test3 = [
        "turn on 0,0 through 0,0",
        "toggle 0,0 through 999,999"
    ]
    result3 = solve_part2(test3)
    print(f"组合指令后总亮度: {result3}")
    print()


def main():
    test_examples()

    instructions = read_input()
    print(f"共读取 {len(instructions)} 条指令")

    result = solve_part2(instructions)

    print(f"\n所有灯的总亮度: {result:,}")

if __name__ == "__main__":
    main()