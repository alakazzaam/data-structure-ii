def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    numbers = {}

    for i in range(len(nums)):
        current = nums[i]
        complement = target - current
        if complement in numbers:
            return (numbers[complement], i)
        numbers[current] = i


nums = [2, 7, 11, 15]
target = 9

print(two_sum(nums, target))
