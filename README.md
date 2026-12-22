# Agoda Hotel Prices: Python & JavaScript examples

Download hotel prices, discounts and availability on Agoda for any city and travel dates as JSON, CSV or Excel.

These examples use the [Agoda Hotel Scraper](https://apify.com/knagymate/fast-agoda-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Agoda.

## What you get

- Price per room per night and for the whole stay, taxes and fees included
- Original price and discount
- Free cancellation and its deadline, pay later and pay at hotel flags, sold-out flag
- Star rating, guest score, number of reviews and sub-scores for cleanliness, facilities, location, staff and value
- Property type, city, area, coordinates and distance from the city center
- Photo links

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 60 real rows.

## Who it is for

- **Hotels and revenue managers:** follow competitor rates for the dates that matter to you
- **Travel agencies and travel apps:** fill comparison pages and deal lists with current prices
- **Market research:** measure average daily rate and supply by city or district
- **Short-term rental hosts:** compare your price with apartments and homes nearby

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "search": "Bangkok",
    "maxItems": 50
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/fast-agoda-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("name"), item.get("pricePerRoomPerNight"), item.get("reviewScore"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  search: "Bangkok",
  maxItems: 50
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/fast-agoda-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.name, item.pricePerRoomPerNight, item.reviewScore);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

### Compare two dates

A discount badge doesn't tell you if a night is cheap. The price of the same hotel on another night does:

```bash
python compare_dates.py Sydney 2027-01-14 2026-12-31
```

[compare_dates.py](examples/compare_dates.py) runs the Actor once per date, matches the hotels on `propertyId` and prints how much each price changes. Both dates must be in the future. Two runs of 50 hotels cost about $0.40 on the Free plan. Only hotels that are in both results can be compared, so expect fewer than 50 matches; raise `MAX_ITEMS` in the script for a more reliable result.

## What it costs

You pay per result plus a small start fee. ~1,000 properties ≈ $4.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 properties | $0.20 | $0.07 |
| 1,000 properties | $4.00 | $1.50 |
| 10,000 properties | $40.00 | $15.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/fast-agoda-scraper) always shows the current ones. The examples stop at 50 properties, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. Change the travel dates if they are in the past.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Track competitor rates | Prices of a district for fixed dates. Run it on a schedule to see how rates move. | [competitor-rates.json](examples/competitor-rates.json) | [Run it](https://apify.com/knagymate/fast-agoda-scraper) |
| Find the cheapest hotels | Lowest prices first, up to 100 euros a night and with a guest score of at least 7. | [cheapest-hotels.json](examples/cheapest-hotels.json) | [Run it](https://apify.com/knagymate/fast-agoda-scraper) |
| Measure the upscale market | Only 4 and 5 star properties, for average rate and discount levels. | [upscale-market.json](examples/upscale-market.json) | [Run it](https://apify.com/knagymate/fast-agoda-scraper) |
| Benchmark a short-term rental | Apartments and homes for four guests and a weekend stay. | [rental-benchmark.json](examples/rental-benchmark.json) | [Run it](https://apify.com/knagymate/fast-agoda-scraper) |
| List the best rated places | Only properties with a guest score of 9 or higher. | [best-rated.json](examples/best-rated.json) | [Run it](https://apify.com/knagymate/fast-agoda-scraper) |

## Example analysis: New Year's Eve prices

I compared the December 31 price of 2,720 hotels in ten cities with their own mid-January price. The typical 4 or 5 star hotel in Sydney went from $141 to $548.

- **Article:** [The same Sydney hotels: $141 in January, $548 on New Year's Eve](https://dev.to/knagymate/the-same-sydney-hotels-141-in-january-548-on-new-years-eve-1400)
- **Dataset:** free on [Kaggle](https://www.kaggle.com/datasets/mtkovcsnagy/new-years-eve-hotel-prices-in-10-cities-agoda) and [Hugging Face](https://huggingface.co/datasets/knagymate/new-years-eve-hotel-prices), without hotel names

## FAQ

**What are the limits?** One destination per run, at least 10 properties. The Actor returns 100 properties by default; `maxItems` changes that.

**Which dates are used if I leave them empty?** A one-night stay seven days from the day of the run.

**Which currencies and languages are covered?** 53 currencies. `language` changes the country, city and area names; type the destination in English.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Agoda and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [Agoda Reviews Scraper](https://apify.com/knagymate/fast-agoda-reviews-scraper): guest reviews of Agoda hotels and apartments, with ratings, room type, length of stay and reviewer country.
- [Trip.com & Ctrip Reviews Scraper](https://apify.com/knagymate/trip-com-reviews-scraper): hotel reviews from Trip.com and Ctrip (携程), with original and translated text and sub-ratings.
- [Traveloka Reviews Scraper](https://apify.com/knagymate/traveloka-reviews-scraper): hotel and activity reviews from Traveloka, with original and translated text and business replies.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
