from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import util

def get_frequencies(data: list[int]) -> dict[int, int]:
    frequencies = dict()
    for line in data:
        if line not in frequencies:
            frequencies[line] = 0
        frequencies[line] += 1
    return frequencies

def sort_values_by_count(frequencies: dict[int, int], reverse:bool=False) -> list[int]:
    return sorted([value for value in frequencies], key=lambda value: frequencies[value], reverse=reverse)

def solve_most_common(data: list[int]) -> int:
    freqs = get_frequencies(values)
    sorted_values = sort_values_by_count(freqs, reverse=True)
    if len(sorted_values) < 3:
        raise ValueError('Not enough values in input data')
    return sorted_values[0] * sorted_values[1] * sorted_values[2]

def solve_least_common(data: list[int]) -> int:
    freqs = get_frequencies(values)
    sorted_values = sort_values_by_count(freqs, reverse=False)
    if len(sorted_values) < 3:
        raise ValueError('Not enough values in input data')
    return sorted_values[0] * sorted_values[1] * sorted_values[2]


if __name__ == '__main__':
    values = util.get_input(str(Path(__file__).resolve().parent / 'input.txt'), int)
    util.output_solution(solve_most_common(values))
    util.output_solution(solve_least_common(values))