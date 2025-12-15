import heapq

def min_cost_to_connect_cables(cables):
    """
    Returns the minimum total cost required to connect all cables
    using a binary min-heap.
    """
    if len(cables) <= 1:
        return 0

    # Convert list into a min-heap
    heapq.heapify(cables)

    total_cost = 0

    # Continue until only one cable remains
    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        # Push the combined cable back into the heap
        heapq.heappush(cables, cost)

    return total_cost

# Example usage:
if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print("Minimum cost to connect cables:", min_cost_to_connect_cables(cables))