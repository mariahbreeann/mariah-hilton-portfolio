"""
All of the words on the site live in this file, so you can edit copy
without touching the layout code in app.py.

Images: drop files into the folders noted below and list the file names
in an item's "images". Anything missing is skipped, so nothing breaks.
"""

# ---------------------------------------------------------------------------
# Basics
# ---------------------------------------------------------------------------
NAME = "Mariah Hilton"
TITLE = "Senior Customer Intelligence Analyst · Allegiant Air"
TAGLINE = (
    "Marketing professional, metalhead, foodie, and sports fanatic, helping my favorite brands "
    "grow through strategy and analytics."
)
LOCATION = "Henderson, NV"
EMAIL = "mariahbhilton@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/mariah-hilton-a26793193"
GITHUB = ""    # optional

HEADSHOT = "assets/headshot.jpg"  # add a photo here; initials show until you do
RESUME_PDF = "assets/resume/Mariah_Hilton_Resume.pdf"

QUICK_FACTS = [
    ("Based in", "Henderson, NV"),
    ("Education", "B.S. Business Administration, Marketing · UNLV"),
    ("Industries", "Airline · Hospitality & gaming · Sports & entertainment · Retail · Real estate"),
    ("Tools", "Python · SQL · BigQuery · Databricks · AWS Athena · Tableau · Power BI · Adobe Analytics · Google Analytics · Streamlit"),
]

# ---------------------------------------------------------------------------
# Home: About me
# ---------------------------------------------------------------------------
ABOUT = [
    "Sports and entertainment have been my passions for as long as I can remember. At 12, my dream "
    "job was **bracketologist**, the college basketball analyst who predicts where teams will land in "
    "the March Madness bracket. I was also already a proud metalhead, and that same year I got to meet "
    "**Chuck Billy and Eric Peterson of Testament**. Our family's annual trip to "
    "**NBA Summer League at UNLV** is a big part of why I chose to attend UNLV, where I earned my "
    "marketing degree.",

    "Before analytics came real estate. I tagged along to open houses with my grandmother, a "
    "**Keller Williams** realtor, and earned my own license with the brokerage at 19. Today I use that eye "
    "to create renderings for my Auntie Kim's remodel of the home she, my father, and my uncle grew up in.",

    "In college I worked at **Raider Image**, the Raiders' official store, at their Las Vegas Strip "
    "locations, serving everyone from locals to international guests. My dad has been Raider Nation since his "
    "Oakland season ticket days, so that one meant a lot to both of us.",

    "I joined **Allegiant Air** in 2022 as a marketing communications intern, working with partners like "
    "the Raiders, Vegas Golden Knights, and Live Nation, before transitioning into various analytics "
    "positions. Along the way I spent time at **MGM Resorts International**, pricing sports and "
    "entertainment packages for the likes of Formula 1, Mötley Crüe, and Bruno Mars.",

    "Today I'm a **Senior Customer Intelligence Analyst** in Allegiant's Commercial Analytics team, "
    "partnering with Data Science and Revenue Planning on automation, data visualization, and analysis. "
    "For fun, I build websites in Python, including this one.",
]

# ---------------------------------------------------------------------------
# Home: My Why
# ---------------------------------------------------------------------------
WHY_HEADLINE = "Every company I've worked for, I was a fan of first."

WHY = [
    "I was a supporter of each of these companies first. Every job I've had connects with one of my "
    "preexisting passions, and I remain an advocate for each of those organizations.",

    "Those experiences taught me to spot **small changes a company can make, at little to no upfront "
    "cost, that can bring a big return.** I notice them as a fan, and as an analyst, I have the skills "
    "to build the solution.",
]

# Short example under My Why (the full story lives on the Websites tab)
WHY_EXAMPLE = {
    "label": "For example",
    "text": (
        "Handel's, my favorite ice cream shop, has grown quickly, but its website lists every flavor any "
        "location *could* carry. So I built a prototype map that would let each location show the flavors it "
        "actually carries, with seasonal flavors flagged. Cost to build: $0."
    ),
    "url": "https://handels-flavor-finder.streamlit.app/?embed=true",
    "more": "The full story is in my Portfolio.",
}

# ---------------------------------------------------------------------------
# Home: What you'll find here
# ---------------------------------------------------------------------------
SITE_OVERVIEW = [
    ("Portfolio", "My professional and personal projects, including the websites I've built in Python, like the Handel's Flavor Finder."),
    ("Resume", "My experience, skills, and education, plus a PDF to download."),
]

# ---------------------------------------------------------------------------
# Work with me (bottom of Home)
# ---------------------------------------------------------------------------
WORK_WITH_ME_HEADLINE = "Let's work together!"
WORK_WITH_ME = (
    "If you're a brand I love (or one I'm about to), I'm always excited to hear about short-term "
    "consulting opportunities. Here are a few ways I can help:"
)
SERVICES = [
    ("Getting to know your customers", "Who your guests are, what attracts them, and what will keep them coming back."),
    ("Dashboards & automation", "Reporting that runs on its own, so your team can focus on what's most important."),
    ("Quick prototypes", "Small web tools, like the Flavor Finder, that test an idea before you invest in it."),
    ("Marketing strategy", "Guidance and recommendations that turn small, low-lift changes into big returns."),
    ("Content creation", "Social content and campaigns that connect with your fans and bring your brand to life."),
]
WORK_WITH_ME_CLOSE = "Say hi anytime. I'd love to hear from you!"

# ---------------------------------------------------------------------------
# Portfolio  (images go in assets/portfolio/professional or /personal)
# ---------------------------------------------------------------------------
PORTFOLIO_PROFESSIONAL = [
    # The Handel's Flavor Finder shows here automatically from WEBSITES below.
]

PORTFOLIO_PERSONAL = []  # add cards here once photos are ready

# Saved drafts (not shown on the site). Move any of these into the list above
# once you have photos for them.
PORTFOLIO_PERSONAL_DRAFTS = [
    {
        "title": "Family Home Remodel Renderings",
        "subtitle": "For my Aunt Kim · the home my dad grew up in",
        "description": "Renderings built from photos taken over the years, showing upgrades within her budget that brighten the home without making it unrecognizable.",
        "tags": ["Design", "Real estate"],
        "link": "",
        "images": [],  # before/after pairs work great here
    },
    {
        "title": "A's Birthday Tradition",
        "subtitle": "Every season since I was 12",
        "description": "A birthday A's game every season at the Oakland Coliseum. Since the move, my dad and I catch a September home game every year, plus away games in San Francisco, San Diego, or Las Vegas.",
        "tags": ["Baseball", "Family"],
        "link": "",
        "images": [],
    },
    {
        "title": "Metalhead Since Day One",
        "subtitle": "Meeting Chuck Billy & Eric Peterson of Testament",
        "description": "Concerts, setlists, and the bands that got me here. This passion is also what inspired my Concert Tracker.",
        "tags": ["Music", "Concerts"],
        "link": "",
        "images": [],
    },
    {
        "title": "Handel's Grand Opening Tour",
        "subtitle": "Rainbow · St. Rose · Walnut Creek",
        "description": "Front of the line for three grand openings and counting. Quality, Variety, Affordability.",
        "tags": ["Ice cream", "Fan life"],
        "link": "",
        "images": [],
    },
    {
        "title": "NBA Summer League Family Trips",
        "subtitle": "UNLV · the trip that picked my college",
        "description": "Our annual family vacation to Las Vegas for Summer League, and the reason I became a Rebel.",
        "tags": ["Basketball", "Family"],
        "link": "",
        "images": [],
    },
]

# ---------------------------------------------------------------------------
# Websites  (shown at the top of the Portfolio folder named in "folder";
#            screenshots go in assets/websites, a live preview shows until then)
# ---------------------------------------------------------------------------
WEBSITES = [
    {
        "name": "Handel's Flavor Finder",
        "folder": "professional",
        "url": "https://handels-flavor-finder.streamlit.app/?embed=true",
        "description": "A prototype map of Handel's locations, built so each one could show the flavors it carries, with seasonal flavors flagged.",
        "stack": ["Python", "Streamlit", "Maps"],
        "screenshot": "assets/websites/handels_flavor_finder.png",
        "screenshots": ["assets/websites/handels_flavor_list.png"],  # extra images shown underneath
        "story": [
            ("The fan's view", "Since 2020 I've watched Handel's grow from one location in the Las Vegas/Henderson area to six, and from none in the Bay Area to three. I've been at the grand openings in Rainbow (Las Vegas), St. Rose (Henderson), and Walnut Creek. Handel's has mastered what I'd call the three pillars of ice cream: **Quality, Variety, and Affordability.**"),
            ("The opportunity", "Each location carries its own flavors, but the website lists every flavor that *could* be offered. A guest can check the site, drive over, and learn the flavor is seasonal or that the closest location carrying it is 20 minutes away."),
            ("What I built", "A prototype map in the style of Handel's site, built so each location could list the flavors it carries, with seasonal flavors flagged."),
            ("Cost to build", "$0. Just the technical skills and the business context."),
        ],
    },
    {
        "name": "Mariah's Concert Tracker",
        "folder": "personal",
        "url": "https://mariah-s-concert-tracker.streamlit.app/?embed=true",
        "description": "Shares the concerts I plan to attend each year with family and friends, and projects what I'll spend per ticket so I stay within my budget.",
        "stack": ["Python", "Streamlit", "Ticketmaster API"],
        "screenshot": "assets/websites/concert_tracker.png",
        "story": [
            ("Why I built it", "I wanted one place to share my concert plans for the year with family and friends, and to project what I'll spend on each ticket so I stay within my budget."),
            ("The strategy", "Austin McPhillips, a former Revenue Management Manager at Allegiant who previously worked at Vivid Seats, taught me how concert and sports tickets are priced based on supply, demand, and timing. I use that approach to buy tickets at or below face value without giving up the seats I want."),
            ("What it does", "Pulls artist, venue, and show dates from the Ticketmaster API into a calendar, a map, and a ticket tracker that compares projected and actual spend against my budget."),
        ],
    },
    {
        "name": "Fantasy Football Draft Recommender",
        "folder": "personal",
        "url": "https://mariah-and-tori-s-fantasy-football-draft-recommender.streamlit.app/Yahoo_Draft?embed=true",
        "description": "A draft-day recommender I built for my best friend Tori and me for our Yahoo and Sleeper leagues.",
        "stack": ["Python", "Streamlit", "Weighted scoring"],
        "screenshot": "assets/websites/fantasy_football_home.png",
        "screenshots": ["assets/websites/fantasy_football_yahoo.png"],
        "story": [
            ("Why I built it", "I've played fantasy football since high school, and this was the first year my best friend Tori, also an analyst, drafted on her own. I built us side-by-side recommenders for our Yahoo and Sleeper drafts."),
            ("How it works", "Players are scored on their real fantasy points from the last two seasons, using each league's most common scoring settings: Standard for Yahoo and full PPR for Sleeper."),
            ("Adjustable weights", "Sliders let us decide how much to factor in injury likelihood, whether a player's offensive line improved or declined in the offseason, whether a new quarterback is likely to help or hurt, and whether rookies with no NFL history should be ranked up, down, or left as is."),
        ],
    },
    {
        "name": "Grinchmas Games",
        "folder": "personal",
        "url": "https://grinchmas-games.streamlit.app/?embed=true",
        "description": "Three party games for my dad's annual ugly Christmas sweater party, inspired by Jeopardy, Family Feud, and Name That Tune.",
        "stack": ["Python", "Streamlit", "Game design"],
        "screenshot": "assets/websites/grinchmas_games.png",
        "story": [
            ("The problem", "Every year my dad hosts an ugly Christmas sweater party. With a big group and a home that isn't very open, card and store-bought games were hard to play because not everyone could hear or see them."),
            ("The solution", "This year's theme was the Grinch, so I built Grinchmas Games: Geopardy, Frumpy Feud, and Name That T-Who-n. They're simplified versions of popular game shows, with rules everyone can follow and rounds that don't take hours with a big group. The host runs everything from one laptop, which keeps score and moves the turns along."),
            ("Made for the crowd", "I wrote every question with our guests in mind: a mostly Black, Bay Area crowd ages 21 to 67, with most in their mid-30s. Categories include Bay Area music, classic sitcoms, quotable comedies, sports, food, and Who-ville trivia."),
        ],
    },
]

# ---------------------------------------------------------------------------
# Social content  (images in assets/portfolio/<folder>/; shown after the websites)
#   layout "row":  title, text, then every image side by side in order
#   layout "side": text on the left, image on the right
# ---------------------------------------------------------------------------
PORTFOLIO_MEDIA = [
    {
        "title": "Look at This!",
        "folder": "professional",
        "layout": "side",
        "subtitle": "Instagram Reel · Allegiant Air",
        "description": "Allegiant's Instagram Reel with the most organic engagement to date, at 33.3K views. I filmed it on my flight from Las Vegas, NV to Stockton, CA.",
        "link": ("Watch on Instagram", "https://www.instagram.com/reel/Ci_M-ULMv_U/"),
        "images": ["look_at_this_reel.jpg"],
        "tags": ["Instagram Reels", "Organic social"],
    },
    {
        "title": "Hall of Fans",
        "folder": "professional",
        "layout": "row",
        "subtitle": "Instagram Stories · Allegiant Air × Indianapolis Colts",
        "description": "A story series with the Colts welcoming the season's Allegiant Hall of Fans inductees at Lucas Oil Stadium, ending with a call for fans to be featured next.",
        "link": None,
        "images": [f"hall_of_fans_{i}.jpg" for i in range(1, 7)],
        "tags": ["Instagram Stories", "Sports partnership"],
    },
    {
        "title": "Calling All Football Fans",
        "folder": "professional",
        "layout": "row",
        "subtitle": "Instagram Stories · Allegiant Air × Allegiant Stadium",
        "description": "A story series inviting fans to plan a game-day trip to Las Vegas, with a poll and a link to book flight, hotel, and tickets in one place.",
        "link": None,
        "images": [f"calling_all_football_fans_{i}.jpg" for i in range(1, 5)],
        "tags": ["Instagram Stories", "Polls", "Travel packages"],
    },
    {
        "title": "Auntie Kim's Home",
        "folder": "personal",
        "layout": "pairs",
        "subtitle": "Front and backyard remodel renderings · 2026",
        "description": "",
        "story": [
            ("The home", "My Auntie Kim is the oldest of three siblings: her, my uncle, and the youngest, my father. The home has been in our family since the 1970s, and she still lives there today. We have a big family, and so many of us grew up in this house, looked after by Auntie Kim."),
            ("The project", "In September 2026, Auntie Kim wanted to start remodeling the home, beginning with the front and backyard, but didn't know where to start. Using my real estate background and the technical skills I've built as an analyst, I created renderings that helped her picture the changes and gave her landscaper, Pham, a clear view of her vision."),
            ("Why it matters", "Auntie Kim has the most vibrant personality and deserves a home that reflects her. She has spent so much of her life taking care of others, and this was the least I could do to give back to her."),
        ],
        "link": None,
        # (label, before image, rendering image)
        "pairs": [
            ("Front yard", "front_yard_before.jpg", "front_yard_rendering.jpg"),
            ("Backyard", "backyard_before.jpg", "backyard_rendering.jpg"),
        ],
        "images": [],
        "tags": ["Renderings", "Real estate", "Design"],
    },
]

# ---------------------------------------------------------------------------
# Resume (rendered on the page; PDF download uses RESUME_PDF)
# ---------------------------------------------------------------------------
RESUME_HEADLINE = "Partnership, Marketing & Customer Analytics"

RESUME_SUMMARY = (
    "Analytics professional with 4+ years of experience turning customer, fan, and campaign data into revenue "
    "strategy across sports and entertainment, hospitality, and airline industries. Delivers partnership recaps "
    "and partner ROI analysis for brands including the Las Vegas Raiders and Bank of America, and built tiered "
    "pricing models for premium packages at the Formula 1 Las Vegas Grand Prix and MGM Resorts headline "
    "residencies. Experienced in customer segmentation, lifetime value modeling, loyalty strategy, and "
    "cross-channel marketing performance. Skilled in SQL, BigQuery, Python, Tableau, Power BI, and Adobe Analytics."
)

EXPERIENCE = [
    {
        "role": "Senior Customer Intelligence Analyst",
        "org": "Allegiant Air", "dates": "Oct 2026 – Present",
        "note": "Customer Intelligence Analyst, Apr 2025 – Oct 2026",
        "bullets": [
            "Lead customer segmentation and lifetime value modeling that informs marketing, loyalty, and product roadmaps",
            "Designed loyalty promotions that grew loyalty customer bookings by 2% while staying within point liability and profitability targets",
            "Deliver post-campaign recaps and recommendations for partnership promotions with the Las Vegas Raiders, measuring activation results and partner ROI",
            "Built automated Tableau revenue dashboards and Python reporting automation that replaced 6 hours per week of manual work, and present root-cause analysis to Marketing and Commercial leadership",
            "Build BigQuery tables and custom audience traits in Segment with Personalization and Data Engineering, enabling targeted, personalized campaigns",
        ],
    },
    {
        "role": "CoBrand Strategy Analyst",
        "org": "Allegiant Air", "dates": "Nov 2023 – Apr 2025", "note": "",
        "bullets": [
            "Drove growth of the Bank of America co-branded credit card program through segmented, multi-channel acquisition campaigns, contributing to 10% cardholder growth",
            "Built and presented partner recap decks with ROI projections and growth recommendations in business reviews with Bank of America and senior leadership",
            "Segmented the cardholder base with Bank of America and consulting partner Bond for targeted acquisition and retention",
            "Managed the vendor relationship with loyalty platform Phaedon, leading weekly business reviews to track performance and drive platform enhancements",
        ],
    },
    {
        "role": "Marketing Analytics Analyst",
        "org": "Allegiant Air", "dates": "Dec 2022 – Nov 2023", "note": "",
        "bullets": [
            "Owned cross-channel marketing performance reporting, including CAC, ROAS, conversion, and campaign ROI",
            "Built the Social Media Master Metrics Dashboard in Tableau, integrating Sprout Social and Emplifi data",
            "Mentored an analytics intern for six months on technical skills, analysis, and presentation development",
        ],
    },
    {
        "role": "Marketing Communications Intern",
        "org": "Allegiant Air", "dates": "Jun 2022 – Dec 2022", "note": "",
        "bullets": [
            "Developed partnership activations with the Indianapolis Colts, Las Vegas Raiders, and Vegas Golden Knights, including the Allegiant Hall of Fans series at Lucas Oil Stadium, and executed 300+ posts across 8+ sports and entertainment partnerships",
            "Produced Allegiant's Instagram Reel with the most organic engagement to date, earning 33.3K views",
            "Ran influencer campaigns end to end in Klear, from vetting and contracts to execution and engagement measurement",
        ],
    },
    {
        "role": "Enterprise Analytics Analyst",
        "org": "MGM Resorts International", "dates": "Oct 2024 – Apr 2025",
        "note": "Full-time, held concurrently with Allegiant Air CoBrand Strategy Analyst role",
        "bullets": [
            "Built tiered pricing models for premium entertainment packages, including the Formula 1 Las Vegas Grand Prix, Bruno Mars, and Mötley Crüe, identifying revenue opportunities that drove ticket sales and package profitability",
            "Helped launch a customizable package experience that pairs a guest's preferred room type with preferred event seating",
            "Partnered with MGM Rewards, VIP, and BetMGM teams on targeted campaigns and cross-sell analysis across entertainment, casino, and sportsbook audiences",
            "Validated ticket allocation, inventory, and package fulfillment in Ticketmaster Archtics for premium customer segments",
            "Built trackable links for email, QR, and web campaigns, validated tracking with Omnibug, and delivered post-campaign reports in Adobe Analytics",
        ],
    },
]

ADDITIONAL_EXPERIENCE = [
    {"role": "Lead Sales Associate", "org": "Raider Image (Las Vegas Raiders official retail)", "dates": "Aug 2020 – Jan 2025"},
]

PROJECTS = [
    ("Concert Tracker", "Python, Streamlit, Ticketmaster API"),
    ("Fantasy Football Draft Recommender", "Python, Streamlit, Weighted Scoring"),
    ("Handel's Flavor Finder", "Python, Streamlit, Maps"),
]

SKILLS = {
    "Analytics & data": ["SQL (BigQuery, Teradata, MS SQL Server)", "Python (pandas, APIs, automation)", "Azure Databricks", "AWS Athena", "Segment", "Adobe Analytics", "Google Analytics"],
    "BI & data visualization": ["Tableau", "Power BI", "Streamlit", "Excel", "PowerPoint", "Canva"],
    "Customer & marketing analytics": ["Customer segmentation", "Lifetime value modeling", "Loyalty strategy", "Campaign attribution & tracking", "CAC & ROAS reporting"],
    "Partnership & entertainment": ["Partner ROI analysis", "Pricing strategy", "Revenue forecasting", "Influencer tracking (Klear)", "Ticketmaster Archtics"],
    "Marketing platforms": ["Sprout Social", "Emplifi", "Claravine", "Adobe Creative Suite"],
    "AI tools": ["Claude", "ChatGPT", "Copilot", "Cursor"],
}

CERTIFICATIONS = ["Advanced Microsoft PowerPoint Certification"]
