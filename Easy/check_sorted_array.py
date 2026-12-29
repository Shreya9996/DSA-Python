nums = [1,2,3,7,8,9,10,12]


def check_sorted(nums)->bool:
    n = len(nums)
    for i in range(0,n-1):
        if nums[i] > nums[i+1]:
            return False

    return True   

result = check_sorted(nums)
print(f"Given nums is sorted : {result}")


