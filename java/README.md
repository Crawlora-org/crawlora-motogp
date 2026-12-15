# Crawlora MotoGP API client for Java

The official Java client for Crawlora's hosted MotoGP API. It exposes 26 endpoints covering seasons, riders, race events, session classifications, and championship standings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-motogp</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-console) to get an API key.

```java
import net.crawlora.motogp.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.seasons(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported MotoGP API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-motogp)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-java-api-docs)
