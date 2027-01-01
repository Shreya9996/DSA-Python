nums = [5,9,1,2,4,15,6,3]
nums.sort()

target = 13
n = len(nums)

left = 0
right = n - 1
result = []

while left < right:
    total = nums[left] + nums[right]

    if total ==  target:
        result.append([nums[left],nums[right]])
        left += 1
        right -= 1

    elif total < target:
        left += 1

    else:
        right -= 1
print(f"final two sum result : {result}")                
