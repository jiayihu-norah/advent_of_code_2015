# day_03.py

def read_input():
    with open('input/day_03.txt', 'r') as file_object:
        return file_object.read().strip()


def count_houses_with_presents(directions):
    x, y = 0, 0

    visited_houses = {(x, y)}

    for direction in directions:
        if direction == '^':  # 北
            y += 1
        elif direction == 'v':  # 南
            y -= 1
        elif direction == '>':  # 东
            x += 1
        elif direction == '<':  # 西
            x -= 1

        visited_houses.add((x, y))

    return len(visited_houses)


def test_examples():
    test_cases = [
        ("^v^v^v^v^v", 2),
        ("^>v<", 4),
        (">", 2),
    ]

    print("测试示例：")
    for directions, expected in test_cases:
        result = count_houses_with_presents(directions)
        status = "✓" if result == expected else "✗"
        print(f"指令: {directions:10} 预期: {expected:2} 实际: {result:2} {status}")
    print()


def main():
    # 测试示例
    test_examples()

    # 读取实际输入
    directions = read_input()

    # 计算至少收到一份礼物的房子数量
    result = count_houses_with_presents(directions)

    print(f"至少收到一份礼物的房子数量: {result}")
    print(f"指令长度: {len(directions)} 个字符")


if __name__ == "__main__":
    main()