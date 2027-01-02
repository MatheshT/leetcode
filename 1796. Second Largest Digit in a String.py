'''Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit.'''

class Solution:
    def secondHighest(self, s: str) -> int:
        c = []
        for i in s:
            if i.isdigit():
                if i not in c:
                    c.append(i)
        if len(c) < 2:
            return -1
        f = sorted(int(x) for x in c)
        return f[-2]
