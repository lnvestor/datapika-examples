#!/usr/bin/env bash
# Influencer Finder: find influencers by niche on TikTok, Instagram, YouTube and 6 more platforms, with the emails they publish.
#
# One synchronous request: starts a run, waits for it (up to 300 seconds)
# and returns the dataset rows as JSON.
#
# Usage:
#   export APIFY_TOKEN=<your Apify API token>
#   ./curl.sh > output.json
#
# Docs: https://datapika.com/actors/influencer-finder
# Input fields: https://apify.com/openclawai/influencer-finder/input-schema
set -euo pipefail

: "${APIFY_TOKEN:?Set the APIFY_TOKEN environment variable first.}"

curl --silent --show-error --fail-with-body -X POST \
  "https://api.apify.com/v2/acts/openclawai~influencer-finder/run-sync-get-dataset-items?format=json" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  --data-binary @- <<'JSON'
{
    "keywords": ["vegan recipes"],
    "platforms": ["tiktok", "instagram", "youtube"],
    "minFollowers": 5000,
    "maxFollowers": 100000,
    "onlyWithEmail": true,
    "maxCreators": 5
}
JSON
