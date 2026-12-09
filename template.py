from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

def solve_1(values):
    pass

def solve_2(values):
    pass

if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), data_type=str)
    print('Part 1:')
    util.output_solution(solve_1(values))
    print('Part 2:')
    util.output_solution(solve_2(values))