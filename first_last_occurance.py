
nums = [1,2,3,3,3,3,3,5,6,8,9,9,10]

target = 2
n = len(nums)
first = -1
last = -1

for i in range(0,n):

    if first == -1 and nums[i] == target:
        first = i
        last = i

    elif first != -1 and nums[i] == target:
        last = i

    else:
        pass

print(first)
print(last)

