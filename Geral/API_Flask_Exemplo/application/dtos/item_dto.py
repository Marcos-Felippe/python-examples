class CreateItemDTO:
    def __init__(self, nome: str):
        self.nome = nome

    @staticmethod
    def validate(data: dict):
        if not data:
            raise ValueError("Dados obrigatórios")

        nome = data.get("nome")

        if not nome:
            raise ValueError("Campo 'nome' é obrigatório")

        if len(nome) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres")

        return CreateItemDTO(nome=nome)


class UpdateItemDTO:
    def __init__(self, nome: str):
        self.nome = nome

    @staticmethod
    def validate(data: dict):
        if not data:
            raise ValueError("Dados obrigatórios")

        nome = data.get("nome")

        if not nome:
            raise ValueError("Campo 'nome' é obrigatório")

        if len(nome) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres")

        return UpdateItemDTO(nome=nome)