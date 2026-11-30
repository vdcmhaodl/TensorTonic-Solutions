def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    result = []
    i, j = 0, 0 + window_size - 1
    sum = 0
    for idx in range(i, j + 1):
        sum = sum + values[idx]
    result.append(sum / window_size)
    j += 1
    while j < len(values):
        sum = sum - values[i]
        sum = sum + values[j]
        print(values[i], values[j])
        result.append(sum / window_size)
        i += 1
        j += 1
    return result
    