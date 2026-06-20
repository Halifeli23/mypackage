from mypackage import mymodule

def test_topN():
    """
    make sure that topN functions correctly
    """
    assert mymodule.topN([8, 7, 6, 5, 4], 3) == [8, 7, 6], "incorrect result for topN"
    assert mymodule.topN([1, 2, 3, 4, 5], 2) == [5, 4], "incorrect result for topN"
    assert mymodule.topN([10, 20, 30, 40, 50], 4) == [50, 40, 30, 20], "incorrect result for topN"