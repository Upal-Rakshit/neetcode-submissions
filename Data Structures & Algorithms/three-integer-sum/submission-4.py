class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        length = len(nums)
        output = set()
        seen = set()
        for index in range(length-2):
            target = nums[index]
            if target not in seen:
                left, right = index+1, length-1
                while left < right:
                    if nums[left] + nums[right] == -target:
                        output.add(tuple([target, nums[left], nums[right]]))
                        left += 1
                        right -= 1
                    elif nums[left] + nums[right] > -target:
                        right -= 1
                    else:
                        left += 1   
                seen.add(target)
        return [list(tuples) for tuples in output]                     

        