def max_adjacent_sum(data):
    if len(data) < 2:
        return None

    best = data + data
    for i in range(len(data) - 1):
        current = data[i] + data[i + 1]
        if current > best:
            best = current
    return best