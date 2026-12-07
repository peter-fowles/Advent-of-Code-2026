import sys

def get_input(path: str, data_type: type = str) -> list:
    input_list = []
    try:
        with open(path, 'r') as f:
            while True:
                line = f.readline().strip()
                if not line:
                    break
                input_list.append(line)
    except FileNotFoundError:
        print(f'{path} does not exist')
        sys.exit(1)
    return input_list

if __name__ == '__main__':
    print(get_input('test_input.txt'))