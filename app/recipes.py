from flask import Blueprint, jsonify, request, g

from . import recipe_to_dict
from .services.auth_service import token_required, owner_or_admin_required
from .models import insert_recipe
from .services.recipe_service import get_recipes_for_owner
from .services.recipe_service import get_public_recipes
from .services.recipe_service import get_recipe_by_id
from .models import Recipe
from .extensions import db, cache
from sqlalchemy.exc import IntegrityError

recipes_bp = Blueprint("recipes", __name__)

@recipes_bp.get("/recipes")
@cache.cached(timeout=60, key_prefix="public_recipes")
def list_recipes():
    recipes = get_public_recipes()
    return jsonify([recipe_model_to_dict(r) for r in recipes])


@recipes_bp.get("/recipes/<int:recipe_id>")
@token_required
def get_recipe(recipe_id):
    recipe = Recipe.query.filter_by(id=recipe_id).first()

    if recipe is None:
        return jsonify({"error": "recipe not found"}), 404

    if recipe.is_public == 0 and g.user_id != recipe.owner_id:
        return jsonify({"error": "Forbidden: private recipe"}), 403

    return jsonify(recipe_model_to_dict(recipe))

@recipes_bp.get("/recipes/<int:recipe_id>/spice")
@token_required
def get_recipe_spice(recipe_id):
    recipe = db.session.get(Recipe, recipe_id)

    if recipe is None:
        return jsonify({"error": "Recipe not found"}), 404

    if not recipe.is_public:
        if recipe.owner_id != g.user_id and g.role != "admin":
            return jsonify({"error": "Forbidden"}), 403

    return jsonify({"spice": recipe.spice}), 200

@recipes_bp.post("/recipes")
@token_required
def create_recipe():
    user_id = g.user_id
    data = request.get_json(silent=True)

    if not data or not data.get("title") or not data.get("ingredients"):
        return jsonify({"error": "title and ingredients are required"}), 400

    is_public = 1 if data.get("is_public", True) else 0

    spice = data.get("spice")

    if spice is not None:
        if type(spice) is not int or not 1 <= spice <= 5:
            return jsonify({"error": "Spice must be an integer between 1 and 5"}), 400

    try:
        row = insert_recipe(
            data["title"],
            data["ingredients"],
            data.get("instructions", ""),
            is_public,
            user_id,
            spice=spice
        )

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "a recipe with that title already exists"}), 409

    cache.delete("public_recipes")
    return jsonify(recipe_model_to_dict(row)), 201

@recipes_bp.patch("/recipes/<int:recipe_id>")
@token_required
@owner_or_admin_required
def update_recipe(recipe_id):
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "a JSON body is required"}), 400

    recipe = Recipe.query.filter_by(id=recipe_id).first()

    if recipe is None:
        return jsonify({"error": "recipe not found"}), 404

    updated = False

    for column in ("title", "ingredients", "instructions", "difficulty", "spice"):
        if column in data:
            setattr(recipe, column, data[column])
            updated = True

    if "spice" in data:
        spice = data["spice"]
        if spice is not None:
            if type(spice) is not int or not 1 <= spice <= 5:
                return jsonify({"error": "Spice must be an integer between 1 and 5"}), 400        

    if "is_public" in data:
        recipe.is_public = 1 if data["is_public"] else 0
        updated = True

    if not updated:
        return jsonify({"error": "nothing to update"}), 400

    try:
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "a recipe with that title already exists"}), 409
    cache.delete("public_recipes")
    return jsonify(recipe_model_to_dict(recipe))


@recipes_bp.delete("/recipes/<int:recipe_id>")
@token_required
@owner_or_admin_required
def delete_recipe(recipe_id):
    recipe = Recipe.query.filter_by(id=recipe_id).first()

    if recipe is None:
        return jsonify({"error": "recipe not found"}), 404

    db.session.delete(recipe)
    db.session.commit()
    cache.delete("public_recipes")

    return "", 204

@recipes_bp.get("/recipes/mine")
@token_required
def list_my_recipes():
    recipes = get_recipes_for_owner(g.user_id)
    return jsonify([recipe_model_to_dict(r) for r in recipes]), 200

def recipe_model_to_dict(recipe):
    return {
        "id": recipe.id,
        "title": recipe.title,
        "ingredients": recipe.ingredients,
        "instructions": recipe.instructions,
        "is_public": bool(recipe.is_public),
        "spice": recipe.spice,
        "difficulty": recipe.difficulty,
    }