# crawlora-tcgplayer — TCGplayer API client for Python

Python client for Crawlora's hosted TCGplayer API. It exposes 9 API endpoints covering trading-card search, sets, listings, price guides, price history, and sales. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-homepage); the package does not run a browser or scrape
TCGplayer locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
TCGplayer or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-pricing)

## Install

```sh
python -m pip install crawlora-tcgplayer
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_tcgplayer import TCGplayerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TCGplayerClient(api_key=api_key) as client:
    result_1 = client.search(q='Pikachu', limit=3)
    print(result_1)
    result_2 = client.price_history(id=268213, range='month')
    print(result_2)
```

The package also exports `Client` as an alias for `TCGplayerClient`. Operation
methods are available directly in snake_case and through the `tcgplayer`
group. The async package client is `AsyncTCGplayerClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_tcgplayer import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Pikachu', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/examples/python.py) for a complete usage example.

## Supported TCGplayer API endpoints

This package exposes every route below through direct snake_case methods and the `tcgplayer` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/tcgplayer/filters` | `tcgplayer-filters` | List the printing, condition and language filters of a TCGplayer product line |
| `GET` | `/tcgplayer/listings` | `tcgplayer-listings` | List the sellers offering a TCGplayer product |
| `GET` | `/tcgplayer/price-guide` | `tcgplayer-price-guide` | Get TCGplayer's price guide for a whole set |
| `GET` | `/tcgplayer/price-history` | `tcgplayer-price-history` | Get a TCGplayer product's price history |
| `GET` | `/tcgplayer/product` | `tcgplayer-product` | Get a TCGplayer product's detail and price points |
| `GET` | `/tcgplayer/product-lines` | `tcgplayer-product-lines` | List TCGplayer product lines |
| `GET` | `/tcgplayer/sales` | `tcgplayer-sales` | Get a TCGplayer product's most recent sales |
| `GET` | `/tcgplayer/search` | `tcgplayer-search` | Search TCGplayer trading-card products |
| `GET` | `/tcgplayer/sets` | `tcgplayer-sets` | List the sets of a TCGplayer product line |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
