# Crawlora TCGplayer API client for PHP (`crawlora/tcgplayer`)

This PHP package calls Crawlora's hosted TCGplayer API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering trading-card search, sets, listings, price guides, price history, and sales. It does not call or scrape TCGplayer directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-pricing)

## Install

```sh
composer require crawlora/tcgplayer
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Tcgplayer\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("tcgplayer-search", ['q' => 'Pikachu', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 9 API operations.

## Supported TCGplayer API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-tcgplayer). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md).
