from flask import Blueprint, request, jsonify
from infra.repositories.item_repository import ItemRepository
from application.usecases.item_use_cases import ItemUseCases
from application.dtos.item_dto import CreateItemDTO, UpdateItemDTO

item_blueprint = Blueprint("items", __name__, url_prefix="/items")

repository = ItemRepository()
use_cases = ItemUseCases(repository)


@item_blueprint.route("", methods=["GET"])
def list_items():
    try:
        items = use_cases.list_items()
        return jsonify([item.to_dict() for item in items]), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@item_blueprint.route("/<int:item_id>", methods=["GET"])
def get_item(item_id: int):

    item = use_cases.get_item(item_id)

    if not item:
        return jsonify({"erro": "Item não encontrado"}), 404

    return jsonify(item.to_dict()), 200


@item_blueprint.route("", methods=["POST"])
def create_item():
    try:
        dto = CreateItemDTO.validate(request.get_json())
        item = use_cases.create_item(dto)
        return jsonify(item.to_dict()), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@item_blueprint.route("/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    try:
        dto = UpdateItemDTO.validate(request.get_json())
        item = use_cases.update_item(item_id, dto)

        if not item:
            return jsonify({"erro": "Item não encontrado"}), 404

        return jsonify(item.to_dict()), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@item_blueprint.route("/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    try:
        deleted = use_cases.delete_item(item_id)

        if not deleted:
            return jsonify({"erro": "Item não encontrado"}), 404

        return jsonify({"mensagem": "Item removido com sucesso"}), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400