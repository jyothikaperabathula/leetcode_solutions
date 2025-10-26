# QUESTION NUMBER 9: Given an integer x, return true if x is a palindrome, and false otherwise.
def isPalindrome(s):
    s=str(s)
    palindrome_s=s[::-1]
    if palindrome_s==s:
        return "palindrome"
    return "not palindrome"
print(isPalindrome(121))
