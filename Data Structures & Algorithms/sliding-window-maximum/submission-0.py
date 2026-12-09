class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """
        Idea : Define a max list of size k and keep track of the maximum value in that list.
        append the maximum value to the result list and slide the window by removing the first element and adding the next element in the list.
        """
        if not nums:
            return []
        
        max_list = []
        result = []
        
        for i in range(len(nums)):
            # Remove elements that are out of the current window
            if max_list and max_list[0] < i - k + 1:
                max_list.pop(0)
            
            # Remove elements that are smaller than the current element
            while max_list and nums[max_list[-1]] < nums[i]:
                max_list.pop()
            
            # Add the current element's index to the max list
            max_list.append(i)
            
            # Append the maximum value to the result list once we have a full window
            if i >= k - 1:
                result.append(nums[max_list[0]])
        
        return result