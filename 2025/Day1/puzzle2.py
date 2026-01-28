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

            for i in range(unit):
                if direction == 'L':
                    current_pos = (current_pos - 1) % 100
                elif direction == 'R':
                    current_pos = (current_pos + 1) % 100
                
                if current_pos == 0:
                    password += 1

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found")

print("final password: ", password)
