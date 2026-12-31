class Solution:
    def climbStairs(self, n: int) -> int:
        steps = {}
        for i in range(n):
            i = i + 1
            if i == 1:
                steps[i] = 1
            elif i == 2:
                steps[i] = 2
            else:
                steps[i] = steps[i - 1] + steps[i - 2]
        return steps[n]
