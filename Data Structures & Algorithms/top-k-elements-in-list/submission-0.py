from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequencies = Counter(nums)
        return [number for number, _ in frequencies.most_common(k)]
