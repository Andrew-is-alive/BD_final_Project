# VolleyScout

VolleyScout is a prototype volleyball-court discovery and reservation-information web app for a Big Data Systems final project. It collects scattered court information from compliant sources, normalizes it into one court database, and delivers a player-facing web interface for finding nearby courts, checking availability clues, and starting a reservation request.

## Demo

Open `index.html` in a browser. The demo is fully static and uses `data/courts.js`, so no server is required.

## Repository Contents

- `index.html`, `styles.css`, `app.js` - player-facing web prototype.
- `data/courts.js` - sample normalized court records used by the demo.
- `ingestion/google_places_connector.py` - Google Places API connector template.
- `ingestion/facebook_pages_connector.py` - Meta Facebook Pages API connector template.
- `ingestion/public_page_agent.py` - respectful public-page crawler template for school/city reservation pages.
- `scripts/build_court_dataset.py` - normalizes raw source records into the app schema.
- `docs/architecture.md` - technical architecture and data model summary.
- `outputs/BDA_Final_Project_Report.pdf` - generated project report.

## Running the Data Pipeline

The demo uses sample records, but the intended production pipeline is:

1. Discover candidate courts with official APIs, school/city pages, and user submissions.
2. Extract court facts such as address, surface, reservation method, hours, price, contact, and evidence URL.
3. Normalize and deduplicate records by geohash, name similarity, and source confidence.
4. Save verified records to the operational database.
5. Publish public fields to the web app and reservation workflow.

To rebuild the sample dataset:

```bash
python3 scripts/build_court_dataset.py
```

## Compliance Notes

The project avoids unauthorized scraping of Google Maps and Facebook. Google Maps data should be accessed through Google Maps Platform APIs and displayed/cached only as permitted by the applicable terms. Facebook Page content should be accessed through Meta's official Pages API or with direct venue permission. Public school/city pages should be fetched only when allowed by robots.txt and site terms, with rate limiting and source attribution.

## Deployment

Because the app is static, it can be deployed to GitHub Pages, Vercel, Netlify, or any static host. Add the deployed URL and final GitHub URL to the first page of the report before submission.
