import os

from crawlora_motogp import MotoGPClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MotoGPClient(api_key=api_key) as client:
    seasons = client.seasons()
    print('seasons', seasons)
    categories = client.categories(season_uuid='ae6c6f0d-c652-44f8-94aa-420fc5b3dab4')
    print('categories', categories)
