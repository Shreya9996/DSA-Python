class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        dict = {
            "1":"00",
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }


        result = []
        def solve(index,subset):

            if index >= len(digits):
                result.append("".join(subset))
                return  

            for ch in dict[digits[index]]:
                subset.append(ch)
                solve(index+1,subset)
                subset.pop()

                
        solve(0,[])
        return result

        