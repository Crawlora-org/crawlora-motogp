# MotoGP API endpoint reference and client usage

This reference lists all 26 public MotoGP API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/motogp`, `crawlora-motogp`, and `crawlora-motogp` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape MotoGP locally; Crawlora is independent from and not endorsed by MotoGP or its owners.

The package tracks the public API contract revision `sha256:be7f6206f0d28db10fbebadd4d728b357f0af0bf366dcfa940f120eeb844baae` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `motogp`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `bmwAward` | `bmw_award` | `motogp.bmw_award` | `GET /motogp/bmw-award` | `season_year` (query, required) | Get MotoGP BMW Award standings |
| `categories` | `categories` | `motogp.categories` | `GET /motogp/categories` | `season_uuid` (query, optional), `event_uuid` (query, optional) | Discover historical result categories |
| `circuitPoles` | `circuit_poles` | `motogp.circuit_poles` | `GET /motogp/circuit-poles` | `circuit_uuid` (query, required), `category_name` (query, required; values: `motogp`, `moto2`, `moto3`, `motoe`) | Get native MotoGP circuit pole records |
| `circuitRecords` | `circuit_records` | `motogp.circuit_records` | `GET /motogp/circuit-records` | `circuit_uuid` (query, required) | Get native circuit record metadata |
| `circuitWins` | `circuit_wins` | `motogp.circuit_wins` | `GET /motogp/circuit-wins` | `circuit_uuid` (query, required), `category_name` (query, required; values: `motogp`, `moto2`, `moto3`, `motoe`) | Get native MotoGP circuit win records |
| `classifications` | `classifications` | `motogp.classifications` | `GET /motogp/classifications` | `session_uuid` (query, required), `test` (query, optional) | Get a native MotoGP session classification |
| `contentCategories` | `content_categories` | `motogp.content_categories` | `GET /motogp/content/categories` | `season_year` (query, required) | Read MotoGP content category catalog |
| `contentEvent` | `content_event` | `motogp.content_event` | `GET /motogp/content/events/{id}` | `id` (path, required) | Read MotoGP content event metadata |
| `contentEvents` | `content_events` | `motogp.content_events` | `GET /motogp/content/events` | `season_year` (query, required) | Read MotoGP content event catalog |
| `entryGridOptions` | `entry_grid_options` | `motogp.entry_grid_options` | `GET /motogp/entry-grid-options/{id}` | `id` (path, required) | Discover MotoGP entry-list and grid selectors |
| `entryList` | `entry_list` | `motogp.entry_list` | `GET /motogp/entries` | `event_uuid` (query, required), `category_uuid` (query, required) | Read a MotoGP event category's published entry list |
| `eventFiles` | `event_files` | `motogp.event_files` | `GET /motogp/event-files` | `event_uuid` (query, required), `category_uuid` (query, required) | Get native event and category report links |
| `events` | `events` | `motogp.events` | `GET /motogp/events` | `season_uuid` (query, required), `is_finished` (query, optional) | List native season events |
| `latestSession` | `latest_session` | `motogp.latest_session` | `GET /motogp/content/sessions/latest` | `category_legacy_id` (query, optional; values: `-1`, `1`, `2`, `3`, `5`, `7`, `8`, `9`, `10`, `19`), `event_kind` (query, optional; values: `gp`, `test`) | Read latest MotoGP sports session metadata |
| `nextLiveSession` | `next_live_session` | `motogp.next_live_session` | `GET /motogp/content/sessions/next-live` | — | Read next live MotoGP session metadata |
| `rider` | `rider` | `motogp.rider` | `GET /motogp/riders/{id}` | `id` (path, required) | Read one MotoGP rider profile |
| `riders` | `riders` | `motogp.riders` | `GET /motogp/riders` | `category_uuid` (query, optional) | List the MotoGP rider directory |
| `riderStatistics` | `rider_statistics` | `motogp.rider_statistics` | `GET /motogp/riders/{id}/statistics` | `id` (path, required) | Read one MotoGP rider's season-by-season statistics |
| `riderStats` | `rider_stats` | `motogp.rider_stats` | `GET /motogp/riders/{id}/stats` | `id` (path, required) | Read one MotoGP rider's career statistics summary |
| `seasons` | `seasons` | `motogp.seasons` | `GET /motogp/seasons` | — | Discover MotoGP result seasons |
| `sessions` | `sessions` | `motogp.sessions` | `GET /motogp/sessions` | `event_uuid` (query, required), `category_uuid` (query, required) | List event and category sessions |
| `standingsFiles` | `standings_files` | `motogp.standings_files` | `GET /motogp/standings-files` | `season_uuid` (query, required), `category_uuid` (query, required) | Get native standings report links |
| `startingGrid` | `starting_grid` | `motogp.starting_grid` | `GET /motogp/starting-grid` | `season_year` (query, required), `shortname` (query, required), `category_name` (query, required) | Read a published MotoGP starting grid |
| `team` | `team` | `motogp.team` | `GET /motogp/teams/{id}` | `id` (path, required) | Read one MotoGP team profile |
| `teams` | `teams` | `motogp.teams` | `GET /motogp/teams` | `season_year` (query, required), `category_uuid` (query, required) | List MotoGP teams for one season and category |
| `worldStandings` | `world_standings` | `motogp.world_standings` | `GET /motogp/world-standings` | `type` (query, required; values: `team`, `constructor`, `rider`), `season_uuid` (query, required), `category_uuid` (query, required) | Read MotoGP rider, team or constructor world standings |

## Client forms

- JavaScript: import `MotoGPClient` (also exported as `Client`) from `@crawlora-org/motogp`; use `new MotoGPClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MotoGPClient` (also exported as `Client`) from `crawlora_motogp`; use `with MotoGPClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMotoGPClient`, used with `async with` and `await`.
- Rust: add `crawlora-motogp` with Cargo; import `Client` and the generated operation parameter struct, then call `client.motogp.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-motogp/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
