from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

PATTERN_VALS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
IDEAL_ORDER = ['r', 'v', 'b', 'g', 'y', 'o']

def get_distance(current_pos:str, dest:str) -> int:
    if PATTERN_VALS[dest] <= PATTERN_VALS[current_pos]:
        return len(PATTERN_VALS) - PATTERN_VALS[current_pos] + PATTERN_VALS[dest]
    return PATTERN_VALS[dest] - PATTERN_VALS[current_pos]

def convert_data(data: list[str]) -> str:
    return data[0]

def solve_part_1(data: str, show_travel:bool=False):
    total_distance = 0
    current_pos = 'r'
    for dest in data:
        if show_travel:
            print(f'robot travels {get_distance(current_pos, dest)} from {current_pos} to {dest}')
        total_distance += get_distance(current_pos, dest)
        current_pos = dest
    return total_distance

def sort_instructions(data:str) -> str:
    return ''.join(sorted(data, key=lambda s:IDEAL_ORDER.index(s)))

if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), str)
    util.output_solution(solve_part_1(convert_data(values)))
    util.output_solution(solve_part_1(sort_instructions(convert_data(values))))