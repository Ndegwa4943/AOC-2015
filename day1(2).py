def solve_floor(input):
    floor = 0
    for position, char in enumerate(input, start=1):
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1

        if floor == -1:
            return position  # Return immediately when floor hits -1

    return None  # If it never reaches -1

try:
    with open('input.txt', 'r') as file:
        input_data = file.read().strip()
    result = solve_floor(input_data)
    if result:
        print(f"Position where floor first reaches -1: {result}")
    else:
        print("Floor never reached -1.")
except FileNotFoundError:
    print("Input file not found.")# Advent of Code - Day 1 part 2