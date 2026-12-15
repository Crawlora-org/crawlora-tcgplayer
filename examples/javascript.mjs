import { TCGplayerClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TCGplayerClient({ apiKey });

  const search = await client.search({ q: "Pikachu", limit: 3 });
  console.log("search", search);
  const priceHistory = await client.priceHistory({ id: 268213, range: "month" });
  console.log("priceHistory", priceHistory);
