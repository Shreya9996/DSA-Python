nums = [1,2,3,4,5,6,7,8]
left = 0
n = len(nums)
right = n - 1

while left < right:
    nums[left],nums[right] = nums[right],nums[left]
    left += 1
    right -= 1


print(f"Reverse array is : {nums}")
