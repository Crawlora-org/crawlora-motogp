# @crawlora-org/motogp — MotoGP API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted MotoGP API.
It exposes 26 API endpoints for seasons, riders, race events, session classifications, and championship standings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-homepage). It does not run a browser or scrape MotoGP locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by MotoGP or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-pricing)

## Install

```sh
npm install @crawlora-org/motogp
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=motogp-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MotoGPClient } from "@crawlora-org/motogp";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MotoGPClient({ apiKey });
const result1 = await client.seasons({});
console.log(result1);
const result2 = await client.categories({ season_uuid: "ae6c6f0d-c652-44f8-94aa-420fc5b3dab4" });
console.log(result2);
```

The client also exports `Client` as an alias for `MotoGPClient`. Operation
methods are available directly in camelCase and through the `motogp`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-motogp/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported MotoGP API endpoints

This package exposes each route below as a direct method and through the `motogp` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-motogp/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
