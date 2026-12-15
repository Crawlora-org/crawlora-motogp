import { MotoGPClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MotoGPClient({ apiKey });

  const seasons = await client.seasons({  });
  console.log("seasons", seasons);
  const categories = await client.categories({ season_uuid: "ae6c6f0d-c652-44f8-94aa-420fc5b3dab4" });
  console.log("categories", categories);
