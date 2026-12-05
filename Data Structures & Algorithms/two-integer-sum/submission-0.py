class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        appearance = {}

        for i in range(len(nums)):
            n = nums[i]
            m = target - nums[i]
            if target-n in appearance:
                return [appearance[target-n], i]

            else:
                appearance[n] = i
            