num = [9,6,4,2,3,5,7,0,1]
n = len(num)

sum = sum(num)
print(sum)
natural_sum = (n * (n+1)) / 2
print(natural_sum)

ans = natural_sum -  sum
print(f"This {ans} number is missing ! ")
