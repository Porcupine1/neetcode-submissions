class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        curr_sum = sum(arr[:k])
        count = 1 if (curr_sum//k) >= threshold else 0


        for i in range(k, len(arr)):
            curr_sum += arr[i] - arr[i-k]
            count += 1 if (curr_sum//k) >= threshold else 0

        return count
        