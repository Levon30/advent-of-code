import importlib
import pathlib
from functools import wraps
from typing import TYPE_CHECKING, final

import utils

if TYPE_CHECKING:
    from collections.abc import Callable

RESULT = int | str | None


class BaseSolution:

    year = None
    day = None

    def __init__(self, use_test_input=False):
        self.use_test_input = use_test_input
        self.input = self.read_input(use_test_input)

    def solve(self, text: str) -> tuple[RESULT, RESULT]:
        return self.part_a(text), self.part_b(text)

    def part_a(self, text: str) -> RESULT | None:
        return None

    def part_b(self, text: str) -> RESULT | None:
        return None

    @final
    def _read_input_file(self, filename: str) -> str:
        module = importlib.import_module(self.__class__.__module__)
        input_path = pathlib.Path(module.__file__).parent / filename
        return input_path.read_text().strip()

    @final
    def read_input(self, use_test_input: bool) -> str:
        filename = 'test_input.txt' if use_test_input else 'input.txt'
        return self._read_input_file(filename)

    @final
    def run(self, output: bool = True) -> None:
        a, b = self.solve(self.input)
        if not output:
            return
        if a is not None:
            print(f'Part 1: {a}')
        if b is not None:
            print(f'Part 2: {b}')


def check[S: BaseSolution, R](
        test: R | None,
        problem: R | None = None
) -> Callable[[Callable[[S, str], R]], Callable[[S, str], R]]:

    def decorator(func: Callable[[S, str], R]) -> Callable[[S, str], R]:

        @wraps(func)
        def inner(self: S, text: str) -> R:

            if self.use_test_input:
                expected = test
                title = 'Test'
            else:
                expected = problem
                title = 'Problem'

            result = func(self, text)

            if expected is None:
                return result

            if func.__name__ == 'solve':
                checks = (('A', expected[0], result[0]), ('B', expected[1], result[1]))
            else:
                checks = (func.__name__[-1].upper(), expected, result),

            for part, e, g in checks:
                if result is not None and e is not None and g != e:
                    raise utils.IncorrectResult(year=self.year, day=self.day,
                                                expected=e, got=g, title=f'{title} {part}')

            return result

        return inner

    return decorator
