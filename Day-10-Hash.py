n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,6,7,2]

hash_dict = [0] * 11

for i in n:
    hash_dict[i] += 1

for i in m:
    if i > 10 or i < 0:
        print(f"value of {i} is : 0")
    else:
        print(f"value of {i} is : {hash_dict[i]} ")



# second Method

dict= {}

for i in n:
    if i not in dict:
        dict[i] = 1
    else:
        dict[i] += 1

for i in m :
    if i not in dict:
        print(f"value of {i} is : 0")
    else:
        print(f"value of {i} is : {dict[i]}")



s = ["a","b","a","c","d","s","a","s","b","s"]
q = ["a","b","s","d"]
hash_dict = [0] * 27

#acsii value 97 - 122 

for i in s:
    acsii_val = ord(i)
    index = acsii_val - 97
    hash_dict[index] += 1

for j in q:
    acsii_val = ord(j)
    index = acsii_val - 97
    print(f"value of {j} is : {hash_dict[index]}")    





s = ["a","b","a","c","d","s","a","s","b","s"]
q = ["a","b","s","d"]
hash_dict = [0] * 27

#acsii value 97 - 122 

for i in s:
    acsii_val = ord(i)
    index = acsii_val - 62 + 122
    hash_dict[index] += 1

for j in q:
    acsii_val = ord(j)
    index = acsii_val - 97
    print(f"value of {j} is : {hash_dict[index]}")    


