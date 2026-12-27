
nums = [-2,1,-3,4,-1,2,1,-5,4]
def Find_max_sum(mums):
    max_value = float("-inf")
    total  = 0
    n = len(nums)

    for i in range(0,n):
        total = total + nums[i]
        max_value = max(total,max_value)
        if total < 0:
            total = 0
    return max_value 
        
ans = Find_max_sum(nums)
print(f"Maxi sum in subarray is : {ans}")        