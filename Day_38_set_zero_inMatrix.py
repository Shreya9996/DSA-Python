
matrix = [
    [3,8,9],
    [7,0,5],
    [0,1,2]
]

r = len(matrix)
c = len(matrix[0])
row_tracker = [0 for _ in range(0,r)]
column_tracker = [0 for _ in range(0,c)]

for i in range(0,r):
    for j in range(0,c):
        if matrix[i][j]==0:
            row_tracker[i] = -1
            column_tracker[j] = -1

print()
print("To print Matrix")
for i in range(0,r):
    for j in range(0,c):
        print(matrix[i][j],end=" ")
    print()


for i in range(0,r):
    for j in range(0,c):
        if row_tracker[i]==-1 or column_tracker[j]==-1:
            matrix[i][j] = 0


print()
print("To print Matrix")
for i in range(0,r):
    for j in range(0,c):
        print(matrix[i][j],end=" ")
    print()
