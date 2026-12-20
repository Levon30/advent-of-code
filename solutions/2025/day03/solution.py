"""Advent of Code 2025, Day 3
https://adventofcode.com/2025/day/3"""

import base_solution


def max_joltage(line, num=2):
    digits = []
    for i in range(num):
        leave = num - 1 - i
        if leave > 0:
            search = line[:-leave]
        else:
            search = line
        digit = max({int(d) for d in search})
        digits.append(digit)
        line = line[line.find(str(digit)) + 1:]
        assert len(line) >= leave

    digits = [str(d) for d in digits]
    return int(''.join(digits))


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 3

    @base_solution.check((357, 3121910778619), (16887, 167302518850275))
    def solve(self, text: str) -> tuple[int, int]:
        lines = text.split('\n')
        return (
            sum(max_joltage(line, num=2) for line in lines),
            sum(max_joltage(line, num=12) for line in lines)
        )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
