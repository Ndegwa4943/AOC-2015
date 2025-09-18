def solve_floor(input):
    floor = 0
    for char in input:
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
    return floor

try:
    with open('input.txt', 'r') as file:
        input_data = file.read().strip()
    result = solve_floor(input_data)
    print(f"Final floor: {result}")
except FileNotFoundError:
    print("Input file not found.")

if input_data:
    final_floor = solve_floor(input_data)
    print(f"Final floor: {final_floor}")# Advent of Code - Day 1
    