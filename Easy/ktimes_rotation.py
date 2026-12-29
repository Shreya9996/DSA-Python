nums = [3,5,6,1,9,10,2,1]
k = 3
n = len(nums)

def reverse(left,right,nums):

    while left < right:

        nums[left] , nums[right] = nums[right] , nums[left]
        left += 1
        right -= 1

reverse(n-k,n-1,nums)
reverse(0,n-k-1,nums)
reverse(0,n-1,nums)

print(f"right shift by {k} is  : {nums}")


