num = [3,4,5,2,4,6,7,10,1]
# k = 5
# n = len(num)
# k = k % n

# for i in range(0,k):
#     e = num.pop()
#     num.insert(0,e)

# print(num)


num = [3,4,5,2,4,6,7,10,1]
n=len(num)
k = 5
k = k % n
def Reverse(num,left,right):
    while left < right:
        num[left],num[right] = num[right],num[left]
        left +=1
        right -=1

Reverse(num,n-k,n-1)
Reverse(num,0,n-k-1)
Reverse(num,0,n-1)
print(num) 



arr = [1,2,3,4,5,6,7,8]
k = 3
n = len(arr)


def reves(arr,left,right):

    while left <= right:
        arr[left],arr[right] = arr[right],arr[left]
        left += 1
        right -= 1

reves(arr,n-k,n-1)
reves(arr,0,(n-k)-1)
reves(arr,0,n-1)

print(arr)



# temp = []
# for i in range(0,k):
#     temp.append(arr[i])
# print(f"Temp is : {temp}")

# for i in range(k,n):
#     arr[i-k] = arr[i]
# print(f"another list : {arr}")

# for i in range(n-k,n):
#     arr[i] = temp[i-(n-k)]

# print(arr)
    

    

