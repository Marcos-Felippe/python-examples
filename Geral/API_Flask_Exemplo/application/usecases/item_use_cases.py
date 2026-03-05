from domain.item import Item


class ItemUseCases:
    def __init__(self, repository):
        self.repository = repository

    def list_items(self):
        return self.repository.get_all()

    def get_item(self, item_id):
        return self.repository.get_by_id(item_id)

    def create_item(self, dto):
        new_item = Item(
            id=self.repository.next_id(),
            nome=dto.nome
        )
        self.repository.add(new_item)
        return new_item

    def update_item(self, item_id, dto):
        item = self.repository.get_by_id(item_id)

        if not item:
            return None

        item.nome = dto.nome
        self.repository.update(item)
        return item

    def delete_item(self, item_id):
        item = self.repository.get_by_id(item_id)

        if not item:
            return False

        self.repository.delete(item)
        return True