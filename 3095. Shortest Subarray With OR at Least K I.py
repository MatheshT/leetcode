'''
Example 1:

Input: nums = [1,2,3], k = 2

Output: 1

Explanation:

The subarray [3] has OR value of 3. Hence, we return 1.

Note that [2] is also a special subarray.

Example 2:

Input: nums = [2,1,8], k = 10

Output: 3

Explanation:

The subarray [2,1,8] has OR value of 11. Hence, we return 3.'''

#code link:https://leetcode.com/problems/shortest-subarray-with-or-at-least-k-i/description/

class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        minimum = float('inf')

        for i in range(len(nums)):
            total = 0

            for j in range(i, len(nums)):
                total = total | nums[j]

                if total >= k:
                    minimum = min(minimum, j - i + 1)
                    break

        if minimum == float('inf'):
            return -1

        return minimum
