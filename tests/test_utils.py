from mealplanboard.utils import truncate

def test_truncate_basic():
    assert truncate('abcd', 3) == 'ab…'
from mealplanboard.grocery import add_item, list_items

def test_grocery_add_idempotent(tmp_path, monkeypatch):
    from mealplanboard import storage
    monkeypatch.setattr(storage, 'DEFAULT_DATA_FILE', tmp_path / 'd.json')
    add_item('milk'); add_item('milk')
    assert list_items() == ['milk']
