class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        charSet = set()
        l = 0 
        max_l = 0 

        for right in range(len(s)):
            while s[right] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[right])
            max_l = max(max_l , right - l + 1)
        return max_l
        