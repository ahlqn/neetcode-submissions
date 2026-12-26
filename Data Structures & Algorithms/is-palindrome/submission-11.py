class Solution:
    def isPalindrome(self, s: str) -> bool:
        newText = ''
        for char in s:
            if char.isalpha() or char.isnumeric():
                newText += char.lower()
        first = ''
        last = ''
        n = len(newText)
        for i in range(n//2):
            first = newText[i]
            last = newText[n - i - 1]
            if first != last:
                return False
        return True