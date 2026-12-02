"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.
    """

    # Create a copy so the original list remains unchanged.
    sorted_list = lst.copy()

    n = len(sorted_list)

    for i in range(n):
        swapped = False

        # Compare adjacent elements.
        for j in range(0, n - i - 1):

            # Swap values if they are out of order.
            if sorted_list[j] > sorted_list[j + 1]:
                sorted_list[j], sorted_list[j + 1] = \
                    sorted_list[j + 1], sorted_list[j]
                swapped = True

        # Stop early if no swaps occurred.
        if not swapped:
            break

    return sorted_list


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.
    """

    # Base case: lists with 0 or 1 element are already sorted.
    if len(lst) <= 1:
        return lst

    midpoint = len(lst) // 2

    # Divide the list into two halves.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    # Merge the sorted halves.
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """

    result = []

    left_index = 0
    right_index = 0

    # Compare values from both lists and build
    # a new sorted result list.
    while left_index < len(left) and right_index < len(right):

        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Append any remaining values.
    result.extend(left[left_index:])
    result.extend(right[right_index:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================

    dataset1 = [42, 15, 87, 23, 5, 61, 38]

    print("\n=== DATASET #1 ===")
    print("Original:", dataset1)
    print("Bubble Sort:", bubble_sort(dataset1))
    print("Merge Sort:", merge_sort(dataset1))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================

    dataset2 = [99, 12, 75, 44, 18, 63, 27, 3]

    print("\n=== DATASET #2 ===")
    print("Original:", dataset2)
    print("Bubble Sort:", bubble_sort(dataset2))
    print("Merge Sort:", merge_sort(dataset2))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Empty list
    empty_list = []
    print("\nEmpty List:")
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))

    # Edge Case 2: Already sorted list
    sorted_list = [1, 2, 3, 4, 5]
    print("\nAlready Sorted List:")
    print("Bubble Sort:", bubble_sort(sorted_list))
    print("Merge Sort:", merge_sort(sorted_list))

    # Edge Case 3: List with duplicates
    duplicates = [4, 2, 4, 1, 2]
    print("\nList with Duplicates:")
    print("Bubble Sort:", bubble_sort(duplicates))
    print("Merge Sort:", merge_sort(duplicates))

    # Real-world example
    print("\n=== REAL-WORLD EXAMPLE ===")
    print("Streaming services sort content recommendations.")
    print("Merge Sort is often preferred for larger datasets")
    print("because it scales better than Bubble Sort.")


if __name__ == "__main__":
    main()