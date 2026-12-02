"""Influencer Finder: find influencers by niche on TikTok, Instagram, YouTube and 6 more platforms, with the emails they publish.

Usage (from the repository root):
    pip install -r requirements.txt
    export APIFY_TOKEN=<your Apify API token>
    python influencer-finder/python/run.py

Docs: https://datapika.com/actors/influencer-finder
"""

import json
import os
import sys

from apify_client import ApifyClient

ACTOR_ID = "openclawai/influencer-finder"

# Input fields: https://apify.com/openclawai/influencer-finder/input-schema
run_input = {
    "keywords": ["vegan recipes"],
    "platforms": ["tiktok", "instagram", "youtube"],
    "minFollowers": 5000,
    "maxFollowers": 100000,
    "onlyWithEmail": True,
    "maxCreators": 5,
}


def summarize(item: dict) -> str:
    return (f"{item.get('platform')} | @{item.get('handle')} | {item.get('followers')} followers | "
            f"engagement {item.get('engagement_rate_pct')}% | email {item.get('email') or '-'}")


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set the APIFY_TOKEN environment variable first.")

    client = ApifyClient(token)

    # Start the run and wait for it to finish. The run log streams to the console.
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    if run is None:
        sys.exit("The run could not be found.")

    status = getattr(run.status, "value", run.status)
    print(f"Run {run.id} finished with status {status}")
    if status != "SUCCEEDED":
        sys.exit(f"See the log: https://console.apify.com/actors/runs/{run.id}")

    items = client.dataset(run.default_dataset_id).list_items().items
    print(f"{len(items)} rows")
    for item in items:
        print(" ", summarize(item))

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
    print("Saved every row to output.json")


if __name__ == "__main__":
    main()
