Below is our updated description of the data schemas.  All references to user log-ins have been removed from the main design; a brief note about optional per-user storage appears at the end.

---

## 1 · Relational schema (ER view)

```text
┌───────────────┐     1       ┌───────────────┐
│   DESTINATION │────────────▶│    AIRPORT    │
└───────────────┘             └───────────────┘
      ▲ 1                               ▲ 1
      │                                 │
      │ n                               │ n
┌───────────────┐     n       ┌────────────────┐
│  FLIGHT_OFFER │────────────▶│   CARRIER      │
└───────────────┘             └────────────────┘

┌───────────────┐     n       ┌───────────────┐
│     EVENT     │────────────▶│     VENUE     │
└───────────────┘             └───────────────┘
      ▲                                     
      │  n                                   
      │                                      
┌───────────────┐                           
│ SEARCH_RESULT │                           
└───────────────┘                           
```

| Table | Primary key | Main columns |
|-------|-------------|--------------|
| **DESTINATION** | `dest_id` (IATA code) | city_name, country, lat, lon |
| **AIRPORT** | `iata_code` | name, `dest_id` (FK), timezone |
| **CARRIER** | `carrier_code` | airline_name |
| **FLIGHT_OFFER** | `offer_id` | origin_iata, dest_iata, price_total, currency, depart_date, return_date, carrier_code (FK), fetched_at, ttl_expiry |
| **VENUE** | `venue_id` | name, city, country, lat, lon |
| **EVENT** | `event_id` (Ticketmaster) | venue_id (FK), dest_id (FK), event_name, category, start_time, end_time, min_price, currency, fetched_at, ttl_expiry |
| **SEARCH_RESULT** | (`session_id`, `dest_id`) | flight_offer_id (FK), event_score, total_score, returned_at |

---

## 2 · DynamoDB design

| Table | PK / SK pattern | Purpose (plus GSIs) |
|-------|-----------------|----------------------|
| **OffersEvents** | **PK** `DEST#<iata>`<br>**SK** `TYPE#<Flight\|Event>#<ISO-date>` | One read fetches every fresh flight and event for a destination. TTL handles expiry.<br>GSI-1 for cheapest fares (`TYPE#Flight` / `price_total`).<br>GSI-2 for upcoming events (`TYPE#Event` / `start_time`). |
| **SearchCache** | **PK** `SESSION#<uuid>`<br>**SK** `DEST#<iata>` | Stores the ranked list that the aggregation Lambda returns; TTL ≈ 30 min so page reloads stay free. |

(If heavy analytics become necessary, we can export DynamoDB to S3 via Glue and query with Athena or QuickSight.)

---

## 3 · Source payload → column mapping

| Amadeus JSON field | Column / attribute |
|--------------------|--------------------|
| `price.total` | `price_total` |
| `price.currency` | `currency` |
| `itineraries[0].segments[0].departure.iataCode` | `origin_iata` |
| `itineraries[0].segments[-1].arrival.iataCode` | `dest_iata` |
| `validatingAirlineCodes[0]` | `carrier_code` |
| `id` | `offer_id` |
| Derived in code | `depart_date`, `return_date`, `fetched_at` |

| Ticketmaster JSON field | Column / attribute |
|-------------------------|---------------------|
| `id` | `event_id` |
| `name` | `event_name` |
| `classifications[0].segment.name` | `category` |
| `dates.start.dateTime` | `start_time` |
| `dates.end.dateTime` (if present) | `end_time` |
| `priceRanges[0].min` / `max` | `min_price` / (optionally `max_price`) |
| `currency` | `currency` |
| `embedded.venues[0].id` | `venue_id` |
| `embedded.venues[0].city.name` | joins to DESTINATION.city_name |

---

### Why this structure works for us

* Flight and event records expire independently, so our Lambdas never serve stale data.  
* A single partition read in DynamoDB gives us everything about, for example, **BCN** in one go.  
* The relational model supports BI queries such as “average flight price versus event density.”  
* Glue ETL can upsert by primary key and refresh TTL on each ingest—no complex merge logic.

---

### Next steps

1. Choose the primary store (DynamoDB for speed, RDS if complex joins dominate).  
2. Implement the *cache-then-fetch* pattern in both micro-services, driven by TTL.  
3. Write SEARCH_RESULT rows only after the ranking Lambda returns, keeping the hot path slim.

---

#### Optional per-user extension

If we decide to personalise results and support log-in, we can:

* Add a **USER** table (or DynamoDB `UserProfile` table) keyed by Cognito `sub`.  
* Add `user_id` as an FK in SEARCH_RESULT to track each user’s history and preferences.  
* Keep authentication logic (Cognito) in a separate module so the core schemas above remain valid for a public, no-login version.