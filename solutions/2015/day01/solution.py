"""Advent of Code 2015, Day 1
https://adventofcode.com/2015/day/1"""

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 1

    @base_solution.check(1, 74)
    def part_a(self, text: str) -> int:
        return text.count('(') - text.count(')')

    @base_solution.check(9, 1795)
    def part_b(self, text: str) -> int:
        level = 0
        for i, char in enumerate(text):
            if char == ')':
                if level == 0:
                    return i+1
                level += 1
                continue
            level -= 1

        raise ValueError

if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
