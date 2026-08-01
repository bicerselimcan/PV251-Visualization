# Czechia Road Safety & Incident Analytics (PV251)

This repository contains an interactive geospatial data analytics web application completed during my **Erasmus+ studies at Masaryk University** (Faculty of Informatics, Brno, Czech Republic) for **PV251 (Data Visualization)** in Fall 2025.

The project transforms multi-dimensional traffic accident data provided by the Czech Police (*Policie ČR*) into an intuitive visual exploration platform built on **Python**, **Dash**, **Dash Leaflet**, **Plotly**, and **Vega/Altair**.

![Czechia Road Safety Dashboard Overview](assets/dashboard_overview.jpg)
*Figure 1: Czechia Road Safety Dashboard — Czech tricolor header, live KPI metric counters, dark-slate filter panel, DatePicker portal, and interactive Leaflet map with English region hover tooltips.*

![Regional Analytics & Analytics Dashboard](assets/regional_analytics.jpg)
*Figure 2: Analytics Dashboard & Regional Breakdown — South Moravia region selected (2,518 incidents), Road Type Frequency bar chart, Collision Type Distribution donut chart with central total badge, and Sankey flow diagram.*

## Objectives
* **Geospatial Hotspot Analysis:** Map regional accident density across Czech regions (*kraje*) and visualize spatial point clusters using Leaflet choropleth layers with dynamic risk scoring.
* **Real-Time Cross-Filtering:** Provide multi-variable filtering across region, weather condition, road type, accident type, vehicle category, victim age range, and date range.
* **Non-Overlapping Analytics Visualizations:** Display linked charts (Road Type Frequency, Collision Share Donut, Car Brand Safety, and Collision-to-Severity Sankey Flow) with clean tooltips and zero label collision.
* **Regional Drill-Down Metrics:** Enable dynamic click-selection on any region to display localized severity breakdowns, top vehicle brands, and victim demographics.
* **Executive KPI Summary:** Present top-level counters (Total Incidents, Fatalities, Serious Injuries, Avg Victim Age) updated live with every filter query.

## Methodology & Project Evolution (v1.0 → v2.0)

### 👥 Version 1.0 — Academic Team Release (Fall 2025)
Co-developed at **Masaryk University** (Brno, Czech Republic) as a team term project for **PV251 (Data Visualization)** in collaboration with Erasmus teammates **Ivan Burlutskyi** and **Lucas Beranger**. 
- Executed collaborative UI design wireframing sheets, domain brainstorming, Czech Police dataset assembly, and final academic slide presentations.
- Established the foundational 3-column layout, Dash Leaflet map integration, and baseline Altair/Plotly analytical charts.

### 👤 Version 2.0 — Individual Production Overhaul (August 2026)
Engineered independently by **M. Selimcan Biçer** as an executive portfolio upgrade to elevate data visualization standards and resolve UI rendering constraints:
1. **Live Metric KPI Header Bar:** Integrated an executive summary bar at the top displaying real-time incident counters, fatalities, serious injuries, and victim demographics, accented with Czech national tricolor styling (`#002b7f` & `#d7141a`).
2. **100% English Region Localization:** Converted all Czech GADM region identifiers (*Jihočeský, Středočeský, Kraj Vysočina*) into standardized English names (*South Bohemia, Central Bohemia, Vysocina*) across GeoJSON maps, hover tooltips, charts, and filter controls.
3. **Chart Layout & Label Collision Fixes:** Resolved text label overlaps in Altair/Vega and Plotly charts by introducing angled x-axis text (-35°), centered donut total badges, and elevated white card containers (`analytics-card`) with `dcc.Loading` spinners.
4. **Z-Index Portal & Layout Alignment:** Fixed DatePicker calendar popover clipping using React portals (`withinPortal=True`) and adjusted Leaflet map badge coordinates to prevent zoom button collisions.

## Evaluation & Key Retrospective Learnings

* **Label Hierarchy in Complex Dashboards:** Fixed text label collisions in crowded Vega charts by introducing clean tooltips, angled x-axis text (-35°), and centered donut summary badges.
* **State Synchronization in Dash Leaflet:** Linking client-side GeoJSON map clicks with server-side Pandas filtering required dual-layer GeoJSON handling to maintain background context during regional drill-downs.
* **Containerized Visual Performance:** Optimized Gunicorn server response times for 21,000+ data rows by pre-aggregating GeoJSON properties during startup.

## Repository Structure

```text
├── assets/                               # Custom CSS design system & preview screenshots
│   ├── custom.css
│   ├── dashboard_overview.jpg
│   └── regional_analytics.jpg
├── components/                           # Modular UI view components
│   ├── dashboard_views/                  # Map, Filters, Charts, Header, and Regional Cards
│   ├── chart_template.py
│   ├── filter_dropwdown.py
│   └── ids.py
├── data/                                 # Official Czech Police accident dataset & GeoJSON
│   ├── accidents.csv
│   └── czechia_regions.geojson
├── pages/                                # Multi-page Dash layout routing
│   └── dashboard.py
├── utils/                                # Data processors, GeoJSON encoders, Plotly & Vega builders
│   ├── create_charts.py
│   ├── data_processing.py
│   └── utils.py
├── app.py                                # Main Dash application entry point
├── Dockerfile                            # Production deployment container
├── requirements.txt                      # Python dependencies
└── README.md                             # Project documentation
```

## Setup & How to Run

1. **Prerequisites:** Install Python 3.10+ and `pip`.
2. **Clone & Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Analysis:**
   ```bash
   python app.py
   ```
4. **Browser Access:** Open `http://127.0.0.1:8050` or `http://localhost:8050` in your web browser.

### Docker Deployment

```bash
docker build -t czechia-road-safety .
docker run -p 8050:8050 czechia-road-safety
```

## Tech Stack
* **Language & Core:** Python 3.10+, Pandas, NumPy
* **Framework & UI:** Dash, Dash Mantine Components, Dash Leaflet, Dash Extensions
* **Visualizations:** Plotly, Vega / Altair, Plotly Graph Objects
* **Styling:** Custom CSS Design System, Tailwind CSS, Google Fonts (`Inter` & `Outfit`), Czech National Palette
* **Deployment:** Docker, Gunicorn

## Authors & Academic Context

* **Version 1.0 (Academic Team Project - Fall 2025):** M. Selimcan Biçer, Ivan Burlutskyi, Lucas Beranger (*Masaryk University — Faculty of Informatics*)
* **Version 2.0 (Individual Production Overhaul - August 2026):** M. Selimcan Biçer
* **Academic Institution:** Masaryk University (Brno, Czech Republic)
* **Completion Dates:** Jan 2025 (Team Baseline v1.0) / August 2026 (Individual Overhaul v2.0)
