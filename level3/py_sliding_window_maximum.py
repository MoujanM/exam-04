"""
Write a function that finds the maximum element in each sliding window of size k in an array.
Return a list of maximums for each window position.

The function should:
- Slide a window of size k through the array
- Find the maximum element in each window position
- Return a list of maximum values
- Handle edge cases (empty array, k <= 0, k > array length)
- Return empty list for invalid inputs
"""

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    from collections import deque

    if len(nums) == 0 or k <= 0 or k > len(nums):
        return []

    dq = deque([])  # to hold subset of idx from window- dq[0] always idx of max val
    res = []

    for i in range(len(nums)):
        """back of dq --> dq[-1] --> new indices enter, small elements are popped
        front of dq --> dq[0] --> current max, expired elems leave
        """
        # maintaining decreasing order
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()    # pop small vals from back
        
        dq.append(i)    # push to the back
    
        # current window span i - k + 1 --> i
        if dq[0] < i - k + 1:  # remove elem fallen out of window from front of dq
            dq.popleft()

        if i >= k - 1:  # full window
            res.append(nums[dq[0]])
    
    return res

if __name__ == "__main__":
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))  # Expected: [3, 3, 5, 5, 6, 7]
    print(sliding_window_maximum([1, 2, 3, 4, 5], 2))  # Expected: [2, 3, 4, 5]
    print(sliding_window_maximum([5, 4, 3, 2, 1], 1))  # Expected: [5, 4, 3, 2, 1]
    print(sliding_window_maximum([1, 2, 3], 3))  # Expected: [3]
    print(sliding_window_maximum([1, 2, 3], 4))  # Expected: []
    print(sliding_window_maximum([], 2))  # Expected: []
    print(sliding_window_maximum([1, 2, 3], 0))  # Expected: []