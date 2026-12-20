"""Advent of Code 2025, Day 10
https://adventofcode.com/2025/day/10"""

import functools
import heapq

import base_solution


class Problem:

    def __init__(self, states: set[int], buttons: list[frozenset[int]], joltages: list[int]):
        self.states = states
        self.buttons = buttons
        self.joltages = tuple(joltages)

        self.button_lens = tuple(len(button) for button in buttons)
        self.longest_button = max(self.button_lens)

        # width, height and rows of the matrix
        self.width = len(self.buttons)
        self.height = len(self.joltages)
        self.rows = []
        # We encode the rows of the matrix as integers for fast computation.
        # The bit of row j at position i (from the right) is 1 iff the i-th button contains j.
        # This means if we write the matrix as a 0,1-array, we read the rows left-to-right.
        for i in range(self.height):
            self.rows.append(sum(1 << j for j, button in enumerate(self.buttons) if i in button))

        self.echelon_rows = self.rows.copy()
        self.row_operations: list[tuple[int, int]] = []
        self.pivots: list[tuple[int, int]] = []
        self.frees: set[int] = set()
        # This performs gaussian elimination on the matrix.
        # This mutates self.rows and sets the above 3 variables.
        self._gauss()

    @classmethod
    def from_line(cls, line: str) -> 'Problem':
        a, *b, c = line.split(' ')
        states = {i for i, c in enumerate(a[1:-1]) if c == '#'}
        buttons = []
        for button in b:
            set_button = {int(i) for i in button[1:-1].split(',')}
            buttons.append(frozenset(set_button))
        joltages = [int(j) for j in c[1:-1].split(',')]
        return cls(states, buttons, joltages)

    def _gauss(self) -> None:
        """Performs Gaussian elimination to get M into row echelon form.
        Also keeps track of the row operations performed."""

        rows = self.echelon_rows

        # This stores a pivot together with its row index.
        unfinished_rows = set(range(len(rows)))

        for column in range(self.width):
            # Grab the first unfinished row that contains a 1 in column
            pivot_row = next((i for i in unfinished_rows if (rows[i] >> column) & 1), None)

            if pivot_row is None:
                self.frees.add(column)
                continue

            unfinished_rows.remove(pivot_row)
            self.pivots.append((column, pivot_row))
            row = rows[pivot_row]

            # We eliminate all other 1s in column.
            for i, other in enumerate(rows):
                if i == pivot_row:
                    continue
                if (other >> column) & 1:
                    self.row_operations.append((pivot_row, i))
                    rows[i] ^= row

    @staticmethod
    def encode(states: set[int]) -> int:
        """Encode the state into a number."""
        b = 0
        for i in states:
            b |= 1 << i
        return b

    @functools.cache
    def get_all_solutions(self, b: int) -> set[int]:
        """Returns list of all solutions.
        A solution consists of the button_ids needed to press."""

        # Apply row_operations to states
        for i, j in self.row_operations:
            b ^= ((b >> i) & 1) << j

        for i, row in enumerate(self.echelon_rows):
            # 0 row with non-zero solution
            if row == 0 and (b >> i) & 1:
                return set()

        points = [0]

        frees = self.frees.copy()
        for pivot, row_index in self.pivots[::-1]:
            row = self.echelon_rows[row_index]
            # Every free past pivot copies the solutions.
            for free in frees.copy():
                if free < pivot:
                    continue
                val = 1 << free
                points += [p | val for p in points]
                frees.remove(free)

            # Now we calculate the (forced) value at the pivot for each solution.
            for i, point in enumerate(points):
                if ((point & row).bit_count() % 2) != ((b >> row_index) & 1):
                    points[i] = point | (1 << pivot)

        # assert not frees
        # This works iff there are no free columns
        # before the first pivot column.
        # This is true in our case because there are no empty buttons.

        return set(points)

    def solve_a(self) -> int:
        best = len(self.buttons)
        for solution in self.get_all_solutions(self.encode(self.states)):
            best = min(best, solution.bit_count())
        return best

    @functools.cache
    def get_disabled_buttons(self, joltages: tuple[int, ...]) -> int:
        disabled_buttons = 0
        for i, j in enumerate(joltages):
            if j == 0:
                disabled_buttons |= self.rows[i]
        return disabled_buttons

    @functools.cache
    def get_longest_button(self, disabled_buttons: int) -> int | None:
        # Returns the longest button that is currently legal to press
        return max(l for i, l in enumerate(self.button_lens) if not (1 << i) & disabled_buttons)

    def heuristic(self, joltages: tuple[int, ...], multiplier: int, disabled_buttons: int
                  ) -> int | None:
        # We assume that every joltage is removed as quickly as possible,
        # i.e. with the longest button that we can press.
        longest = self.get_longest_button(disabled_buttons)
        return ((sum(joltages) + longest - 1) // longest) * multiplier

    @functools.cache
    def press_buttons(self, solution: int) -> list[int]:
        # row[i] is 1 if button contains joltage i.
        # Therefore, bitwise AND-ing that with solution and getting
        # the bit count yields the presses of that joltage.
        return [(row & solution).bit_count() for row in self.rows]

    def solve_b(self) -> int:
        # We search the best solution this using A*.

        heuristic = self.heuristic

        # (f_cost, -g_cost, joltages, multiplier, disabled_buttons)
        g_costs: dict[tuple[tuple[int, ...], int], int] = {(self.joltages, 1): 0}
        states = [(heuristic(self.joltages, 1, 0), 0, self.joltages, 1, 0)]

        new_items = []
        all_disabled_buttons = (1 << self.width) - 1

        while states or new_items:
            if new_items:
                state = heapq.heappushpop(states, new_items[0])
                new_items = []
            else:
                state = heapq.heappop(states)

            f_cost, neg_g, joltages, multiplier, disabled_buttons = state

            if not any(joltages):
                # We popped a goal state
                return -neg_g

            if -neg_g > g_costs[joltages, multiplier]:
                # Stale state
                continue

            b = sum((j & 1) << i for i, j in enumerate(joltages))
            solutions = self.get_all_solutions(b)

            for solution in solutions:

                new_joltages = tuple(
                    (j - p)//2
                    for j, p in zip(joltages, self.press_buttons(solution))
                )

                if any(j < 0 for j in new_joltages):
                    continue

                new_disabled_buttons = self.get_disabled_buttons(new_joltages)
                not_goal = any(new_joltages)

                if new_disabled_buttons == all_disabled_buttons and not_goal:
                    continue

                g_score = -neg_g + solution.bit_count() * multiplier
                new_multiplier = multiplier * 2

                g_cost_key = new_joltages, new_multiplier
                if g_cost_key in g_costs and g_costs[g_cost_key] <= g_score:
                    # We already found something better.
                    continue

                g_costs[g_cost_key] = g_score
                if not_goal:
                    h_score = heuristic(new_joltages, new_multiplier, new_disabled_buttons)
                else:
                    h_score = 0
                new_items.append((g_score + h_score, -g_score,
                                  new_joltages, new_multiplier, new_disabled_buttons))

            for item in new_items[1:]:
                heapq.heappush(states, item)

        raise ValueError


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 10

    @base_solution.check((7, 33), (475, 18273))
    def solve(self, text: str) -> tuple[int, int]:
        problems = [Problem.from_line(line) for line in text.split('\n')]

        return (
            sum(problem.solve_a() for problem in problems),
            sum(problem.solve_b() for problem in problems)
        )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
