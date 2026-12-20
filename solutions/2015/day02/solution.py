"""Advent of Code 2015, Day 2
https://adventofcode.com/2015/day/2"""

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 2

    @base_solution.check((101, 48), (1598415, 3812909))
    def solve(self, text: str) -> tuple[int, int]:
        total_a = 0
        total_b = 0
        for line in text.split('\n'):
            a, b, c = line.split('x')
            a, b, c = sorted((int(a), int(b), int(c)))
            total_a += 3 * a * b + 2 * b * c + 2 * a * c
            total_b += 2*a + 2*b + a*b*c
        return total_a, total_b


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
