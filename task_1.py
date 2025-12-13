
from timeit import timeit
import random


# MERGE SORT
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


# INSERTION SORT
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >= 0 and key < lst[j]:
            lst[j+1] = lst[j]
            j -= 1
        lst[j+1] = key
    return lst


def generate_random_list(number: int):
    numbers = list(range(1, number + 1))
    random.shuffle(numbers)
    return numbers


def main():
    sizes = [100, 1_000, 10_000]

    for number in sizes:
        print(f"Sorting timing for {number}")

        numbers = generate_random_list(number)

        time_sorted_sort = timeit(
            lambda: sorted(numbers.copy()),
            number=3,
        )
        print(
            "[sorted] execution time: "
            f"{time_sorted_sort * 1000:.3f} ms"
        )

        time_merge_sort = timeit(
            lambda: merge_sort(numbers.copy()),
            number=3,
        )
        print(
            "[merge sort] execution time: "
            f"{time_merge_sort * 1000:.3f} ms"
        )

        time_insertion_sort = timeit(
            lambda: insertion_sort(numbers.copy()),
            number=3,
        )
        print(
            "[insertion sort] execution time: "
            f"{time_insertion_sort * 1000:.3f} ms\n"
        )


if __name__ == "__main__":
    main()
