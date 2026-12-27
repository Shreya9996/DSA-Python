nums = [2,2,2,2,2,-1]

n = len(nums)
low = 0
high = n - 1
mini = float("inf")

while low<= high : 
    mid = (low + high)//2

    if nums[mid] < nums[high]:
        high = mid
    elif nums[mid] > nums[high]:
        low = mid + 1
    else:
        high -= 1

print(nums[low])