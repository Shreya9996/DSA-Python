# arr = [1,2,9,4,-5,6,7,0]

# for i in range(1,len(arr)):
#     if arr[i] >= arr[i-1]:
#         pass
#     else:
#         print("not sorted")
#         break


# smalest = float("inf")
# for num in arr:
#     if num < smalest:
#         smalest = num
# print(smalest)        




# dict = {}
# for num in duplicate:
#     if num not in dict:
#         dict[num] = 1

# print(dict)
# print(len(dict))        

arr = [1,1,1,2,2,2,2,2,2,3,4,4,4,4,4,4,5]
i = 0
for j in range(1,len(arr)):
    if arr[i] != arr[j]:
        arr[i+1] = arr[j]
        i += 1

print(i+1)

    