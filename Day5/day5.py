from pathlib import Path
import sys
import re
from collections import deque

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

def execute_instruction(token:str, value:int):
    token = token.strip('[]')
    if re.fullmatch(r'\*\d+', token) is not None:
        value = times(value, int(token[1:]))
    elif re.fullmatch(r'\d+', token):
        value = append_num(value, int(token))         
    elif re.fullmatch(r'/\d*', token):
        value = divide(value, int(token[1:]))
    elif re.fullmatch(r'\d+->\d+', token):
        a, b = token.split('->', 1)
        value = replace(value, int(a), int(b))
    elif re.fullmatch(r'oct', token):
        value = octal(value)
    elif re.fullmatch(r'bksp', token):
        value = bksp(value)
    return value


def reachable_numbers(instruction_set:list[str], button_presses:int=-1, max_value:int=-1) -> set[int]:
    reached = set()
    queue = deque()

    reached.add(0)
    queue.append((0, 1))

    while queue:
        value, presses = queue.popleft()
        for instruction in instruction_set:
            next = execute_instruction(instruction, value)
            if next not in reached and (max_value < 0 or next <= max_value):
                # we found a new, valid number
                reached.add(next)
                if button_presses < 0 or presses < button_presses:
                    # we can continue expanding on this number
                    queue.append((next, presses + 1))
    return reached



def times(value:int, a:int):
    return value * a

def append_num(value:int, a:int):
    return int(str(value) + str(a))

def divide(value:int, a:int):
    return value // a

def replace(value:int, a:int, b:int):
    return int(str(value).replace(str(a), str(b)))

def octal(value:int):
    return int(oct(value)[2:])

def bksp(value:int):
    return value // 10

def solve_1(values:list[str]):
    result = reachable_numbers(values, 3)
    return sum(result)

def solve_2(values:list[str]):
    reachable = reachable_numbers(values, -1, 9999)
    return sum(reachable)


if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), data_type=str)
    print('Part 1:')
    util.output_solution(solve_1(values[0].split(' ')))
    print('Part 2:')
    util.output_solution(solve_2(values[0].split(' ')))