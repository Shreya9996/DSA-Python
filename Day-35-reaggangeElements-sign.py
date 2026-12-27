# # Method 1

# nums = [5,10,-3,-1,-10,6]
# n = len(nums)
# pos_lis = []
# neg_lis=[]

# for i in range(0,n):
#     if nums[i] > 0:
#         pos_lis.append(nums[i])

#     else:
#         neg_lis.append(nums[i])

# print(pos_lis)
# print(neg_lis)

# for i in range(0,len(pos_lis)):
#     nums[(2*i)] = pos_lis[i]
#     nums[(2*i)+1] = neg_lis[i]

# print(f"Final array is : {nums}")    





# Method 2

nums = [5,10,-3,-1,-10,6]
n = len(nums)
result = [0]*n
pos_index = 0
neg_index = 1

for i in range (0,n):
    if nums[i] > 0:
        result[pos_index] = nums[i]
        pos_index += 2

    else:
        result[neg_index] = nums[i]
        neg_index += 2

print(result)

