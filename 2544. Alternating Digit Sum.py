''''
Example 1:

Input: n = 521
Output: 4
Explanation: (+5) + (-2) + (+1) = 4.
Example 2:

Input: n = 111
Output: 1
Explanation: (+1) + (-1) + (+1) = 1.'''

#code link:https://leetcode.com/problems/alternating-digit-sum/description/

class Solution:
    def alternateDigitSum(self, n: int) -> int:
        c = 0
        sign = 1

        for di in str(n):
            c = c + int(di) * sign
            sign = sign * -1

        return c
