package net.crawlora.motogp;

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

/** Client for the MotoGP endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 26;
    public static final List<String> OPERATION_IDS = List.of(
            "motogp-bmw-award",
            "motogp-categories",
            "motogp-circuit-poles",
            "motogp-circuit-records",
            "motogp-circuit-wins",
            "motogp-classifications",
            "motogp-content-categories",
            "motogp-content-event",
            "motogp-content-events",
            "motogp-entry-grid-options",
            "motogp-entry-list",
            "motogp-event-files",
            "motogp-events",
            "motogp-latest-session",
            "motogp-next-live-session",
            "motogp-rider",
            "motogp-rider-statistics",
            "motogp-rider-stats",
            "motogp-riders",
            "motogp-seasons",
            "motogp-sessions",
            "motogp-standings-files",
            "motogp-starting-grid",
            "motogp-team",
            "motogp-teams",
            "motogp-world-standings"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("motogp-bmw-award", new Operation("motogp-bmw-award", "GET", "/motogp/bmw-award", Map.ofEntries(Map.entry("season_year", new Param("season_year", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-categories", new Operation("motogp-categories", "GET", "/motogp/categories", Map.ofEntries(Map.entry("season_uuid", new Param("season_uuid", "query", false, "string", List.of(), "csv")), Map.entry("event_uuid", new Param("event_uuid", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-circuit-poles", new Operation("motogp-circuit-poles", "GET", "/motogp/circuit-poles", Map.ofEntries(Map.entry("circuit_uuid", new Param("circuit_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_name", new Param("category_name", "query", true, "string", List.of("motogp", "moto2", "moto3", "motoe"), "csv"))), List.of("application/json")));
        operations.put("motogp-circuit-records", new Operation("motogp-circuit-records", "GET", "/motogp/circuit-records", Map.ofEntries(Map.entry("circuit_uuid", new Param("circuit_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-circuit-wins", new Operation("motogp-circuit-wins", "GET", "/motogp/circuit-wins", Map.ofEntries(Map.entry("circuit_uuid", new Param("circuit_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_name", new Param("category_name", "query", true, "string", List.of("motogp", "moto2", "moto3", "motoe"), "csv"))), List.of("application/json")));
        operations.put("motogp-classifications", new Operation("motogp-classifications", "GET", "/motogp/classifications", Map.ofEntries(Map.entry("session_uuid", new Param("session_uuid", "query", true, "string", List.of(), "csv")), Map.entry("test", new Param("test", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-content-categories", new Operation("motogp-content-categories", "GET", "/motogp/content/categories", Map.ofEntries(Map.entry("season_year", new Param("season_year", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-content-events", new Operation("motogp-content-events", "GET", "/motogp/content/events", Map.ofEntries(Map.entry("season_year", new Param("season_year", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-content-event", new Operation("motogp-content-event", "GET", "/motogp/content/events/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-latest-session", new Operation("motogp-latest-session", "GET", "/motogp/content/sessions/latest", Map.ofEntries(Map.entry("category_legacy_id", new Param("category_legacy_id", "query", false, "integer", List.of("-1", "1", "2", "3", "5", "7", "8", "9", "10", "19"), "csv")), Map.entry("event_kind", new Param("event_kind", "query", false, "string", List.of("gp", "test"), "csv"))), List.of("application/json")));
        operations.put("motogp-next-live-session", new Operation("motogp-next-live-session", "GET", "/motogp/content/sessions/next-live", Map.of(), List.of("application/json")));
        operations.put("motogp-entry-list", new Operation("motogp-entry-list", "GET", "/motogp/entries", Map.ofEntries(Map.entry("event_uuid", new Param("event_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-entry-grid-options", new Operation("motogp-entry-grid-options", "GET", "/motogp/entry-grid-options/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-event-files", new Operation("motogp-event-files", "GET", "/motogp/event-files", Map.ofEntries(Map.entry("event_uuid", new Param("event_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-events", new Operation("motogp-events", "GET", "/motogp/events", Map.ofEntries(Map.entry("season_uuid", new Param("season_uuid", "query", true, "string", List.of(), "csv")), Map.entry("is_finished", new Param("is_finished", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-riders", new Operation("motogp-riders", "GET", "/motogp/riders", Map.ofEntries(Map.entry("category_uuid", new Param("category_uuid", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-rider", new Operation("motogp-rider", "GET", "/motogp/riders/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-rider-statistics", new Operation("motogp-rider-statistics", "GET", "/motogp/riders/{id}/statistics", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-rider-stats", new Operation("motogp-rider-stats", "GET", "/motogp/riders/{id}/stats", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-seasons", new Operation("motogp-seasons", "GET", "/motogp/seasons", Map.of(), List.of("application/json")));
        operations.put("motogp-sessions", new Operation("motogp-sessions", "GET", "/motogp/sessions", Map.ofEntries(Map.entry("event_uuid", new Param("event_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-standings-files", new Operation("motogp-standings-files", "GET", "/motogp/standings-files", Map.ofEntries(Map.entry("season_uuid", new Param("season_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-starting-grid", new Operation("motogp-starting-grid", "GET", "/motogp/starting-grid", Map.ofEntries(Map.entry("season_year", new Param("season_year", "query", true, "integer", List.of(), "csv")), Map.entry("shortname", new Param("shortname", "query", true, "string", List.of(), "csv")), Map.entry("category_name", new Param("category_name", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-teams", new Operation("motogp-teams", "GET", "/motogp/teams", Map.ofEntries(Map.entry("season_year", new Param("season_year", "query", true, "integer", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-team", new Operation("motogp-team", "GET", "/motogp/teams/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("motogp-world-standings", new Operation("motogp-world-standings", "GET", "/motogp/world-standings", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("team", "constructor", "rider"), "csv")), Map.entry("season_uuid", new Param("season_uuid", "query", true, "string", List.of(), "csv")), Map.entry("category_uuid", new Param("category_uuid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown MotoGP operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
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
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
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

    public Object bmwAward(Map<String, ?> params) { return request("motogp-bmw-award", params); }
    public Object categories(Map<String, ?> params) { return request("motogp-categories", params); }
    public Object circuitPoles(Map<String, ?> params) { return request("motogp-circuit-poles", params); }
    public Object circuitRecords(Map<String, ?> params) { return request("motogp-circuit-records", params); }
    public Object circuitWins(Map<String, ?> params) { return request("motogp-circuit-wins", params); }
    public Object classifications(Map<String, ?> params) { return request("motogp-classifications", params); }
    public Object contentCategories(Map<String, ?> params) { return request("motogp-content-categories", params); }
    public Object contentEvents(Map<String, ?> params) { return request("motogp-content-events", params); }
    public Object contentEvent(Map<String, ?> params) { return request("motogp-content-event", params); }
    public Object latestSession(Map<String, ?> params) { return request("motogp-latest-session", params); }
    public Object nextLiveSession(Map<String, ?> params) { return request("motogp-next-live-session", params); }
    public Object entryList(Map<String, ?> params) { return request("motogp-entry-list", params); }
    public Object entryGridOptions(Map<String, ?> params) { return request("motogp-entry-grid-options", params); }
    public Object eventFiles(Map<String, ?> params) { return request("motogp-event-files", params); }
    public Object events(Map<String, ?> params) { return request("motogp-events", params); }
    public Object riders(Map<String, ?> params) { return request("motogp-riders", params); }
    public Object rider(Map<String, ?> params) { return request("motogp-rider", params); }
    public Object riderStatistics(Map<String, ?> params) { return request("motogp-rider-statistics", params); }
    public Object riderStats(Map<String, ?> params) { return request("motogp-rider-stats", params); }
    public Object seasons(Map<String, ?> params) { return request("motogp-seasons", params); }
    public Object sessions(Map<String, ?> params) { return request("motogp-sessions", params); }
    public Object standingsFiles(Map<String, ?> params) { return request("motogp-standings-files", params); }
    public Object startingGrid(Map<String, ?> params) { return request("motogp-starting-grid", params); }
    public Object teams(Map<String, ?> params) { return request("motogp-teams", params); }
    public Object team(Map<String, ?> params) { return request("motogp-team", params); }
    public Object worldStandings(Map<String, ?> params) { return request("motogp-world-standings", params); }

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
