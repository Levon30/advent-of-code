"""Advent of Code 2025, Day 11
https://adventofcode.com/2025/day/11"""

import functools

import base_solution


class Machine:
    def __init__(self, text: str):
        # If we don't manually include this, this function won't add it
        # since there's no machine connected to the output of out.

        ids: dict[str, int] = {'out': 0}
        self.outputs: dict[int, tuple[int, ...]] = {}

        devices = []
        for line in text.split('\n'):
            source, targets = line.split(': ', 1)
            devices.append((source, targets.split(' ')))

        for i, (source, _) in enumerate(devices):
            ids[source] = i+1

        known_devices = set(ids.keys())

        for source, targets in devices:
            this = tuple(ids[target] for target in targets if target in known_devices)
            self.outputs[ids[source]] = this

        self.you = ids.get('you', None)
        self.svr = ids.get('svr', None)
        self.dac = ids.get('dac', None)
        self.fft = ids.get('fft', None)

    @functools.cache
    def find_path(self, start: int, visited_dac=False, visited_fft=False) -> int:

        if start == 0:
            if visited_dac and visited_fft:
                return 1
            return 0

        if start not in self.outputs:
            return 0

        visited_dac = visited_dac or start == self.dac
        visited_fft = visited_fft or start == self.fft

        return sum(
            self.find_path(device, visited_dac, visited_fft) for device in self.outputs[start]
        )


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 11

    @base_solution.check((5, 2), (555, 502447498690860))
    def solve(self, text: str) -> tuple[int, int]:

        if self.use_test_input:
            a, b = text.split('\n\n')
            machine1 = Machine(a)
            machine2 = Machine(b)
            return (
                machine1.find_path(machine1.you, True, True),
                machine2.find_path(machine2.svr)
            )

        machine = Machine(text)
        return (
                machine.find_path(machine.you, True, True),
                machine.find_path(machine.svr)
            )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
