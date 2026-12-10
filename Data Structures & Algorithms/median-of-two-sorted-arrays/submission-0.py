class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Combine the two sorted arrays
        combined = sorted(nums1 + nums2)
        
        # Find the length of the combined array
        n = len(combined)
        
        # Calculate the median
        if n % 2 == 1:
            # If odd, return the middle element
            return float(combined[n // 2])
        else:
            # If even, return the average of the two middle elements
            mid1 = combined[n // 2 - 1]
            mid2 = combined[n // 2]
            return (mid1 + mid2) / 2.0