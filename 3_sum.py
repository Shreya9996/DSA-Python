nums = [-1,-1,0,0,1,1,2,-2,-2]
n = len(nums)
result = []
target = 0

nums.sort()

for i in range(n):

    if i > 0 and nums[i] == nums[i-1]:
        continue

    for j in range(i+1,n):

        if j > i+1 and nums[j] == nums[j-1]:
            continue

        k = j+1
        l = n-1

        while k < l:

            total = nums[i]+nums[j]+nums[k]+nums[l]

            if total == target:

                temp = [nums[i],nums[j],nums[k],nums[l]]
                result.append(temp)

                k += 1
                l -= 1

                while k < l and nums[k] == nums[k-1]:
                    k += 1

                while k < l and nums[l] == nums[l+1]:
                    l -= 1

            elif total > target:
                l -= 1

            else:
                k += 1

print(result)