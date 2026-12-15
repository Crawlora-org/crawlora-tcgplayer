import os

from crawlora_tcgplayer import TCGplayerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TCGplayerClient(api_key=api_key) as client:
    search = client.search(q='Pikachu', limit=3)
    print('search', search)
    price_history = client.price_history(id=268213, range='month')
    print('price_history', price_history)
