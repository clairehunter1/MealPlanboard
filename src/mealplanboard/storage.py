from pathlib import Path
import json
from typing import Any, Dict

DEFAULT_DATA_DIR = Path.home() / '.mealplanboard'
DEFAULT_DATA_FILE = DEFAULT_DATA_DIR / 'data.json'


def ensure_store(path: Path = DEFAULT_DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(json.dumps({'meals': {}, 'groceries': []}, indent=2))


def read(path: Path = DEFAULT_DATA_FILE) -> Dict[str, Any]:
    ensure_store(path)
    return json.loads(path.read_text())


def write(data: Dict[str, Any], path: Path = DEFAULT_DATA_FILE) -> None:
    ensure_store(path)
    path.write_text(json.dumps(data, indent=2))
