from turtle import back


nums = [1,1,1,2,3]
subset = []
target = 4
result = []

def backtracking(index,total,subset,nums,result):
    n = len(nums)
    if total == 0:
        result.append(subset.copy())
        return 

    elif total < 0:
        return

    for i in range(index,n):
        if i>index and nums[i] == nums[i-1]:
            continue
        subset.append(nums[i])
        sum = total - nums[i]
        backtracking(i+1,sum,subset,nums,result)
        subset.pop()

backtracking(0,target,subset,nums,result)
print(result)

