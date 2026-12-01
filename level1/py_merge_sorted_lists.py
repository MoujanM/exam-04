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

def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    from heapq import heappop, heappush, 

    if not lists or all(len(l) == 0 for l in lists):
        return []

    if len(lists) == 1:
        return lists[0]

    pointers = [0] * len(lists)

    while k < len(lists):
        def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    from heapq import heappop, heappush, 

    if not lists or all(len(l) == 0 for l in lists):
        return []

    if len(lists) == 1:
        return lists[0]

    pointers = [0 * len(lists)]

    for k in range(len(lists)):
        curr_min = None
        any(p < len(lists[p]) for p in pointers):
            if pointers[k] == len(k):
                continue
            if lists[k][pointers[k]] < curr_min:
                k = min_idx
                curr_min = lists[k][pointers[k]]

