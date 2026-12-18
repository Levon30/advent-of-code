"""Advent of Code 2026, Day 1
https://adventofcode.com/2026/day/1"""

import collections

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 1

    @base_solution.check((186276, 193050), (289762200, 67156852))
    def solve(self, text: str) -> tuple[int, int]:
        ids = (int(line) for line in text.split('\n'))
        common = tuple(i[0] for i in collections.Counter(ids).most_common())

        a,b,c = common[:3]
        x,y,z = common[-3:]

        return a*b*c, x*y*z


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
