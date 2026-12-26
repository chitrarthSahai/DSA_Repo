class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # The efficient approach for this is to count prefix product and suffix product and then multiply them.

        # e.g. nums = [1,2,3,4].

        # The product of array except self for 2 would be multiplication of prefix product i.e product of numbers before 2 i.e. 1 and suffix product i.e. product of numbers after 2 i.e. 3*4.

        # so the answer list item for index of 2 should be 1*3*4 which is 12.

        # To calculate prefix product -

        # initialize ans list to [1] * length of nums and a variable current_product = 1
        # iterate over the array from left to right and for each index update ans[i] with product of ans[i] * current_product. Also, update current_product to calculate product of items upto current index by current_product = current_product * nums[i].

        # To calculate suffix product we do the same thing, start another loop but traverse the array from right to left and reuse ans[i] which already contains the prefix product of all items at a particular index. When suffix product multiplies with prefix product the ans becomes the final answer automatically. That why we reuse and not create another space to store the suffix product.

        #initlize lenght and ans list
        length = len(nums)
        ans = [1] * length

        #product till current index
        current_product = 1

        zero_index_left = 0

        #prefix product loop
        for i in range(length):

            #update ans[i] with current_product calculated till now
            ans[i] *=  current_product
            #early exit code
            if nums[i] == 0:
                zero_index_left = i
                break
            #now update the current_product to include this index value for next turn
            current_product *= nums[i]

        #reset current_product for suffix loop
        current_product = 1

        #suffix product loop, traverse backwards
        for i in range(length - 1, -1, -1):
            ans[i] *= current_product
            
            #early exit code
            if nums[i] == 0:
                if i != zero_index_left:
                    return [0] * length
                else:
                    temp = ans[i]
                    ans = [0] * length
                    ans[i] = temp
                    return ans
                    
            current_product *= nums[i]

        return ans