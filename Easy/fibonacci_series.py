result = []
nums = 12

def fibonacco_series(nums):

    for i in range(0,nums):
        if i == 0:
            result.append(0)

        elif i == 1:
            result.append(1)

        else:
            result.append(result[i-1] + result[i-2])
    return result

output = fibonacco_series(nums)
print(f"fibonacci series is : {output}")

    