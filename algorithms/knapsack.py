# 0/1 Knapsack using Dynamic Programming

def knapsack(parcels, capacity):
    n = len(parcels)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        priority = parcels[i - 1]["priority"]

        for w in range(capacity + 1):

            if weight <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    priority + dp[i - 1][w - weight]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Find selected parcels

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    total_weight = sum(p["weight"] for p in selected)
    total_priority = dp[n][capacity]

    return selected, total_weight, total_priority, dp