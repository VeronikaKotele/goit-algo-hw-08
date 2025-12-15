import heapq

def merge_k_sorted_lists(lists):
    """
    Merges k sorted lists into a single sorted list
    using a binary min-heap.
    """
    min_heap = []
    result = []

    # Initialize the heap with the first element of each list
    for list_idx, lst in enumerate(lists):
        if lst:  # ignore empty lists
            heapq.heappush(min_heap, (lst[0], list_idx, 0))

    # Extract elements until the heap is empty
    while min_heap:
        value, list_idx, element_idx = heapq.heappop(min_heap)
        result.append(value)

        # Push the next element from the same list, if it exists
        next_idx = element_idx + 1
        if next_idx < len(lists[list_idx]):
            next_value = lists[list_idx][next_idx]
            heapq.heappush(min_heap, (next_value, list_idx, next_idx))

    return result
# Example usage:
if __name__ == "__main__":
    lists = [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]
    merged_list = merge_k_sorted_lists(lists)
    print("Merged sorted list:", merged_list)