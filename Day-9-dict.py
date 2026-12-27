dict = {}
num = [2,3,4,6,3,45,23,56,24,2,31,2,3,23,56,24,89,87,89]

for i in num:
    if i not in  dict:
        dict[i] = 1
    else:
        dict[i] += 1

print(dict)

# Time complexity is = O(n) n is num of elements in the list
# Space complexity is = O(n) n is num of unique elements in the list 

hash_dict = {}
n = len(num)
for i in range(0,n):
    hash_dict[num[i]] = hash_dict.get(num[i],0) + 1
    

print(hash_dict)

