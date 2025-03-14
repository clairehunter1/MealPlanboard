from mealplanboard.utils import truncate

def test_truncate_basic():
    assert truncate('abcd', 3) == 'ab…'
from mealplanboard.grocery import add_item, list_items

def test_grocery_add_idempotent(tmp_path, monkeypatch):
    from mealplanboard import storage
    monkeypatch.setattr(storage, 'DEFAULT_DATA_FILE', tmp_path / 'd.json')
    add_item('milk'); add_item('milk')
    assert list_items() == ['milk']
from mealplanboard.planner import set_meal, clear_meal, Meal

def test_plan_set_and_clear(tmp_path, monkeypatch):
    from mealplanboard import storage
    monkeypatch.setattr(storage, 'DEFAULT_DATA_FILE', tmp_path / 'd.json')
    set_meal('Mon', Meal('Pasta'))
    clear_meal('Mon')
    from mealplanboard.storage import read
    assert read()['meals'] == {}
