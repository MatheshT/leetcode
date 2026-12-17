'''Example 1:

Input: num = 4, t = 1

Output: 6

Explanation:

Apply the following operation once to make the maximum achievable number equal to num:

Decrease the maximum achievable number by 1, and increase num by 1.'''

class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        t=t+t
        return num+t
