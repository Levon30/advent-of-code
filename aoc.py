import argparse
import cProfile
import importlib
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import benchmark
import utils

sys.path.insert(0, str(Path.cwd()))
sys.dont_write_bytecode = True

parser = argparse.ArgumentParser(prog='aoc', allow_abbrev=False)
subparsers = parser.add_subparsers(dest='subcommand')
make = subparsers.add_parser('make', help='Creates template and downloads input.txt.')
bmark = subparsers.add_parser('benchmark', help='Benchmark entire year.')

parser.add_argument('-y', '--year', nargs='?', default=str(utils.get_current_year()),
                    help='Defaults to the current year.')
make.add_argument('-y', '--year', nargs='?', default=str(utils.get_current_year()),
                    help='Defaults to the current year.')
bmark.add_argument('-y', '--year', nargs='?', default=str(utils.get_current_year()),
                   help='Defaults to the current year.')

parser.add_argument('-d', '--day', nargs='?', type=int, default=None,
                    help='Defaults to the current day in the specified year, if applicable.')
make.add_argument('-d', '--day', nargs='?', type=int, default=None,
                  help='Defaults to the current day in the specified year, if applicable.')

parser.add_argument('-t', '--test-input', action='store_true', help=(
    'Use test_input.txt instead of input.txt.'
))

parser.add_argument('-s', '--silent', action='store_true', help=(
    'Disables printing the solution.'
))

parser.add_argument('-p', '--profile', action='store_true', help=(
    'Profile your solution.'
))


def make_template(year: str, day: int) -> None:
    day_dir = Path(f'solutions/{year}/day{day:02}')
    day_dir.mkdir(parents=True, exist_ok=True)
    text = utils.download_input(year, day)
    with open(day_dir / 'input.txt', 'w') as f:
        f.write(text)
    test_input_dir = day_dir / 'test_input.txt'
    test_input_dir.touch()

    solutions_dir = day_dir / 'solution.py'
    if not solutions_dir.exists():
        with open('template.py', 'r') as template:
            content = template.read().replace(
                'year = -1',
                f'year = {year}'
            ).replace(
                'day = -1',
                f'day = {day}'
            )
        url = f'https://adventofcode.com/{year}/day/{day}'
        doc = f'"""Advent of Code {year}, Day {day}\n{url}"""'
        with open(solutions_dir, 'w') as solution:
            solution.write(f'{doc}\n\n{content}')


def run(year: str, day: int | None, test_input: bool, profile: bool, silent: bool) -> None:
    day_dir = Path(f'solutions/{year}/day{day:02}')
    path = f'solutions.{year}.day{day:02}.solution'

    try:
        solution_class = importlib.import_module(path).Solution
    except ModuleNotFoundError:
        print(f'No solution.py found in {day_dir}')
        sys.exit(1)

    solution = solution_class(use_test_input=test_input)
    start = time.perf_counter_ns()

    profiler = None
    try:
        if profile:
            profiler = cProfile.Profile()
            profiler.runcall(solution.run, not silent)
        else:
            solution.run(not silent)

    except utils.IncorrectResult as e:
        print(e.format())
    else:
        delay = time.perf_counter_ns() - start
        print(f'All problems passed in {delay/1_000_000:.02f}ms.')

    if profile:
        dump_profiler(profiler)


def dump_profiler(profiler: cProfile.Profile):
    with tempfile.NamedTemporaryFile(suffix='.prof', delete=False) as f:
        profile_path = Path(f.name)

    try:
        profiler.dump_stats(str(profile_path))
        proc = subprocess.Popen(["snakeviz", str(profile_path)], stdout=subprocess.DEVNULL)
        print('Showing profiler output.')
        try:
            time.sleep(2)
        finally:
            proc.terminate()
            proc.wait()
    finally:
        profile_path.unlink(missing_ok=True)


def main():
    args = parser.parse_args()
    sub = args.subcommand

    year = args.year
    if len(year) == 2:
        year = '20' + year

    if sub == 'benchmark':
        benchmark.benchmark(int(year))
        return

    day = args.day
    if day is None:
        day = utils.get_current_day(int(year))
    if day is None:
        parser.error('No day determined!')

    if not 1 <= day <= 25:
        parser.error(f'Day {day} not in interval [1, 25]')
    if day > 12 and int(year) > 2024:
        parser.error(f'Day {day} not in interval [1, 12]')

    if sub == 'make':
        make_template(year, day)
    else:
        run(args.year, args.day, args.test_input, args.profile, args.silent)


if __name__ == '__main__':
    main()
