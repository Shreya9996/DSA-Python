
vow = ['a','e','i','o','u']
vow_count = 0
con_count = 0

string = "shreya patil"

for ch in string:
    if ch in vow:
        vow_count += 1

    else:
        con_count += 1

print(f"Vowel count is : {vow_count}")
print(f"Consonant count is : {con_count}")
            