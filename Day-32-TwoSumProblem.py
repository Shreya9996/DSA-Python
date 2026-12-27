nums = [5,9,1,2,4,15,6,3]
dict_frq = {}
target = 13
n = len(nums)

def Find_two_sum(nums,dict_frq,target):

    for i in range(0,n):
        remeaing = target - nums[i]

        if remeaing in dict_frq:
            return [dict_frq[remeaing],i]
        
        dict_frq[nums[i]] = i
    print("Not Found !")      
    return [0,0]
                      
a,b = Find_two_sum(nums,dict_frq,target)
print(a,b)