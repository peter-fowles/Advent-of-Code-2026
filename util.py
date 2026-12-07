import sys

def get_input(path: str, data_type: type = str) -> list:
    input_list = []
    try:
        with open(path, 'r') as f:
            while True:
                line = f.readline().strip()
                if not line:
                    break
                try:
                    input_list.append(data_type(line))
                except ValueError:
                    print(f'data type of input is not compatible with {data_type}')
                    sys.exit(1)
    except FileNotFoundError:
        print(f'{path} does not exist')
        sys.exit(1)
    return input_list

def output_solution(solution):
    print(f'The solution is {solution}')

if __name__ == '__main__':
    print(get_input('test_input.txt'))