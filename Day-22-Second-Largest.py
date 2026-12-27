nums = [35,32,97,-55,45,32,97,0,88,21]
n = len(nums)
max , second_largest = 0,0

for i in range(0,n):

    if nums[i] > max:
        second_largest = max
        max = nums[i]

    elif nums[i] > second_largest and nums[i] != max :
        second_largest  = nums[i]

print(f"Largest elements in this list is : {max}")
print(f"The second largest elements in this list is {second_largest}")


