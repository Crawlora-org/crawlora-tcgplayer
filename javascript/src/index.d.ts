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

export class TCGplayerClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["tcgplayer-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listings(params: OperationParamsMap["tcgplayer-listings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuide(params: OperationParamsMap["tcgplayer-price-guide"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceHistory(params: OperationParamsMap["tcgplayer-price-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["tcgplayer-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productLines(params?: OperationParamsMap["tcgplayer-product-lines"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sales(params: OperationParamsMap["tcgplayer-sales"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["tcgplayer-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params: OperationParamsMap["tcgplayer-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["tcgplayer-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listings(params: OperationParamsMap["tcgplayer-listings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuide(params: OperationParamsMap["tcgplayer-price-guide"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceHistory(params: OperationParamsMap["tcgplayer-price-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["tcgplayer-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productLines(params?: OperationParamsMap["tcgplayer-product-lines"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sales(params: OperationParamsMap["tcgplayer-sales"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["tcgplayer-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params: OperationParamsMap["tcgplayer-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  filters(...args: OperationRequestArgs<"tcgplayer-filters">): Promise<OperationResponseMap["tcgplayer-filters"]>;
  listings(...args: OperationRequestArgs<"tcgplayer-listings">): Promise<OperationResponseMap["tcgplayer-listings"]>;
  priceGuide(...args: OperationRequestArgs<"tcgplayer-price-guide">): Promise<OperationResponseMap["tcgplayer-price-guide"]>;
  priceHistory(...args: OperationRequestArgs<"tcgplayer-price-history">): Promise<OperationResponseMap["tcgplayer-price-history"]>;
  product(...args: OperationRequestArgs<"tcgplayer-product">): Promise<OperationResponseMap["tcgplayer-product"]>;
  productLines(...args: OperationRequestArgs<"tcgplayer-product-lines">): Promise<OperationResponseMap["tcgplayer-product-lines"]>;
  sales(...args: OperationRequestArgs<"tcgplayer-sales">): Promise<OperationResponseMap["tcgplayer-sales"]>;
  search(...args: OperationRequestArgs<"tcgplayer-search">): Promise<OperationResponseMap["tcgplayer-search"]>;
  sets(...args: OperationRequestArgs<"tcgplayer-sets">): Promise<OperationResponseMap["tcgplayer-sets"]>;
}
export { TCGplayerClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TCGplayerClient;
