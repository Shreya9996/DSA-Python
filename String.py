
# name = "Shreya Patil !"
# print(name,id(name))
# name="Shreya"
# print(name,id(name))
# print(name.count("a"))
# print(name.isalpha())


# # +91-7776-9741-91
# phone = "+91-7776-9741-91"
# phone = phone.replace("-","")
# phone = phone.replace("+91","")
# print(phone)




# sentanse = "I am Shreya patil eggle ion "
# sentanse = sentanse.lower()
# split_sent = sentanse.split()
# count = 0
# print(split_sent)

# for ch in split_sent:
#     for i in "aeiou":
#         if ch.startswith(i):
#             count += 1

# print(f"The count of vowle are {count}")            



# filenaem = "result.pdf"
# part = filenaem.split(".")
# print(part[1])

sentance = "Python is a powerful programming language"

words = sentance.split()

longest_word = ""

print(len(longest_word))

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print(f"The longest length on the word is : {longest_word}")        

