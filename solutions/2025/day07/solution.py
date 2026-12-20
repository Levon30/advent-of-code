"""Advent of Code 2025, Day 7
https://adventofcode.com/2025/day/7"""

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 7

    @base_solution.check(21, 1656)
    def part_a(self, text: str) -> int:
        lines = text.split('\n')

        hits = 0
        beams = set()

        beams.add(lines[0].find('S'))
        for line in lines[1:]:
            splitters = {i for i, c in enumerate(line) if c == '^'}
            for splitter in splitters:
                if splitter in beams:
                    beams.remove(splitter)
                    beams.add(splitter - 1)
                    beams.add(splitter + 1)
                    hits += 1

        return hits

    @base_solution.check(40, 76624086587804)
    def part_b(self, text: str) -> int:
        lines = text.split('\n')

        beams = {i: 0 for i in range(len(lines[0]))}

        beams[lines[0].find('S')] = 1
        for line in lines[1:]:
            splitters = {i for i, c in enumerate(line) if c == '^'}
            for splitter in splitters:
                beams[splitter - 1] += beams[splitter]
                beams[splitter + 1] += beams[splitter]
                beams[splitter] = 0

        return sum(beams.values())


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
