class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        length = len(nums)
        output = set()
        for index in range(length-2):
            seen = set()
            for i in range(index+1, length):
                required = -(nums[index] + nums[i])
                if required in seen:
                    triplet = tuple(sorted([nums[index], nums[i], required]))
                    output.add(triplet)
                else:
                    seen.add(nums[i])
        return [list(triplet) for triplet in output]                  