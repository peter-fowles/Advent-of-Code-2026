from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

def can_project_substring(substr:str, full_str:str) -> bool:
    result = True
    for start_pos in range(len(substr), len(full_str), len(substr)):
        for pos in range(len(substr)):
            if start_pos + pos >= len(full_str):
                break
            if substr[pos] == '?':
                substr = substr[:pos] + full_str[start_pos + pos] + substr[pos+1:]
            result &= substr[pos] == full_str[start_pos + pos] or full_str[start_pos + pos] == '?'
    return result

def get_min_instructions(barcode:str) -> int:
    min_instructions = len(barcode)
    for substr_end in range(1, len(barcode)):
        if can_project_substring(barcode[:substr_end], barcode):
            min_instructions = substr_end
            break
    return min_instructions

def solve_1(values):
    total = 0
    for line in values:
        total += get_min_instructions(line)
    return total

def solve_2(values):
    return get_min_instructions(''.join(values))

if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), data_type=str)
    print('Part 1:')
    util.output_solution(solve_1(values))
    print('Part 2:')
    util.output_solution(solve_2(values))