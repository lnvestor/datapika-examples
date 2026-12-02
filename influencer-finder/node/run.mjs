// Influencer Finder: find influencers by niche on TikTok, Instagram, YouTube and 6 more platforms, with the emails they publish.
//
// Usage (from the repository root):
//   npm install
//   export APIFY_TOKEN=<your Apify API token>
//   node influencer-finder/node/run.mjs
//
// Docs: https://datapika.com/actors/influencer-finder

import { writeFile } from 'node:fs/promises';
import { ApifyClient } from 'apify-client';

const ACTOR_ID = 'openclawai/influencer-finder';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

// Input fields: https://apify.com/openclawai/influencer-finder/input-schema
const input = {
    keywords: ['vegan recipes'],
    platforms: ['tiktok', 'instagram', 'youtube'],
    minFollowers: 5000,
    maxFollowers: 100000,
    onlyWithEmail: true,
    maxCreators: 5,
};

const summarize = (item) =>
    `${item.platform} | @${item.handle} | ${item.followers} followers | engagement ${item.engagement_rate_pct}% | email ${item.email ?? '-'}`;

const client = new ApifyClient({ token });

// Start the run and wait for it to finish. The run log streams to the console.
const run = await client.actor(ACTOR_ID).call(input);
console.log(`Run ${run.id} finished with status ${run.status}`);
if (run.status !== 'SUCCEEDED') {
    console.error(`See the log: https://console.apify.com/actors/runs/${run.id}`);
    process.exit(1);
}

const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
for (const item of items) console.log(' ', summarize(item));

await writeFile('output.json', JSON.stringify(items, null, 2));
console.log('Saved every row to output.json');
