<?php

declare(strict_types=1);

namespace Crawlora\Motogp;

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

    public const PLATFORM = 'motogp';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 26;
    public const OPERATION_IDS = ["motogp-bmw-award", "motogp-categories", "motogp-circuit-poles", "motogp-circuit-records", "motogp-circuit-wins", "motogp-classifications", "motogp-content-categories", "motogp-content-event", "motogp-content-events", "motogp-entry-grid-options", "motogp-entry-list", "motogp-event-files", "motogp-events", "motogp-latest-session", "motogp-next-live-session", "motogp-rider", "motogp-rider-statistics", "motogp-rider-stats", "motogp-riders", "motogp-seasons", "motogp-sessions", "motogp-standings-files", "motogp-starting-grid", "motogp-team", "motogp-teams", "motogp-world-standings"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"motogp-bmw-award": {"bodyParam": null, "bodyRequired": false, "id": "motogp-bmw-award", "method": "GET", "params": [{"description": "Four-digit native season year; seasons discovery supplies observed years", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/bmw-award", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-categories": {"bodyParam": null, "bodyRequired": false, "id": "motogp-categories", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "type": "string"}], "path": "/motogp/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "type": "string"}, {"in": "query", "name": "event_uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-poles": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-poles", "method": "GET", "params": [{"description": "Native result-circuit UUID from result event metadata", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"description": "Native circuit-statistics category name", "enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/circuit-poles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-records": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-records", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}], "path": "/motogp/circuit-records", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-circuit-wins": {"bodyParam": null, "bodyRequired": false, "id": "motogp-circuit-wins", "method": "GET", "params": [{"description": "Native result-circuit UUID from result event metadata", "in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"description": "Native circuit-statistics category name", "enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/circuit-wins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "circuit_uuid", "required": true, "type": "string"}, {"enum": ["motogp", "moto2", "moto3", "motoe"], "in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-classifications": {"bodyParam": null, "bodyRequired": false, "id": "motogp-classifications", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "session_uuid", "required": true, "type": "string"}, {"default": false, "description": "Native test-session flag; defaults to false", "in": "query", "name": "test", "type": "boolean"}], "path": "/motogp/classifications", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "session_uuid", "required": true, "type": "string"}, {"in": "query", "name": "test", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "motogp-content-categories": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-categories", "method": "GET", "params": [{"description": "Four-digit source year; seasons discovery supplies published choices", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/content/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-content-event": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-event", "method": "GET", "params": [{"description": "Content-event UUID; not a result-event UUID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/content/events/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-content-events": {"bodyParam": null, "bodyRequired": false, "id": "motogp-content-events", "method": "GET", "params": [{"description": "Four-digit source season year", "in": "query", "name": "season_year", "required": true, "type": "integer"}], "path": "/motogp/content/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "motogp-entry-grid-options": {"bodyParam": null, "bodyRequired": false, "id": "motogp-entry-grid-options", "method": "GET", "params": [{"description": "Content-event UUID from content event discovery; this is a different namespace from result UUIDs", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/entry-grid-options/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-entry-list": {"bodyParam": null, "bodyRequired": false, "id": "motogp-entry-list", "method": "GET", "params": [{"description": "Result-event UUID from entry/grid options or event discovery", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result-category UUID from that event's category discovery", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/entries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-event-files": {"bodyParam": null, "bodyRequired": false, "id": "motogp-event-files", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/event-files", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-events": {"bodyParam": null, "bodyRequired": false, "id": "motogp-events", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Native selector; omitted, true and false are distinct; true also includes the current weekend", "in": "query", "name": "is_finished", "type": "boolean"}], "path": "/motogp/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "is_finished", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "motogp-latest-session": {"bodyParam": null, "bodyRequired": false, "id": "motogp-latest-session", "method": "GET", "params": [{"description": "Native numeric legacy_id from content category catalog", "enum": [-1, 1, 2, 3, 5, 7, 8, 9, 10, 19], "in": "query", "name": "category_legacy_id", "type": "integer"}, {"description": "Optional native sports-event kind", "enum": ["gp", "test"], "in": "query", "name": "event_kind", "type": "string"}], "path": "/motogp/content/sessions/latest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["-1", "1", "2", "3", "5", "7", "8", "9", "10", "19"], "in": "query", "name": "category_legacy_id", "type": "integer"}, {"enum": ["gp", "test"], "in": "query", "name": "event_kind", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-next-live-session": {"bodyParam": null, "bodyRequired": false, "id": "motogp-next-live-session", "method": "GET", "params": [], "path": "/motogp/content/sessions/next-live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider", "method": "GET", "params": [{"description": "Riders API rider UUID from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/riders/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider-statistics": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider-statistics", "method": "GET", "params": [{"description": "Numeric rider legacy_id from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/motogp/riders/{id}/statistics", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-rider-stats": {"bodyParam": null, "bodyRequired": false, "id": "motogp-rider-stats", "method": "GET", "params": [{"description": "Numeric rider legacy_id from /motogp/riders", "in": "path", "name": "id", "required": true, "type": "integer"}], "path": "/motogp/riders/{id}/stats", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-riders": {"bodyParam": null, "bodyRequired": false, "id": "motogp-riders", "method": "GET", "params": [{"description": "Content-category UUID from /motogp/content/categories", "in": "query", "name": "category_uuid", "type": "string"}], "path": "/motogp/riders", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_uuid", "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-seasons": {"bodyParam": null, "bodyRequired": false, "id": "motogp-seasons", "method": "GET", "params": [], "path": "/motogp/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-sessions": {"bodyParam": null, "bodyRequired": false, "id": "motogp-sessions", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/sessions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-standings-files": {"bodyParam": null, "bodyRequired": false, "id": "motogp-standings-files", "method": "GET", "params": [{"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Result UUID from the corresponding discovery resource", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/standings-files", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-starting-grid": {"bodyParam": null, "bodyRequired": false, "id": "motogp-starting-grid", "method": "GET", "params": [{"description": "Native season_year from entry/grid options", "in": "query", "name": "season_year", "required": true, "type": "integer"}, {"description": "Exact native GP event shortname, up to four characters, from entry/grid options", "in": "query", "name": "shortname", "required": true, "type": "string"}, {"description": "Exact native category label from the same starting_grid option tuple", "in": "query", "name": "category_name", "required": true, "type": "string"}], "path": "/motogp/starting-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}, {"in": "query", "name": "shortname", "required": true, "type": "string"}, {"in": "query", "name": "category_name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-team": {"bodyParam": null, "bodyRequired": false, "id": "motogp-team", "method": "GET", "params": [{"description": "Riders API team UUID from /motogp/teams", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/motogp/teams/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "motogp-teams": {"bodyParam": null, "bodyRequired": false, "id": "motogp-teams", "method": "GET", "params": [{"description": "Four-digit source season year", "in": "query", "name": "season_year", "required": true, "type": "integer"}, {"description": "Content-category UUID from /motogp/content/categories for the same season_year", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season_year", "required": true, "type": "integer"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "motogp-world-standings": {"bodyParam": null, "bodyRequired": false, "id": "motogp-world-standings", "method": "GET", "params": [{"description": "Native standings entity", "enum": ["team", "constructor", "rider"], "in": "query", "name": "type", "required": true, "type": "string"}, {"description": "Result-season UUID from seasons discovery", "in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"description": "Result-category UUID from categories for the same season", "in": "query", "name": "category_uuid", "required": true, "type": "string"}], "path": "/motogp/world-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["team", "constructor", "rider"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "season_uuid", "required": true, "type": "string"}, {"in": "query", "name": "category_uuid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-motogp-php/0.1.0',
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

    public function bmw_award(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-bmw-award", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-categories", $params, $responseType);
    }
    public function circuit_poles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-circuit-poles", $params, $responseType);
    }
    public function circuit_records(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-circuit-records", $params, $responseType);
    }
    public function circuit_wins(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-circuit-wins", $params, $responseType);
    }
    public function classifications(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-classifications", $params, $responseType);
    }
    public function content_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-content-categories", $params, $responseType);
    }
    public function content_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-content-events", $params, $responseType);
    }
    public function content_event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-content-event", $params, $responseType);
    }
    public function latest_session(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-latest-session", $params, $responseType);
    }
    public function next_live_session(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-next-live-session", $params, $responseType);
    }
    public function entry_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-entry-list", $params, $responseType);
    }
    public function entry_grid_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-entry-grid-options", $params, $responseType);
    }
    public function event_files(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-event-files", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-events", $params, $responseType);
    }
    public function riders(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-riders", $params, $responseType);
    }
    public function rider(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-rider", $params, $responseType);
    }
    public function rider_statistics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-rider-statistics", $params, $responseType);
    }
    public function rider_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-rider-stats", $params, $responseType);
    }
    public function seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-seasons", $params, $responseType);
    }
    public function sessions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-sessions", $params, $responseType);
    }
    public function standings_files(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-standings-files", $params, $responseType);
    }
    public function starting_grid(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-starting-grid", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-teams", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-team", $params, $responseType);
    }
    public function world_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("motogp-world-standings", $params, $responseType);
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
