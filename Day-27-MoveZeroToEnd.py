# num = [1,0,2,4,3,0,0,3,5,1]
# n = len(num)
# list = []
# count = 0

# for i in range(0,n):
#     if num[i] != 0:
#         list.append(num[i])
#     else:    
#        count +=1    
        



# for i in range(0,count ):
#     list.append(0)



# num = list
# print(num)
    

nums = [1,0,2,0,0,3,0,4,5]

j = -1
n = len(nums)

for i in range(0,n):
    if nums[i] == 0:
        j = i
        break

for i in range(j+1,n):
    if nums[i] != 0:
        nums[j],nums[i] = nums[i],nums[j]
        j += 1
print(nums)        