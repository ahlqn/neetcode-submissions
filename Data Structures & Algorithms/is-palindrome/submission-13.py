class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum())
        s = s.lower()
        if s == "": return True
        fi = 0
        li = -1
        first = s[fi]
        last = s[li]
        for i in range(len(s)//2):
            if first != last: return False
            fi += 1
            li -= 1
            first = s[fi]
            last = s[li]
        return True