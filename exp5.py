import random

# Global counter for Divide & Conquer comparisons
comparison_count = 0

def min_max_dc(arr, low, high):
    global comparison_count

    # Base case: Only one element
    if low == high:
        return arr[low], arr[low]

    # Base case: Two elements
    if high == low + 1:
        comparison_count += 1
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    # Conquer
    left_min, left_max = min_max_dc(arr, low, mid)
    right_min, right_max = min_max_dc(arr, mid + 1, high)

    # Combine
    comparison_count += 1
    overall_min = left_min if left_min < right_min else right_min

    comparison_count += 1
    overall_max = left_max if left_max > right_max else right_max

    return overall_min, overall_max


def min_max_naive(arr):
    minimum = arr[0]
    maximum = arr[0]
    comparisons = 0

    for value in arr[1:]:
        comparisons += 1
        if value < minimum:
            minimum = value

        comparisons += 1
        if value > maximum:
            maximum = value

    return minimum, maximum, comparisons


# ------------------ Test Case ------------------

arr = [45, 12, 67, 89, 5, 34, 76, 23, 91, 10]

comparison_count = 0

minimum, maximum = min_max_dc(arr, 0, len(arr) - 1)
dc_comparisons = comparison_count

_, _, naive_comparisons = min_max_naive(arr)

print("Input Array:", arr)
print("Minimum Value :", minimum)
print("Maximum Value :", maximum)
print("Divide & Conquer Comparisons :", dc_comparisons)
print("Naive Method Comparisons     :", naive_comparisons)

# ---------------- Performance Analysis ----------------

print("\nPerformance Analysis")
print("-" * 55)
print(f'{"Array Size":<12}{"D&C":<10}{"Naive":<12}{"Formula"}')
print("-" * 55)

for size in [8, 16, 32, 64]:
    arr = [random.randint(1, 500) for _ in range(size)]

    comparison_count = 0
    minimum, maximum = min_max_dc(arr, 0, len(arr) - 1)
    dc = comparison_count

    _, _, naive = min_max_naive(arr)

    formula = (3 * size // 2) - 2

    print(f'{size:<12}{dc:<10}{naive:<12}{formula}')