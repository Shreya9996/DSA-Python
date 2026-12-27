l1 = [1,2,2,1]
l2 = [2,2]
result = []

i = 0
j = 0
n = len(l1)
m = len(l2)

while i < n and j < m :
    if l1[i] > l2[j]:
        j += 1

    elif l1[i] < l2[j]:
        i += 1

    else :
        result.append(l1[i])
        i += 1
        j += 1
print(result)


