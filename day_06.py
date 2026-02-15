# day_06.py

def read_input():
    with open('input/day_06.txt', 'r') as file_object:
        return file_object.readlines()


def parse_instruction(instruction):
    parts = instruction.strip().split()

    # toggle 0,0 through 999,999
    if parts[0] == 'toggle':
        cmd = 'toggle'
        first_coord = parts[1].split(',')
        second_coord = parts[3].split(',')
    else:
        # turn on 或 turn off
        cmd = 'on' if parts[1] == 'on' else 'off'
        first_coord = parts[2].split(',')
        second_coord = parts[4].split(',')

    # 转换为整数
    x1 = int(first_coord[0])
    y1 = int(first_coord[1])
    x2 = int(second_coord[0])
    y2 = int(second_coord[1])

    # 确保坐标范围正确（小的在前，大的在后）
    if x1 > x2:
        x1, x2 = x2, x1
    if y1 > y2:
        y1, y2 = y2, y1

    return cmd, x1, y1, x2, y2


def solve(instructions):
    grid = []
    for i in range(1000):
        row = [0] * 1000  # 每一行有1000个0
        grid.append(row)

    for instruction in instructions:
        cmd, x1, y1, x2, y2 = parse_instruction(instruction)

        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                if cmd == 'on':
                    grid[x][y] = 1
                elif cmd == 'off':
                    grid[x][y] = 0
                else:
                    if grid[x][y] == 0:
                        grid[x][y] = 1
                    else:
                        grid[x][y] = 0

    count = 0
    for x in range(1000):
        for y in range(1000):
            if grid[x][y] == 1:
                count += 1

    return count


def test_examples():
    print("测试示例：")

    test1 = ["turn on 0,0 through 999,999"]
    result1 = solve(test1)
    print(f"指令 'turn on 0,0 through 999,999' 后: {result1} 盏灯亮着 (预期: 1,000,000)")

    test2 = ["toggle 0,0 through 999,0"]
    result2 = solve(["turn off 0,0 through 999,999"] + test2)
    print(f"指令 'toggle 0,0 through 999,0' 后: {result2} 盏灯亮着 (预期: 1,000)")

    test3 = ["turn on 0,0 through 999,999", "turn off 499,499 through 500,500"]
    result3 = solve(test3)
    print(f"指令 'turn off 499,499 through 500,500' 后: {result3} 盏灯亮着 (预期: 999,996)")
    print()


def main():
    test_examples()

    instructions = read_input()
    print(f"共读取 {len(instructions)} 条指令")

    result = solve(instructions)

    print(f"\n最终亮着的灯数量: {result:,}")


if __name__ == "__main__":
    main()