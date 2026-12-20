"""Advent of Code 2025, Day 9
https://adventofcode.com/2025/day/9"""

import itertools

import base_solution

Point = tuple[int, int]
# {[x, y]: ((x_min, x_max), (y_min, y_max))}
cache_type = tuple[tuple[int, int], tuple[int, int]]


class Edge:
    def __init__(self, p: Point, q: Point):
        self.p: Point = p
        self.q: Point = q
        self.horizontal = p[1] == q[1]
        self.vertical = not self.horizontal

        if self.horizontal:
            self.sign = self.p[0] < self.q[0]
        else:
            self.sign = self.p[1] < self.q[1]

        self.clockwise = None

    def contains(self, x: int) -> bool:
        """Checks whether the value is contained on this edge.
        If self.horizontal, the passed value ie the x coordinate.
        If self.vertical, the passed value is the y coordinate."""
        if self.vertical:
            a, b = self.p[1], self.q[1]
        else:
            a, b = self.p[0], self.q[0]

        if b < a:
            a, b = b, a
        return a <= x <= b

    def __str__(self):
        return str((self.p, self.q))


class Board:
    def __init__(self, coordinates: list[Point]):
        num = len(coordinates)

        self.edges: list[Edge] = []
        self.horizontals: list[Edge] = []
        self.verticals: list[Edge] = []

        all_coordinates = set.union(*[{x, y} for x, y in coordinates])
        self.large = max(all_coordinates)

        self.cache: dict[Point, cache_type] = {}

        # Here we check which edges are clockwise and counterclockwise
        # (that means, the edge after that makes a clockwise turn)

        previous = Edge(coordinates[0], coordinates[1])
        self.edges.append(previous)
        for i, p in enumerate(coordinates[1:]):
            if i == num - 2:
                j = 0
            else:
                j = i + 2
            q = coordinates[j]
            edge = Edge(p, q)
            self.edges.append(edge)
            previous.clockwise = previous.vertical ^ (previous.sign ^ edge.sign)
            previous = edge

        self.edges[-1].clockwise = self.edges[-1].vertical ^ (self.edges[-1].sign ^ self.edges[0].sign)

        for edge in self.edges:
            if edge.vertical:
                self.verticals.append(edge)
                continue
            self.horizontals.append(edge)

        cw = sum(1 for edge in self.edges if edge.clockwise)
        # self.clockwise tells us whether more edges go cw than ccw.
        # If so, the interior is to the right side of all edges.
        self.clockwise = cw > num // 2
        assert abs(2 * cw - num) == 4

        self.bloat()

    def bloat(self):
        # We now bloat the polygon, moving all corners x -> 2x ± 1
        # to make the square containment check easier.

        self.large = 2 * self.large + 1

        inc_x = inc_y = None
        edge = self.edges[0]
        if edge.vertical:
            inc_x = edge.sign ^ self.clockwise
        else:
            inc_y = not edge.sign ^ self.clockwise

        for edge in self.edges:
            if edge.vertical:
                inc_y = edge.sign ^ edge.clockwise ^ self.clockwise
            else:
                inc_x = edge.sign ^ edge.clockwise ^ self.clockwise
            edge.q = (2*edge.q[0] + (1 if inc_x else -1), 2*edge.q[1] + (1 if inc_y else -1))

        for i, edge in enumerate(self.edges):
            edge.p = self.edges[i-1].q

    def check_point(self, point: Point) -> cache_type:
        """For a given point, we store the maximal
        horizontal and vertical line segment passing through the point
        that is contained in the polygon."""
        x, y = point
        left = 0
        right = self.large
        for edge in self.verticals:
            if not edge.contains(y):
                continue
            if edge.p[0] > x:
                right = edge.p[0] if edge.p[0] < right else right
                continue
            left = edge.p[0] if edge.p[0] > left else left

        up = self.large
        down = 0
        for edge in self.horizontals:
            if not edge.contains(x):
                continue
            if edge.p[1] > y:
                up = edge.p[1] if edge.p[1] < up else up
                continue
            down = edge.p[1] if edge.p[1] > down else down

        ret = self.cache[point] = ((left, right), (down, up))
        return ret

    def contains_rectangle(self, p: Point, q: Point) -> bool:
        # Rectangle is contained iff all points on the boundary are contained.

        if p not in self.cache:
            self.check_point(p)
        if q not in self.cache:
            self.check_point(q)

        x0, y0 = p
        x1, y1 = q
        if x1 < x0:
            x0, x1 = x1, x0
        if y1 < y0:
            y0, y1 = y1, y0

        (x_min, x_max), (y_min, y_max) = self.cache[p]
        if not (x_min < x0 and x1 < x_max):
            return False
        if not (y_min < y0 and y1 < y_max):
            return False

        (x_min, x_max), (y_min, y_max) = self.cache[q]
        if not (x_min < x0 and x1 < x_max):
            return False
        if not (y_min < y0 and y1 < y_max):
            return False

        return True

    def get_max_area(self, coordinates: list[Point]) -> int:
        """Idea: We want to generate over all tuples (i, j) where i and j
        correspond to the i-th and j-th coordinates.
        Instead of using itertools.combinations, we just
        naively start with i=0 and find the j which maximises the area,
        then we set the next i to this optimal j and so on.
        """
        num = len(coordinates)
        indices = set(range(num))

        distance = 0
        next_i = None

        while indices:

            if next_i is not None:
                i = next_i
                indices.remove(next_i)
            else:
                i = indices.pop()
            next_i = None

            for j in indices:

                x, y = coordinates[i]
                u, v = coordinates[j]
                dx = x - u
                dx = -dx if dx < 0 else dx
                dy = y - v
                dy = -dy if dy < 0 else dy
                d = (dx + 2) * (dy + 2)

                if d <= distance:
                    continue

                if self.contains_rectangle(coordinates[i], coordinates[j]):
                    distance = d
                    if j in indices:
                        next_i = j

        return distance // 4


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 9

    @base_solution.check(50, 4733727792)
    def part_a(self, text: str) -> int:
        lines = text.split('\n')
        lines = (line.split(',') for line in lines)
        coordinates = [(int(x), int(y)) for x, y in lines]

        distance = 0
        for (x0, y0), (x1, y1) in itertools.combinations(coordinates, 2):
            dx = x1 - x0
            dx = -dx if dx < 0 else dx
            dy = y1 - y0
            dy = -dy if dy < 0 else dy
            d = (dx + 1) * (dy + 1)
            if d > distance:
                distance = d

        return distance

    @base_solution.check(24, 1566346198)
    def part_b(self, text: str) -> int:
        lines = text.split('\n')
        coordinates = []
        for line in lines:
            x, y = line.split(',')
            coordinates.append((int(x), int(y)))

        board = Board(coordinates)
        b_coordinates = [(2*x, 2*y) for x, y in coordinates]
        return board.get_max_area(b_coordinates)

if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
