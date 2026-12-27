
nums = [5,8,9,7,2,6,1,4]
n = len(nums)

for i in range(0,n):
    mini_index = i
    for j in range(i+1,n):
        if nums[mini_index] < nums[j]:
            mini_index = j
    nums[i],nums[mini_index] = nums[mini_index],nums[i]

print(nums)

