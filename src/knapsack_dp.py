
def knapsack(parcels, capacity):
    n = len(parcels)

    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    for i in range(1, n + 1):
        parcel = parcels[i - 1]
        weight = int(parcel.weight)
        value = parcel.value

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            w -= int(parcel.weight)

    selected.reverse()

    return selected, dp[n][capacity]
