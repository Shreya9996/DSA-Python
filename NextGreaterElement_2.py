nums = [1,2,3,4,3]
n = len(nums)
ans = [-1] * n
stack = []

for i in range((2*n)-1 , -1 , -1):

    while len(stack) != 0 and stack[-1] <= nums[i%n]:
        stack.pop()

    if i < n:
        if len(stack) != 0:
            ans[i] = stack[-1]

    stack.append(nums[i%n])


print(f"Final answer : {ans}")

