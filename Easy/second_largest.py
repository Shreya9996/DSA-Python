nums = [35,32,97,-55,45,32,88,21]
n = len(nums)


def find_second_largest(nums):

    second_largest = 0
    first_largest = float("-inf")

    for i in range(0,n):

        if nums[i] > first_largest:
            second_largest = first_largest
            first_largest = nums[i]

        elif nums[i] > second_largest and nums[i] != first_largest:
            second_largest = nums[i]

    return second_largest

result = find_second_largest(nums)
print(f"Second largest is : {result}")
        

