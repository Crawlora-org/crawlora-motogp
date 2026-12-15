# Crawlora MotoGP JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `26`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| motogp | `motogp.bmwAward` | `motogp-bmw-award` | `GET /motogp/bmw-award` | `season_year` (query number required) | `ApiKeyAuth` | `MotogpBmwAwardResponse` |  |
| motogp | `motogp.categories` | `motogp-categories` | `GET /motogp/categories` | `season_uuid` (query string)<br>`event_uuid` (query string) | `ApiKeyAuth` | `MotogpCategoriesResponse` |  |
| motogp | `motogp.circuitPoles` | `motogp-circuit-poles` | `GET /motogp/circuit-poles` | `circuit_uuid` (query string required)<br>`category_name` (query "motogp" \| "moto2" \| "moto3" \| "motoe" required) | `ApiKeyAuth` | `MotogpCircuitPolesResponse` |  |
| motogp | `motogp.circuitRecords` | `motogp-circuit-records` | `GET /motogp/circuit-records` | `circuit_uuid` (query string required) | `ApiKeyAuth` | `MotogpCircuitRecordsResponse` |  |
| motogp | `motogp.circuitWins` | `motogp-circuit-wins` | `GET /motogp/circuit-wins` | `circuit_uuid` (query string required)<br>`category_name` (query "motogp" \| "moto2" \| "moto3" \| "motoe" required) | `ApiKeyAuth` | `MotogpCircuitWinsResponse` |  |
| motogp | `motogp.classifications` | `motogp-classifications` | `GET /motogp/classifications` | `session_uuid` (query string required)<br>`test` (query boolean) | `ApiKeyAuth` | `MotogpClassificationsResponse` |  |
| motogp | `motogp.contentCategories` | `motogp-content-categories` | `GET /motogp/content/categories` | `season_year` (query number required) | `ApiKeyAuth` | `MotogpContentCategoriesResponse` |  |
| motogp | `motogp.contentEvents` | `motogp-content-events` | `GET /motogp/content/events` | `season_year` (query number required) | `ApiKeyAuth` | `MotogpContentEventsResponse` |  |
| motogp | `motogp.contentEvent` | `motogp-content-event` | `GET /motogp/content/events/{id}` | `id` (path string required) | `ApiKeyAuth` | `MotogpContentEventResponse` |  |
| motogp | `motogp.latestSession` | `motogp-latest-session` | `GET /motogp/content/sessions/latest` | `category_legacy_id` (query -1 \| 1 \| 2 \| 3 \| 5 \| 7 \| 8 \| 9 \| 10 \| 19)<br>`event_kind` (query "gp" \| "test") | `ApiKeyAuth` | `MotogpLatestSessionResponse` |  |
| motogp | `motogp.nextLiveSession` | `motogp-next-live-session` | `GET /motogp/content/sessions/next-live` | none | `ApiKeyAuth` | `MotogpNextLiveSessionResponse` |  |
| motogp | `motogp.entryList` | `motogp-entry-list` | `GET /motogp/entries` | `event_uuid` (query string required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpEntryListResponse` |  |
| motogp | `motogp.entryGridOptions` | `motogp-entry-grid-options` | `GET /motogp/entry-grid-options/{id}` | `id` (path string required) | `ApiKeyAuth` | `MotogpEntryGridOptionsResponse` |  |
| motogp | `motogp.eventFiles` | `motogp-event-files` | `GET /motogp/event-files` | `event_uuid` (query string required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpEventFilesResponse` |  |
| motogp | `motogp.events` | `motogp-events` | `GET /motogp/events` | `season_uuid` (query string required)<br>`is_finished` (query boolean) | `ApiKeyAuth` | `MotogpEventsResponse` |  |
| motogp | `motogp.riders` | `motogp-riders` | `GET /motogp/riders` | `category_uuid` (query string) | `ApiKeyAuth` | `MotogpRidersResponse` |  |
| motogp | `motogp.rider` | `motogp-rider` | `GET /motogp/riders/{id}` | `id` (path string required) | `ApiKeyAuth` | `MotogpRiderResponse` |  |
| motogp | `motogp.riderStatistics` | `motogp-rider-statistics` | `GET /motogp/riders/{id}/statistics` | `id` (path number required) | `ApiKeyAuth` | `MotogpRiderStatisticsResponse` |  |
| motogp | `motogp.riderStats` | `motogp-rider-stats` | `GET /motogp/riders/{id}/stats` | `id` (path number required) | `ApiKeyAuth` | `MotogpRiderStatsResponse` |  |
| motogp | `motogp.seasons` | `motogp-seasons` | `GET /motogp/seasons` | none | `ApiKeyAuth` | `MotogpSeasonsResponse` |  |
| motogp | `motogp.sessions` | `motogp-sessions` | `GET /motogp/sessions` | `event_uuid` (query string required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpSessionsResponse` |  |
| motogp | `motogp.standingsFiles` | `motogp-standings-files` | `GET /motogp/standings-files` | `season_uuid` (query string required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpStandingsFilesResponse` |  |
| motogp | `motogp.startingGrid` | `motogp-starting-grid` | `GET /motogp/starting-grid` | `season_year` (query number required)<br>`shortname` (query string required)<br>`category_name` (query string required) | `ApiKeyAuth` | `MotogpStartingGridResponse` |  |
| motogp | `motogp.teams` | `motogp-teams` | `GET /motogp/teams` | `season_year` (query number required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpTeamsResponse` |  |
| motogp | `motogp.team` | `motogp-team` | `GET /motogp/teams/{id}` | `id` (path string required) | `ApiKeyAuth` | `MotogpTeamResponse` |  |
| motogp | `motogp.worldStandings` | `motogp-world-standings` | `GET /motogp/world-standings` | `type` (query "team" \| "constructor" \| "rider" required)<br>`season_uuid` (query string required)<br>`category_uuid` (query string required) | `ApiKeyAuth` | `MotogpWorldStandingsResponse` |  |
