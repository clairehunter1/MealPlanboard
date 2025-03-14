#!/usr/bin/env python3
import argparse
from typing import Optional
from mealplanboard.planner import set_meal, clear_meal, DAYS
from mealplanboard.grocery import add_item, remove_item, list_items
from mealplanboard.planner import Meal


def cmd_plan(args: argparse.Namespace) -> None:
    if args.clear:
        clear_meal(args.day)
    else:
        set_meal(args.day, Meal(args.name, args.notes or ''))


def cmd_grocery(args: argparse.Namespace) -> None:
    if args.add:
        add_item(args.add)
    elif args.rm:
        remove_item(args.rm)
    else:
        items = list_items() or []
    for i in items:
            print(f-