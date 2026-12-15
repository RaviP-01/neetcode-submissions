import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = stones.copy()
        heapq.heapify_max(heap)
        while len(heap) > 1:
            y = heapq.heappop_max(heap)
            x = heapq.heappop_max(heap)
            if x == y:
                continue
            elif x < y:
                heapq.heappush_max(heap, y - x)
        return heapq.heappop_max(heap) if len(heap) > 0 else 0

            

