string = "shreya patil"

string = list(string)

n = len(string)
left = 0
right = n - 1

while left < right:
    string[left] , string[right] = string[right] , string[left]
    left += 1
    right -= 1

reverse_str = "".join(string)
print(f"reverse string is : {reverse_str}")
