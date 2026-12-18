"""Advent of Code 2026, Day 2
https://adventofcode.com/2026/day/2"""

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 2

    @base_solution.check((76, 191), (3798, 6313))
    def solve(self, text: str) -> tuple[int, int]:
        if self.use_test_input:
            a, b = text.split('\n\n')
            return (
                sum(type(self).part_a(self, line) for line in a.split('\n')),
                sum(type(self).part_b(self, line) for line in b.split('\n'))
            )
        return super().solve(text)

    def part_a(self, text: str) -> int:

        order = ['r', 'o', 'y', 'g', 'b', 'v']
        indices = {color: order.index(color) for color in order}

        distance = 0
        position = 0
        for waypoint in text:
            new_position = indices[waypoint]
            if new_position <= position:
                distance += 6
            distance += new_position - position
            position = new_position
        return distance

    def part_b(self, text: str) -> int:

        distance = 0
        remaining = ''
        for waypoint in 'rvbgyo':
            if waypoint in text:
                distance += 6*(text.count(waypoint)-1)
                remaining = remaining + waypoint
        return distance + self.part_a(remaining)


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
