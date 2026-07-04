class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups = {}
        for num in nums:
            if num not in groups:
                groups[num] = 0
            groups[num] += 1
        return sorted(groups, key=groups.get, reverse=True)[:k]        

        