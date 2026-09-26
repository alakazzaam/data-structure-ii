def search_range(nums, target):
    left = 0
    right = len(nums) - 1
    first = -1

    while left <= right:
        middle = (left + right) // 2

        if nums[middle] == target:
            first = middle
            right = middle - 1
        elif nums[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    left = 0
    right = len(nums) - 1
    last = -1

    while left <= right:
        middle = (left + right) // 2
        if nums[middle] == target:
            last = middle
            left = middle + 1
        elif nums[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return (first, last)


nums = [5, 7, 7, 8, 8, 8, 10]

print(search_range(nums, 8))
print(search_range(nums, 7))
print(search_range(nums, 5))
print(search_range(nums, 10))
print(search_range(nums, 6))
