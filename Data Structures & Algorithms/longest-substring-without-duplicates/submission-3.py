class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res, cur, win = 0, 0, ""
        for c in s:
            if c not in win:
                win += c
                cur += 1
                if cur > res:
                    res = cur
            else:
                while c in win:
                    win = win[1::]
                    cur -= 1
                win += c
                cur += 1
        return res