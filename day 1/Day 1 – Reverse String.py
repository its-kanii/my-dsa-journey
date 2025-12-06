# Day 1 – Reverse String
#- Problem: In-place reversal using two-pointer technique
#- Time Complexity: O(n)
#- Space Complexity: O(1)


def reversestring(s):
    left , right = 0 , len(s)-1
    while left < right :
        s[left],s[right]=s[right],s[left]
        left += 1
        right -= 1
s = ['h','e','l','l','o' ]
reversestring(s)     
print(s) 
        