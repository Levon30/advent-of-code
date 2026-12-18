"""Advent of Code 2026, Day 6
https://adventofcode.com/2026/day/6"""

import math

import numpy as np

import base_solution

CONNECTIONS_TYPE = dict[int, set[int]]
SQUARE_TYPE = list[list[int | None]]


def parse_input(text: str) -> CONNECTIONS_TYPE:
    ids = set(text.replace(',', '-').replace('\n', '-').split('-'))

    connections = {int(i): set() for i in ids}
    for line in text.split('\n'):
        a, other = line.split('-')
        a = int(a)
        bs = other.split(',')
        for b in bs:
            b = int(b)
            connections[a].add(b)
            connections[b].add(a)

    return connections


def remove_connections(connections: CONNECTIONS_TYPE, removal: set[int]) -> None:
    for i in removal:
        del connections[i]
    for i, conn in connections.items():
        connections[i].difference_update(removal)


def solve_a(text: str) -> int:
    connections = parse_input(text)
    while len(connections) > 1:
        removal = {i for i, conn in connections.items() if len(conn) < 4}
        remove_connections(connections, removal)

    return next(iter(connections))


class Square:
    def __init__(self, width: int):
        self.rows: list[list[int | None]] = [[None for _ in range(width)] for _ in range(width)]

    def pprint(self) -> None:
        width = 5

        for row in self.rows:
            print(''.join(
                f'{"?" if value is None else value:>{width}}'
                for value in row
            ))

    def pprint_2(self) -> None:
        for row in self.rows:
            print(''.join(
                f'{" " if value is None else "."}'
                for value in row
            ))

    def _reconstruct(
            self,
            layer: int,
            connections: CONNECTIONS_TYPE,
            top_left: int,
            right: int) -> None:
        frame = {i for i, conn in connections.items() if len(conn) < 4}
        assert top_left in frame and right in frame

        # top_left is connected to 2 more nodes, which are both connected
        # to the top_left node one layer down. We find this new top_left node.
        a, b = connections[top_left]
        inters = connections[a].intersection(connections[b])
        inters.remove(top_left)
        new_top_left = inters.pop()

        self.rows[layer][layer] = top_left
        self.rows[layer][layer+1] = right
        x, y = layer+1, layer
        dire = 0
        dirs = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]
        this_node = right
        used = {top_left, right}
        while dire < 4:
            dx, dy = dirs[dire]
            while True:
                x += dx
                y += dy
                conn = connections[this_node].intersection(frame).difference(used)
                if len(conn) == 0:
                    break
                this_node = conn.pop()
                self.rows[y][x] = this_node
                used.add(this_node)
                if len(connections[this_node]) == 2:
                    break
            dire += 1

        if len(frame) == 8:
            # We manually finish the square and return early.
            removal = {i for i, conn in connections.items() if len(conn) < 4}
            remove_connections(connections, removal)
            self.rows[layer+1][layer+1] = new_top_left
            return

        # There is still more work to do. We find the node right of new_top_left.
        # The node at (layer+2, layer) is connected to exactly one node not on the frame.
        # This node will become new_right.
        new_right = connections[self.rows[layer][layer+2]].difference(frame).pop()
        removal = {i for i, conn in connections.items() if len(conn) < 4}
        remove_connections(connections, removal)
        self._reconstruct(layer+1, connections, new_top_left, new_right)

    def reconstruct(self, connections: CONNECTIONS_TYPE) -> None:
        corners = {i for i, conn in connections.items() if len(conn) == 2}
        top_left = next(iter(corners))
        right = tuple(connections[top_left])[0]

        self._reconstruct(0, connections, top_left, right)


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 6

    @base_solution.check(6, 535)
    def part_a(self, text: str) -> tuple[int, int]:
        pass

    @base_solution.check((12, 22), (41, 37))
    def part_b(self, text: str) -> tuple[int, int]:
        connections = parse_input(text)
        num = len(connections)
        width = int(math.sqrt(num))
        assert width*width == num
        square = Square(width)
        square.reconstruct(connections)
        # pprint_square(square)
        # pprint_square_2(square)

        if len(square.rows) > 3:
            extra_data = [None, (47, 30), (29, 59), (56, 35)]
            target = 2026
        else:
            extra_data = [None, (11, 20), (10, 22), (12, 20)]
            target = 7

        coordinates = {}
        for y, row in enumerate(square.rows):
            for x, node in enumerate(row):
                if node <= 3 or node == target:
                    coordinates[node] = (x, y)

        t = target
        v1 = np.array((coordinates[2][0] - coordinates[1][0], coordinates[2][1] - coordinates[1][1]))
        v2 = np.array((coordinates[3][0] - coordinates[1][0], coordinates[3][1] - coordinates[1][1]))
        vt = np.array((coordinates[t][0] - coordinates[1][0], coordinates[t][1] - coordinates[1][1]))
        w1 = np.array((extra_data[2][0] - extra_data[1][0], extra_data[2][1] - extra_data[1][1]))
        w2 = np.array((extra_data[3][0] - extra_data[1][0], extra_data[3][1] - extra_data[1][1]))
        w0 = np.array(extra_data[1])

        a, b = np.linalg.solve(np.column_stack((v1, v2)), vt)
        result = w0 + a*w1 + b*w2
        return int(result[0]), int(result[1])


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
