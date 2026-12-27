
nums = [5,9,4]
n = len(nums)
result = []
k = 9


def backtracking(index,total,subseq):

    if total == k:
        result.append(subseq.copy())
        return 

    elif total > k :
        return

    elif index >= n:
        return

    subseq.append(nums[index])
    sum = total + nums[index]
    backtracking(index + 1 , sum,subseq)
    e = subseq.pop()
    sum -= e
    backtracking(index + 1 , sum , subseq)


backtracking(0,0,[])
print(result)


