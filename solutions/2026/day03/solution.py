"""Advent of Code 2026, Day 3
https://adventofcode.com/2026/day/3"""

import itertools

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 3

    @base_solution.check((47, 217), (364, 1594))
    def solve(self, text: str) -> tuple[int, int]:
        if self.use_test_input:
            a, b = text.split('\n\n\n')
            return (
                sum(type(self).part_a(self, forest) for forest in a.split('\n\n')),
                sum(type(self).part_b(self, forest) for forest in b.split('\n\n'))
            )
        return super().solve(text)

    def part_a(self, text: str) -> int:

        rows = text.split('\n')
        trees = [[char == '#' for char in row] for row in rows]
        height, width = len(rows), len(trees[0])
        assert height == width

        squares = 0

        for y, row in enumerate(rows):
            for x, column in enumerate(row):
                if column != '#':
                    continue
                dist = min(width - x, height - y)
                for i in range(1, dist):
                    if trees[y][x + i] and trees[y + i][x] and trees[y + i][x + i]:
                        squares += 1

        return squares

    def part_b(self, text: str) -> int:

        trees: list[tuple[int, int]] = []
        for y, row in enumerate(text.split('\n')):
            for x, char in enumerate(row):
                if char == '#':
                    trees.append((x, y))

        tree_set = set(trees)
        total = 0

        for a, b in itertools.combinations(trees, 2):
            dx = b[0] - a[0]
            dy = b[1] - a[1]

            if (dx-dy) % 2:
                continue

            adx = -dx if dx < 0 else dx
            ady = -dy if dy < 0 else dy

            if adx < ady or dx == dy:
                continue

            blue = (dx-dy) // 2
            if (b[0] - blue, a[1] - blue) in tree_set and (a[0] + blue, b[1] + blue) in tree_set:
                total += 1

        return total


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
