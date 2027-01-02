from inspect import currentframe


nums = [1,99,101,98,2,5,3,100,1,1]
my_set = set(nums)
print(my_set)
maxi_count = 0

for num in my_set:
    count = 0

    if num - 1 not in my_set:
        current_num = num
        count += 1

        while current_num + 1 in my_set:
            count += 1
            current_num += 1

        maxi_count = max(maxi_count,count)    
print(maxi_count)
