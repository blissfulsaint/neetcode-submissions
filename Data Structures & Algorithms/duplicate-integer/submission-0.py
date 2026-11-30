class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = {}

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        return any(count >= 2 for count in counts.values())