
file_path = './input.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        ans = 0
        for line in f:
            first_digit = 0
            first_index = 0
            second_digit = 0

            line = line.strip()

            for i in range(len(line) - 1):
                if int(line[i]) > first_digit:
                    first_digit = int(line[i])
                    first_index = i
            
            for i in range(first_index + 1, len(line)):
                if int(line[i]) > second_digit:
                    second_digit = int(line[i])

            ans += first_digit*10 + second_digit

        print(ans)

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found")
