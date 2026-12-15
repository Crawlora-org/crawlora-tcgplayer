# Crawlora TCGplayer Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tcgplayer | `tcgplayer.filters` | `tcgplayer-filters` | `GET /tcgplayer/filters` | `product_line` (query String)<br>`id` (query i64) | `ApiKeyAuth` | `TcgplayerFiltersResponse` |  |
| tcgplayer | `tcgplayer.listings` | `tcgplayer-listings` | `GET /tcgplayer/listings` | `id` (query i64 required)<br>`condition` (query String enum{near-mint, lightly-played, moderately-played, heavily-played, damaged})<br>`printing` (query String)<br>`language` (query String)<br>`sort` (query String enum{price, price-with-shipping})<br>`order` (query String enum{asc, desc})<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `TcgplayerListingsResponse` |  |
| tcgplayer | `tcgplayer.price_guide` | `tcgplayer-price-guide` | `GET /tcgplayer/price-guide` | `set_id` (query i64 required)<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `TcgplayerPriceGuideResponse` |  |
| tcgplayer | `tcgplayer.price_history` | `tcgplayer-price-history` | `GET /tcgplayer/price-history` | `id` (query i64 required)<br>`range` (query String enum{month, quarter, semi-annual, annual}) | `ApiKeyAuth` | `TcgplayerPriceHistoryResponse` |  |
| tcgplayer | `tcgplayer.product` | `tcgplayer-product` | `GET /tcgplayer/product` | `id` (query i64 required) | `ApiKeyAuth` | `TcgplayerProductResponse` |  |
| tcgplayer | `tcgplayer.product_lines` | `tcgplayer-product-lines` | `GET /tcgplayer/product-lines` | none | `ApiKeyAuth` | `TcgplayerProductLinesResponse` |  |
| tcgplayer | `tcgplayer.sales` | `tcgplayer-sales` | `GET /tcgplayer/sales` | `id` (query i64 required)<br>`condition` (query String enum{near-mint, lightly-played, moderately-played, heavily-played, damaged, unopened})<br>`variant` (query String)<br>`language` (query String)<br>`listing_type` (query String enum{all, with-photos, without-photos}) | `ApiKeyAuth` | `TcgplayerSalesResponse` |  |
| tcgplayer | `tcgplayer.search` | `tcgplayer-search` | `GET /tcgplayer/search` | `q` (query String)<br>`product_line` (query String)<br>`set` (query String)<br>`product_type` (query String)<br>`rarity` (query String)<br>`card_type` (query String)<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`sort` (query String enum{market-price, lowest-price, lowest-price-with-shipping, median-price, listings, sales, product-name})<br>`order` (query String enum{asc, desc})<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `TcgplayerSearchResponse` |  |
| tcgplayer | `tcgplayer.sets` | `tcgplayer-sets` | `GET /tcgplayer/sets` | `product_line` (query String required) | `ApiKeyAuth` | `TcgplayerSetsResponse` |  |
