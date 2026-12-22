"""Compare the price of the same hotels on two nights.

python compare_dates.py Sydney 2027-01-14 2026-12-31

The first date is the normal night, the second one is the night you want to check.
Both dates must be in the future. This starts two runs, one per date.
"""

import os
import statistics
import sys
from datetime import date, timedelta
from decimal import Decimal

from apify_client import ApifyClient

MAX_ITEMS = 50  # per date; more hotels give more matches and cost more


def get_hotels(client, city, check_in):
    """Return the hotels that have a price for one night, by property ID."""
    run_input = {
        "search": city,
        "checkIn": check_in.isoformat(),
        "checkOut": (check_in + timedelta(days=1)).isoformat(),
        "starRating": ["4", "5"],
        "propertyTypes": ["hotel"],
        "currency": "USD",
        "maxItems": MAX_ITEMS,
    }
    # max_total_charge_usd stops the run before it can cost more than this.
    run = client.actor("knagymate/fast-agoda-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))
    items = client.dataset(run.default_dataset_id).iterate_items()
    return {item["propertyId"]: item for item in items if item["pricePerRoomPerNight"]}


city = sys.argv[1]
normal_date, checked_date = (date.fromisoformat(value) for value in sys.argv[2:4])
client = ApifyClient(os.environ["APIFY_TOKEN"])
normal = get_hotels(client, city, normal_date)
checked = get_hotels(client, city, checked_date)

rows = []
for property_id in normal.keys() & checked.keys():
    before = normal[property_id]["pricePerRoomPerNight"]
    after = checked[property_id]["pricePerRoomPerNight"]
    rows.append((after / before, before, after, normal[property_id]["name"]))

if not rows:
    sys.exit("No hotel has a price on both dates. Raise MAX_ITEMS or try other dates.")

print(f"{'Change':>6} {normal_date} {checked_date}  Hotel")
for ratio, before, after, name in sorted(rows, reverse=True):
    print(f"{ratio:5.1f}x {before:10.0f} {after:10.0f}  {name}")

median = statistics.median(row[0] for row in rows)
print(f"\n{len(rows)} hotels have a price on both dates. Typical (median) change: {median:.1f}x")
