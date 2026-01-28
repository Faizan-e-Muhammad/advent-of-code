
file_path = './input.txt'

def check_invalid_string(string):
    for i in range(1, len(string) // 2 + 1):
        if len(string) % i == 0:
            pattern = string[:i]
            test_string = pattern * int(len(string) / i)

            if test_string != string:
                continue
            elif test_string == string:
                return True

    return False

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

        string_list = content.split(',')
        invalid_ids = []
        ans = 0

        for i in range(len(string_list)):
            start, end = string_list[i].split('-')
            start = int(start)
            end = int(end)

            for temp in range(start, end+1):
                temp_string = str(temp)

                if check_invalid_string(temp_string):
                    invalid_ids.append(temp)
                    ans += temp

        print("invalid_ids: ", invalid_ids)
        print("ans: ", ans)

except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found")
