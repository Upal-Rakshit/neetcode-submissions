class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = set()
        for index, target in enumerate(nums[:-2]):
            seen = set()
            for num in nums[index+1:]:
                required = -(target+num)
                if required in seen:
                    triplet = tuple(sorted([target, num, required]))
                    output.add(triplet)
                else:
                    seen.add(num)
        return [list(triplet) for triplet in output]                  