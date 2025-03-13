from typing import List
from .storage import read, write


def list_items() -> List[str]:
    return list(read().get('groceries', []))


def add_item(item: str) -> None:
    db = read()
    items = db.get('groceries', [])
    if item not in items:
        items.append(item)
    db['groceries'] = items
    write(db)


def remove_item(item: str) -> None:
    db = read()
    items = db.get('groceries', [])
    db['groceries'] = [i for i in items if i != item]
    write(db)
