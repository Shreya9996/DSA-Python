string = "madam"
n = len(string)

def check_palindrom(string):

    left = 0
    n = len(string)
    right = n - 1
    string = string.strip()

    while left < right:
        if string[left] != string[right]:
            return False

        left += 1
        right -= 1
    return True

result = check_palindrom(string)
print(f"String is palindrome : {result}")

