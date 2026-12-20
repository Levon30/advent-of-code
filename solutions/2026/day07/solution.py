"""Advent of Code 2026, Day 7
https://adventofcode.com/2026/day/7"""

import abc
import typing
from collections import Counter

import base_solution


class Instruction(metaclass=abc.ABCMeta):

    waypoints: set[str]

    @classmethod
    def from_line(cls, line: list[str]):

        if line[2] == 'at':
            x, y = line[3].split(',')
            return AtInstruction(line[0], int(x), int(y))
        if line[2] == 'between':
            return BetweenInstruction(line[0], line[3], line[5])
        dx, dy = line[2].split(',')
        dx = int(dx)
        dy = int(dy)
        return FromInstruction(line[0], line[4], dx, dy)

    @abc.abstractmethod
    def solve_for(self, waypoint: str):
        pass


class AtInstruction(Instruction):
    def __init__(self, waypoint: str, x: int, y: int):
        self.waypoint = waypoint
        self.x = x
        self.y = y
        self.waypoints = {self.waypoint}

    def solve_for(self, waypoint: str):
        raise NotImplementedError

    def __str__(self):
        return f'{self.waypoint} at {self.x}, {self.y}'


class FromInstruction(Instruction):
    def __init__(self, a: str, b: str, dx: int, dy: int):
        # a = b + (dx,dy)
        self.a = a
        self.b = b
        self.dx = dx
        self.dy = dy
        self.waypoints = {self.a, self.b}

    def solve_for(self, waypoint: str) -> tuple[str, int, int]:
        if waypoint == self.a:
            return self.b, self.dx, self.dy
        return self.a, -self.dx, -self.dy

    def __str__(self):
        return f'{self.a} is {self.dx}, {self.dy} from {self.b}'


class BetweenInstruction(Instruction):
    def __init__(self, a: str, x: str, y: str):
        self.a = a
        self.x = x
        self.y = y
        self.waypoints = {self.a, self.x, self.y}

    def solve_for(self, waypoint: str) -> tuple[tuple[float, str], tuple[float, str]]:
        # If this function returns (c, 'x'), (d, 'y'), then
        # waypoint = c*'x' + d*'y'

        # 2A = X + Y
        if waypoint == self.a:
            return (1/2, self.x), (1/2, self.y)
        if waypoint == self.x:
            return (2, self.a), (-1, self.y)
        return (2, self.a), (-1, self.x)

    def __str__(self):
        return f'{self.a} between {self.x} and {self.y}'


def find_instruction(waypoint: str, instructions: list[Instruction]) -> Instruction:
    for instruction in instructions:
        if waypoint not in instruction.waypoints:
            continue

        instructions.remove(instruction)
        return instruction

    raise ValueError


def eliminate(waypoint: str,
              instructions: list[Instruction],
              waypoints: list[str],
              combination: list[int],
              offset: list[int]
              ) -> None:

    anchor_index = waypoints.index(waypoint)
    c = combination[anchor_index]
    if c == 0:
        return

    instruction = find_instruction(waypoint, instructions)

    if isinstance(instruction, AtInstruction):
        offset[0] += c*instruction.x
        offset[1] += c*instruction.y
        return

    if isinstance(instruction, FromInstruction):
        other, dx, dy = instruction.solve_for(waypoint)
        offset[0] += c*dx
        offset[1] += c*dy
        combination[waypoints.index(other)] += c
        combination[anchor_index] = 0
        eliminate(other, instructions, waypoints, combination, offset)
        return

    subst = []
    for d, other in instruction.solve_for(waypoint):
        combination[waypoints.index(other)] += c*d
        subst.append(other)

    combination[anchor_index] = 0

    for other in subst:
        eliminate(other, instructions, waypoints, combination, offset)


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 7


    test_solutions = 10185, 13797
    solutions = (14770, 18422), (10783, 16349)

    @base_solution.check(
        test=((10185, 13797), typing.cast(tuple[int, int], None)),
        problem=((14770, 18422), (10783, 16349))
    )
    def solve(self, text: str) -> tuple[tuple[int, int], tuple[int, int] | None]:
        instructions = []
        for line in text.split('\n'):
            instructions.append(Instruction.from_line(line.split(' ')))

        shovel = self.find_target('SHOVEL', instructions[::])
        x = None
        if not self.use_test_input:
            x = self.find_target('X', instructions)
        return shovel, x

    @staticmethod
    def find_target(target: str, instructions: list[Instruction]) -> tuple[int, int]:
        waypoints = set()
        for instruction in instructions:
            for waypoint in instruction.waypoints:
                waypoints.add(waypoint)
        # We remove all waypoints that only appear in one instruction (except for target)
        c = Counter(waypoint for instruction in instructions for waypoint in instruction.waypoints)
        singles = {waypoint for waypoint, n in c.items() if n == 1}
        singles.remove(target)

        for instruction in instructions[:]:
            if instruction.waypoints.intersection(singles):
                instructions.remove(instruction)

        # Now every waypoint (except for target) appears in exactly 2 instructions.
        waypoints = list(waypoints.difference(singles))
        combination = [1 if waypoint == target else 0 for waypoint in waypoints]
        offset = [0, 0]
        eliminate(target, instructions, waypoints, combination, offset)

        return int(offset[0]), int(offset[1])


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
