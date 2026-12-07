from app import create_app
from app.extensions import db
from app.models import User, Recipe

app = create_app("testing")

with app.app_context():
    db.create_all()