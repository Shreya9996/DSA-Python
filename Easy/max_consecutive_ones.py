nums = [1,1,0,1,0,1,1,1,1,0,1,1]
n = len(nums)
maxi = 0
count = 0

for i in range(0,n):
    if nums[i] != 1:
        maxi = max(maxi,count)
        count = 0
    else:
        count += 1

print(f"Maximum consecutive ones are : {maxi}")



