# day_03_part2.py

def read_input():
    with open('input/day_03.txt', 'r') as file_object:
        return file_object.read().strip()


def count_houses_with_robot(directions):
    santa_x, santa_y = 0, 0
    robot_x, robot_y = 0, 0

    visited_houses = {(0, 0)}

    for i, direction in enumerate(directions):
        if i % 2 == 0:
            if direction == '^':
                santa_y += 1
            elif direction == 'v':
                santa_y -= 1
            elif direction == '>':
                santa_x += 1
            elif direction == '<':
                santa_x -= 1
            visited_houses.add((santa_x, santa_y))
        else:
            if direction == '^':
                robot_y += 1
            elif direction == 'v':
                robot_y -= 1
            elif direction == '>':
                robot_x += 1
            elif direction == '<':
                robot_x -= 1
            visited_houses.add((robot_x, robot_y))

    return len(visited_houses)


def test_examples():
    test_cases = [
        ("^v", 3),
        ("^>v<", 3),
        ("^v^v^v^v^v", 11),
    ]

    print("测试示例：")
    for directions, expected in test_cases:
        result = count_houses_with_robot(directions)
        status = "✓" if result == expected else "✗"
        print(f"指令: {directions:12} 预期: {expected:2} 实际: {result:2} {status}")
    print()


def visualize_path(directions, max_steps=None):
    if max_steps:
        directions = directions[:max_steps]

    santa_x, santa_y = 0, 0
    robot_x, robot_y = 0, 0
    santa_path = [(0, 0)]
    robot_path = [(0, 0)]

    for i, direction in enumerate(directions):
        if i % 2 == 0:
            if direction == '^':
                santa_y += 1
            elif direction == 'v':
                santa_y -= 1
            elif direction == '>':
                santa_x += 1
            elif direction == '<':
                santa_x -= 1
            santa_path.append((santa_x, santa_y))
        else:
            if direction == '^':
                robot_y += 1
            elif direction == 'v':
                robot_y -= 1
            elif direction == '>':
                robot_x += 1
            elif direction == '<':
                robot_x -= 1
            robot_path.append((robot_x, robot_y))

    print(f"Santa路径（前{len(santa_path)}个位置）: {santa_path}")
    print(f"Robo-Santa路径（前{len(robot_path)}个位置）: {robot_path}")
    print(f"所有访问过的位置（去重后）: {set(santa_path + robot_path)}")


def main():
    test_examples()

    directions = read_input()

    result = count_houses_with_robot(directions)

    print(f"Santa和Robo-Santa一起至少收到一份礼物的房子数量: {result}")

    santa_only = len(directions[::2])  # Santa走的步数
    robot_only = len(directions[1::2])  # Robo-Santa走的步数


if __name__ == "__main__":
    main()