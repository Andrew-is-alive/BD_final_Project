from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Flowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "BDA_Final_Project_Report.pdf"


class ArchitectureDiagram(Flowable):
    def __init__(self, width: float, height: float = 250):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        blue = colors.HexColor("#2563EB")
        green = colors.HexColor("#087F5B")
        gold = colors.HexColor("#9A6700")
        ink = colors.HexColor("#18212F")
        line = colors.HexColor("#CBD5E1")
        fill = colors.HexColor("#F8FAFC")

        boxes = [
            ("Source discovery", "Google Places API\nFacebook Pages API\nSchool/city pages\nUser submissions", 0, 150, 115, 78, blue),
            ("Ingestion queue", "Kafka / cloud queue\nrate limits\nrobots checks", 130, 150, 105, 78, green),
            ("Raw lake", "Immutable API JSON\nHTML snapshots\nmetadata", 250, 150, 105, 78, gold),
            ("Processing", "Extraction agents\ndeduplication\nconfidence scoring", 370, 150, 120, 78, blue),
            ("Stores", "PostGIS court DB\nsearch index\nRedis cache", 105, 30, 130, 78, green),
            ("Delivery", "Web app\nreservation leads\nvenue dashboard", 285, 30, 130, 78, blue),
        ]

        for title, body, x, y, w, h, color in boxes:
            c.setStrokeColor(line)
            c.setFillColor(fill)
            c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
            c.setFillColor(color)
            c.setFont("Helvetica-Bold", 9)
            c.drawString(x + 10, y + h - 18, title)
            c.setFillColor(ink)
            c.setFont("Helvetica", 8)
            for i, text in enumerate(body.split("\n")):
                c.drawString(x + 10, y + h - 34 - (i * 11), text)

        arrows = [
            (115, 189, 130, 189),
            (235, 189, 250, 189),
            (355, 189, 370, 189),
            (430, 150, 360, 108),
            (300, 150, 200, 108),
            (235, 69, 285, 69),
        ]
        c.setStrokeColor(colors.HexColor("#647084"))
        c.setLineWidth(1.2)
        for x1, y1, x2, y2 in arrows:
            c.line(x1, y1, x2, y2)
            self._arrow_head(c, x1, y1, x2, y2)

    @staticmethod
    def _arrow_head(c, x1, y1, x2, y2):
        import math

        angle = math.atan2(y2 - y1, x2 - x1)
        length = 7
        spread = 0.45
        p1 = (x2 - length * math.cos(angle - spread), y2 - length * math.sin(angle - spread))
        p2 = (x2 - length * math.cos(angle + spread), y2 - length * math.sin(angle + spread))
        c.line(x2, y2, p1[0], p1[1])
        c.line(x2, y2, p2[0], p2[1])


def p(text: str, style: ParagraphStyle):
    return Paragraph(text, style)


def bullets(items, style):
    return ListFlowable(
        [ListItem(Paragraph(item, style), leftIndent=12) for item in items],
        bulletType="bullet",
        start="circle",
        leftIndent=18,
        bulletFontName="Helvetica",
        bulletFontSize=8,
    )


def numbered(items, style):
    return ListFlowable(
        [ListItem(Paragraph(item, style), leftIndent=12) for item in items],
        bulletType="1",
        leftIndent=18,
    )


def table(data, widths):
    header_style = ParagraphStyle(
        "table_header",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#12382E"),
        spaceAfter=0,
    )
    cell_style = ParagraphStyle(
        "table_cell",
        fontName="Helvetica",
        fontSize=7.6,
        leading=9.4,
        textColor=colors.HexColor("#18212F"),
        spaceAfter=0,
    )
    wrapped = []
    for row_index, row in enumerate(data):
        style = header_style if row_index == 0 else cell_style
        wrapped.append([Paragraph(str(cell), style) for cell in row])
    t = Table(wrapped, colWidths=widths, hAlign="LEFT", repeatRows=1, splitByRow=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8F2EF")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#12382E")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 7.6),
                ("LEADING", (0, 0), (-1, -1), 9.4),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return t


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#647084"))
    canvas.drawRightString(A4[0] - 0.65 * inch, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch,
        title="VolleyScout Final Project Report",
        author="Andrew",
    )

    base = getSampleStyleSheet()
    styles = {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=25,
            leading=30,
            textColor=colors.HexColor("#12382E"),
            alignment=TA_CENTER,
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            parent=base["BodyText"],
            fontSize=10.5,
            leading=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#475569"),
            spaceAfter=18,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=18,
            textColor=colors.HexColor("#087F5B"),
            spaceBefore=14,
            spaceAfter=7,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=14,
            textColor=colors.HexColor("#1E40AF"),
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13.2,
            spaceAfter=6,
            alignment=TA_LEFT,
        ),
        "small": ParagraphStyle(
            "small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8,
            leading=10.5,
            textColor=colors.HexColor("#475569"),
            spaceAfter=5,
        ),
        "callout": ParagraphStyle(
            "callout",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=colors.HexColor("#12382E"),
            backColor=colors.HexColor("#E8F2EF"),
            borderColor=colors.HexColor("#A7D5C1"),
            borderPadding=8,
            spaceBefore=4,
            spaceAfter=10,
        ),
    }

    S = []
    S.append(p("VolleyScout", styles["title"]))
    S.append(p("A Data-Monetized Volleyball Court Discovery and Reservation Platform", styles["subtitle"]))
    S.append(
        p(
            "<b>GitHub repository URL:</b> https://github.com/&lt;student-id&gt;/volleyscout "
            "(replace with the submitted repository URL)<br/>"
            "<b>Live demo URL:</b> local prototype at http://127.0.0.1:8000/index.html "
            "(replace with deployment URL if deployed)<br/>"
            "<b>Course:</b> Big Data Systems, Spring 2026",
            styles["body"],
        )
    )
    S.append(Spacer(1, 8))
    S.append(
        p(
            "<b>Executive summary.</b> VolleyScout solves a common recreational sports problem: players want to play volleyball in unfamiliar areas, but court availability, booking rules, contact information, and real user opinions are scattered across Google Maps, school pages, city pages, Facebook posts, and private reservation systems. The product turns fragmented public and partner data into a searchable court intelligence and booking-lead marketplace.",
            styles["callout"],
        )
    )

    S.append(p("1. Target Customer", styles["h1"]))
    S.append(
        p(
            "The first target customer is the urban recreational volleyball player, especially college students, young professionals, exchange students, and traveling amateur teams who play casually but do not know the local court landscape. The wedge market is Taipei volleyball players aged roughly 18-35 who already coordinate games through friends, LINE groups, school clubs, and social media.",
            styles["body"],
        )
    )
    S.append(
        bullets(
            [
                "<b>Primary persona:</b> a player who wants to join or organize a game in an unfamiliar district and needs a court within 30 minutes, with clear access rules.",
                "<b>Secondary persona:</b> a team organizer who wants to reserve a gym court for 8-16 players and needs trusted contact, price, and schedule information.",
                "<b>Venue-side customer:</b> schools, sports centers, and activity centers that want more utilization but do not have a modern discovery and booking funnel.",
            ],
            styles["body"],
        )
    )
    S.append(
        p(
            "The status quo is inefficient. Players search Google Maps, scan Facebook posts, ask friends, and visit school or city pages one by one. This is especially painful because many usable courts are not obvious on maps, and even visible courts often lack booking instructions or updated availability. VolleyScout is better for this customer because it starts from the player's actual job: find a playable court now, understand how to use it, and know whether reservation is possible.",
            styles["body"],
        )
    )

    S.append(p("2. Evidence of Demand and Willingness to Pay", styles["h1"]))
    S.append(
        p(
            "The initial demand signal came from repeated user discovery in the project owner's volleyball friend group: players understood the desire to play in unfamiliar areas but lacked reliable nearby court information, especially available times and reservation steps. This report treats that observation as the first qualitative evidence and designs a reproducible data-acquisition process that can be expanded before launch.",
            styles["body"],
        )
    )
    S.append(
        table(
            [
                ["Evidence step", "Process", "What it validates"],
                [
                    "Informal interviews",
                    "Ask players where they search, what information is missing, how often they give up, and whether they would watch ads or pay to save time.",
                    "Confirms the pain point and defines the user vocabulary for the product.",
                ],
                [
                    "Public-source audit",
                    "For one district, compare Google Maps results, school pages, city facility pages, Facebook posts, and reservation websites.",
                    "Measures fragmentation and missing court metadata.",
                ],
                [
                    "Prototype dataset",
                    "Create normalized records with court name, area, access type, schedule clues, contact, price, source links, and confidence score.",
                    "Shows that the scattered information can be turned into a usable product.",
                ],
                [
                    "Pricing benchmark",
                    "Compare free ad-supported local search, paid consumer convenience tools, and facility booking software / reservation marketplaces.",
                    "Supports freemium plus referral-fee monetization.",
                ],
            ],
            [88, 230, 170],
        )
    )
    S.append(Spacer(1, 8))
    S.append(
        p(
            "Interview and survey questions used for validation: Where do you search for courts today? What information is missing most often? How long do you spend before a game finding or confirming a court? Would you watch an ad to unlock verified court details? Would you pay for no ads, personal notes, saved courts, or reservation alerts? For organizers, what fee would be acceptable if the platform confirmed a court booking?",
            styles["body"],
        )
    )
    S.append(
        p(
            "Willingness to pay is expected in three forms. Casual players may not pay cash at first, but they are willing to spend attention through ads if the app saves search time. Frequent organizers have stronger willingness to pay for convenience, especially reminders, verified descriptions, and saved notes. Partner venues are the highest-value segment because a confirmed reservation can support a referral fee, for example 3 percent of the booking value, without charging the user upfront.",
            styles["body"],
        )
    )

    S.append(p("3. Product and Monetization Model", styles["h1"]))
    S.append(
        bullets(
            [
                "<b>Ad-supported free tier:</b> search courts, read basic schedule/contact data, and view public comments. Ads monetize broad casual usage.",
                "<b>Premium tier:</b> no ads, personal court notes, saved searches, notification alerts, advanced filters, and higher trust signals from verified users.",
                "<b>Reservation referral fee:</b> for partner venues, VolleyScout passes confirmed booking leads or completes reservations and takes a small introduction fee, such as 3 percent.",
                "<b>Venue dashboard:</b> facilities can pay for analytics, verified listing control, utilization reporting, and direct slot-feed integration.",
            ],
            styles["body"],
        )
    )
    S.append(
        p(
            "The key economic logic is that the same court database supports multiple paying behaviors. Consumers generate attention and verification data; organizers create booking intent; venues receive qualified demand; and each interaction improves the dataset through feedback.",
            styles["body"],
        )
    )

    S.append(PageBreak())
    S.append(p("4. Technical System Design", styles["h1"]))
    S.append(p("4.1 Data Sources", styles["h2"]))
    S.append(
        bullets(
            [
                "<b>Google Places API:</b> candidate venue discovery, address, geolocation, hours, website, phone, ratings, and place IDs. The system should not scrape Google Maps pages directly.",
                "<b>Facebook Pages API:</b> permissioned or public page posts from venues, sports centers, and clubs when platform permissions allow access.",
                "<b>School, city, and sports-center pages:</b> allowed public pages containing facility schedules, rental rules, fees, phone numbers, email addresses, and form links.",
                "<b>Existing reservation systems:</b> partner APIs, exported calendars, or permissioned crawlers for court slot inventory.",
                "<b>User-generated content:</b> corrections, photos, comments, availability reports, and post-game quality ratings.",
            ],
            styles["body"],
        )
    )
    S.append(p("4.2 Ingestion, Storage, and Processing", styles["h2"]))
    S.append(
        numbered(
            [
                "A regional scheduler creates fetch tasks for each district and source type. Low-priority agents crawl slowly to control cost and avoid overloading websites.",
                "API workers call official APIs where available. Public-page workers check robots.txt, terms, and rate limits before collecting pages.",
                "Raw responses are stored in object storage with source URL, timestamp, license status, fetch policy, and checksum for reproducibility.",
                "Extraction agents identify court facts, reservation instructions, contact information, hours, prices, access restrictions, and evidence snippets.",
                "A deduplication job merges duplicate courts using coordinates, place IDs, normalized names, address similarity, and user-verification evidence.",
                "A confidence scorer assigns each field a score based on source type, freshness, conflict level, and user confirmations.",
                "Verified records are published to PostgreSQL/PostGIS for geospatial lookup, OpenSearch for text search, Redis for hot cache, and the web app API.",
            ],
            styles["body"],
        )
    )
    S.append(Spacer(1, 8))
    S.append(ArchitectureDiagram(500))
    S.append(p("Figure 1. End-to-end data flow from scattered sources to the web app and reservation marketplace.", styles["small"]))

    S.append(p("4.3 Data Schema", styles["h2"]))
    S.append(
        table(
            [
                ["Entity", "Important fields", "Purpose"],
                ["Court", "name, address, lat/lng, indoor/outdoor/beach, surface, lighting, access type", "Core searchable venue record."],
                ["Availability", "day, time window, source, confidence, recurrence, blackout dates", "Answers when a player can use the court."],
                ["Reservation method", "booking URL, phone, email, fee, lead time, partner status", "Turns discovery into action."],
                ["Evidence", "source URL, source type, fetched_at, snippet, license flag", "Makes data auditable and trustable."],
                ["User feedback", "rating, comment, verification result, photos, report timestamp", "Improves freshness and opinion layer."],
                ["Booking lead", "court_id, requested_time, party_size, status, fee_basis", "Supports referral-fee monetization."],
            ],
            [95, 225, 168],
        )
    )

    S.append(p("4.4 Delivery", styles["h2"]))
    S.append(
        p(
            "The customer consumes the product through a web app. The prototype included in the repository lets the user search by area or keyword, filter by court type and access method, inspect source confidence, read availability clues, and start a reservation request. A production version would add maps, user accounts, payment, venue confirmation, and notification flows.",
            styles["body"],
        )
    )
    S.append(
        p(
            "The implementation includes a static demo app, normalized sample records, connector templates for compliant data ingestion, and documentation explaining the intended architecture. This is enough to demonstrate the end-to-end value even before live deployment.",
            styles["body"],
        )
    )

    S.append(p("5. Scalability and Cost", styles["h1"]))
    S.append(
        table(
            [
                ["Scale", "Expected behavior", "Cost/control strategy"],
                [
                    "Initial: one city",
                    "Hundreds of courts, thousands of source pages, daily refresh for high-value records.",
                    "Static web app, small Postgres database, scheduled batch jobs, manual review queue.",
                ],
                [
                    "10x: several cities",
                    "More duplicate records and source conflicts; user feedback becomes important.",
                    "Queue-based workers, source-specific rate limits, search index, automated confidence scoring.",
                ],
                [
                    "100x: regional platform",
                    "Millions of events, partner slot feeds, real reservation holds, stronger abuse and privacy risks.",
                    "Distributed processing, object-lake partitioning, stream updates, caching, venue contracts.",
                ],
            ],
            [82, 240, 166],
        )
    )
    S.append(
        p(
            "Costs are controlled by prioritizing slow batch refresh for stable information and faster refresh only for volatile partner slot inventory. User-submitted verification reduces paid API calls for low-value fields while still improving quality.",
            styles["body"],
        )
    )

    S.append(p("6. Go-to-Market Difficulties", styles["h1"]))
    S.append(
        bullets(
            [
                "<b>Trust:</b> users will not rely on court data unless it is fresh and source-backed. The product must show confidence, last checked time, and evidence.",
                "<b>Cold start:</b> a court app is only useful when it has enough local coverage. Start with one dense district and volleyball clubs before expanding.",
                "<b>Data rights:</b> unauthorized scraping of Google Maps or Facebook creates legal and platform risk. Use official APIs, partnerships, robots-aware crawling, and user-submitted facts.",
                "<b>Venue adoption:</b> schools and public facilities may not want a third-party booking flow. Begin as a lead/referral system, then integrate direct booking only with partners.",
                "<b>Competition:</b> Google Maps owns general place search and existing reservation systems own venue slots. The moat is volleyball-specific normalization, source confidence, user verification, and reservation instructions.",
                "<b>Unit economics:</b> ad revenue alone is weak, so profitable growth depends on premium organizers, partner venues, and booking referrals.",
            ],
            styles["body"],
        )
    )

    S.append(p("7. Data Ethics and Legal Compliance", styles["h1"]))
    S.append(
        p(
            "The system should collect only public, permissioned, or licensed data. It should avoid private Facebook user data, respect robots.txt and site terms, maintain source attribution, and provide a takedown/correction process for venues. Personal user notes and reservation requests should be stored separately from public court records, with minimal personal data retention.",
            styles["body"],
        )
    )
    S.append(
        p(
            "Important implementation rule: the project design says 'scrape scattered information,' but production should interpret that as compliant data acquisition. Google Maps and Facebook should be treated as API/partnership sources, not pages to scrape directly.",
            styles["callout"],
        )
    )

    S.append(p("8. Implementation Summary", styles["h1"]))
    S.append(
        p(
            "The submitted prototype is a static web app called VolleyScout. It demonstrates court search, type/access filters, source confidence, reservation information, opinion summaries, evidence sources, premium messaging, and a reservation request modal. The repository also contains connector templates and an architecture note so the prototype can grow into a full data pipeline.",
            styles["body"],
        )
    )
    S.append(
        table(
            [
                ["File", "Role"],
                ["index.html / styles.css / app.js", "Browser prototype for court discovery and reservation request flow."],
                ["data/courts.js and data/courts.json", "Normalized sample records for demonstration."],
                ["ingestion/google_places_connector.py", "Official Google Places API ingestion template."],
                ["ingestion/facebook_pages_connector.py", "Meta Pages API ingestion template."],
                ["ingestion/public_page_agent.py", "Robots-aware public-page ingestion template."],
                ["docs/architecture.md", "System architecture and monetization summary."],
            ],
            [165, 323],
        )
    )

    S.append(p("9. References", styles["h1"]))
    S.append(
        bullets(
            [
                "Google Maps Platform Places API documentation: https://developers.google.com/maps/documentation/places/web-service",
                "Google Maps Platform Terms: https://cloud.google.com/maps-platform/terms",
                "Meta Pages API documentation: https://developers.facebook.com/docs/pages-api",
                "Python requests library: https://requests.readthedocs.io/",
                "Beautiful Soup documentation: https://www.crummy.com/software/BeautifulSoup/bs4/doc/",
            ],
            styles["small"],
        )
    )

    doc.build(S, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(OUT)


if __name__ == "__main__":
    build()
