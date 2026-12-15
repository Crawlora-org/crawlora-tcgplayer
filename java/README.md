# Crawlora TCGplayer API client for Java

The official Java client for Crawlora's hosted TCGplayer API. It exposes 9 endpoints covering trading-card search, sets, listings, price guides, price history, and sales. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-tcgplayer</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-console) to get an API key.

```java
import net.crawlora.tcgplayer.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Pikachu"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported TCGplayer API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-tcgplayer/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-tcgplayer)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=tcgplayer-java-api-docs)
