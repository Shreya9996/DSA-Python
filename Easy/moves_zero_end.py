nums = [0,1,2,4,3,0,0,3,5,1]
n = len(nums)

j = 0

for i in range(0,n):
    if nums[i] != 0:
        nums[j] , nums[i] = nums[i],nums[j]
        j += 1

print(nums)
