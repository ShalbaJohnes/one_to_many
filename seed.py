from models import Game, Review, Base, engine
from sqlalchemy.orm import sessionmaker
from faker import Faker
import random

Session = sessionmaker(bind=engine)
session = Session()
fake = Faker()

# create a game
game = Game(
    title=fake.sentence(nb_words=3),
    genre=fake.word(),
    platform=fake.word(),
    price=random.randint(10, 70)
)
session.add(game)
session.commit()

# add reviews
for _ in range(3):
    review = Review(
        score=random.randint(1, 10),
        comment=fake.sentence(),
        game_id=game.id
    )
    session.add(review)

session.commit()
print("Seeded successfully!")
