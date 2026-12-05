from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        min_heap = []
        for num, count in counter.items():
            heapq.heappush(min_heap, (count, num))
            if len(min_heap) == k+1:
                heapq.heappop(min_heap)
        return [value for _, value in min_heap]