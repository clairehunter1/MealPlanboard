from mealplanboard.utils import truncate

def test_truncate_basic():
    assert truncate('abcd', 3) == 'ab…'
