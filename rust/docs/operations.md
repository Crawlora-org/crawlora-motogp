# Crawlora MotoGP Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `26`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| motogp | `motogp.bmw_award` | `motogp-bmw-award` | `GET /motogp/bmw-award` | `season_year` (query i64 required) | `ApiKeyAuth` | `MotogpBmwAwardResponse` |  |
| motogp | `motogp.categories` | `motogp-categories` | `GET /motogp/categories` | `season_uuid` (query String)<br>`event_uuid` (query String) | `ApiKeyAuth` | `MotogpCategoriesResponse` |  |
| motogp | `motogp.circuit_poles` | `motogp-circuit-poles` | `GET /motogp/circuit-poles` | `circuit_uuid` (query String required)<br>`category_name` (query String enum{motogp, moto2, moto3, motoe} required) | `ApiKeyAuth` | `MotogpCircuitPolesResponse` |  |
| motogp | `motogp.circuit_records` | `motogp-circuit-records` | `GET /motogp/circuit-records` | `circuit_uuid` (query String required) | `ApiKeyAuth` | `MotogpCircuitRecordsResponse` |  |
| motogp | `motogp.circuit_wins` | `motogp-circuit-wins` | `GET /motogp/circuit-wins` | `circuit_uuid` (query String required)<br>`category_name` (query String enum{motogp, moto2, moto3, motoe} required) | `ApiKeyAuth` | `MotogpCircuitWinsResponse` |  |
| motogp | `motogp.classifications` | `motogp-classifications` | `GET /motogp/classifications` | `session_uuid` (query String required)<br>`test` (query bool) | `ApiKeyAuth` | `MotogpClassificationsResponse` |  |
| motogp | `motogp.content_categories` | `motogp-content-categories` | `GET /motogp/content/categories` | `season_year` (query i64 required) | `ApiKeyAuth` | `MotogpContentCategoriesResponse` |  |
| motogp | `motogp.content_events` | `motogp-content-events` | `GET /motogp/content/events` | `season_year` (query i64 required) | `ApiKeyAuth` | `MotogpContentEventsResponse` |  |
| motogp | `motogp.content_event` | `motogp-content-event` | `GET /motogp/content/events/{id}` | `id` (path String required) | `ApiKeyAuth` | `MotogpContentEventResponse` |  |
| motogp | `motogp.latest_session` | `motogp-latest-session` | `GET /motogp/content/sessions/latest` | `category_legacy_id` (query String enum{-1, 1, 2, 3, 5, 7, 8, 9, 10, 19})<br>`event_kind` (query String enum{gp, test}) | `ApiKeyAuth` | `MotogpLatestSessionResponse` |  |
| motogp | `motogp.next_live_session` | `motogp-next-live-session` | `GET /motogp/content/sessions/next-live` | none | `ApiKeyAuth` | `MotogpNextLiveSessionResponse` |  |
| motogp | `motogp.entry_list` | `motogp-entry-list` | `GET /motogp/entries` | `event_uuid` (query String required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpEntryListResponse` |  |
| motogp | `motogp.entry_grid_options` | `motogp-entry-grid-options` | `GET /motogp/entry-grid-options/{id}` | `id` (path String required) | `ApiKeyAuth` | `MotogpEntryGridOptionsResponse` |  |
| motogp | `motogp.event_files` | `motogp-event-files` | `GET /motogp/event-files` | `event_uuid` (query String required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpEventFilesResponse` |  |
| motogp | `motogp.events` | `motogp-events` | `GET /motogp/events` | `season_uuid` (query String required)<br>`is_finished` (query bool) | `ApiKeyAuth` | `MotogpEventsResponse` |  |
| motogp | `motogp.riders` | `motogp-riders` | `GET /motogp/riders` | `category_uuid` (query String) | `ApiKeyAuth` | `MotogpRidersResponse` |  |
| motogp | `motogp.rider` | `motogp-rider` | `GET /motogp/riders/{id}` | `id` (path String required) | `ApiKeyAuth` | `MotogpRiderResponse` |  |
| motogp | `motogp.rider_statistics` | `motogp-rider-statistics` | `GET /motogp/riders/{id}/statistics` | `id` (path i64 required) | `ApiKeyAuth` | `MotogpRiderStatisticsResponse` |  |
| motogp | `motogp.rider_stats` | `motogp-rider-stats` | `GET /motogp/riders/{id}/stats` | `id` (path i64 required) | `ApiKeyAuth` | `MotogpRiderStatsResponse` |  |
| motogp | `motogp.seasons` | `motogp-seasons` | `GET /motogp/seasons` | none | `ApiKeyAuth` | `MotogpSeasonsResponse` |  |
| motogp | `motogp.sessions` | `motogp-sessions` | `GET /motogp/sessions` | `event_uuid` (query String required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpSessionsResponse` |  |
| motogp | `motogp.standings_files` | `motogp-standings-files` | `GET /motogp/standings-files` | `season_uuid` (query String required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpStandingsFilesResponse` |  |
| motogp | `motogp.starting_grid` | `motogp-starting-grid` | `GET /motogp/starting-grid` | `season_year` (query i64 required)<br>`shortname` (query String required)<br>`category_name` (query String required) | `ApiKeyAuth` | `MotogpStartingGridResponse` |  |
| motogp | `motogp.teams` | `motogp-teams` | `GET /motogp/teams` | `season_year` (query i64 required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpTeamsResponse` |  |
| motogp | `motogp.team` | `motogp-team` | `GET /motogp/teams/{id}` | `id` (path String required) | `ApiKeyAuth` | `MotogpTeamResponse` |  |
| motogp | `motogp.world_standings` | `motogp-world-standings` | `GET /motogp/world-standings` | `type` (query String enum{team, constructor, rider} required)<br>`season_uuid` (query String required)<br>`category_uuid` (query String required) | `ApiKeyAuth` | `MotogpWorldStandingsResponse` |  |
