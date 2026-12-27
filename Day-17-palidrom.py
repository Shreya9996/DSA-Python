s = "abcddcba"

left =0
right = len(s) - 1


def palindrom(s,left,right):
   

    while left < right:
        if s[left]!=s[right]:
            return False
        
        left +=1
        right -=1



    return True

x=palindrom(s,left,right)
print(x)
       



#recursion 
str="shreyapatil"
l=0
r=len(str) -1

def palindrom_recursion(s,left,right):
    if left >=right:
        return True
    
    if s[left]!=s[right]:
        return False
    
    return palindrom_recursion(s,left+1,right-1)

x = palindrom_recursion(str,l,r)
print(x)
        
