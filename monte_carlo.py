import matplotlib.pyplot as plt
import random
from randomized_quicksort import RandomizedQuickSort

def plot_monte_carlo() -> None:
    sizes = (16, 32, 64, 128, 256, 512)
    trial_count = 40
    means = []
    lower_percentiles = []
    upper_percentiles = []
    expected_comparisons = []

    for size in sizes:
        counts = []
        for _ in range(trial_count):
            l = list(range(size))
            random.shuffle(l)
            sorter = RandomizedQuickSort(l)
            sorter.sort(0, size - 1)
            counts.append(sorter.comparisons)

        counts.sort()
        means.append(sum(counts) / trial_count)
        lower_percentiles.append(counts[int((trial_count - 1) * 0.1)])
        upper_percentiles.append(counts[int((trial_count - 1) * 0.9)])

        harmonic_number = sum(1 / k for k in range(1, size + 1))
        expected_comparisons.append(
            2 * (size + 1) * harmonic_number - 4 * size
        )

    _, ax = plt.subplots()
    ax.plot(sizes, means, marker="o", label=f"Monte Carlo mean ({trial_count} runs)")
    ax.fill_between(
        sizes,
        lower_percentiles,
        upper_percentiles,
        alpha=0.2,
        label="10th-90th percentile",
    )
    ax.plot(
        sizes,
        expected_comparisons,
        linestyle="--",
        label="Theory: expected comparisons (n log n)",
    )
    ax.set_xscale("log", base=2)
    ax.set_xticks(sizes, labels=[str(size) for size in sizes])
    ax.set_title("Randomized Quicksort: Monte Carlo Scaling")
    ax.set_xlabel("Input size n (distinct keys)")
    ax.set_ylabel("Key comparisons")
    ax.grid(True, alpha=0.3)
    ax.legend()
