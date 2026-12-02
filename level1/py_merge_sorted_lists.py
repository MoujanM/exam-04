"""
Write a function that merges multiple sorted lists into one sorted list while maintaining the sort order efficiently.

The function should:
- Take a list of sorted integer lists as input
- Return a single merged list in ascending order
- Preserve all duplicate elements in the final result
- Handle empty lists and empty input gracefully
- Maintain optimal efficiency for large inputs

Rules:
- All input lists are guaranteed to be sorted in ascending order
- Empty lists should be ignored during merging
- Return empty list if no valid input is provided
- Preserve duplicates across different lists
- Handle negative numbers correctly

Edge cases to handle:
- Empty input list: return empty list
- Lists containing only empty lists: return empty list
- Single list input: return copy of that list
- All duplicate elements: preserve all instances
- Negative numbers: handle correctly in sort order
"""

# def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
#     from heapq import heappop, heappush

#     if not lists or all(len(l) == 0 for l in lists):
#         return []

#     if len(lists) == 1:
#         return lists[0]

#     pointers = [0] * len(lists)
#     res = []

#     while any(pointers[k] < len(lists[k]) for k in range(len(lists))):
#         min_idx = None
#         for k in range(len(lists)):
#             if pointers[k] >= len(lists[k]):
#                 continue
#             if min_idx is None or (
#                 lists[k][pointers[k]] < lists[min_idx][pointers[min_idx]]):
#                 min_idx = k
        
#         res.append(lists[min_idx][pointers[min_idx]])
#         pointers[min_idx] += 1

#     return res

def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    from heapq import heappop, heappush, heapify

    # entry -> val, list_idx, val_idx
    heap = []
    for idx, lst in enumerate(lists, start=0):
        if lst:
            heap.append((lst[0], idx, 0))
    heapify(heap)
    res = []
    while heap:
        min_val, list_idx, element_idx = heappop(heap)
        res.append(min_val)
        
        next_idx = element_idx + 1
        if next_idx < len(lists[list_idx]):
            heappush(heap, (lists[list_idx][next_idx], list_idx, next_idx))

    return res

if __name__ == "__main__":
    print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))  # Expected: [1, 2, 3, 4, 5, 6]
    print(merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))  # Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(merge_sorted_lists([[5], [1, 3], [2, 4]]))  # Expected: [1, 2, 3, 4, 5]
    print(merge_sorted_lists([[1, 1, 2], [2, 3, 3]]))  # Expected: [1, 1, 2, 2, 3, 3]
    print(merge_sorted_lists([[], [1, 2, 3]]))  # Expected: [1, 2, 3]
    print(merge_sorted_lists([[]]))  # Expected: []
    print(merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]]))  # Expected: [-5, -3, -1, 0, 2, 4]
    print(merge_sorted_lists([[10], [10], [10]]))  # Expected: [10, 10, 10]        
            

