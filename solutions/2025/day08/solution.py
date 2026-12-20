"""Advent of Code 2025, Day 8
https://adventofcode.com/2025/day/8"""

import itertools

import base_solution

Point = tuple[int, int, int]

class Boxes:
    def __init__(self, text: str):
        lines = text.split('\n')
        self.num_boxes = len(lines)
        self.subboxes: dict[tuple[int, int, int], set[int]] = {}
        self.combinations: set[tuple[int, int]] = set()

        self.coordinates: list[Point] = []
        for line in lines:
            x, y, z = line.split(',', 2)
            x = int(x)
            y = int(y)
            z = int(z)
            self.coordinates.append((x, y, z))

        self.circuits = {i: {i} for i in range(self.num_boxes)}
        self.cached_distances: dict[tuple[Point, Point], int] = {}

    def get_bounds(self) -> tuple[int, int, int, int, int, int]:
        x0, y0, z0 = x1, y1, z1 = self.coordinates[0]
        for x, y, z in self.coordinates[1:]:
            x0 = min(x0, x)
            y0 = min(y0, y)
            z0 = min(z0, z)
            x1 = max(x1, x)
            y1 = max(y1, y)
            z1 = max(z1, z)
        return x0, y0, z0, x1, y1, z1

    def make_subboxes(self, n: int) -> None:
        self.subboxes = {(x, y, z): set() for x in range(n) for y in range(n) for z in range(n)}

        x0, y0, z0, x1, y1, z1 = self.get_bounds()
        dx, dy, dz = x1-x0+1, y1-y0+1, z1-z0+1
        sx, sy, sz = dx/n, dy/n, dz/n

        for i, (x, y, z) in enumerate(self.coordinates):
            bx = int((x-x0)/sx)
            by = int((y-y0)/sy)
            bz = int((z-z0)/sz)
            self.subboxes[bx, by, bz].add(i)

        assert all(subbox for subbox in self.subboxes.items())

    def make_combinations(self) -> None:
        self.combinations = set()
        for ((x0, y0, z0), subbox0), ((x1, y1, z1), subbox1) in itertools.combinations(self.subboxes.items(), 2):
            # print(x0, x1, y0, y1, z0, z1)
            if -1 <= x1-x0 <= 1 and -1 <= y1-y0 <= 1 and -1 <= z1-z0 <= 1:
                self.combinations.update({(i, j) for i in subbox0 for j in subbox1})

        for subbox in self.subboxes.values():
            self.combinations.update(set(itertools.combinations(subbox, 2)))

    def _make_subbox(self, x0, y0, z0, x1, y1, z1) -> set[int]:
        this = set()
        for i, (x, y, z) in enumerate(self.coordinates):
            if x0 <= x <= x1 and y0 <= y <= y1 and z0 <= z <= z1:
                this.add(i)
        return this

    def get_distance(self, a: Point, b: Point, cutoff: int | None) -> int | None:
        if (a, b) not in self.cached_distances:
            x0, y0, z0 = a
            x1, y1, z1 = b
            if cutoff is not None:
                dx = x0 - x1
                dx = -dx if dx < 0 else dx
                if dx > cutoff:
                    return None
                dy = y0 - y1
                dy = -dy if dy < 0 else dy
                if dy > cutoff:
                    return None
                dz = z0 - z1
                dz = -dz if dz < 0 else dz
                if dz > cutoff:
                    return None
            else:
                dx = x0 - x1
                dy = y0 - y1
                dz = z0 - z1

            self.cached_distances[a, b] = dx**2 + dy**2 + dz**2
        return self.cached_distances[a, b]

    def get_connections(self, cutoff: int) -> list[tuple[int, int, int]]:
        cutoff2 = cutoff**2
        distances = []
        burned = set()
        for i, j in self.combinations:
            a, b = self.coordinates[i], self.coordinates[j]
            d = self.get_distance(a, b, cutoff)
            if d is None or d > cutoff2:
                continue
            distances.append((i, j, d))
            burned.add((i, j))

        self.combinations.difference_update(burned)
        return sorted(distances, key=lambda item: item[2])

    def connect(self, i: int, j: int) -> None:
        if self.circuits[i] is self.circuits[j]:
            return
        old_j = self.circuits[j].copy()
        self.circuits[i].update(self.circuits[j])
        for k in old_j:
            self.circuits[k] = self.circuits[i]

    def get_a_result(self) -> int:
        out = []
        for circuit in self.circuits.values():
            if circuit in out:
                continue
            out.append(circuit)

        lens = [len(circuit) for circuit in out]
        lens.sort(reverse=True)
        x, y, z = lens[:3]
        return x*y*z


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 8

    @base_solution.check((40, 25272), (115885, 274150525))
    def solve(self, text: str) -> tuple[int, int]:
        boxes = Boxes(text)

        limit_a = 10 if self.use_test_input else 1000
        boxes.make_subboxes(n=1 if self.use_test_input else 10)
        boxes.make_combinations()

        a = 0
        k = 0
        cutoff = 20000

        while True:
            connections = boxes.get_connections(cutoff)
            for i, j, _ in connections:
                boxes.connect(i, j)

                k += 1
                if k == limit_a:
                    a = boxes.get_a_result()

                if len(boxes.circuits[0]) == boxes.num_boxes:
                    return a, boxes.coordinates[i][0] * boxes.coordinates[j][0]
            cutoff *= 2


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
