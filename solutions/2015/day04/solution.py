"""Advent of Code 2015, Day 4
https://adventofcode.com/2015/day/4"""

import hashlib

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 4

    @base_solution.check(1048970, 254575)
    def part_a(self, text: str) -> int:
        i = 1
        while True:
            hsh = hashlib.md5((text + str(i)).encode()).hexdigest()[:5]
            if hsh == '00000':
                return i
            i += 1

    @base_solution.check(1048970, None)
    def part_b(self, text: str) -> int:
        i = 1
        while True:
            hsh = hashlib.md5((text + str(i)).encode()).hexdigest()[:6]
            if hsh == '000000':
                return i
            i += 1


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
