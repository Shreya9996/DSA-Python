# a = [23,45,22,34,12,34,38]
# l = len(a)
# reverse = []
# for i in  range(len(a)-1,-1,-1):
#     reverse.append(a[i])

# print(reverse)    



arr = [34,78,45,78,58,90,49,20]

def reves(arr1,start,end):
    if start > end or start == end :
        return arr1
    
    arr1[start],arr1[end] = arr1[end],arr1[start]
    

    return reves(arr1,start+1,end-1)
    
ans = reves(arr,2,len(arr)-1)
print(ans)


