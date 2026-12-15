from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTcgplayerSetsResponseDoc = TypedDict('ModelTcgplayerSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerSetsResponse = TypedDict('ModelTcgplayerSetsResponse', {
    'product_line': NotRequired[str],
    'sets': NotRequired[list[ModelTcgplayerSet]],
}, total=False)

ModelTcgplayerSet = TypedDict('ModelTcgplayerSet', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'release_date': NotRequired[str],
    'supplemental': NotRequired[bool],
    'url_name': NotRequired[str],
}, total=False)

ModelTcgplayerSearchResponseDoc = TypedDict('ModelTcgplayerSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerSearchResponse = TypedDict('ModelTcgplayerSearchResponse', {
    'facets': NotRequired[ModelTcgplayerFacets],
    'limit': NotRequired[int],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'products': NotRequired[list[ModelTcgplayerProductSummary]],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTcgplayerProductSummary = TypedDict('ModelTcgplayerProductSummary', {
    'card_types': NotRequired[list[str]],
    'foil_only': NotRequired[bool],
    'image_url': NotRequired[str],
    'lowest_price': NotRequired[float],
    'lowest_price_with_shipping': NotRequired[float],
    'market_price': NotRequired[float],
    'median_price': NotRequired[float],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'product_id': NotRequired[int],
    'product_line': NotRequired[str],
    'rarity': NotRequired[str],
    'sealed': NotRequired[bool],
    'set_code': NotRequired[str],
    'set_name': NotRequired[str],
    'total_listings': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelTcgplayerFacets = TypedDict('ModelTcgplayerFacets', {
    'card_types': NotRequired[list[ModelTcgplayerFacet]],
    'energy_types': NotRequired[list[ModelTcgplayerFacet]],
    'product_lines': NotRequired[list[ModelTcgplayerFacet]],
    'product_types': NotRequired[list[ModelTcgplayerFacet]],
    'rarities': NotRequired[list[ModelTcgplayerFacet]],
    'sets': NotRequired[list[ModelTcgplayerFacet]],
}, total=False)

ModelTcgplayerFacet = TypedDict('ModelTcgplayerFacet', {
    'count': NotRequired[int],
    'url_value': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelTcgplayerSalesResponseDoc = TypedDict('ModelTcgplayerSalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerSalesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerSalesResponse = TypedDict('ModelTcgplayerSalesResponse', {
    'product_id': NotRequired[int],
    'sales': NotRequired[list[ModelTcgplayerSale]],
}, total=False)

ModelTcgplayerSale = TypedDict('ModelTcgplayerSale', {
    'condition': NotRequired[str],
    'language': NotRequired[str],
    'listing_type': NotRequired[str],
    'order_date': NotRequired[str],
    'purchase_price': NotRequired[float],
    'quantity': NotRequired[int],
    'shipping_price': NotRequired[float],
    'variant': NotRequired[str],
}, total=False)

ModelTcgplayerProductLinesResponseDoc = TypedDict('ModelTcgplayerProductLinesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerProductLinesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerProductLinesResponse = TypedDict('ModelTcgplayerProductLinesResponse', {
    'product_lines': NotRequired[list[ModelTcgplayerProductLine]],
}, total=False)

ModelTcgplayerProductLine = TypedDict('ModelTcgplayerProductLine', {
    'direct': NotRequired[bool],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url_name': NotRequired[str],
}, total=False)

ModelTcgplayerProductResponseDoc = TypedDict('ModelTcgplayerProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerProductResponse = TypedDict('ModelTcgplayerProductResponse', {
    'product': NotRequired[ModelTcgplayerProduct],
}, total=False)

ModelTcgplayerProduct = TypedDict('ModelTcgplayerProduct', {
    'attributes': NotRequired[dict[str, str]],
    'description': NotRequired[str],
    'foil_only': NotRequired[bool],
    'image_url': NotRequired[str],
    'lowest_price': NotRequired[float],
    'lowest_price_with_shipping': NotRequired[float],
    'market_price': NotRequired[float],
    'median_price': NotRequired[float],
    'name': NotRequired[str],
    'normal_only': NotRequired[bool],
    'number': NotRequired[str],
    'price_points': NotRequired[list[ModelTcgplayerPricePoint]],
    'product_id': NotRequired[int],
    'product_line': NotRequired[str],
    'product_line_url_name': NotRequired[str],
    'product_type': NotRequired[str],
    'rarity': NotRequired[str],
    'sealed': NotRequired[bool],
    'set_code': NotRequired[str],
    'set_name': NotRequired[str],
    'skus': NotRequired[list[ModelTcgplayerSku]],
    'total_listings': NotRequired[int],
    'total_sellers': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelTcgplayerSku = TypedDict('ModelTcgplayerSku', {
    'condition': NotRequired[str],
    'language': NotRequired[str],
    'sku': NotRequired[int],
    'variant': NotRequired[str],
}, total=False)

ModelTcgplayerPricePoint = TypedDict('ModelTcgplayerPricePoint', {
    'buylist_market_price': NotRequired[float],
    'listed_median_price': NotRequired[float],
    'market_price': NotRequired[float],
    'printing': NotRequired[str],
}, total=False)

ModelTcgplayerPriceHistoryResponseDoc = TypedDict('ModelTcgplayerPriceHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerPriceHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerPriceHistoryResponse = TypedDict('ModelTcgplayerPriceHistoryResponse', {
    'product_id': NotRequired[int],
    'range': NotRequired[str],
    'skus': NotRequired[list[ModelTcgplayerSkuhistory]],
}, total=False)

ModelTcgplayerSkuhistory = TypedDict('ModelTcgplayerSkuhistory', {
    'average_daily_quantity_sold': NotRequired[float],
    'average_daily_transaction_count': NotRequired[float],
    'buckets': NotRequired[list[ModelTcgplayerPriceBucket]],
    'condition': NotRequired[str],
    'language': NotRequired[str],
    'sku': NotRequired[int],
    'total_quantity_sold': NotRequired[int],
    'total_transaction_count': NotRequired[int],
    'variant': NotRequired[str],
}, total=False)

ModelTcgplayerPriceBucket = TypedDict('ModelTcgplayerPriceBucket', {
    'high_sale_price': NotRequired[float],
    'high_sale_price_with_shipping': NotRequired[float],
    'low_sale_price': NotRequired[float],
    'low_sale_price_with_shipping': NotRequired[float],
    'market_price': NotRequired[float],
    'quantity_sold': NotRequired[int],
    'start_date': NotRequired[str],
    'transaction_count': NotRequired[int],
}, total=False)

ModelTcgplayerPriceGuideResponseDoc = TypedDict('ModelTcgplayerPriceGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerPriceGuideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerPriceGuideResponse = TypedDict('ModelTcgplayerPriceGuideResponse', {
    'game': NotRequired[str],
    'limit': NotRequired[int],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[ModelTcgplayerPriceGuideRow]],
    'set_abbreviation': NotRequired[str],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTcgplayerPriceGuideRow = TypedDict('ModelTcgplayerPriceGuideRow', {
    'condition': NotRequired[str],
    'language': NotRequired[str],
    'low_price': NotRequired[float],
    'market_price': NotRequired[float],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'printing': NotRequired[str],
    'product_id': NotRequired[int],
    'rarity': NotRequired[str],
    'sales': NotRequired[int],
}, total=False)

ModelTcgplayerListingsResponseDoc = TypedDict('ModelTcgplayerListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerListingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerListingsResponse = TypedDict('ModelTcgplayerListingsResponse', {
    'facets': NotRequired[ModelTcgplayerListingFacets],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelTcgplayerListing]],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'product_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelTcgplayerListing = TypedDict('ModelTcgplayerListing', {
    'condition': NotRequired[str],
    'direct_seller': NotRequired[bool],
    'gold_seller': NotRequired[bool],
    'language': NotRequired[str],
    'listing_id': NotRequired[int],
    'listing_type': NotRequired[str],
    'price': NotRequired[float],
    'printing': NotRequired[str],
    'quantity': NotRequired[int],
    'seller_city': NotRequired[str],
    'seller_country': NotRequired[str],
    'seller_name': NotRequired[str],
    'seller_rating': NotRequired[float],
    'seller_sales': NotRequired[str],
    'seller_state': NotRequired[str],
    'shipping_price': NotRequired[float],
    'verified_seller': NotRequired[bool],
}, total=False)

ModelTcgplayerListingFacets = TypedDict('ModelTcgplayerListingFacets', {
    'conditions': NotRequired[list[ModelTcgplayerFacet]],
    'languages': NotRequired[list[ModelTcgplayerFacet]],
    'printings': NotRequired[list[ModelTcgplayerFacet]],
}, total=False)

ModelTcgplayerFiltersResponseDoc = TypedDict('ModelTcgplayerFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTcgplayerFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTcgplayerFiltersResponse = TypedDict('ModelTcgplayerFiltersResponse', {
    'conditions': NotRequired[list[ModelTcgplayerFilterValue]],
    'languages': NotRequired[list[ModelTcgplayerFilterValue]],
    'listing_types': NotRequired[list[str]],
    'product_id': NotRequired[int],
    'product_line': NotRequired[str],
    'product_line_id': NotRequired[int],
    'variants': NotRequired[list[ModelTcgplayerFilterValue]],
}, total=False)

ModelTcgplayerFilterValue = TypedDict('ModelTcgplayerFilterValue', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

TcgplayerFiltersResponse = ModelTcgplayerFiltersResponseDoc
TcgplayerFiltersParams = TypedDict('TcgplayerFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_line': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

TcgplayerListingsResponse = ModelTcgplayerListingsResponseDoc
TcgplayerListingsParams = TypedDict('TcgplayerListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged']],
    'printing': NotRequired[str],
    'language': NotRequired[str],
    'sort': NotRequired[Literal['price', 'price-with-shipping']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceGuideResponse = ModelTcgplayerPriceGuideResponseDoc
TcgplayerPriceGuideParams = TypedDict('TcgplayerPriceGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceHistoryResponse = ModelTcgplayerPriceHistoryResponseDoc
TcgplayerPriceHistoryParams = TypedDict('TcgplayerPriceHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'range': NotRequired[Literal['month', 'quarter', 'semi-annual', 'annual']],
}, total=False)

TcgplayerProductResponse = ModelTcgplayerProductResponseDoc
TcgplayerProductParams = TypedDict('TcgplayerProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

TcgplayerProductLinesResponse = ModelTcgplayerProductLinesResponseDoc
TcgplayerProductLinesParams = TypedDict('TcgplayerProductLinesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TcgplayerSalesResponse = ModelTcgplayerSalesResponseDoc
TcgplayerSalesParams = TypedDict('TcgplayerSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged', 'unopened']],
    'variant': NotRequired[str],
    'language': NotRequired[str],
    'listing_type': NotRequired[Literal['all', 'with-photos', 'without-photos']],
}, total=False)

TcgplayerSearchResponse = ModelTcgplayerSearchResponseDoc
TcgplayerSearchParams = TypedDict('TcgplayerSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'product_line': NotRequired[str],
    'set': NotRequired[str],
    'product_type': NotRequired[str],
    'rarity': NotRequired[str],
    'card_type': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['market-price', 'lowest-price', 'lowest-price-with-shipping', 'median-price', 'listings', 'sales', 'product-name']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerSetsResponse = ModelTcgplayerSetsResponseDoc
TcgplayerSetsParams = TypedDict('TcgplayerSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_line': Required[str],
}, total=False)

class TcgplayerGroup:
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersDefaultParams]) -> TcgplayerFiltersResponse: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsStreamParams]) -> BinaryIO: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsTextResponseParams]) -> str: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsDefaultParams]) -> TcgplayerListingsResponse: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideDefaultParams]) -> TcgplayerPriceGuideResponse: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryDefaultParams]) -> TcgplayerPriceHistoryResponse: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductDefaultParams]) -> TcgplayerProductResponse: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesStreamParams]) -> BinaryIO: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesTextResponseParams]) -> str: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesDefaultParams]) -> TcgplayerProductLinesResponse: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesDefaultParams]) -> TcgplayerSalesResponse: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchDefaultParams]) -> TcgplayerSearchResponse: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsDefaultParams]) -> TcgplayerSetsResponse: ...

OperationId = Literal[
    'tcgplayer-filters',
    'tcgplayer-listings',
    'tcgplayer-price-guide',
    'tcgplayer-price-history',
    'tcgplayer-product',
    'tcgplayer-product-lines',
    'tcgplayer-sales',
    'tcgplayer-search',
    'tcgplayer-sets',
]

class CrawloraClient:
    tcgplayer: TcgplayerGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-filters'],
        params: TcgplayerFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-listings'],
        params: TcgplayerListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-price-guide'],
        params: TcgplayerPriceGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerPriceGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-price-history'],
        params: TcgplayerPriceHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerPriceHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-product'],
        params: TcgplayerProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-product-lines'],
        params: TcgplayerProductLinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerProductLinesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-sales'],
        params: TcgplayerSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-search'],
        params: TcgplayerSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tcgplayer-sets'],
        params: TcgplayerSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-filters'],
        params: TcgplayerFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-listings'],
        params: TcgplayerListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-price-guide'],
        params: TcgplayerPriceGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerPriceGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-price-history'],
        params: TcgplayerPriceHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerPriceHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-product'],
        params: TcgplayerProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-product-lines'],
        params: TcgplayerProductLinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerProductLinesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-sales'],
        params: TcgplayerSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-search'],
        params: TcgplayerSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tcgplayer-sets'],
        params: TcgplayerSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TcgplayerSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TCGplayerClient(CrawloraClient):
    def __enter__(self) -> TCGplayerClient: ...
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[TcgplayerFiltersDefaultParams]) -> TcgplayerFiltersResponse: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsStreamParams]) -> BinaryIO: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsTextResponseParams]) -> str: ...
    @overload
    def listings(self, **params: Unpack[TcgplayerListingsDefaultParams]) -> TcgplayerListingsResponse: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[TcgplayerPriceGuideDefaultParams]) -> TcgplayerPriceGuideResponse: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryTextResponseParams]) -> str: ...
    @overload
    def price_history(self, **params: Unpack[TcgplayerPriceHistoryDefaultParams]) -> TcgplayerPriceHistoryResponse: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[TcgplayerProductDefaultParams]) -> TcgplayerProductResponse: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesStreamParams]) -> BinaryIO: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesTextResponseParams]) -> str: ...
    @overload
    def product_lines(self, **params: Unpack[TcgplayerProductLinesDefaultParams]) -> TcgplayerProductLinesResponse: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesStreamParams]) -> BinaryIO: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesTextResponseParams]) -> str: ...
    @overload
    def sales(self, **params: Unpack[TcgplayerSalesDefaultParams]) -> TcgplayerSalesResponse: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TcgplayerSearchDefaultParams]) -> TcgplayerSearchResponse: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[TcgplayerSetsDefaultParams]) -> TcgplayerSetsResponse: ...

class AsyncTCGplayerClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTCGplayerClient: ...
    tcgplayer: _AsyncTcgplayerGroup
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersDefaultParams]) -> TcgplayerFiltersResponse: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsTextResponseParams]) -> str: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsDefaultParams]) -> TcgplayerListingsResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideDefaultParams]) -> TcgplayerPriceGuideResponse: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryDefaultParams]) -> TcgplayerPriceHistoryResponse: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductDefaultParams]) -> TcgplayerProductResponse: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesTextResponseParams]) -> str: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesDefaultParams]) -> TcgplayerProductLinesResponse: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesDefaultParams]) -> TcgplayerSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchDefaultParams]) -> TcgplayerSearchResponse: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsDefaultParams]) -> TcgplayerSetsResponse: ...

class _AsyncTcgplayerGroup:
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[TcgplayerFiltersDefaultParams]) -> TcgplayerFiltersResponse: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsTextResponseParams]) -> str: ...
    @overload
    async def listings(self, **params: Unpack[TcgplayerListingsDefaultParams]) -> TcgplayerListingsResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[TcgplayerPriceGuideDefaultParams]) -> TcgplayerPriceGuideResponse: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryTextResponseParams]) -> str: ...
    @overload
    async def price_history(self, **params: Unpack[TcgplayerPriceHistoryDefaultParams]) -> TcgplayerPriceHistoryResponse: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[TcgplayerProductDefaultParams]) -> TcgplayerProductResponse: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesTextResponseParams]) -> str: ...
    @overload
    async def product_lines(self, **params: Unpack[TcgplayerProductLinesDefaultParams]) -> TcgplayerProductLinesResponse: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesTextResponseParams]) -> str: ...
    @overload
    async def sales(self, **params: Unpack[TcgplayerSalesDefaultParams]) -> TcgplayerSalesResponse: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TcgplayerSearchDefaultParams]) -> TcgplayerSearchResponse: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[TcgplayerSetsDefaultParams]) -> TcgplayerSetsResponse: ...

TcgplayerFiltersDefaultParams = TypedDict('TcgplayerFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_line': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

TcgplayerFiltersTextResponseParams = TypedDict('TcgplayerFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_line': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

TcgplayerFiltersStreamParams = TypedDict('TcgplayerFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_line': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

TcgplayerListingsDefaultParams = TypedDict('TcgplayerListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged']],
    'printing': NotRequired[str],
    'language': NotRequired[str],
    'sort': NotRequired[Literal['price', 'price-with-shipping']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerListingsTextResponseParams = TypedDict('TcgplayerListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged']],
    'printing': NotRequired[str],
    'language': NotRequired[str],
    'sort': NotRequired[Literal['price', 'price-with-shipping']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerListingsStreamParams = TypedDict('TcgplayerListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged']],
    'printing': NotRequired[str],
    'language': NotRequired[str],
    'sort': NotRequired[Literal['price', 'price-with-shipping']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceGuideDefaultParams = TypedDict('TcgplayerPriceGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceGuideTextResponseParams = TypedDict('TcgplayerPriceGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceGuideStreamParams = TypedDict('TcgplayerPriceGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerPriceHistoryDefaultParams = TypedDict('TcgplayerPriceHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'range': NotRequired[Literal['month', 'quarter', 'semi-annual', 'annual']],
}, total=False)

TcgplayerPriceHistoryTextResponseParams = TypedDict('TcgplayerPriceHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'range': NotRequired[Literal['month', 'quarter', 'semi-annual', 'annual']],
}, total=False)

TcgplayerPriceHistoryStreamParams = TypedDict('TcgplayerPriceHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'range': NotRequired[Literal['month', 'quarter', 'semi-annual', 'annual']],
}, total=False)

TcgplayerProductDefaultParams = TypedDict('TcgplayerProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

TcgplayerProductTextResponseParams = TypedDict('TcgplayerProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

TcgplayerProductStreamParams = TypedDict('TcgplayerProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

TcgplayerProductLinesDefaultParams = TypedDict('TcgplayerProductLinesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TcgplayerProductLinesTextResponseParams = TypedDict('TcgplayerProductLinesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TcgplayerProductLinesStreamParams = TypedDict('TcgplayerProductLinesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TcgplayerSalesDefaultParams = TypedDict('TcgplayerSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged', 'unopened']],
    'variant': NotRequired[str],
    'language': NotRequired[str],
    'listing_type': NotRequired[Literal['all', 'with-photos', 'without-photos']],
}, total=False)

TcgplayerSalesTextResponseParams = TypedDict('TcgplayerSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged', 'unopened']],
    'variant': NotRequired[str],
    'language': NotRequired[str],
    'listing_type': NotRequired[Literal['all', 'with-photos', 'without-photos']],
}, total=False)

TcgplayerSalesStreamParams = TypedDict('TcgplayerSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'condition': NotRequired[Literal['near-mint', 'lightly-played', 'moderately-played', 'heavily-played', 'damaged', 'unopened']],
    'variant': NotRequired[str],
    'language': NotRequired[str],
    'listing_type': NotRequired[Literal['all', 'with-photos', 'without-photos']],
}, total=False)

TcgplayerSearchDefaultParams = TypedDict('TcgplayerSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'product_line': NotRequired[str],
    'set': NotRequired[str],
    'product_type': NotRequired[str],
    'rarity': NotRequired[str],
    'card_type': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['market-price', 'lowest-price', 'lowest-price-with-shipping', 'median-price', 'listings', 'sales', 'product-name']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerSearchTextResponseParams = TypedDict('TcgplayerSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'product_line': NotRequired[str],
    'set': NotRequired[str],
    'product_type': NotRequired[str],
    'rarity': NotRequired[str],
    'card_type': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['market-price', 'lowest-price', 'lowest-price-with-shipping', 'median-price', 'listings', 'sales', 'product-name']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerSearchStreamParams = TypedDict('TcgplayerSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'product_line': NotRequired[str],
    'set': NotRequired[str],
    'product_type': NotRequired[str],
    'rarity': NotRequired[str],
    'card_type': NotRequired[str],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['market-price', 'lowest-price', 'lowest-price-with-shipping', 'median-price', 'listings', 'sales', 'product-name']],
    'order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TcgplayerSetsDefaultParams = TypedDict('TcgplayerSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_line': Required[str],
}, total=False)

TcgplayerSetsTextResponseParams = TypedDict('TcgplayerSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_line': Required[str],
}, total=False)

TcgplayerSetsStreamParams = TypedDict('TcgplayerSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_line': Required[str],
}, total=False)
