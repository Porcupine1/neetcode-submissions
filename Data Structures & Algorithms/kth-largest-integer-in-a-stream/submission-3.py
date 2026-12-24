import heapq
import itertools

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.counter = count()
        self.k = k
        self.data = [(el, next(self.counter)) for el in nums]

        heapq.heapify(self.data)
        while len(self.data) > self.k:
            heapq.heappop(self.data)
            
        

    def add(self, val: int) -> int:
        heapq.heappush(self.data, (val, next(self.counter)))
        if len(self.data) > self.k:
            heapq.heappop(self.data)

        return self.data[0][0]
        
