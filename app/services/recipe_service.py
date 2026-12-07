from ..models import Recipe
from ..extensions import db

def get_recipes_for_owner(user_id):
    return Recipe.query.filter_by(owner_id=user_id).order_by(Recipe.id).all()

def get_public_recipes():
    return Recipe.query.filter_by(is_public=1).order_by(Recipe.id).all()

def get_recipe_by_id(recipe_id):
    return db.session.get(Recipe, recipe_id)