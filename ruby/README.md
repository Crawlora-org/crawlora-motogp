# Crawlora MotoGP API client for Ruby (`crawlora-motogp`)

This Ruby gem calls Crawlora's hosted MotoGP API at `https://api.crawlora.net/api/v1`. It exposes 26 endpoints covering seasons, riders, race events, session classifications, and championship standings; it does not call or scrape MotoGP directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-pricing)

## Install

```ruby
gem "crawlora-motogp"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/motogp"

client = Crawlora::Motogp::Client.new
result = client.request("motogp-seasons", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 26 API operations.

```ruby
client = Crawlora::Motogp::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported MotoGP API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/motogp/bmw-award` | `motogp-bmw-award` | Get MotoGP BMW Award standings |
| `GET` | `/motogp/categories` | `motogp-categories` | Discover historical result categories |
| `GET` | `/motogp/circuit-poles` | `motogp-circuit-poles` | Get native MotoGP circuit pole records |
| `GET` | `/motogp/circuit-records` | `motogp-circuit-records` | Get native circuit record metadata |
| `GET` | `/motogp/circuit-wins` | `motogp-circuit-wins` | Get native MotoGP circuit win records |
| `GET` | `/motogp/classifications` | `motogp-classifications` | Get a native MotoGP session classification |
| `GET` | `/motogp/content/categories` | `motogp-content-categories` | Read MotoGP content category catalog |
| `GET` | `/motogp/content/events` | `motogp-content-events` | Read MotoGP content event catalog |
| `GET` | `/motogp/content/events/{id}` | `motogp-content-event` | Read MotoGP content event metadata |
| `GET` | `/motogp/content/sessions/latest` | `motogp-latest-session` | Read latest MotoGP sports session metadata |
| `GET` | `/motogp/content/sessions/next-live` | `motogp-next-live-session` | Read next live MotoGP session metadata |
| `GET` | `/motogp/entries` | `motogp-entry-list` | Read a MotoGP event category's published entry list |
| `GET` | `/motogp/entry-grid-options/{id}` | `motogp-entry-grid-options` | Discover MotoGP entry-list and grid selectors |
| `GET` | `/motogp/event-files` | `motogp-event-files` | Get native event and category report links |
| `GET` | `/motogp/events` | `motogp-events` | List native season events |
| `GET` | `/motogp/riders` | `motogp-riders` | List the MotoGP rider directory |
| `GET` | `/motogp/riders/{id}` | `motogp-rider` | Read one MotoGP rider profile |
| `GET` | `/motogp/riders/{id}/statistics` | `motogp-rider-statistics` | Read one MotoGP rider's season-by-season statistics |
| `GET` | `/motogp/riders/{id}/stats` | `motogp-rider-stats` | Read one MotoGP rider's career statistics summary |
| `GET` | `/motogp/seasons` | `motogp-seasons` | Discover MotoGP result seasons |
| `GET` | `/motogp/sessions` | `motogp-sessions` | List event and category sessions |
| `GET` | `/motogp/standings-files` | `motogp-standings-files` | Get native standings report links |
| `GET` | `/motogp/starting-grid` | `motogp-starting-grid` | Read a published MotoGP starting grid |
| `GET` | `/motogp/teams` | `motogp-teams` | List MotoGP teams for one season and category |
| `GET` | `/motogp/teams/{id}` | `motogp-team` | Read one MotoGP team profile |
| `GET` | `/motogp/world-standings` | `motogp-world-standings` | Read MotoGP rider, team or constructor world standings |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-motogp) for account setup, the API operation reference, and release history.
