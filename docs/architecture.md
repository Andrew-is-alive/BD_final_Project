# VolleyScout Architecture

## Product Flow

Player searches for a region, court type, open time, and reservation need. VolleyScout ranks matching courts by verified availability, source confidence, and convenience. If a venue accepts partner bookings, the user can submit a reservation request and VolleyScout records a referral fee.

## Data Sources

- Google Places API: candidate place discovery, address, opening hours, rating, website, phone.
- Meta Facebook Pages API: venue page posts, reservation announcements, comments on owned or permissioned page content.
- School/city reservation pages: court schedules, form links, rental rules, phone/email contact.
- User submissions: missing courts, corrected hours, photos, reviews, and reservation success reports.
- Partner venue feeds: authoritative slot inventory and booking confirmation status.

## Storage

- Object storage: immutable raw HTML/API JSON snapshots with source, timestamp, and fetch policy.
- PostgreSQL + PostGIS: canonical court records, geospatial search, reservation metadata.
- Elasticsearch/OpenSearch: text search over venue names, neighborhoods, rules, and comments.
- Redis: hot search cache, rate-limit counters, reservation holds.

## Processing

1. Ingestion jobs place fetch tasks into Kafka or a managed queue.
2. Workers fetch API responses or allowed pages under rate limits.
3. Extraction agents identify court facts and attach evidence snippets.
4. Deduplication merges records using coordinates, source IDs, names, and addresses.
5. Confidence scoring flags uncertain records for manual or crowd verification.
6. Public API serves only verified, licensed, and privacy-safe fields.

## Monetization

- Free user tier supported by ads.
- Premium user tier removes ads and adds personalized verified notes, watchlists, and notification alerts.
- Reservation referral fee, such as 3 percent, for partner courts booked through VolleyScout.
- Venue dashboard subscription for facilities that want analytics and booking conversion.
