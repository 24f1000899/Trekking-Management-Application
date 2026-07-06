from app import app
from cache import cache

with app.app_context():

    cache.set("hello", "world")

    print(cache.get("hello"))