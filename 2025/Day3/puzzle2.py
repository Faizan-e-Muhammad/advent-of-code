
file_path = './input.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        digits = 12
        result = 0

        for line in f:
            joltage = 0
            prev_index = 0

            line = line.strip()

            for i in range(digits):
                temp_digit = 0
                temp_index = 0
                for k in range(prev_index, (len(line) - (digits - i)) + 1):
                    if int(line[k]) > temp_digit:
                        temp_digit = int(line[k])
                        temp_index = k

                prev_index = temp_index + 1
                joltage += temp_digit * (10 ** (digits - (i + 1)))

            print('line joltage: ', joltage)
            result += joltage

        print('Final: ', result)

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found")
