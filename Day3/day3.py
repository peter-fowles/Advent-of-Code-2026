from pathlib import Path
import math
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

def is_point(point:tuple[int, int], grid:list[list[str]]) -> bool:
    row = point[1]
    col = point[0]
    return 0 <= row < len(grid) and 0 <= col < len(grid[row]) and grid[row][col] == '#'


'''
determines whether a line is the upper part of a square, with up to 90 degreed rotation
'''
def is_square(point_1:tuple[int, int], point_2:tuple[int, int], grid:list[list[str]], rotated:bool=False, test:bool=False) -> bool:
    # either point doesn't exist or angle between points is at least 90 degrees
    if not is_point(point_1, grid) or not is_point(point_2, grid) or \
        point_1[0] >= point_2[0]:
        return False
    # We only want lines out of the same row if we aren't rotating
    if not rotated and point_1[1] != point_2[1]:
        return False
    dx = point_2[0] - point_1[0]
    dy = point_2[1] - point_1[1]
    if is_point((point_1[0] - dy, point_1[1] + dx), grid) and \
        is_point((point_2[0] - dy, point_2[1] + dx), grid):
        if test:
            print(f'Square found from line {point_1} -> {point_2}')
        return True
    return False

def count_squares(current_point:tuple[int, int], grid: list[list[str]], rotated:bool=False, test:bool=False) -> int:
    count = 0
    for y in range(current_point[1], len(grid)):
        for x in range(len(grid[y])):
            if is_square(current_point, (x, y), grid, rotated, test):
                count += 1
    return count

def solve(data: list[list[str]], rotated:bool=False, test:bool=False) -> int:
    total = 0
    for y in range(len(data)):
        for x in range(len(data[y])):
            total += count_squares((x, y), data, rotated, test)
    return total

if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), list)
    print('Part 1:')
    util.output_solution(solve(values, rotated=False))
    print('Part 2:')
    util.output_solution(solve(values, rotated=True))