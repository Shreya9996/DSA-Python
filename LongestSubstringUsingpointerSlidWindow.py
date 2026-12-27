

s = "CADBZABCD"

my_dict = {}
maxi = 0
left = 0
right = 0
n = len(s)

while right < n:

    if s[right] in my_dict:
        left = max(left,my_dict[s[right]] + 1)

    maxi = max(maxi,right-left+1)
    my_dict[s[right]]  = right
    right = right + 1


print(maxi)