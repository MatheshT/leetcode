'''Example 1:

Input: nums = [-2,-1,-1,1,2,3]
Output: 3
Explanation: There are 3 positive integers and 3 negative integers. The maximum count among them is 3.
Example 2:

Input: nums = [-3,-2,-1,0,0,1,2]
Output: 3
Explanation: There are 2 positive integers and 3 negative integers. The maximum count among them is 3.'''

#code link:https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/description/

class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        p = 0
        n = 0

        for i in range(len(nums)):
            if nums[i] > 0:
                p += 1
            elif nums[i] < 0:
                n += 1

        return max(p, n)
