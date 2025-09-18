def calculate_ribbon_length (dimensions_string):
    ribbon_length = 0
    presents = dimensions_string.strip().splitlines()

    for present in presents:
        l,w,h = map(int, present.split('x'))
        perimeters = [2*(l+w), 2*(w+h), 2*(h+l)]
        smallest_perimeter = min(perimeters)
        bow_length = l*w*h
        ribbon_length += smallest_perimeter + bow_length
    return ribbon_length

try:
    with open('day2input.txt', 'r') as file:
        input_data = file.read()
except FileNotFoundError:
    print("Input file not found.")
if input_data:
    total = calculate_ribbon_length(input_data)
    print(f"Total ribbon length needed: {total} feet")
    