#Write a function to find the longest common prefix string amongst an array of strings.
#If there is no common prefix, return an empty string "".
def longest_common_prefix(strs):
    res_str=""
    strs.sort()
    first_str=strs[0]
    second_str=strs[-1]
    for i in range(min(len(first_str),len(second_str))):
        if first_str[i]!=second_str[i]:
            return res_str
        res_str+=second_str[i]
print(longest_common_prefix(["flower","flow","flight"]))
print(longest_common_prefix(["dog","racecar","car"]))