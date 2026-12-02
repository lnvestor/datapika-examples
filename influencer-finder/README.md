# Influencer Finder

Finds influencers and creators by niche on TikTok, Instagram, YouTube, Twitch, Threads, Bluesky, Kick, Pinterest and podcasts, with followers, engagement from recent posts, sponsored posts and the emails the creators published themselves (bio, link-in-bio page, website). No login, no cookies, no API key. One row per creator.

- Actor page: [datapika.com/actors/influencer-finder](https://datapika.com/actors/influencer-finder)
- Run it in the browser: [apify.com/openclawai/influencer-finder](https://apify.com/openclawai/influencer-finder)
- Every input field: [input schema](https://apify.com/openclawai/influencer-finder/input-schema)

## Run the examples

Set up once from the repository root (see the [main README](../README.md#quick-start)), then:

```bash
./influencer-finder/curl.sh > output.json     # curl, synchronous
python influencer-finder/python/run.py        # Python, apify-client
node influencer-finder/node/run.mjs           # Node.js, apify-client
```

The Python and Node.js scripts print one line per creator and save every row to `output.json`.

## Input used in the examples

Micro influencers (5,000 to 100,000 followers) in one niche, on three platforms, keeping only creators with a published email:

```json
{
  "keywords": ["vegan recipes"],
  "platforms": ["tiktok", "instagram", "youtube"],
  "minFollowers": 5000,
  "maxFollowers": 100000,
  "onlyWithEmail": true,
  "maxCreators": 5
}
```

| Field | Meaning |
|---|---|
| `keywords` | Niches or topics to search, such as `skincare` or `fitness coach`. |
| `platforms` | Any of `tiktok`, `instagram`, `youtube`, `twitch`, `threads`, `bluesky`, `kick`, `pinterest`, `podcast`. |
| `minFollowers`, `maxFollowers` | Follower band: 1,000 to 10,000 for nano influencers, 5,000 to 100,000 for micro influencers. |
| `onlyWithEmail` | Keep (and pay for) only creators with a published email. |
| `maxCreators` | Maximum creators in the run. |

Other inputs: `profiles` (look up given handles or profile links instead of searching), `location`, `country`, `minEngagementRate`, `activeWithinDays`, `onlyVerifiedEmail`, `onlyBusiness`, `minScore`.

## Ask your AI agent

With the Datapika MCP server or skill installed (see the [main README](../README.md#use-it-from-your-ai-agent)), plain requests like these run this actor:

- "Find 30 micro influencers in skincare on TikTok and Instagram with emails."
- "List YouTubers who review budget travel gear, with their business emails."
- "Get the email of these TikTok creators: @handle1, @handle2."
- "Build an influencer list for a vegan snack brand: 5K–50K followers, engagement above 3%, US only."
- "Find UGC creators and nano influencers for a coffee brand, with contact emails."

## What it returns

One JSON object per creator. Main fields:

| Field | Description |
|---|---|
| `platform`, `handle`, `name`, `profile_url` | Where the creator was found |
| `followers`, `audience_size` | Followers and size band (nano, micro, mid, macro, mega) |
| `engagement_rate_pct`, `engagement_basis` | Engagement from recent posts and how it was measured |
| `avg_views`, `median_views`, `posts_per_week`, `last_post_at` | Recent activity |
| `sponsored_posts`, `brands_mentioned` | Brand deals seen in recent posts |
| `email`, `email_source`, `email_status` | Email the creator published, where it was found, and the mail-server check |
| `website`, `link_in_bio`, `instagram_url`, `tiktok_url`, `youtube_url` and more | Links and the same creator on other platforms |
| `lead_score`, `lead_grade` | 0–100 score for outreach |

[`sample-output.json`](sample-output.json) holds the first two rows of a real run of the Python example, made on 2026-12-02. Long text is shortened and email addresses are masked.

## Tips

- Email fill depends on the niche: creators who sell, coach or take brand deals publish contact details far more often than hobby accounts.
- Nothing is guessed: every email comes from a page the creator published, and each one gets a mail-server check.

Pricing is per creator delivered after your filters. See the [actor page](https://datapika.com/actors/influencer-finder) for current prices.
