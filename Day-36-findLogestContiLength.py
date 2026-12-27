num = [1,99,101,98,2,5,3,100,1,1]

my_set = set()

for i in range(0,len(num)):
    my_set.add(num[i])

logest = 0 


for num in my_set:
    count = 0
    if num - 1 not in my_set:
        x = num
        count += 1

        while x+1 in my_set:
            count +=1
            x += 1

        logest = max(logest,count)

print(f"logest length is : {logest}") 


    