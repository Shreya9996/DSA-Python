nums = [1,1,1,2,3,4,4,4,5,6,6,6,6]
n = len(nums)

i=0
for j in range(i+1,n):
    if nums[i] != nums[j]:
        i += 1
        nums[i] = nums[j]


print(nums[:i+1])

