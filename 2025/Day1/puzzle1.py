current_pos = 50
smallest_pos = 0
highest_pos = 99
password = 0

file_path = './input.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            direction = line[0]
            unit = int(line[1:])

            if direction == 'L':
                current_pos = (current_pos - unit) % 100
            elif direction == 'R':
                current_pos = (current_pos + unit) % 100

            print("current_pos: ", current_pos)

            if current_pos == 0:
                password = password + 1
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found")

print("final password: ", password)