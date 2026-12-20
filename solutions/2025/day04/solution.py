"""Advent of Code 2025, Day 4
https://adventofcode.com/2025/day/4"""

import base_solution


def get_surrounds(x: int, y: int) -> set[tuple[int, int]]:
    surrounds = set()
    for a in range(-1, 2):
        for b in range(-1, 2):
            if a == b == 0:
                continue
            surrounds.add((x+a, y+b))
    return surrounds


class Grid:
    def __init__(self, text: str):

        self.paper_ids: dict[tuple[int, int], int] = {}
        self.paper: list[tuple[int, int]] = []
        self.surrounding: list[set[int]] = []

        running_id = 0
        for y, row in enumerate(text.split('\n')):
            for x, char in enumerate(row):
                if char == '@':
                    self.paper_ids[(x, y)] = running_id
                    running_id += 1
                    self.paper.append((x, y))
                    self.surrounding.append(set())

        for paper, surrounding in zip(self.paper, self.surrounding):
            for x, y in get_surrounds(*paper):
                if (x, y) in self.paper_ids:
                    surrounding.add(self.paper_ids[x, y])

    def remove_accessible(self) -> int:
        removed = set()
        updated = set(range(len(self.paper)))
        while updated:
            new_updated = set()
            for paper in updated:
                surr = self.surrounding[paper]
                if len(surr) >= 4:
                    continue
                removed.add(paper)
                for other_paper in surr:
                    self.surrounding[other_paper].remove(paper)
                    new_updated.add(other_paper)
            updated = new_updated.difference(removed)
        return len(removed)


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 4

    @base_solution.check((13, 43), (1551, 9784))
    def solve(self, text: str) -> tuple[int, int]:
        grid = Grid(text)
        return (
            len([None for surr in grid.surrounding if len(surr) < 4]),
            grid.remove_accessible()
        )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
