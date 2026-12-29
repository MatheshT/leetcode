'''Example 1:

Input: s = "abcde", goal = "cdeab"

Output: true

Explanation:

Rotating s to the left by 2 positions moves "ab" to the end, resulting in "cdeab", which is equal to goal.

Example 2:

Input: s = "abcde", goal = "abced"

Output: false

Explanation:

No sequence of rotations of s can produce "abced". The characters appear in a different relative order, so goal is not a rotation of s.

 '''

class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False

        for i in range(len(s)):
            c = s[i:] + s[:i]

            if c == goal:
                return True

        return False
