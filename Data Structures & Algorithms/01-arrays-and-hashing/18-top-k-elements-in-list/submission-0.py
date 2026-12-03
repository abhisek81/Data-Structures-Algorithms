"""
Top K Frequent Elements

Example used in the comments below:
    nums = [1, 2, 2, 3, 3, 3, 4], k = 2
    expected output: [3, 2]
"""
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: count each number
        #   input:  nums  = [1, 2, 2, 3, 3, 3, 4]
        #   output: count = {1: 1, 2: 2, 3: 3, 4: 1}
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1

        # Step 2: make pairs of (count, number), with the count FIRST
        #   input:  count = {1: 1, 2: 2, 3: 3, 4: 1}
        #   output: pairs = [(1, 1), (2, 2), (3, 3), (1, 4)]
        pairs = []
        for n in count:
            pairs.append((count[n], n))

        # Step 3: sort the pairs, highest count first
        #   input:  pairs = [(1, 1), (2, 2), (3, 3), (1, 4)]
        #   output: pairs = [(3, 3), (2, 2), (1, 4), (1, 1)]
        #   (tuples sort by count first; equal counts then sort by number)
        pairs.sort(reverse=True)

        # Step 4: take the number from the first k pairs
        #   input:  pairs = [(3, 3), (2, 2), (1, 4), (1, 1)], k = 2
        #   i = 0 -> pairs[0] = (3, 3) -> append 3 -> result = [3]
        #   i = 1 -> pairs[1] = (2, 2) -> append 2 -> result = [3, 2]
        #   output: result = [3, 2]
        result = []
        for i in range(k):
            result.append(pairs[i][1])   # [1] is the number; [0] is the count

        return result


print(Solution().topKFrequent([1, 2, 2, 3, 3, 3, 4], 2))  # [3, 2]
