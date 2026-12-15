import { TCGplayerClient } from "../src/index.js";

const client = new TCGplayerClient({ apiKey: "test-key" });
void client.listings({"id": 1});
void client.request("tcgplayer-listings", {"id": 1});
const streamResponse: Promise<Response> = client.request("tcgplayer-listings", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("tcgplayer-listings", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.listings({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("tcgplayer-listings", {"id": 1, "condition": "near-mint", "printing": "sample", "language": "sample", "sort": "price", "order": "asc", "limit": 1, "offset": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("tcgplayer-listings", {"id": 1}, { responseType: "text" });
void rawText;


void client.filters();
void client.request("tcgplayer-filters");
// @ts-expect-error The selected operation requires its documented params.
void client.listings();
