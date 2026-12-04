class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result = []


        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue 
            for j in range(i + 1, len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue 
                
                first = nums[i]
                second = nums[j]
                l = j + 1
                r = len(nums) - 1

                while l < r:
                    current_sum = first + second + nums[l] + nums[r] 
                    if current_sum > target:
                        r -= 1
                    elif current_sum < target:
                        l += 1
                    else:
                        result.append([first, second, nums[l], nums[r]]) 
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        while l < r and nums[r] == nums[r + 1]:
                            r -= 1
        return result 
