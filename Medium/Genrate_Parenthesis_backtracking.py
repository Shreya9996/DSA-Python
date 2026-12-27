class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        def solve(index,total,bracket,result):

            if index >= len(bracket) :
                if total == 0:
                    result.append("".join(bracket))
                    return
                return

            if total > len(bracket) // 2:
                return

            if total < 0 :
                return

            bracket[index] = "("
            sum = total + 1
            solve(index+1,sum,bracket,result)

            bracket[index] = ")"
            sum = total - 1
            solve(index+1,sum,bracket,result)

        bracket = [""]*(n*2)
        result = []
        solve(0,0,bracket,result)
        
        return result

        