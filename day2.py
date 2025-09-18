def calculate_total_wrapping_paper(dimensions):
    total_paper = 0
    presents = dimensions.strip().splitlines()
    for present in presents:
        l, w, h = map(int, present.split('x'))
        side1 = l * w
        side2 = w * h
        side3 = h * l
        surface_area = 2 * (side1 + side2 + side3)
        extra_paper = min(side1, side2, side3)
        total_paper += surface_area + extra_paper 
    return total_paper

try:
    with open('day2input.txt', 'r') as file:
            input_data = file.read()
except FileNotFoundError:
        print("Input file not found.") 

if input_data:        
    total = calculate_total_wrapping_paper(input_data)
    print(f"Total wrapping paper needed: {total} square feet")