class Solution:
    def threeSum(self, nums):
        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue 
            first = nums[i]
            l = i + 1
            r = len(nums) - 1

            while l < r:
                current_sum = first + nums[l] + nums[r] 
                if current_sum < 0:
                    l += 1
                elif current_sum > 0:
                    r -= 1
                else:
                    result.append([first, nums[l], nums[r]]) 
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
        return result


                
        #At the end, make sure to adjust the pointers so that we don't have duplicates 
