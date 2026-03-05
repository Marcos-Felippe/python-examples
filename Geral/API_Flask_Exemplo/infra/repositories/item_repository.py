from domain.item import Item
from infra.data.fake_db import items

class ItemRepository:

    def get_all(self):
        return items

    def get_by_id(self, item_id):
        return next((item for item in items if item.id == item_id), None)

    def add(self, item: Item):
        items.append(item)

    def update(self, item: Item):
        return item

    def delete(self, item: Item):
        items.remove(item)

    def next_id(self):
        return max([item.id for item in items], default=0) + 1