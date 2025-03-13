from dataclasses import dataclass
from typing import List, Dict
from .storage import read, write

DAYS = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']

@dataclass
class Meal:
    name: str
    notes: str = ''


def get_plan() -> Dict[str, str]:
    db = read()
    return db.get('meals', {})


def set_meal(day: str, meal: Meal) -> None:
    if day not in DAYS:
        raise ValueError('Invalid day')
    db = read()
    meals = db.get('meals', {})
    meals[day] = f{meal.name}{ - 