
matrix = [[1,2,3,4],
          [5,6,7,8],
          [9,10,11,12],
          [13,14,15,16]
          ]

r = len(matrix)
c = len(matrix[0])

for i in range (0,r-1):
    for j in range(i+1,r):
        matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

print("Transpose of matrix is \n\n")

for i in range(0,r):
    for j in range(0,c):
        print(matrix[i][j],end=" ")

    print()

print("Reverse each row \n")

for i in range(0,r):
    
    matrix[i].reverse()


print("After Transpose and reverse we get final matrix \n ")
for i in range(0,r):
    for j in range(0,c):
        print(matrix[i][j],end=" ")

    print()