
file_path = './input.txt'

def check_invalid_string(string):
    if len(string) % 2 == 0:
        mid = len(temp_string) // 2

        return string[:mid] == string[mid:]
    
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
