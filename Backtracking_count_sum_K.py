
k = 9
nums = [5,9,4]
n = len(nums)

def backtracking(index,total):

    if total == k:
        return 1

    elif total > k :
        return 0

    elif index >= n:
        return 0

    sum = total + nums[index]
    pick = backtracking(index + 1 , sum)

    sum = total
    not_pick = backtracking(index + 1,sum)


    return pick + not_pick

result = backtracking(0,0)
print(f"count of number that have sum is equal to k : {result} ")
