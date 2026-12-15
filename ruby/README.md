# Crawlora TCGplayer API client for Ruby (`crawlora-tcgplayer`)

This Ruby gem calls Crawlora's hosted TCGplayer API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering trading-card search, sets, listings, price guides, price history, and sales; it does not call or scrape TCGplayer directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-pricing)

## Install

```ruby
gem "crawlora-tcgplayer"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/tcgplayer"

client = Crawlora::Tcgplayer::Client.new
result = client.request("tcgplayer-search", JSON.parse("{\"q\": \"Pikachu\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 9 API operations.

```ruby
client = Crawlora::Tcgplayer::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported TCGplayer API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-tcgplayer) for account setup, the API operation reference, and release history.
