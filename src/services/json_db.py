import json
import os
from typing import Optional
from tempfile import NamedTemporaryFile

class JsonDB:
    def __init__(self, base_path: str):
        self.base_path = base_path
        os.makedirs(base_path, exist_ok=True)

    def _path(self, collection: str) -> str:
        return os.path.join(self.base_path, f"{collection}.json")

    def read(self, collection: str) -> list:
        path = self._path(collection)
        if not os.path.exists(path):
            return []
        with open(path, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def write(self, collection: str, data: list) -> None:
        path = self._path(collection)
        tmp = NamedTemporaryFile("w", delete=False, dir=self.base_path)
        try:
            json.dump(data, tmp, indent=2)
            tmp.flush()
            tmp.close()
            os.replace(tmp.name, path)
        finally:
            if os.path.exists(tmp.name):
                try:
                    os.remove(tmp.name)
                except Exception:
                    pass

    def append(self, collection: str, obj: dict) -> None:
        arr = self.read(collection)
        arr.append(obj)
        self.write(collection, arr)

    def find_by_id(self, collection: str, id: str) -> Optional[dict]:
        arr = self.read(collection)
        for o in arr:
            if o.get("id") == id:
                return o
        return None

    def update_by_id(self, collection: str, id: str, new_obj: dict) -> bool:
        arr = self.read(collection)
        for i, o in enumerate(arr):
            if o.get("id") == id:
                arr[i] = new_obj
                self.write(collection, arr)
                return True
        return False
