import random
import time
import matplotlib.pyplot as plt

def insertion_sort_stats(arr):
    """Sorts a copy of arr and returns (sorted_arr, comparisons, shifts)."""
    a = arr.copy()
    comparisons = 0
    shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comparisons, shifts

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    res, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i]); i += 1
        else:
            res.append(right[j]); j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res

def run_experiments():
    sizes = [100, 500, 1000, 2500, 5000]
    data_types = ["Sorted", "Random", "Reversed"]
    results = {dt: {"time": [], "comps": [], "shifts": [], "merge_time": []} for dt in data_types}

    for dt in data_types:
        print(f"\n=== {dt} Input ===")
        for n in sizes:
            if dt == "Sorted":
                data = list(range(n))
            elif dt == "Reversed":
                data = list(range(n, 0, -1))
            else:
                data = [random.randint(0, n) for _ in range(n)]

            t0 = time.perf_counter()
            _, comps, shifts = insertion_sort_stats(data)
            t_ins = time.perf_counter() - t0

            t1 = time.perf_counter()
            merge_sort(data)
            t_mrg = time.perf_counter() - t1

            results[dt]["time"].append(t_ins)
            results[dt]["comps"].append(comps)
            results[dt]["shifts"].append(shifts)
            results[dt]["merge_time"].append(t_mrg)

            print(f"n={n:<5} | Time: {t_ins:.5f}s | Merge: {t_mrg:.5f}s | Comps: {comps:<9} | Shifts: {shifts:<9}")

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    for dt in data_types:
        axes[0].plot(sizes, results[dt]["time"], marker='o', label=f"Insertion ({dt})")
    axes[0].plot(sizes, results["Random"]["merge_time"], marker='s', linestyle='--', label="Merge Sort (Random)")
    axes[0].set_title("Empirical Runtime: Insertion Sort vs Merge Sort")
    axes[0].set_xlabel("Input Size (n)")
    axes[0].set_ylabel("Time (seconds)")
    axes[0].legend()
    axes[0].grid(True)

    n_norm = [n / sizes[-1] for n in sizes]
    o_n = n_norm
    o_n2 = [x ** 2 for x in n_norm]

    axes[1].plot(sizes, o_n, linestyle=':', color='green', linewidth=2, label="Theoretical O(n)")
    axes[1].plot(sizes, o_n2, linestyle=':', color='red', linewidth=2, label="Theoretical O(n^2)")
    for dt in data_types:
        max_t = max(results[dt]["time"]) or 1e-9
        norm_t = [t / max_t for t in results[dt]["time"]]
        axes[1].plot(sizes, norm_t, marker='o', label=f"Normalized {dt}")

    axes[1].set_title("Normalized Growth vs O(n) and O(n^2)")
    axes[1].set_xlabel("Input Size (n)")
    axes[1].set_ylabel("Normalized Scale (0 to 1)")
    axes[1].legend()
    axes[1].grid(True)

    plt.tight_layout()
    plt.savefig("insertion_curves.png")
    print("\nSaved insertion_curves.png!")

if __name__ == '__main__':
    run_experiments()