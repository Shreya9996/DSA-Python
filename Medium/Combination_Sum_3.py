
n=8,k=3
def solve(last,total,subseq,result):

    if total == n and len(subseq) == k:
        result.append(subseq[:])
        return

    elif total > n or len(subseq) > k:
        return 

    for i in range(last,10):
        sum = total + i
        subseq.append(i)
        solve(i+1,sum,subseq,result)
        subseq.pop()


result = []
solve(1,0,[],result)
print(result)

