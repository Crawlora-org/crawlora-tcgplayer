package net.crawlora.tcgplayer;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the TCGplayer endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 9;
    public static final List<String> OPERATION_IDS = List.of(
            "tcgplayer-filters",
            "tcgplayer-listings",
            "tcgplayer-price-guide",
            "tcgplayer-price-history",
            "tcgplayer-product",
            "tcgplayer-product-lines",
            "tcgplayer-sales",
            "tcgplayer-search",
            "tcgplayer-sets"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("tcgplayer-filters", new Operation("tcgplayer-filters", "GET", "/tcgplayer/filters", Map.ofEntries(Map.entry("product_line", new Param("product_line", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-listings", new Operation("tcgplayer-listings", "GET", "/tcgplayer/listings", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged"), "csv")), Map.entry("printing", new Param("printing", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("price", "price-with-shipping"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-price-guide", new Operation("tcgplayer-price-guide", "GET", "/tcgplayer/price-guide", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-price-history", new Operation("tcgplayer-price-history", "GET", "/tcgplayer/price-history", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv")), Map.entry("range", new Param("range", "query", false, "string", List.of("month", "quarter", "semi-annual", "annual"), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-product", new Operation("tcgplayer-product", "GET", "/tcgplayer/product", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-product-lines", new Operation("tcgplayer-product-lines", "GET", "/tcgplayer/product-lines", Map.of(), List.of("application/json")));
        operations.put("tcgplayer-sales", new Operation("tcgplayer-sales", "GET", "/tcgplayer/sales", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("near-mint", "lightly-played", "moderately-played", "heavily-played", "damaged", "unopened"), "csv")), Map.entry("variant", new Param("variant", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("listing_type", new Param("listing_type", "query", false, "string", List.of("all", "with-photos", "without-photos"), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-search", new Operation("tcgplayer-search", "GET", "/tcgplayer/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("product_line", new Param("product_line", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "string", List.of(), "csv")), Map.entry("product_type", new Param("product_type", "query", false, "string", List.of(), "csv")), Map.entry("rarity", new Param("rarity", "query", false, "string", List.of(), "csv")), Map.entry("card_type", new Param("card_type", "query", false, "string", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("market-price", "lowest-price", "lowest-price-with-shipping", "median-price", "listings", "sales", "product-name"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tcgplayer-sets", new Operation("tcgplayer-sets", "GET", "/tcgplayer/sets", Map.ofEntries(Map.entry("product_line", new Param("product_line", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown TCGplayer operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object filters(Map<String, ?> params) { return request("tcgplayer-filters", params); }
    public Object listings(Map<String, ?> params) { return request("tcgplayer-listings", params); }
    public Object priceGuide(Map<String, ?> params) { return request("tcgplayer-price-guide", params); }
    public Object priceHistory(Map<String, ?> params) { return request("tcgplayer-price-history", params); }
    public Object product(Map<String, ?> params) { return request("tcgplayer-product", params); }
    public Object productLines(Map<String, ?> params) { return request("tcgplayer-product-lines", params); }
    public Object sales(Map<String, ?> params) { return request("tcgplayer-sales", params); }
    public Object search(Map<String, ?> params) { return request("tcgplayer-search", params); }
    public Object sets(Map<String, ?> params) { return request("tcgplayer-sets", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
