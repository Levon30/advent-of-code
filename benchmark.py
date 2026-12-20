import pathlib
import importlib.util
import sys
import time
import matplotlib.pyplot as plt
import matplotlib as mpl


sys.dont_write_bytecode = True


def _make_autopct(total):
    def inner(p: float) -> str:
        if p < 5:
            return ''
        return f'{p:.1f}%\n{p/100*total/1000:.2f}s'
    return inner


def benchmark(year: int):
    root = pathlib.Path(f'solutions/{year}')
    results = []

    for day_dir in sorted(root.glob('day[0-9][0-9]')):
        day_number = day_dir.name[-2:]
        path = day_dir / f'solution.py'

        if not path.is_file():
            continue

        module = importlib.import_module(f'solutions.{year}.day{day_number}.solution')
        start = time.perf_counter()
        module.Solution().run(False)
        elapsed = (time.perf_counter() - start) * 1000
        results.append((day_number, elapsed))

        print(f'Day {day_number}: {elapsed:.3f} ms')

    if not results:
        print('No solutions found.')
        sys.exit(0)

    results.sort(key=lambda x: x[0])

    total = sum(ms for _, ms in results)
    labels = [str(int(day)) for day, _ in results]
    times = [t for _, t in results]

    fig, ax = plt.subplots(figsize=(11, 8))

    wedges, _, _ = ax.pie(
        times,
        labels=labels,
        labeldistance=1.05,
        autopct=_make_autopct(total),
        startangle=90,
        counterclock=False,
    )

    legend_labels = [
        f'Day {day}: {ms:.2f} ms'
        for day, ms in results
    ]

    ax.legend(
        wedges,
        legend_labels,
        title='Execution times',
        loc='center left',
        bbox_to_anchor=(1, 0, 0.5, 1),
    )

    ax.set_title(f'Advent of Code {year} Benchmark\nTotal: {total:.2f} ms')

    plt.tight_layout()
    mpl.rcParams['savefig.directory'] = str(root)
    plt.show()


if __name__ == '__main__':
    benchmark(2025)