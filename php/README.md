# Crawlora MotoGP API client for PHP (`crawlora/motogp`)

This PHP package calls Crawlora's hosted MotoGP API at `https://api.crawlora.net/api/v1`. It exposes 26 endpoints covering seasons, riders, race events, session classifications, and championship standings. It does not call or scrape MotoGP directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-pricing)

## Install

```sh
composer require crawlora/motogp
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Motogp\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("motogp-seasons", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 26 API operations.

## Supported MotoGP API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-motogp). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md).
