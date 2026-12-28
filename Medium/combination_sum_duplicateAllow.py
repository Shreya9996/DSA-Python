class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        def solve(index,total,subseq,candidates,target,result):

            if total == target:
                result.append(subseq[:])
                return

            elif index>= len(candidates):
                return

            elif total>target:
                return        
            
            sum = total + candidates[index]
            subseq.append(candidates[index])
            solve(index,sum,subseq,candidates,target,result)

            sum = total
            subseq.pop()
            solve(index+1,sum,subseq,candidates,target,result)
        
        result = []
        solve(0,0,[],candidates,target,result)
        return result

