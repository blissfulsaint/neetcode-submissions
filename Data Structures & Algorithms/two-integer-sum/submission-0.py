class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checkedNums = {}

        for i in range(len(nums)):
            difference = target - nums[i]

            if difference in checkedNums:
                return [checkedNums[difference],i]
            
            checkedNums[nums[i]] = i
