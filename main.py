"""
SORTING ALGORITHMS ANALYSIS
Subject: Introduction to Analysis of Algorithms

Algorithms:
1. Bubble Sort
2. Selection Sort
3. Insertion Sort
4. Merge Sort
5. Quick Sort

Test Cases:
1. Random Data
2. Sorted Data
3. Reverse Sorted Data

Install: pip install matplotlib
Run: python sorting_analysis.py
"""

import random
import time
import matplotlib.pyplot as plt


# ==========================================
# 1. BUBBLE SORT
# ==========================================

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True

        if not swapped:
            break

    return a


# ==========================================
# 2. SELECTION SORT
# ==========================================

def selection_sort(arr):
    a = arr.copy()
    n = len(a)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j

        a[i], a[min_idx] = a[min_idx], a[i]

    return a


# ==========================================
# 3. INSERTION SORT
# ==========================================

def insertion_sort(arr):
    a = arr.copy()

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


# ==========================================
# 4. MERGE SORT
# ==========================================

def merge_sort(arr):

    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ==========================================
# 5. QUICK SORT (ITERATIVE)
# ==========================================

def quick_sort(arr):

    a = arr.copy()

    def partition(low, high):

        pivot = a[high]
        i = low - 1

        for j in range(low, high):

            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]

        a[i + 1], a[high] = a[high], a[i + 1]

        return i + 1

    # Explicit stack avoids recursive call depth
    stack = [(0, len(a) - 1)]

    while stack:

        low, high = stack.pop()

        if low < high:

            p = partition(low, high)

            if low < p - 1:
                stack.append((low, p - 1))

            if p + 1 < high:
                stack.append((p + 1, high))

    return a


# ==========================================
# 6. ALGORITHM DICTIONARY
# ==========================================

ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}


# ==========================================
# 7. TEST DATA
# ==========================================

SIZES = [100, 500, 1000, 2000, 3000]

CASES = [
    "Random Data",
    "Sorted Data",
    "Reverse Sorted Data"
]


def make_data(case, n):

    if case == "Random Data":
        return random.sample(range(n * 10), n)

    elif case == "Sorted Data":
        return list(range(n))

    elif case == "Reverse Sorted Data":
        return list(range(n, 0, -1))


# ==========================================
# 8. EXECUTION TIME MEASUREMENT
# ==========================================

def measure(func, data, repeats=2):

    times = []

    for _ in range(repeats):

        start = time.perf_counter()

        result = func(data)

        end = time.perf_counter()

        if result != sorted(data):
            raise ValueError("Sorting algorithm produced wrong output!")

        times.append(end - start)

    return min(times)


# ==========================================
# 9. MAIN PROGRAM
# ==========================================

def main():

    random.seed(42)

    results = {
        case: {
            name: [] for name in ALGORITHMS
        }
        for case in CASES
    }

    # Generate test data once for fair comparison
    test_data = {
        case: {
            n: make_data(case, n)
            for n in SIZES
        }
        for case in CASES
    }

    print("\n======================================")
    print("     SORTING ALGORITHMS ANALYSIS")
    print("======================================")

    for case in CASES:

        print("\n\nTEST CASE:", case)
        print("-" * 70)

        print(
            f"{'Algorithm':<18}"
            + "".join(f"{n:>11}" for n in SIZES)
        )

        print("-" * 70)

        for name, func in ALGORITHMS.items():

            row = []

            for n in SIZES:

                data = test_data[case][n]

                execution_time = measure(func, data)

                row.append(execution_time)

            results[case][name] = row

            print(
                f"{name:<18}"
                + "".join(f"{t:>11.5f}" for t in row)
            )

    # ======================================
    # 10. GRAPH GENERATION
    # ======================================

    fig, axes = plt.subplots(
        1, 3,
        figsize=(19, 6)
    )

    for ax, case in zip(axes, CASES):

        for name, times in results[case].items():

            ax.plot(
                SIZES,
                times,
                marker="o",
                linewidth=2,
                label=name
            )

        ax.set_title(case)
        ax.set_xlabel("Input Size (n)")
        ax.set_ylabel("Execution Time (Seconds)")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)

    fig.suptitle(
        "Sorting Algorithms: Performance Comparison",
        fontsize=15
    )

    plt.tight_layout()

    plt.savefig(
        "sorting_comparison.png",
        dpi=150
    )

    print("\n======================================")
    print("PROJECT EXECUTION COMPLETED!")
    print("Graph saved as sorting_comparison.png")
    print("======================================")

    plt.show()


# ==========================================
# 11. PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":
    main()