nums = [8,2,5,9,12,1]
n = len(nums)

for i in range(n-2,-1,-1):
    is_swap = False
    for j in range(0,i+1):
        if nums[j] > nums[j+1]:
            nums[j],nums[j+1] = nums[j+1],nums[j]
            is_swap = True
    if is_swap == False:
        break
print(f" Ascending order Sorted array is : {nums}")




#Descending order sort 


nums = [8,2,5,9,12,1]
n = len(nums)

for i in range(n-2,-1,-1):
    is_swap = False
    for j in range(0,i+1):
        if nums[j] < nums[j+1]:
            nums[j+1],nums[j] = nums[j],nums[j+1]
            is_swap = True
    if is_swap == False: 
        break
print(f"Descending order Sorted array is : {nums}")





    
            