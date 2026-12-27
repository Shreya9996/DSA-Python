
# for i in range(1,6):
#     for j in range(5,i-1,-1):
#         print(j,end=" ")
#     print("\n")    



# 5 4 3 2 1
# 5 4 3 2
# 5 4 3
# 5 4
# 5 

# @@@@5
# @@@54
# @@543
# @5432
# 54321

# for i in range(5,0,-1):
#     for k in range(1,i):
#         print(" ",end=" ")
#     for j in range(5,i-1,-1):
#         print(j,end=" ")
#     print()


# for i in range(1,6):
#     for k in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(1,(i*2)-1+1):
#         print(j,end=" ")
#     print()

# for i in range(4,0,-1):
#     for k in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(1,(i*2)-1+1):
#         print(j,end=" ")
#     print()    


#         1 
#       1 2 3 
#     1 2 3 4 5 
#   1 2 3 4 5 6 7 
# 1 2 3 4 5 6 7 8 9 
#   1 2 3 4 5 6 7 
#     1 2 3 4 5 
#       1 2 3 
#         1 


# for i in range(1,6):
#     for k in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(1,(i*2)-1+1):
#         print("*",end=" ")
#     print()

# for i in range(4,0,-1):
#     for k in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(1,(i*2)-1+1):
#         print("*",end=" ")
#     print()    



#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 


# max min in list 

# lis = [23,-45,78,247,56,-23,85,91]

# maxi = lis[0]
# mini = lis[0]

# for i in lis:
#     if i > maxi:
#         maxi = i

# for i in lis:
#     if i < mini:
#         mini= i


    
           
# print(f"maximum number in the list is {maxi} minimum number in the list is {mini}")



# Remove the duplicate into  the list 

# original_list = [23,45,78,544,23,34,1,45,1,78]
# new_list = []

# for i in original_list:
#     if i not in new_list:
#         new_list.append(i)

# print(f"After removing duplicate the list is : {new_list}")        



# remove the target element from the list 

# my_list = [10,20,30,20,10,40,10]
# target = int(input("Enter a target element : "))

# for i in my_list:
#     if i == target :
#         my_list.remove(target)

# print(f"After removing the target elemets the list is : {my_list}")        




# replace the negative numbers with Zero

# neg_list = [12,-2,45,76,-30,45,90,-44]

# for i in neg_list:
#     if i < 0:
#         index = neg_list.index(i)
#         neg_list[index] = 0

# print(neg_list)        


# inplace reverse 
# def reverse_list(lis):
#     new_list = []
#     n = len(lis)
#     for i in range(n-1,-1,-1):
#         new_list.append(lis[i])

#     return new_list
    
        
# lis = [12,45,23,34,67,99,67,65]
# ans = reverse_list(lis)
# print(f"Reverse list is {ans}")



# check the numbers is prime or not

# def is_prime(num):
#     count = 0
#     for i in range(1,num+1):
#         if  num%i == 0:
#             count += 1
    
#     if count == 2:
#         return True
#     return False

# prime_numbers = [i for i in range(2,101) if is_prime(i) == True]
# print(f"Prime numbers are : {prime_numbers}")



# create a square of all odd number

# odd_sqr = [i*i for i in range(1,101) if i%2 != 0]
# print(odd_sqr)


