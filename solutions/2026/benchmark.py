from pathlib import Path
import importlib.util
import sys
import time
import matplotlib.pyplot as plt

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
results = []

for day_dir in sorted(ROOT.glob('day[0-9][0-9]')):
    day_number = day_dir.name[-2:]
    path = day_dir / f'solution.py'

    if not path.is_file():
        continue

    module = importlib.import_module(f'day{day_number}.solution')
    start = time.perf_counter()
    module.Solution().run(False)
    elapsed = (time.perf_counter() - start) * 1000
    results.append((day_number, elapsed))

    # print(f'Day {day_number}: {elapsed:.3f} ms')


results.sort(key=lambda x: x[0])

if not results:
    print('No solutions found.')
    sys.exit(0)

total = sum(ms for _, ms in results)
labels = [str(int(day)) for day, _ in results]
times = [ms for _, ms in results]

fig, ax = plt.subplots(figsize=(11, 8))

def autopct(p: float) -> str:
    if p < 5:
        return ''
    return f'{p:.1f}%\n{p/100*total/1000:.2f}s'

wedges, _, _ = ax.pie(
    times,
    labels=labels,
    labeldistance=1.05,
    autopct=autopct,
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

ax.set_title(f'Advent of Code Benchmark\nTotal: {total:.2f} ms')

plt.tight_layout()
if total < 900:
    plt.show()
