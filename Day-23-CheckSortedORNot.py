nums = [3,5,6,8,9,10,20,7,21]

def check_sorted(list):

    for i in range(len(list)-1):
        if list[i] > list[i+1]:
            return False
        
    return True

ans = check_sorted(nums)

if ans == True:
    print("List is Sorted !")

else:
    print("List is Not Sorted !")   
