nums = [9,2,0,5,3,4,6,7,1]
n = len(nums)

sum = (n*(n+1)) // 2

nums_sum = 0

for i in range(0,n):
    nums_sum += nums[i]

result = sum - nums_sum
print(f"Missing number is : {result}")

