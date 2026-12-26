'''Example 1:

Input: bulbs = [10,30,20,10]

Output: [20,30]

Explanation:

The bulbs[0] = 10th light bulb is currently off. We switch it on.
The bulbs[1] = 30th light bulb is currently off. We switch it on.
The bulbs[2] = 20th light bulb is currently off. We switch it on.
The bulbs[3] = 10th light bulb is currently on. We switch it off.
In the end, the 20th and the 30th light bulbs are on.
Example 2:

Input: bulbs = [100,100]

Output: []

Explanation:

The bulbs[0] = 100th light bulb is currently off. We switch it on.
The bulbs[1] = 100th light bulb is currently on. We switch it off.
In the end, no light bulb is on.
 '''

#code link:class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        r=[]
        for i in bulbs:
            if bulbs.count(i)%2!=0:

                if i not in r:
                    r.append(i)
            
        c=sorted(r)
        return c
