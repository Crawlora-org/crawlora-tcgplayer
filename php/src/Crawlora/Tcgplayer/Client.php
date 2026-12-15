<?php

declare(strict_types=1);

namespace Crawlora\Tcgplayer;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'tcgplayer';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 9;
    public const OPERATION_IDS = ["tcgplayer-filters", "tcgplayer-listings", "tcgplayer-price-guide", "tcgplayer-price-history", "tcgplayer-product", "tcgplayer-product-lines", "tcgplayer-sales", "tcgplayer-search", "tcgplayer-sets"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"tcgplayer-filters": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-filters", "method": "GET", "params": [{"description": "Product line url_name from tcgplayer-product-lines; give this or id", "in": "query", "name": "product_line", "type": "string", "x-example": "pokemon"}, {"description": "TCGplayer product id from tcgplayer-search; give this or product_line", "in": "query", "name": "id", "type": "integer", "x-example": 684332}], "path": "/tcgplayer/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_line", "type": "string"}, {"in": "query", "name": "id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-listings": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-listings", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 243172}, {"description": "Condition filter", "enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged"], "in": "query", "name": "condition", "type": "string", "x-example": "near-mint"}, {"description": "Exact printing label such as Normal or Foil; see facets.printings", "in": "query", "name": "printing", "type": "string", "x-example": "Foil"}, {"description": "Exact language label such as English; see facets.languages", "in": "query", "name": "language", "type": "string", "x-example": "English"}, {"description": "Sort field; omit for TCGplayer's own order", "enum": ["price", "price-with-shipping"], "in": "query", "name": "sort", "type": "string", "x-example": "price"}, {"description": "Sort direction, needs sort; default asc", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "asc"}, {"description": "Page size, 1 to 50; defaults to 24", "in": "query", "name": "limit", "type": "integer", "x-example": 5}, {"description": "Listings to skip; offset plus limit must be 9999 or less", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "printing", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["price", "price-with-shipping"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-price-guide", "method": "GET", "params": [{"description": "Numeric set id from tcgplayer-sets (the id field)", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 604}, {"description": "Page size, 1 to 500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Rows to skip; use the previous response's next_offset", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-price-history": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-price-history", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 42382}, {"description": "History window; defaults to quarter", "enum": ["month", "quarter", "semi-annual", "annual"], "in": "query", "name": "range", "type": "string", "x-example": "quarter"}], "path": "/tcgplayer/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["month", "quarter", "semi-annual", "annual"], "in": "query", "name": "range", "type": "string"}], "security": ["ApiKeyAuth"]}, "tcgplayer-product": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-product", "method": "GET", "params": [{"description": "TCGplayer product id (the number in tcgplayer.com/product/<id>), from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 243172}], "path": "/tcgplayer/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-product-lines": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-product-lines", "method": "GET", "params": [], "path": "/tcgplayer/product-lines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tcgplayer-sales": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-sales", "method": "GET", "params": [{"description": "TCGplayer product id from tcgplayer-search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 42382}, {"description": "Condition filter", "enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged", "unopened"], "in": "query", "name": "condition", "type": "string", "x-example": "near-mint"}, {"description": "Printing label of the product's product line, such as Normal, Foil, Holofoil or Reverse Holofoil; see tcgplayer-filters", "in": "query", "name": "variant", "type": "string", "x-example": "Reverse Holofoil"}, {"description": "Language label: English, Chinese (S), Chinese (T), French, German, Italian, Japanese, Korean, Portuguese, Russian or Spanish, limited to the languages of the product's line; see tcgplayer-filters", "in": "query", "name": "language", "type": "string", "x-example": "Japanese"}, {"description": "Listing type filter; default all", "enum": ["all", "with-photos", "without-photos"], "in": "query", "name": "listing_type", "type": "string", "x-example": "all"}], "path": "/tcgplayer/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged", "unopened"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["all", "with-photos", "without-photos"], "in": "query", "name": "listing_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "tcgplayer-search": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-search", "method": "GET", "params": [{"description": "Search text, up to 100 characters; optional when product_line is set", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Product line url_name from tcgplayer-product-lines, for example pokemon, magic, yugioh", "in": "query", "name": "product_line", "type": "string", "x-example": "pokemon"}, {"description": "Set url_name from tcgplayer-sets; needs product_line", "in": "query", "name": "set", "type": "string", "x-example": "base-set"}, {"description": "Exact product type label such as Cards or Booster Box; see facets.product_types", "in": "query", "name": "product_type", "type": "string", "x-example": "Cards"}, {"description": "Exact rarity label such as Holo Rare; see facets.rarities", "in": "query", "name": "rarity", "type": "string", "x-example": "Holo Rare"}, {"description": "Exact card type label such as Pokemon; see facets.card_types", "in": "query", "name": "card_type", "type": "string", "x-example": "Pokemon"}, {"description": "Minimum market price in US dollars", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Maximum market price in US dollars", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort field; omit for relevance", "enum": ["market-price", "lowest-price", "lowest-price-with-shipping", "median-price", "listings", "sales", "product-name"], "in": "query", "name": "sort", "type": "string", "x-example": "market-price"}, {"description": "Sort direction, needs sort; default desc (asc for product-name)", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string", "x-example": "desc"}, {"description": "Page size, 1 to 50; defaults to 24", "in": "query", "name": "limit", "type": "integer", "x-example": 5}, {"description": "Results to skip; offset plus limit must be 9999 or less", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/tcgplayer/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "product_line", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "rarity", "type": "string"}, {"in": "query", "name": "card_type", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["market-price", "lowest-price", "lowest-price-with-shipping", "median-price", "listings", "sales", "product-name"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tcgplayer-sets": {"bodyParam": null, "bodyRequired": false, "id": "tcgplayer-sets", "method": "GET", "params": [{"description": "Product line url_name from tcgplayer-product-lines", "in": "query", "name": "product_line", "required": true, "type": "string", "x-example": "pokemon"}], "path": "/tcgplayer/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_line", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-tcgplayer-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-filters", $params, $responseType);
    }
    public function listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-listings", $params, $responseType);
    }
    public function price_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-price-guide", $params, $responseType);
    }
    public function price_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-price-history", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-product", $params, $responseType);
    }
    public function product_lines(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-product-lines", $params, $responseType);
    }
    public function sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-sales", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-search", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tcgplayer-sets", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
