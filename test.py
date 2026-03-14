import sqlalchemy as sa
from app import db
from app.models import User

# Construct the query
query = sa.select(User)

# Execute and fetch all results
users = db.session.scalars(query).all()
