"""Advent of Code 2015, Day 3
https://adventofcode.com/2015/day/3"""

import base_solution


def read(char: str, x: int, y: int) -> tuple[int, int]:
    if char == '<':
        return x-1, y
    if char == '>':
        return x+1, y
    if char == 'v':
        return x, y+1
    return x, y-1


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 3

    @base_solution.check(2, 2592)
    def part_a(self, text: str) -> int:
        x, y = 0, 0
        houses: set[tuple[int, int]] = {(0, 0)}
        for char in text:
            x, y = read(char, x, y)
            houses.add((x, y))
        return len(houses)

    @base_solution.check(11, 2360)
    def part_b(self, text: str) -> int:
        x0, y0 = 0, 0
        x1, y1 = 0, 0
        houses: set[tuple[int, int]] = {(0, 0)}
        for i, char in enumerate(text):
            if i % 2:
                x0, y0 = read(char, x0, y0)
                houses.add((x0, y0))
                continue
            x1, y1 = read(char, x1, y1)
            houses.add((x1, y1))
        return len(houses)


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
