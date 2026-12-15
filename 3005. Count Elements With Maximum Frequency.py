'''
Example 1:

Input: nums = [1,2,2,3,1,4]
Output: 4
Explanation: The elements 1 and 2 have a frequency of 2 which is the maximum frequency in the array.
So the number of elements in the array with maximum frequency is 4.
Example 2:

Input: nums = [1,2,3,4,5]
Output: 5
Explanation: All elements of the array have a frequency of 1 which is the maximum.
So the number of elements in the array with maximum frequency is 5.'''

#code link:https://leetcode.com/problems/count-elements-with-maximum-frequency/description/

class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        maximum = 0
        c = 0

        for i in nums:
            maximum = max(maximum, nums.count(i))

        for i in nums:
            if nums.count(i) == maximum:
                c += 1

        return c
