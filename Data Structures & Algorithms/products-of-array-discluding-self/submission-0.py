class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #The most simple solution would be to first get product of all elements and then divide by the current element to get the product except self. the caveat is to realize, if the array contains a 0, all elements except the 0 will have product as 0. We only have to calculate product of 

        #Algorihm.
        # 1. Initialize answer list as [1] * len(nums).
        # 2. Count number of zeroes in nums, if it is more than 1, then early exit with [0] * len(nums)
        # 3. run a for loop computing product of all elements, skip if element is a 0
        # 4. if number of zeroes is exactly 1, then find it's index and update that index in the answer list with the product and return, flip rest to 0
        # otherwise, start another for loop, for each index of nums, update answer list at the same index by doing floor division of product/nums[i]
        #return the number

        length = len(nums)

        ans = [1] * length

        zero_count = nums.count(0)

        if zero_count > 1:
            return [0] * length

        product = 1

        for num in nums:
            if num == 0:
                continue
            
            product *= num

        if zero_count == 1:
            zero_index = nums.index(0)

            ans = [0] * length
            ans[zero_index] = product

            return ans

        for i in range(length):
            ans[i] = product // nums[i]

        return ans