
# matrix = [
#     [1,2,4,6],
#     [5,7,4,5],
#     [4,6,7,8],
#     [5,6,3,9]
# ]

# row = len(matrix)
# column = len(matrix[0])

# for i in range(0,row):
#     for j in range(0,column):
#         print(matrix[i][j],end=" ")

#     print()    



# replace lower triangle with * 

# matrix =  [
#     [1,2,4],
#     [7,5,8],
#     [7,9,2],
# ]

# row = len(matrix)
# column = len(matrix[0])

# for i in range(0,row):
#     for j in range(0,column):
#         if j>=i:
#             print(matrix[i][j],end=" ")
#         else:    
#            print("*",end=" ")

#     print()

        


# only print diagonal condition is check i + j = row -1 or column-1

matrix =  [
     [1,2,4],
     [7,5,8],
     [7,9,2],
 ]

row = len(matrix)
columns = len(matrix[0])
sum = row - 1

for i in range(0,row):
    for j in range(0,columns):
        if i+j == sum:
            print(matrix[i][j],end=" ")

        else:
            print("*",end=" ")    

    print()        