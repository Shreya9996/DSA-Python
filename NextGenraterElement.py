from inspect import stack


nums = [9,2,4,9,3,5,8,10]
n = len(nums)
ans = [-1] * n
stack = []

for i in range(n-1,-1,-1):

    while len(stack) != 0 and nums[i] >= stack[-1]:
        stack.pop()

    if len(stack) != 0:
        ans[i] = stack[-1]

    stack.append(nums[i])

print(f"final answer : {ans}")