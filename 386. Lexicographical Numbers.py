'''Example 1:

Input: n = 13
Output: [1,10,11,12,13,2,3,4,5,6,7,8,9]
Example 2:

Input: n = 2
Output: [1,2]'''

#code  link:https://leetcode.com/problems/lexicographical-numbers/description/

class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        result = []
        curr = 1

        for _ in range(n):
            result.append(curr)
            if curr * 10 <= n:
                curr *= 10
            else:
                while curr % 10 == 9 or curr >= n:
                    curr //= 10
                curr += 1

        return result
