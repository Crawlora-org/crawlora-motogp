import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MotoGPClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bmwAward(params: OperationParamsMap["motogp-bmw-award"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["motogp-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  circuitPoles(params: OperationParamsMap["motogp-circuit-poles"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  circuitRecords(params: OperationParamsMap["motogp-circuit-records"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  circuitWins(params: OperationParamsMap["motogp-circuit-wins"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  classifications(params: OperationParamsMap["motogp-classifications"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  contentCategories(params: OperationParamsMap["motogp-content-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  contentEvents(params: OperationParamsMap["motogp-content-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  contentEvent(params: OperationParamsMap["motogp-content-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  latestSession(params?: OperationParamsMap["motogp-latest-session"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nextLiveSession(params?: OperationParamsMap["motogp-next-live-session"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  entryList(params: OperationParamsMap["motogp-entry-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  entryGridOptions(params: OperationParamsMap["motogp-entry-grid-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventFiles(params: OperationParamsMap["motogp-event-files"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params: OperationParamsMap["motogp-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  riders(params?: OperationParamsMap["motogp-riders"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rider(params: OperationParamsMap["motogp-rider"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  riderStatistics(params: OperationParamsMap["motogp-rider-statistics"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  riderStats(params: OperationParamsMap["motogp-rider-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasons(params?: OperationParamsMap["motogp-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sessions(params: OperationParamsMap["motogp-sessions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standingsFiles(params: OperationParamsMap["motogp-standings-files"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  startingGrid(params: OperationParamsMap["motogp-starting-grid"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params: OperationParamsMap["motogp-teams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["motogp-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  worldStandings(params: OperationParamsMap["motogp-world-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bmwAward(params: OperationParamsMap["motogp-bmw-award"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["motogp-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  circuitPoles(params: OperationParamsMap["motogp-circuit-poles"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  circuitRecords(params: OperationParamsMap["motogp-circuit-records"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  circuitWins(params: OperationParamsMap["motogp-circuit-wins"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  classifications(params: OperationParamsMap["motogp-classifications"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  contentCategories(params: OperationParamsMap["motogp-content-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  contentEvents(params: OperationParamsMap["motogp-content-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  contentEvent(params: OperationParamsMap["motogp-content-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  latestSession(params?: OperationParamsMap["motogp-latest-session"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nextLiveSession(params?: OperationParamsMap["motogp-next-live-session"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  entryList(params: OperationParamsMap["motogp-entry-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  entryGridOptions(params: OperationParamsMap["motogp-entry-grid-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventFiles(params: OperationParamsMap["motogp-event-files"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params: OperationParamsMap["motogp-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  riders(params?: OperationParamsMap["motogp-riders"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rider(params: OperationParamsMap["motogp-rider"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  riderStatistics(params: OperationParamsMap["motogp-rider-statistics"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  riderStats(params: OperationParamsMap["motogp-rider-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasons(params?: OperationParamsMap["motogp-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sessions(params: OperationParamsMap["motogp-sessions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standingsFiles(params: OperationParamsMap["motogp-standings-files"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  startingGrid(params: OperationParamsMap["motogp-starting-grid"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params: OperationParamsMap["motogp-teams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["motogp-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  worldStandings(params: OperationParamsMap["motogp-world-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  bmwAward(...args: OperationRequestArgs<"motogp-bmw-award">): Promise<OperationResponseMap["motogp-bmw-award"]>;
  categories(...args: OperationRequestArgs<"motogp-categories">): Promise<OperationResponseMap["motogp-categories"]>;
  circuitPoles(...args: OperationRequestArgs<"motogp-circuit-poles">): Promise<OperationResponseMap["motogp-circuit-poles"]>;
  circuitRecords(...args: OperationRequestArgs<"motogp-circuit-records">): Promise<OperationResponseMap["motogp-circuit-records"]>;
  circuitWins(...args: OperationRequestArgs<"motogp-circuit-wins">): Promise<OperationResponseMap["motogp-circuit-wins"]>;
  classifications(...args: OperationRequestArgs<"motogp-classifications">): Promise<OperationResponseMap["motogp-classifications"]>;
  contentCategories(...args: OperationRequestArgs<"motogp-content-categories">): Promise<OperationResponseMap["motogp-content-categories"]>;
  contentEvents(...args: OperationRequestArgs<"motogp-content-events">): Promise<OperationResponseMap["motogp-content-events"]>;
  contentEvent(...args: OperationRequestArgs<"motogp-content-event">): Promise<OperationResponseMap["motogp-content-event"]>;
  latestSession(...args: OperationRequestArgs<"motogp-latest-session">): Promise<OperationResponseMap["motogp-latest-session"]>;
  nextLiveSession(...args: OperationRequestArgs<"motogp-next-live-session">): Promise<OperationResponseMap["motogp-next-live-session"]>;
  entryList(...args: OperationRequestArgs<"motogp-entry-list">): Promise<OperationResponseMap["motogp-entry-list"]>;
  entryGridOptions(...args: OperationRequestArgs<"motogp-entry-grid-options">): Promise<OperationResponseMap["motogp-entry-grid-options"]>;
  eventFiles(...args: OperationRequestArgs<"motogp-event-files">): Promise<OperationResponseMap["motogp-event-files"]>;
  events(...args: OperationRequestArgs<"motogp-events">): Promise<OperationResponseMap["motogp-events"]>;
  riders(...args: OperationRequestArgs<"motogp-riders">): Promise<OperationResponseMap["motogp-riders"]>;
  rider(...args: OperationRequestArgs<"motogp-rider">): Promise<OperationResponseMap["motogp-rider"]>;
  riderStatistics(...args: OperationRequestArgs<"motogp-rider-statistics">): Promise<OperationResponseMap["motogp-rider-statistics"]>;
  riderStats(...args: OperationRequestArgs<"motogp-rider-stats">): Promise<OperationResponseMap["motogp-rider-stats"]>;
  seasons(...args: OperationRequestArgs<"motogp-seasons">): Promise<OperationResponseMap["motogp-seasons"]>;
  sessions(...args: OperationRequestArgs<"motogp-sessions">): Promise<OperationResponseMap["motogp-sessions"]>;
  standingsFiles(...args: OperationRequestArgs<"motogp-standings-files">): Promise<OperationResponseMap["motogp-standings-files"]>;
  startingGrid(...args: OperationRequestArgs<"motogp-starting-grid">): Promise<OperationResponseMap["motogp-starting-grid"]>;
  teams(...args: OperationRequestArgs<"motogp-teams">): Promise<OperationResponseMap["motogp-teams"]>;
  team(...args: OperationRequestArgs<"motogp-team">): Promise<OperationResponseMap["motogp-team"]>;
  worldStandings(...args: OperationRequestArgs<"motogp-world-standings">): Promise<OperationResponseMap["motogp-world-standings"]>;
}
export { MotoGPClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MotoGPClient;
