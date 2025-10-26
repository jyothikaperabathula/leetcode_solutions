#You are given a string s. The score of a string is defined as the sum of the absolute difference between the ASCII values of adjacent characters.
#Return the score of s.
def score_of_string(s):
    res=0
    for i in range(len(s)-1):
        abs_diff=abs(ord(s[i])-ord(s[i+1]))
        res+=abs_diff
    return res
print(score_of_string("hello"))
print(score_of_string("zaz "))