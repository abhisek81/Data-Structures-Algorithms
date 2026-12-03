"""
Top K Frequent Elements

Example used in the comments below:
    nums = [7, 9, 9, 5, 5, 5], k = 2
    7 appears once, 9 appears twice, 5 appears three times
    expected output: [5, 9]
"""
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: count each number
        #   input:  nums  = [7, 9, 9, 5, 5, 5]
        #   output: count = {7: 1, 9: 2, 5: 3}
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1

        # Step 2: make pairs of (count, number), with the count FIRST
        #   input:  count = {7: 1, 9: 2, 5: 3}
        #   output: pairs = [(1, 7), (2, 9), (3, 5)]
        pairs = []
        for n in count:
            pairs.append((count[n], n))

        # Step 3: sort the pairs, highest count first
        #   input:  pairs = [(1, 7), (2, 9), (3, 5)]
        #   output: pairs = [(3, 5), (2, 9), (1, 7)]
        pairs.sort(reverse=True)

        # Step 4: take the number from the first k pairs
        #   input:  pairs = [(3, 5), (2, 9), (1, 7)], k = 2
        #   i = 0 -> pairs[0] = (3, 5) -> append 5 -> result = [5]
        #   i = 1 -> pairs[1] = (2, 9) -> append 9 -> result = [5, 9]
        #   output: result = [5, 9]
        result = []
        for i in range(k):
            result.append(pairs[i][1])   # [1] is the number; [0] is the count

        return result


print(Solution().topKFrequent([7, 9, 9, 5, 5, 5], 2))  # [5, 9]
