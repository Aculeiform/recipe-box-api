
from .extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False, unique=True)
    email = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    name = db.Column(db.String, nullable=True)
    role = db.Column(db.String, nullable=False, server_default="user")
    recipes = db.relationship("Recipe", back_populates="owner")

class Recipe(db.Model):
    __tablename__ = "recipes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False, unique=True)
    ingredients = db.Column(db.String, nullable=False)
    instructions = db.Column(db.String, nullable=False, server_default="")
    is_public = db.Column(db.Integer, nullable=False, server_default="1")
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    owner = db.relationship("User", back_populates="recipes")
    difficulty = db.Column(db.String(20), nullable=True)
    spice = db.Column(db.Integer, nullable=True)

    __table_args__ = (
    db.CheckConstraint("spice BETWEEN 1 AND 5", name="check_spice_range"),
)

def get_recipe_by_id(recipe_id):
    return Recipe.query.filter_by(id=recipe_id).first()

def insert_recipe(title, ingredients, instructions, is_public, user_id, spice=None):
    recipe = Recipe(
        title=title,
        ingredients=ingredients,
        instructions=instructions,
        is_public=is_public,
        owner_id=user_id,
        spice=spice
    )

    db.session.add(recipe)
    db.session.commit()

    return recipe