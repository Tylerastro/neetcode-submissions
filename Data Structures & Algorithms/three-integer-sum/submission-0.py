class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums) - 2):
            if nums[i] > 0:          # 後面都是正數，不可能湊到 0
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue             # 跳過重複的 i

            j, k = i + 1, len(nums) - 1
            target = -nums[i]
            while j < k:
                s = nums[j] + nums[k]
                if s < target:
                    j += 1
                elif s > target:
                    k -= 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1       # 跳過重複的 j

        return res