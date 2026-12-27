
nums = [5,9,4]
n = len(nums)
k = 9

def backtracking(index,total):

    if total == k:
        return True

    elif total > k :
        return False

    elif index >= n:
        return False

   
    total += nums[index]

    pick = backtracking(index + 1 , total)

    if pick == True:
        return True
    
    
    total -= nums[index]

    not_pick = backtracking(index + 1 , total )
    return not_pick


result = backtracking(0,0)
print(result)


