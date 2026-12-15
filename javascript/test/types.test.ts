import { MotoGPClient } from "../src/index.js";

const client = new MotoGPClient({ apiKey: "test-key" });
void client.bmwAward({"season_year": 1});
void client.request("motogp-bmw-award", {"season_year": 1});
const streamResponse: Promise<Response> = client.request("motogp-bmw-award", {"season_year": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("motogp-bmw-award", {"season_year": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.bmwAward({"season_year": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("motogp-bmw-award", {"season_year": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("motogp-bmw-award", {"season_year": 1}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("motogp-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.bmwAward();
