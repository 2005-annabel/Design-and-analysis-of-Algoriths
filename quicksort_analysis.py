# quicksort_analysis.py
# Counts comparisons & swaps for QuickSort on the array [5,10,15,20,25,30]
# Implements both Lomuto (pivot = last) and Hoare (pivot = first) partition schemes.

from copy import deepcopy

# The array from the notebook images
ARRAY = [5, 10, 15, 20, 25, 30]

# -------------------------
# Lomuto partition version
# -------------------------
class Counter:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

def lomuto_partition(A, low, high, counter):
    pivot = A[high]
    i = low - 1
    for j in range(low, high):
        counter.comparisons += 1  # compare A[j] <= pivot
        if A[j] <= pivot:
            i += 1
            A[i], A[j] = A[j], A[i]
            counter.swaps += 1
    # final pivot swap
    A[i+1], A[high] = A[high], A[i+1]
    counter.swaps += 1
    return i + 1

def lomuto_quicksort(A, low, high, counter):
    if low < high:
        p = lomuto_partition(A, low, high, counter)
        lomuto_quicksort(A, low, p-1, counter)
        lomuto_quicksort(A, p+1, high, counter)

# -------------------------
# Hoare partition version
# -------------------------
def hoare_partition(A, low, high, counter):
    pivot = A[low]
    i = low - 1
    j = high + 1
    while True:
        # move i right
        while True:
            i += 1
            counter.comparisons += 1  # A[i] < pivot check (or <= depending impl)
            if A[i] >= pivot:
                break
        # move j left
        while True:
            j -= 1
            counter.comparisons += 1  # A[j] > pivot check (or >= depending impl)
            if A[j] <= pivot:
                break
        if i >= j:
            return j
        A[i], A[j] = A[j], A[i]
        counter.swaps += 1

def hoare_quicksort(A, low, high, counter):
    if low < high:
        p = hoare_partition(A, low, high, counter)
        hoare_quicksort(A, low, p, counter)
        hoare_quicksort(A, p+1, high, counter)

# -------------------------
# Run analysis
# -------------------------
def analyze():
    a1 = deepcopy(ARRAY)
    c1 = Counter()
    lomuto_quicksort(a1, 0, len(a1)-1, c1)

    a2 = deepcopy(ARRAY)
    c2 = Counter()
    hoare_quicksort(a2, 0, len(a2)-1, c2)

    print("Array:", ARRAY)
    print("\nLomuto partition (pivot = last):")
    print("  Final array:", a1)
    print(f"  Comparisons: {c1.comparisons}")
    print(f"  Swaps (including self-swaps): {c1.swaps}")

    print("\nHoare partition (pivot = first):")
    print("  Final array:", a2)
    print(f"  Comparisons: {c2.comparisons}")
    print(f"  Swaps: {c2.swaps}")

    print("\nSummary (theoretical):")
    print("  Exact comparisons formula (worst-case): n(n-1)/2 -> for n=6 => 15 comparisons")
    print("  Asymptotic worst-case time: O(n^2)")
    print("  Worst-case recursion space: O(n)")

if __name__ == '__main__':
    analyze()
