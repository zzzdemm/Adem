
def linear_search(numbers, target):
    result = []

    for i in range(len(numbers)):
        if numbers[i] == target:
            result.append(i)

    return result


def binary_search(numbers, target):
    numbers = sorted(numbers)

    left = 0
    right = len(numbers) - 1
    first = -1

    # Find the first occurrence
    while left <= right:
        middle = (left + right) // 2

        if numbers[middle] == target:
            first = middle
            right = middle - 1

        elif numbers[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    if first == -1:
        return []

    result = []

    # Collect all matching indexes
    i = first

    while i < len(numbers) and numbers[i] == target:
        result.append(i)
        i += 1

    return result
