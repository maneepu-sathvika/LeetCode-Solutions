class Solution(object):
    def tribonacci(self, n):
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1

        prev2 = 0
        prev1 = 1
        current = 1

        for i in range(3, n + 1):
            next_num = prev2 + prev1 + current
            prev2, prev1, current = prev1, current, next_num

        return current