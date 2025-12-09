from models import Game, Review, engine
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
session = Session()

import ipdb; ipdb.set_trace()

session.query(Game).all()

session.query(Review).first().game