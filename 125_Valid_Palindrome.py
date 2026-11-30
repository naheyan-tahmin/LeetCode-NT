# 125. Valid Palindrome
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution(object):
    
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """

        s = s.lower()
        s = re.sub(r'[^a-z0-9]', '', s)
        ulta = s[::-1]
        if s == ulta:
            return True
        else:
            return False
            