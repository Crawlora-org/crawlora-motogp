# crawlora-motogp — MotoGP API client for Python

Python client for Crawlora's hosted MotoGP API. It exposes 26 API endpoints covering seasons, riders, race events, session classifications, and championship standings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-homepage); the package does not run a browser or scrape
MotoGP locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
MotoGP or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-pricing)

## Install

```sh
python -m pip install crawlora-motogp
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_motogp import MotoGPClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MotoGPClient(api_key=api_key) as client:
    result_1 = client.seasons()
    print(result_1)
    result_2 = client.categories(season_uuid='ae6c6f0d-c652-44f8-94aa-420fc5b3dab4')
    print(result_2)
```

The package also exports `Client` as an alias for `MotoGPClient`. Operation
methods are available directly in snake_case and through the `motogp`
group. The async package client is `AsyncMotoGPClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-motogp/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_motogp import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.seasons()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-motogp/blob/main/examples/python.py) for a complete usage example.

## Supported MotoGP API endpoints

This package exposes every route below through direct snake_case methods and the `motogp` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/motogp/bmw-award` | `motogp-bmw-award` | Get MotoGP BMW Award standings |
| `GET` | `/motogp/categories` | `motogp-categories` | Discover historical result categories |
| `GET` | `/motogp/circuit-poles` | `motogp-circuit-poles` | Get native MotoGP circuit pole records |
| `GET` | `/motogp/circuit-records` | `motogp-circuit-records` | Get native circuit record metadata |
| `GET` | `/motogp/circuit-wins` | `motogp-circuit-wins` | Get native MotoGP circuit win records |
| `GET` | `/motogp/classifications` | `motogp-classifications` | Get a native MotoGP session classification |
| `GET` | `/motogp/content/categories` | `motogp-content-categories` | Read MotoGP content category catalog |
| `GET` | `/motogp/content/events` | `motogp-content-events` | Read MotoGP content event catalog |
| `GET` | `/motogp/content/events/{id}` | `motogp-content-event` | Read MotoGP content event metadata |
| `GET` | `/motogp/content/sessions/latest` | `motogp-latest-session` | Read latest MotoGP sports session metadata |
| `GET` | `/motogp/content/sessions/next-live` | `motogp-next-live-session` | Read next live MotoGP session metadata |
| `GET` | `/motogp/entries` | `motogp-entry-list` | Read a MotoGP event category's published entry list |
| `GET` | `/motogp/entry-grid-options/{id}` | `motogp-entry-grid-options` | Discover MotoGP entry-list and grid selectors |
| `GET` | `/motogp/event-files` | `motogp-event-files` | Get native event and category report links |
| `GET` | `/motogp/events` | `motogp-events` | List native season events |
| `GET` | `/motogp/riders` | `motogp-riders` | List the MotoGP rider directory |
| `GET` | `/motogp/riders/{id}` | `motogp-rider` | Read one MotoGP rider profile |
| `GET` | `/motogp/riders/{id}/statistics` | `motogp-rider-statistics` | Read one MotoGP rider's season-by-season statistics |
| `GET` | `/motogp/riders/{id}/stats` | `motogp-rider-stats` | Read one MotoGP rider's career statistics summary |
| `GET` | `/motogp/seasons` | `motogp-seasons` | Discover MotoGP result seasons |
| `GET` | `/motogp/sessions` | `motogp-sessions` | List event and category sessions |
| `GET` | `/motogp/standings-files` | `motogp-standings-files` | Get native standings report links |
| `GET` | `/motogp/starting-grid` | `motogp-starting-grid` | Read a published MotoGP starting grid |
| `GET` | `/motogp/teams` | `motogp-teams` | List MotoGP teams for one season and category |
| `GET` | `/motogp/teams/{id}` | `motogp-team` | Read one MotoGP team profile |
| `GET` | `/motogp/world-standings` | `motogp-world-standings` | Read MotoGP rider, team or constructor world standings |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
