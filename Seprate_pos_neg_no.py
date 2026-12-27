nums = [5,10,-3,-1,-10,6]
n = len(nums)
result = [0] * n
print(f"Result is : {result}")

p = 0
n = 1

for i in range(0,len(nums)):
    if nums[i] >= 0:
        result[p] = nums[i]
        p += 2

    else:
        result[n] = nums[i]
        n += 2

print(result)

