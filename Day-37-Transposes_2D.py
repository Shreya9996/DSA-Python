nums = [
    [5,20,3],
    [7,-10,9],
    [1,-52,6]
]

# To Print Matrix 

row = len(nums)
cols = len(nums[0])

for i in range(0,row):
    for j in range(0,cols):
        print(nums[i][j],end=" ")

    print()

        
# To print Upper triangular matrix 
print("\n\n\n")
for i in range(0,row):
    for j in range(0,cols):
        if j >= i:
            print(nums[i][j],end=" ")
        else : 
            print("*",end=" ")
    print()


# To print lower  Triangular 
print("\n\n\n")
for i in range(0,row):
    for j in range(0,cols):
        if i >= j :
            print(nums[i][j],end=" ")
        else:
            print("*",end=" ")
    print()


# To print Diagonoles only 
for i in range(0,row):
    for j in range(0,cols):
        if i==j:
            print(nums[i][j],end=" ")

        else :
            print("*",end=" ")
    print()


# To Print Transpose of matrix 
result = [[0]*row for _ in range(cols)]

for i in range(0,row):
    for j in range(0,cols):
        result[j][i] = nums[i][j]

print(result)

print()
print("Tranpose of matrix is : \n")

for i in range(0,row):
    for j in range(0,cols):
        print(result[i][j],end=" ")

    print()
