nums = [1,1,1,2,3,4,4,7,9,9,10]

def Remove_Duplicate(list):
    n = len(list)
    i = 0
    j = i+1

    while j < n :
        if list[j] != list[i]:
            i += 1
            list[i],list[j] = list[j],list[i]
        j+=1

    return i+1 , list

length , num = Remove_Duplicate(nums)

print(f"Uniques Elemts in the list are : {length}")
print(num)



