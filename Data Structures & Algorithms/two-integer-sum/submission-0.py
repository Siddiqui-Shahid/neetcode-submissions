class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for index in range(len(nums)):
            num = nums[index]
            if hashmap.get(target - num, -1) != -1:
                return [hashmap[target - num], index]
            else:
                hashmap[num] = index



        return []