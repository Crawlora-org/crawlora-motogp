import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MotoGPClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-motogp-js/0.1.0" });
    this["bmwAward"] = (...args) => this.request("motogp-bmw-award", ...args);
    this["categories"] = (...args) => this.request("motogp-categories", ...args);
    this["circuitPoles"] = (...args) => this.request("motogp-circuit-poles", ...args);
    this["circuitRecords"] = (...args) => this.request("motogp-circuit-records", ...args);
    this["circuitWins"] = (...args) => this.request("motogp-circuit-wins", ...args);
    this["classifications"] = (...args) => this.request("motogp-classifications", ...args);
    this["contentCategories"] = (...args) => this.request("motogp-content-categories", ...args);
    this["contentEvents"] = (...args) => this.request("motogp-content-events", ...args);
    this["contentEvent"] = (...args) => this.request("motogp-content-event", ...args);
    this["latestSession"] = (...args) => this.request("motogp-latest-session", ...args);
    this["nextLiveSession"] = (...args) => this.request("motogp-next-live-session", ...args);
    this["entryList"] = (...args) => this.request("motogp-entry-list", ...args);
    this["entryGridOptions"] = (...args) => this.request("motogp-entry-grid-options", ...args);
    this["eventFiles"] = (...args) => this.request("motogp-event-files", ...args);
    this["events"] = (...args) => this.request("motogp-events", ...args);
    this["riders"] = (...args) => this.request("motogp-riders", ...args);
    this["rider"] = (...args) => this.request("motogp-rider", ...args);
    this["riderStatistics"] = (...args) => this.request("motogp-rider-statistics", ...args);
    this["riderStats"] = (...args) => this.request("motogp-rider-stats", ...args);
    this["seasons"] = (...args) => this.request("motogp-seasons", ...args);
    this["sessions"] = (...args) => this.request("motogp-sessions", ...args);
    this["standingsFiles"] = (...args) => this.request("motogp-standings-files", ...args);
    this["startingGrid"] = (...args) => this.request("motogp-starting-grid", ...args);
    this["teams"] = (...args) => this.request("motogp-teams", ...args);
    this["team"] = (...args) => this.request("motogp-team", ...args);
    this["worldStandings"] = (...args) => this.request("motogp-world-standings", ...args);
  }
}

export { MotoGPClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MotoGPClient;
