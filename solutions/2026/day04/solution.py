"""Advent of Code 2026, Day 4
https://adventofcode.com/2026/day/4"""

import base_solution


def print_with_length(text: str, length: int) -> bool:
    letters: list[None | str] = [None for _ in range(length)]
    index = -1
    for letter in text:
        index += 1
        if index == length:
            index = 0

        if letter == '?':
            continue

        if letters[index] is None:
            letters[index] = letter
            continue

        if letters[index] != letter:
            return False

    return True

def solve_line(text: str) -> int:
    i = 0
    while True:
        i += 1
        if i == len(text):
            return len(text)
        if print_with_length(text, i):
            return i

class Solution(base_solution.BaseSolution):

    year = 2026
    day = 4

    @base_solution.check((16, 16), (8001, 1597))
    def solve(self, text: str) -> tuple[int, int]:

        if self.use_test_input:
            text_a, text_b = text.split('\n\n')
            text_b = text_b.replace('\n', '')
        else:
            text_a, text_b = text, text.replace('\n', '')

        a = sum(solve_line(line) for line in text_a.split('\n'))
        b = sum(solve_line(line) for line in text_b.split('\n'))
        return a, b


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
