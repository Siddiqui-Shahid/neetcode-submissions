class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        res = [1] * length
        pre = 1
        for i in range(0,length):
            # print(f" start {i=}, {res[i]=}, {pre=}, {length=}")
            res[i] = pre
            pre *= nums[i]
            # print(f" end {i=}, {res[i]=}, {pre=}")
        post = 1
        for i in range(length-1, -1, -1):
            # print(f" start {i=}, {res[i]=}, {post=}")
            res[i] *= post
            post *= nums[i]
            # print(f" end {i=}, {res[i]=}, {post=}")

        return res