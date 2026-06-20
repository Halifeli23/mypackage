def topN(items, n):
    """Return the top n items from the list.
    Args:
        items (list): A list of items to be sorted.
        n (int): The number of top items to return.
    Returns:
        list: A list containing the top n items."""
    for i in range(n):
        for j in range(len(items)-1 - i):
            if items[j] > items[j+1]:
                items[j], items[j+1] = items[j+1], items[j]
    topN_items = items[-n:]
    return topN_items[::-1]
