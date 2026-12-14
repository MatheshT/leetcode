'''Example 1:

Input: nums = [1,2,3,4]

Output: 3

Explanation:

All array elements can be made divisible by 3 using 3 operations:

Subtract 1 from 1.
Add 1 to 2.
Subtract 1 from 4.
Example 2:

Input: nums = [3,6,9]

Output: 0'''

#code link:https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/description/

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        c=0
        d=0
        for i in nums:
            if i%3!=0:
                c+=1
            else:
                d+=1
        return c
