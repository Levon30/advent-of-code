"""Advent of Code 2025, Day 12
https://adventofcode.com/2025/day/12"""


import base_solution


class Piece:
    def __init__(self, text: str):
        self.size = text.count('#')


class Problem:
    def __init__(self, width: int, height: int,
                 pieces: list[Piece],
                 pieces_left: list[int]):
        self.width = width
        self.height = height
        self.pieces = pieces
        self.pieces_left = pieces_left

    @classmethod
    def from_line(cls, line: str, pieces: list[Piece]) -> 'Problem':
        dim, s_pieces = line.split(': ', 1)
        x, y = dim.split('x', 1)
        pieces_left = [int(p) for p in s_pieces.split(' ')]
        return cls(int(x), int(y), pieces, pieces_left)

    def get_required_space(self) -> int:
        return sum(left * piece.size for piece, left in zip(self.pieces, self.pieces_left))

    def cheese(self) -> bool:
        squares = (self.width // 3) * (self.height // 3)
        return sum(self.pieces_left) <= squares

    def solve(self) -> bool:
        if self.cheese():
            return True
        if self.get_required_space() > self.width*self.height:
            return False
        raise ValueError


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 12

    @base_solution.check(None, 433)
    def part_a(self, text: str) -> int:

        pieces: list[Piece] = []

        *s_pieces, s_problems = text.split('\n\n')
        for s_piece in s_pieces:
            pieces.append(Piece(s_piece[s_piece.find('\n'):]))
        problems = [Problem.from_line(p, pieces) for p in s_problems.split('\n')]

        return sum(problem.solve() for problem in problems)


if __name__ == '__main__':
    Solution(False).run()
