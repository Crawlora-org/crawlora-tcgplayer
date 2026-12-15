# Crawlora TCGplayer JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tcgplayer | `tcgplayer.filters` | `tcgplayer-filters` | `GET /tcgplayer/filters` | `product_line` (query string)<br>`id` (query number) | `ApiKeyAuth` | `TcgplayerFiltersResponse` |  |
| tcgplayer | `tcgplayer.listings` | `tcgplayer-listings` | `GET /tcgplayer/listings` | `id` (query number required)<br>`condition` (query "near-mint" \| "lightly-played" \| "moderately-played" \| "heavily-played" \| "damaged")<br>`printing` (query string)<br>`language` (query string)<br>`sort` (query "price" \| "price-with-shipping")<br>`order` (query "asc" \| "desc")<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `TcgplayerListingsResponse` |  |
| tcgplayer | `tcgplayer.priceGuide` | `tcgplayer-price-guide` | `GET /tcgplayer/price-guide` | `set_id` (query number required)<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `TcgplayerPriceGuideResponse` |  |
| tcgplayer | `tcgplayer.priceHistory` | `tcgplayer-price-history` | `GET /tcgplayer/price-history` | `id` (query number required)<br>`range` (query "month" \| "quarter" \| "semi-annual" \| "annual") | `ApiKeyAuth` | `TcgplayerPriceHistoryResponse` |  |
| tcgplayer | `tcgplayer.product` | `tcgplayer-product` | `GET /tcgplayer/product` | `id` (query number required) | `ApiKeyAuth` | `TcgplayerProductResponse` |  |
| tcgplayer | `tcgplayer.productLines` | `tcgplayer-product-lines` | `GET /tcgplayer/product-lines` | none | `ApiKeyAuth` | `TcgplayerProductLinesResponse` |  |
| tcgplayer | `tcgplayer.sales` | `tcgplayer-sales` | `GET /tcgplayer/sales` | `id` (query number required)<br>`condition` (query "near-mint" \| "lightly-played" \| "moderately-played" \| "heavily-played" \| "damaged" \| "unopened")<br>`variant` (query string)<br>`language` (query string)<br>`listing_type` (query "all" \| "with-photos" \| "without-photos") | `ApiKeyAuth` | `TcgplayerSalesResponse` |  |
| tcgplayer | `tcgplayer.search` | `tcgplayer-search` | `GET /tcgplayer/search` | `q` (query string)<br>`product_line` (query string)<br>`set` (query string)<br>`product_type` (query string)<br>`rarity` (query string)<br>`card_type` (query string)<br>`min_price` (query number)<br>`max_price` (query number)<br>`sort` (query "market-price" \| "lowest-price" \| "lowest-price-with-shipping" \| "median-price" \| "listings" \| "sales" \| "product-name")<br>`order` (query "asc" \| "desc")<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `TcgplayerSearchResponse` |  |
| tcgplayer | `tcgplayer.sets` | `tcgplayer-sets` | `GET /tcgplayer/sets` | `product_line` (query string required) | `ApiKeyAuth` | `TcgplayerSetsResponse` |  |
