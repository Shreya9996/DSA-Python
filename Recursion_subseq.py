nums = [5,9,7]
n = len(nums)
result = []

def recursion_sub(ind,subseq):

    if ind >= n:
        result.append(subseq.copy())
        return


    subseq.append(nums[ind])
    recursion_sub(ind + 1,subseq)
    subseq.pop()
    recursion_sub(ind + 1 , subseq)


recursion_sub(0,[])
print(result)
print(f"length of subseq is {len(result)}")

