# TCGplayer API endpoint reference and client usage

This reference lists all 9 public TCGplayer API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/tcgplayer`, `crawlora-tcgplayer`, and `crawlora-tcgplayer` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape TCGplayer locally; Crawlora is independent from and not endorsed by TCGplayer or its owners.

The package tracks the public API contract revision `sha256:5072c3bb9a14dde6a244e67c0b4ab4432096ed8a4a6bc1b31e9daa7b0b5cf70e` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `tcgplayer`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `filters` | `filters` | `tcgplayer.filters` | `GET /tcgplayer/filters` | `product_line` (query, optional), `id` (query, optional) | List the printing, condition and language filters of a TCGplayer product line |
| `listings` | `listings` | `tcgplayer.listings` | `GET /tcgplayer/listings` | `id` (query, required), `condition` (query, optional; values: `near-mint`, `lightly-played`, `moderately-played`, `heavily-played`, `damaged`), `printing` (query, optional), `language` (query, optional), `sort` (query, optional; values: `price`, `price-with-shipping`), `order` (query, optional; values: `asc`, `desc`), `limit` (query, optional), `offset` (query, optional) | List the sellers offering a TCGplayer product |
| `priceGuide` | `price_guide` | `tcgplayer.price_guide` | `GET /tcgplayer/price-guide` | `set_id` (query, required), `limit` (query, optional), `offset` (query, optional) | Get TCGplayer's price guide for a whole set |
| `priceHistory` | `price_history` | `tcgplayer.price_history` | `GET /tcgplayer/price-history` | `id` (query, required), `range` (query, optional; values: `month`, `quarter`, `semi-annual`, `annual`) | Get a TCGplayer product's price history |
| `product` | `product` | `tcgplayer.product` | `GET /tcgplayer/product` | `id` (query, required) | Get a TCGplayer product's detail and price points |
| `productLines` | `product_lines` | `tcgplayer.product_lines` | `GET /tcgplayer/product-lines` | — | List TCGplayer product lines |
| `sales` | `sales` | `tcgplayer.sales` | `GET /tcgplayer/sales` | `id` (query, required), `condition` (query, optional; values: `near-mint`, `lightly-played`, `moderately-played`, `heavily-played`, `damaged`, `unopened`), `variant` (query, optional), `language` (query, optional), `listing_type` (query, optional; values: `all`, `with-photos`, `without-photos`) | Get a TCGplayer product's most recent sales |
| `search` | `search` | `tcgplayer.search` | `GET /tcgplayer/search` | `q` (query, optional), `product_line` (query, optional), `set` (query, optional), `product_type` (query, optional), `rarity` (query, optional), `card_type` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `sort` (query, optional; values: `market-price`, `lowest-price`, `lowest-price-with-shipping`, `median-price`, `listings`, `sales`, `product-name`), `order` (query, optional; values: `asc`, `desc`), `limit` (query, optional), `offset` (query, optional) | Search TCGplayer trading-card products |
| `sets` | `sets` | `tcgplayer.sets` | `GET /tcgplayer/sets` | `product_line` (query, required) | List the sets of a TCGplayer product line |

## Client forms

- JavaScript: import `TCGplayerClient` (also exported as `Client`) from `@crawlora-org/tcgplayer`; use `new TCGplayerClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TCGplayerClient` (also exported as `Client`) from `crawlora_tcgplayer`; use `with TCGplayerClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTCGplayerClient`, used with `async with` and `await`.
- Rust: add `crawlora-tcgplayer` with Cargo; import `Client` and the generated operation parameter struct, then call `client.tcgplayer.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
