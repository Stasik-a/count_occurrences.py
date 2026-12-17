def lower_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = left + (right - left) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


def upper_bound(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = left + (right - left) // 2

        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left


def count_occurrences(arr, target):
    return upper_bound(arr, target) - lower_bound(arr, target)


numbers = [1, 2, 2, 2, 3, 4, 4, 5, 7]
target = 2

print("Кількість входжень:", count_occurrences(numbers, target))
