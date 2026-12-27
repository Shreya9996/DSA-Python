import numbers


n = 3

def genrateBinaryString(index:int,flag:bool,numbers:list,result:list):

    if index >= len(numbers):
        result.append("".join(numbers))
        return 

    numbers[index] = "0"
    genrateBinaryString(index+1,True,numbers,result)

    if flag == True:
        numbers[index] = "1"
        genrateBinaryString(index+1,False,numbers,result)
        numbers[index] = "0"


numbers = ["0"] * n
result = []
genrateBinaryString(0,True,numbers,result)
print(f"Final result is : {result}")
