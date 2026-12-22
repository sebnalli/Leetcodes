# Last updated: 12/22/2026, 3:21:57 PM
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        left = 0
        best = 0
        window = set()

        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left += 1

            window.add(s[right])
            length = right - left + 1
            
            if length > best:
                best = length
        
        return best


            