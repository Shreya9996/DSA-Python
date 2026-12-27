
num = [3,8,9,4,2,5,1,7,6]
n = len(num)

for i in range(0,n):
    mini_index = i
    for j in range (i+1,n):
        if num[j]<num[mini_index]:
            mini_index = j
    num[i],num[mini_index] = num[mini_index],num[i]

print(num)



#Descending order now 


num = [3,8,9,4,2,5,1,7,6]
n = len(num)

for i in range(0,n):
    maxi_index = i
    for j in range(i+1,n):
        if num[maxi_index] < num[j]:
            maxi_index = j
    num[i],num[maxi_index] = num[maxi_index],num[i]        

print(num)
