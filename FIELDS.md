# Output fields of the Agoda Hotel Scraper

Generated from the dataset schema of the Actor. `a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.
Fields marked **personal** can identify a person, so they have no example here. Leave them out of your export if you don't need them.

| Field | Type | Description | Example |
|---|---|---|---|
| `propertyId` | integer | Property ID | `37171151` |
| `name` | string | Name | `Moxy Brooklyn Williamsburg` |
| `url` | string | URL | `https://www.agoda.com/moxy-brooklyn-williamsburg/hotel/new-y…` |
| `propertyType` | string | Property Type | `Hotel` |
| `image` | string | Image | `https://q-xx.bstatic.com/xdata/images/hotel/max500/554228505…` |
| `images` | array | Images | `https://q-xx.bstatic.com/xdata/images/hotel/max500/554228505…` |
| `address` | object | Address |  |
| `address.country` | string | Country | `United States` |
| `address.city` | string | City | `New York (NY)` |
| `address.area` | string | Area | `Brooklyn` |
| `location` | object | Location |  |
| `location.latitude` | number | Latitude | `40.711631774902344` |
| `location.longitude` | number | Longitude | `-73.96277618408203` |
| `distanceFromCityCenterKm` | number | Distance From City Center (km) | `2.75` |
| `rating` | number | Rating | `4` |
| `reviewCount` | integer | Review Count | `1840` |
| `reviewScore` | number | Review Score | `8.2` |
| `reviewSubScores` | object | Review Sub-scores |  |
| `reviewSubScores.cleanliness` | number | Cleanliness | `9.3` |
| `reviewSubScores.facilities` | number | Facilities | `8.8` |
| `reviewSubScores.location` | number | Location | `8.9` |
| `reviewSubScores.staff` | number | Staff | `9.3` |
| `reviewSubScores.valueForMoney` | number | Value For Money | `8.1` |
| `pricePerRoomPerNight` | number | Price Per Room Per Night | `378.37` |
| `pricePerBook` | number | Price Per Book | `378.37` |
| `originalPricePerRoomPerNight` | number | Original Price Per Room Per Night | `168.41` |
| `originalPricePerBook` | number | Original Price Per Book | `168.41` |
| `discountPercent` | number | Discount % | `27` |
| `priceCurrency` | string | Price Currency | `USD` |
| `priceCancellationPolicy` | string | Price Cancellation Policy | `NonRefundable` |
| `freeCancellation` | boolean | Free Cancellation | `true` |
| `freeCancellationUntil` | string | Free Cancellation Until | `2026-12-04` |
| `payLater` | boolean | Pay Later | `true` |
| `payAtHotel` | boolean | Pay At Hotel | `false` |
| `isSoldOut` | boolean | Sold Out | `false` |
| `checkIn` | string | Check-in | `2026-12-06` |
| `checkOut` | string | Check-out | `2026-12-07` |
| `nights` | integer | Nights | `1` |
| `rooms` | integer | Rooms | `1` |
| `adults` | integer | Adults | `2` |
| `children` | integer | Children | `0` |
| `scrapedAt` | string | Scraped At | `2026-11-29T09:51:46Z` |
