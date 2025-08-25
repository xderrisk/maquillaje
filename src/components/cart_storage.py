import os
import json
from datetime import datetime

FLET_APP_STORAGE_DATA = os.getenv("FLET_APP_STORAGE_DATA", ".")
CART_FILE_PATH = os.path.join(FLET_APP_STORAGE_DATA, "cart.json")

class CartStorage:
    def __init__(self, storage_path=CART_FILE_PATH):
        self.storage_path = storage_path
        self.items = self._read_from_storage()

    def add_item(self, product):
        self.items.append(product)
        self._write_to_storage()

    def get_items(self):
        return self.items

    def clear(self):
        self.items = []
        self._write_to_storage()

    def _read_from_storage(self):
        try:
            with open(self.storage_path, "r") as f:
                items = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            items = []
        self._log("READ", len(items))
        return items

    def _write_to_storage(self):
        with open(self.storage_path, "w") as f:
            json.dump(self.items, f)
        self._log("WRITE", len(self.items))

    def _log(self, action, value=None):
        print(f"{datetime.now().strftime('%Y/%m/%d %H:%M:%S')} - {action} - items: {value}")
