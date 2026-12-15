# TCGplayer clients for Crawlora

Official Crawlora client packages for the hosted TCGplayer API. Access 9 API endpoints covering trading-card search, sets, listings, price guides, price history, and sales from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape TCGplayer locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by TCGplayer or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/tcgplayer`](javascript/README.md)
- Python: [`crawlora-tcgplayer`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-tcgplayer`](go.mod)
- Ruby: [`crawlora-tcgplayer`](ruby/README.md)
- Java: [`net.crawlora:crawlora-tcgplayer:0.1.0`](java/README.md)
- PHP: [`crawlora/tcgplayer`](php/README.md)
- Rust: [`crawlora-tcgplayer`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 9 selected public TCGplayer API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
