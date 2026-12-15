import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TCGplayerClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-tcgplayer-js/0.1.0" });
    this["filters"] = (...args) => this.request("tcgplayer-filters", ...args);
    this["listings"] = (...args) => this.request("tcgplayer-listings", ...args);
    this["priceGuide"] = (...args) => this.request("tcgplayer-price-guide", ...args);
    this["priceHistory"] = (...args) => this.request("tcgplayer-price-history", ...args);
    this["product"] = (...args) => this.request("tcgplayer-product", ...args);
    this["productLines"] = (...args) => this.request("tcgplayer-product-lines", ...args);
    this["sales"] = (...args) => this.request("tcgplayer-sales", ...args);
    this["search"] = (...args) => this.request("tcgplayer-search", ...args);
    this["sets"] = (...args) => this.request("tcgplayer-sets", ...args);
  }
}

export { TCGplayerClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TCGplayerClient;
