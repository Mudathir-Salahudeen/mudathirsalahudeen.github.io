"""Content for the project case studies. Rendered by build_case_studies.py.

Every number here comes from the project's code, tests or README. Keep it that way.
"""

GH = "https://github.com/Mudathir-Salahudeen/"

STUDIES = [
    # ------------------------------------------------------------------ LS
    {
        "slug": "longitudinal-study-platform",
        "title": "Longitudinal Study Data Platform",
        "kicker": "Case study · Production · Natview Foundation · 2024 – present",
        "description": "How I run and extend the data platform behind a health facility study: ODK Central to PostgreSQL every two weeks, tidy reporting tables, a paged analysis-table API and a role-based study management app.",
        "og": "ODK Central to PostgreSQL every two weeks, tidy reporting tables, an analysis API and a study management app.",
        "lead": "A longitudinal health study collects data from 130 facilities across six LGAs in Kaduna State every two weeks. I run the pipeline that turns those submissions into clean tables, and I designed the next layer: reporting tables, a web analysis table backed by a database, and a management app for planning the field rounds.",
        "facts": [
            ("130", "facilities visited every two weeks, across 6 LGAs"),
            ("1.39M", "answers loaded into the analysis database across 32 report pages"),
            ("9", "tidy reporting tables built from one wide staging workbook"),
            ("37", "permissions, enforced by role and by geographic scope"),
        ],
        "flow": "Source::ODK Central::130 facilities|Ingest::pyODK + Python::clean · validate|Store::SQL databases::Postgres · Azure SQL|Serve::API + web apps::analysis · operations",
        "orch": "Every 2 weeks · 6 LGAs · built to add states",
        "note": "This is work for my employer, so the code is private and this page describes the design only. The study's public dashboard is linked below.",
        "sections": [
            ("The problem", """
<p>Every round, field teams visit each facility and submit long ODK forms on staffing, essential medicines, vaccines, cold-chain equipment and services. The study needed three things from that data:</p>
<ul>
  <li><strong>Clean, consistent tables after every round</strong>, so analysts and dashboards never work from raw submissions.</li>
  <li><strong>Round-by-round analysis tables</strong> that programme staff can open in a browser, instead of very large spreadsheets passed around by email.</li>
  <li><strong>A way to run the study itself</strong>: which facilities are enrolled, which Data Champions visit them, which devices they carry, and what the review team found.</li>
</ul>
<p>The study is also set to grow beyond its first six LGAs, so every part had to add states and facilities without code changes.</p>
"""),
            ("Architecture", """
<div class="case__table-wrap">
  <table class="case__table">
    <thead><tr><th>Layer</th><th>What it does</th><th>Built with</th></tr></thead>
    <tbody>
      <tr><td>Ingest</td><td>Pulls each round's submissions from ODK Central, cleans and validates them, and loads PostgreSQL and the staging sheets used by dashboards and analysis</td><td>pyODK, pandas, PostgreSQL on Azure</td></tr>
      <tr><td>Reporting</td><td>Reshapes the wide staging workbook (one row per visit, one 0/1 column per answer) into tidy tables keyed by facility and round</td><td>Python ETL, 9 <code>reporting.rpt_*</code> tables</td></tr>
      <tr><td>Analysis API</td><td>Serves 32 analysis pages from the database, one LGA per request</td><td>Vercel functions, Azure SQL, read-only login</td></tr>
      <tr><td>Operations app</td><td>Plans rounds, maps teams, tracks devices and runs the review workflow</td><td>Next.js, TypeScript, Kysely, PostgreSQL / Azure SQL</td></tr>
    </tbody>
  </table>
</div>
"""),
            ("Key decisions", """
<h3>1. Turn one-hot columns into tidy tables</h3>
<p>The staging sheets store each answer option as its own 0/1 column, which is easy to fill in but hard to analyse. The reporting ETL turns them into nine tables (visits, services, staffing, cold chain, essential medicines, vaccines, HMIS and facility data), keyed by <code>facility_code</code> and <code>round_no</code>. It handles the data's real-world codes, such as "N/O" for stock that was reported but not seen by the team. Re-running it replaces the reporting tables completely, so a corrected round never leaves old rows behind.</p>

<h3>2. Page the API by LGA to stay under hosting limits</h3>
<p>The analysis table started as files embedded in a web page. Moving it to a database meant serving it through Vercel, which caps a single response at 4.5 MB. The largest page was already 3.2 MB for all LGAs, so the browser asks for one LGA at a time and joins the replies. Every response stays small as the study adds LGAs. Facilities keep a fixed index that is never reused, so results line up across rounds.</p>

<h3>3. One schema for two databases</h3>
<p>The study data lives on Azure SQL, but PostgreSQL is quicker to test against. In the management app I used Kysely, so one set of TypeScript migrations produces equivalent schemas for SQL Server and PostgreSQL. All queries are parameterised and nothing builds SQL from user input. The schema avoids features that differ between the two (no enums, no JSON columns, no cascading deletes), and history is deactivated, not deleted.</p>

<h3>4. Enforce access by role <em>and</em> by place</h3>
<p>A programme officer for one state must not see another state's Data Champions or their bank details. Every page, server action and API route checks one of 37 permissions, and every query that returns geographic records is filtered by the user's scope in SQL. A missed check in the interface still can't return data outside the user's area.</p>
"""),
            ("How I verified it", """
<ul>
  <li>The loader's dry run reports row counts before anything is written: 131 facilities, 32 pages and 1,396,359 answers.</li>
  <li>All 32 pages served from the database came back identical to the original files.</li>
  <li>The management app has 10 acceptance tests written from the requirements. They cover only active enrolled facilities going into a round, two Data Champions per visit with distinct roles, rotation warnings that need a recorded reason to override, devices that can't be issued to two people at once, and restricted users who can't reach data outside their scope. HTTP tests and a browser smoke test run alongside them.</li>
  <li>The app, migrations and tests were run against PostgreSQL 16. The SQL Server version of the schema was generated and reviewed; running it on Azure SQL is the next step before go-live.</li>
</ul>
"""),
            ("Where it stands", """
<p>The pipeline runs in production every round. The analysis table and the management app are working prototypes that my organisation is reviewing as the study's move from spreadsheets to a web platform. Until sign-in is added to the API, they run on test data only.</p>
"""),
        ],
        "links": [("Open the live LS dashboard", "https://longitudinal.kdbs.ng/")],
    },
    # ------------------------------------------------------------------ RMNCAH
    {
        "slug": "rmncah-scorecard",
        "title": "RMNCAH-N Scorecard Web App",
        "kicker": "Case study · Kaduna State · 2026",
        "description": "How I rebuilt Kaduna State's RMNCAH-N performance scorecard from a Power BI report into a hosted web app with a public dashboard, admin uploads by period, role-based access and an audit log.",
        "og": "A Power BI scorecard rebuilt as a hosted web app: public dashboard, period-level uploads, roles and an audit log.",
        "lead": "Kaduna State tracks reproductive, maternal, newborn, child and adolescent health and nutrition (RMNCAH-N) indicators on a scorecard for every LGA and ward. It lived in a Power BI report. I rebuilt it as a web app that anyone can view and that the state's data team can update without a developer.",
        "facts": [
            ("2", "levels (LGA and ward) × 2 periods (monthly and quarterly)"),
            ("3", "access levels: public viewer, admin and super admin"),
            ("1", "database file to back up or move"),
            ("0", "developer steps needed to publish a new month"),
        ],
        "flow": "Source::Data workbook::monthly · quarterly|Upload::Admin area::period by period|Store::SQLite::one file|Score::Scoring rules::targets · colours|Serve::Public dashboard::LGA · ward · Excel",
        "orch": "Node.js · Express · ExcelJS · Docker",
        "note": "The code is in a private repository. This page describes the design.",
        "sections": [
            ("The problem", """
<p>The scorecard colours each indicator green, yellow or red against its target, for each LGA and ward. In Power BI that meant licences for viewers, a manual refresh every month, and a report the state's team could not easily share with the public. They wanted a simple link anyone could open, and a safe way to add or correct a month's data themselves.</p>
"""),
            ("How it works", """
<div class="case__table-wrap">
  <table class="case__table">
    <thead><tr><th>Who</th><th>What they can do</th></tr></thead>
    <tbody>
      <tr><td>Anyone</td><td>View the dashboard at LGA and ward level, monthly or quarterly, and download it as Excel</td></tr>
      <tr><td>Admin</td><td>Upload the data workbook, replace or delete any period, delete reference sheets, read the activity log</td></tr>
      <tr><td>Super admin</td><td>Everything an admin can do, plus create, disable, reset and delete admins</td></tr>
    </tbody>
  </table>
</div>
<p>An admin uploads the same workbook the team already maintains. The server reads the monthly, quarterly and ward sheets plus the reference sheets (headers, sort order, organisation units and population) with ExcelJS and stores each period as its own dataset. The public side shows new data as soon as the upload finishes.</p>
"""),
            ("Key decisions", """
<h3>1. Store data by period, not by file</h3>
<p>Each month or quarter is stored separately. Uploading a period that already exists is skipped unless the admin ticks "Replace", and a single period can be replaced from a new file. A correction to March never touches February, and an accidental re-upload never doubles the numbers.</p>

<h3>2. Keep the scoring rules in one place</h3>
<p>The indicator calculations and colour thresholds were in report measures. I moved them into one module shared by the server and the browser: monthly factor 0.083 and quarterly 0.25, the right population for LGA and ward tables, amber floors that depend on the target, and "lower is better" for stockouts. The Excel export and the screen always agree because they use the same code.</p>

<h3>3. Make it cheap and simple to run</h3>
<p>All data lives in one SQLite file through Node's built-in <code>node:sqlite</code>, so a backup is a file copy and the app runs on any small server or in Docker with a persistent volume.</p>

<h3>4. Treat the admin area as a security boundary</h3>
<p>Passwords are hashed with scrypt and compared in constant time. Sessions are random tokens, stored only as hashes. If no super admin password is set, a random one is generated and must be changed at first login. Every upload, deletion and account change goes into an audit log that admins can read.</p>
"""),
            ("What I'd add next", """
<ul>
  <li>Automated tests for the scoring rules against the figures in the original Power BI report.</li>
  <li>Scheduled off-site backups of the database file.</li>
  <li>A pull from DHIS2 to replace the workbook upload, when the state's access allows it.</li>
</ul>
"""),
        ],
        "links": [("Open the live scorecard", "https://rmnch-scorecard-kad.vercel.app/")],
    },
    # ------------------------------------------------------------------ Education
    {
        "slug": "education-template-pipeline",
        "title": "Excel Template Automation Pipeline",
        "kicker": "Case study · Open source · November 2026",
        "description": "How I automated the full life cycle of multi-year Excel data-entry templates for education statistics in Python: build, add a year, translate, validate, calculate indicators and consolidate.",
        "og": "Build, update, translate, validate and consolidate multi-year Excel templates in Python, with 14 tests.",
        "lead": "National statistics offices report education data on multi-year Excel templates. Every year someone has to add a new year to every country's workbook, check each submission by hand and copy everything into one database. I built a Python pipeline that does all of it, and a small web app so non-programmers can use it.",
        "facts": [
            ("12", "configurable validation rules, including age-cohort checks"),
            ("5,488", "cells checked across 8 synthetic submissions in one run"),
            ("4", "languages the templates translate into"),
            ("14", "automated tests"),
        ],
        "flow": "Source::Excel templates::many countries|Validate::Python rules::12 checks|Model::Indicators::GER · NER · GPI|Store::SQLite · Stata::consolidated|Serve::QC reports::per submission",
        "orch": "pytest · 14 automated tests · Streamlit app",
        "note": "All data is synthetic: the countries are fictional and the numbers are generated.",
        "sections": [
            ("The problem", """
<p>A template has sheets for population, enrolment and teachers, with one column per year and Total and indicator formulas. The work around it is repetitive and error-prone:</p>
<ul>
  <li>Adding next year's column to every country's workbook without breaking its formulas.</li>
  <li>Finding text typed into number cells, Totals typed over their formulas, and pupils reported at the wrong age.</li>
  <li>Producing the same templates in French, Spanish, Portuguese and Russian.</li>
  <li>Combining every country into one dataset with a record of what was checked.</li>
</ul>
"""),
            ("What it does", """
<div class="case__table-wrap">
  <table class="case__table">
    <thead><tr><th>Command</th><th>What it does</th></tr></thead>
    <tbody>
      <tr><td><code>generate</code></td><td>Builds a blank template with data validation, Total formulas and a live Indicators sheet, plus synthetic submissions</td></tr>
      <tr><td><code>add-year</code></td><td>Adds the next year to each country's own workbook, shifting the previous year's formulas, and pre-fills known values without overwriting country data</td></tr>
      <tr><td><code>translate</code></td><td>Translates every label while keeping sheet names as stable machine keys</td></tr>
      <tr><td><code>process</code></td><td>Validates, calculates indicators, writes the QC log, a review report per country, SQLite, CSV and Stata files</td></tr>
    </tbody>
  </table>
</div>
"""),
            ("Key decisions", """
<h3>1. Rules live in a YAML file, not in code</h3>
<p>All twelve checks and their severities are in <code>rules.yaml</code>, so the methodology can change without a code change. Errors are things that must be fixed (negative counts, a Total that no longer equals its parts, a net enrolment rate above 100%). Warnings are things to ask the country about (a level total changing by more than 25% in a year).</p>

<h3>2. Use cohorts to catch age misreporting</h3>
<p>Pupils aged <em>a</em> this year should roughly match pupils aged <em>a−1</em> last year. A large break between the two reveals age misreporting that no single-year check can find.</p>

<h3>3. Never treat a blank as zero</h3>
<p>Countries mark cells as missing, not applicable or included elsewhere. Indicators are not calculated when an input is missing, so a gap never becomes a misleading low rate.</p>

<h3>4. Check the Excel formulas against Python</h3>
<p>Countries see their indicators in Excel as they type, and the pipeline calculates them again in Python. I recalculated the workbooks in LibreOffice and confirmed both give identical results.</p>
"""),
            ("Results", """
<p>On the eight synthetic submissions, six of which contain deliberate, realistic errors, one run reads all 5,488 cells and sorts each country into Accepted, Accepted with queries or Needs revision. Every issue is listed with its sheet, cell, year and an explanation to send back to the country.</p>
<figure class="case__shot"><img loading="lazy" src="https://raw.githubusercontent.com/Mudathir-Salahudeen/education-template-pipeline/main/docs/sample_report.png" alt="Example country review report with a QC checklist, issues and enrolment charts"><figcaption>A country review report produced by the pipeline.</figcaption></figure>
"""),
        ],
        "links": [("View the code on GitHub", GH + "education-template-pipeline")],
    },
    # ------------------------------------------------------------------ SCM
    {
        "slug": "health-supply-chain-dashboard",
        "title": "Health Supply Chain Dashboard",
        "kicker": "Case study · Kaduna State · ongoing",
        "description": "How I modelled data from several Kaduna State health supply chain systems into one Power BI reporting layer that tracks order fill rate, lead time, stock and tracer-medicine availability.",
        "og": "Several state systems, one Power BI model: order fill rate, lead time, stock and tracer medicines.",
        "lead": "Kaduna State's health supply chain data sits in several systems, each with its own product names and facility lists. I built the Power BI model that brings them into one reporting layer, so the state can follow medicines from order to facility shelf.",
        "facts": [
            ("50+", "tables in one model"),
            ("100+", "DAX measures"),
            ("1", "product and facility list reconciled across sources"),
        ],
        "flow": "Source::State systems::NHLMIS · KSPHCB|Model::Power BI model::50+ tables|Metrics::DAX measures::100+ KPIs|Serve::State dashboard::fill rate · lead time",
        "orch": "",
        "note": "This is work for a state client, so this page describes the model, not the data.",
        "sections": [
            ("The problem", """
<p>Questions like "how much of what facilities ordered did they receive, and how long did it take?" need data from more than one system. The same medicine can have different names and codes in each, and facility lists don't match. Without one model, every report is a manual merge.</p>
"""),
            ("Key decisions", """
<h3>1. Reconcile products and facilities once</h3>
<p>I built shared product and facility dimensions that map each source's names and codes to one list. Every fact table joins to the same dimensions, so a chart filtered by LGA or product means the same thing on every page.</p>

<h3>2. Define each KPI once in DAX</h3>
<p>Order fill rate, lead time, stock levels and tracer-medicine availability are each defined once as a measure and reused across pages, so the numbers can't drift between reports.</p>
"""),
            ("What it shows", """
<ul>
  <li><strong>Order fill rate:</strong> how much of each order was delivered.</li>
  <li><strong>Lead time:</strong> the days from order to delivery.</li>
  <li><strong>Stock and stockouts</strong> by facility, LGA and product.</li>
  <li><strong>Tracer medicines:</strong> whether the essential items a facility must always have are available.</li>
</ul>
"""),
        ],
        "links": [("Open the live dashboard", "https://scm.kdbs.ng/")],
    },
    # ------------------------------------------------------------------ ISS
    {
        "slug": "iss-supervision-pipeline",
        "title": "Supportive Supervision (ISS) Pipeline",
        "kicker": "Case study · Kaduna State · 2023 – 2024",
        "description": "How I built the data pipeline behind Kaduna State's integrated supportive supervision of 1,600+ health facilities: an 800+ question ODK tool, Python transformation on Azure and outputs for HEFA and the ISS platform.",
        "og": "An 800+ question ODK tool across 1,600+ facilities, and the Python and Azure pipeline behind it.",
        "lead": "Kaduna State supervises its primary and secondary health facilities with a long checklist covering equipment, infrastructure, logistics, services, staff availability and staff training. I built the 800+ question ODK tool and the pipeline that turns each round of submissions into tables for Power BI, the state's HEFA facility registry and the ISS platform.",
        "facts": [
            ("1,600+", "health facilities covered"),
            ("800+", "questions in the ODK tool"),
            ("12", "output tables: 6 areas × primary and secondary facilities"),
        ],
        "flow": "Source::ODK form::1,600+ facilities|Ingest::Python::ODK Central API|Transform::Azure::Blob · Data Factory|Serve::Power BI · HEFA::ISS platform",
        "orch": "",
        "note": "",
        "sections": [
            ("The problem", """
<p>One supervision visit produces a single very wide record. Primary health centres (PHC) and secondary health facilities (SHF) use different versions of the checklist, with different column names for the same question. Analysts needed one clean table per area, with a history across rounds, and the state's systems needed the results in their own formats.</p>
"""),
            ("How it works", """
<ol>
  <li>The pipeline picks the most recently uploaded export from the input folder in Azure Blob Storage, so the team only has to drop the new file in.</li>
  <li>It splits each record into six areas (equipment, infrastructure, logistics, services, staff availability and staff training) for PHC and SHF facilities, giving twelve tables.</li>
  <li>It renames each version's columns to one standard set, so rounds and facility types can be combined.</li>
  <li>It recodes answers consistently (1 to Yes, 0 to No, missing to N/A) without touching the facility IDs, and takes the year and source from the file name.</li>
  <li>It appends each round to the existing output table in Blob Storage, removes duplicates, and creates the table if it doesn't exist yet.</li>
</ol>
"""),
            ("What I'd do differently today", """
<p>This was my first production pipeline, and I would build it differently now:</p>
<ul>
  <li>Keep credentials in Azure Key Vault or environment settings, never in code or notebooks.</li>
  <li>Move the column mappings into a config file so a new checklist version is a config change.</li>
  <li>Load into a database table keyed by facility and round, rather than appending to files, so reruns are idempotent by design.</li>
  <li>Add tests that compare each round's row counts against the raw export.</li>
</ul>
"""),
        ],
        "links": [("Visit the ISS platform", "https://www.iss.kdbs.ng/home")],
    },
    # ------------------------------------------------------------------ Azure API
    {
        "slug": "azure-data-integration-api",
        "title": "Data Integration & API Platform",
        "kicker": "Case study · Azure · 2024",
        "description": "How I moved application data from MongoDB into PostgreSQL with Azure Data Factory and published it through documented REST APIs on Azure API Management.",
        "og": "MongoDB to PostgreSQL with Azure Data Factory, served through documented APIs on Azure API Management.",
        "lead": "A programme kept its application data in MongoDB, but partners needed clean, consistent data they could query. I built the path from MongoDB to PostgreSQL with Azure Data Factory, and published the results through documented REST APIs on Azure API Management.",
        "facts": [
            ("4", "stages: extract, transform and load, serve, publish"),
            ("1", "documented gateway for every data consumer"),
        ],
        "flow": "Source::MongoDB API::app data|Ingest::Data Factory::extract · transform|Store::PostgreSQL::Azure|Serve::REST APIs::Swagger · APIM",
        "orch": "",
        "note": "The APIs are for authenticated users of the organisation only, so this page describes the design.",
        "sections": [
            ("Architecture", """
<div class="case__table-wrap">
  <table class="case__table">
    <thead><tr><th>Stage</th><th>What it does</th><th>Built with</th></tr></thead>
    <tbody>
      <tr><td>Extract</td><td>Pulls application data from MongoDB through its API</td><td>Azure Data Factory</td></tr>
      <tr><td>Transform and load</td><td>Flattens documents into relational tables and loads them</td><td>Data Factory, PostgreSQL</td></tr>
      <tr><td>Serve</td><td>RESTful endpoints over the PostgreSQL tables</td><td>Node.js</td></tr>
      <tr><td>Publish</td><td>Documentation, keys and access control for consumers</td><td>Swagger, Azure API Management</td></tr>
    </tbody>
  </table>
</div>
"""),
            ("Key decisions", """
<h3>1. Query a relational copy, not the application database</h3>
<p>Reporting queries against the live MongoDB would compete with the app. A relational copy in PostgreSQL gives partners joins, filters and indexes without slowing the app down.</p>

<h3>2. Put an API gateway in front</h3>
<p>Azure API Management handles subscription keys, access and rate limits in one place, so the API code only has to answer queries. Swagger documentation lets partners build against the APIs without asking how each endpoint works.</p>
"""),
            ("Result", """
<p>Partners query one documented, access-controlled set of APIs instead of asking for exports.</p>
"""),
        ],
        "links": [("View the project on GitHub", GH + "End-to-End-Data-Integration-and-API-Development-on-Azure")],
    },
    # ------------------------------------------------------------------ AuraOCR
    {
        "slug": "auraocr",
        "title": "AuraOCR",
        "kicker": "Case study · AI · 2026",
        "description": "A deep-learning OCR web service in Flask that extracts text from document images with EasyOCR and PyTorch and stores each image and its text in MySQL.",
        "og": "Flask, EasyOCR and PyTorch: upload an image, get its text, keep both in MySQL.",
        "lead": "AuraOCR turns document images into searchable text. You upload an image, a deep-learning OCR model reads it, and the image and its text are stored together in a relational database so the text can be queried later.",
        "facts": [
            ("1", "upload to get text from an image"),
            ("2", "related tables: images and extracted texts"),
        ],
        "flow": "Source::Image upload::Flask web app|Model::OCR model::PyTorch · EasyOCR|Store::MySQL::SQLAlchemy|Serve::Text results::Gunicorn",
        "orch": "",
        "note": "",
        "sections": [
            ("How it's built", """
<p>The app is split into routes, controllers, a service and models, so the OCR logic is separate from the web layer:</p>
<ul>
  <li><strong>Router and controller</strong> handle the upload and return the result page.</li>
  <li><strong>OCR service</strong> wraps EasyOCR and joins the recognised lines into text.</li>
  <li><strong>Models</strong> (SQLAlchemy) store each image and its extracted texts, with a cascade so deleting an image removes its text.</li>
  <li><strong>Flask-Migrate</strong> manages schema changes, and the app creates its database on first start if it doesn't exist.</li>
</ul>
"""),
            ("Key decisions", """
<h3>1. Load the model once, lazily</h3>
<p>Loading an OCR model takes seconds and a lot of memory. The service loads it on the first request and reuses it afterwards, and uses a GPU automatically when one is available.</p>

<h3>2. Keep configuration out of the code</h3>
<p>Database host, user and password come from environment variables, with an example file in the repository and the real one ignored by Git.</p>
"""),
            ("What I'd add next", """
<ul>
  <li>A background queue for large images, so uploads return immediately.</li>
  <li>Storing each line's confidence score, so low-confidence text can be flagged for review.</li>
  <li>A JSON API alongside the web page, for batch processing.</li>
</ul>
"""),
        ],
        "links": [("View the code on GitHub", GH + "AuraOCR")],
    },
    # ------------------------------------------------------------------ MLOps
    {
        "slug": "text-summarisation-mlops",
        "title": "Text Summarisation MLOps Pipeline",
        "kicker": "Case study · MLOps · 2024",
        "description": "A transformer text summarisation app in Gradio, deployed to Hugging Face Spaces automatically by GitHub Actions on every push.",
        "og": "A transformer summariser deployed to Hugging Face Spaces by GitHub Actions on every push.",
        "lead": "A small end-to-end MLOps project: a transformer model that summarises text, served as a Gradio web app, and a GitHub Actions workflow that deploys every change to Hugging Face Spaces with no manual steps.",
        "facts": [
            ("0", "manual deployment steps"),
            ("1", "push to deploy a new version"),
        ],
        "flow": "Source::Git push::model code|Build::GitHub Actions::CI/CD|Deploy::Hugging Face::Spaces|Serve::Web app::Gradio · Transformers",
        "orch": "",
        "note": "",
        "sections": [
            ("How it works", """
<ol>
  <li>The app loads a Hugging Face Transformers summarisation pipeline and wraps it in a Gradio interface.</li>
  <li>On every push to <code>main</code>, a GitHub Actions workflow pushes the repository to the Hugging Face Space.</li>
  <li>The Space rebuilds and serves the new version.</li>
</ol>
<p>The Hugging Face token is stored as a GitHub secret, never in the code, and a Makefile gives the same install and run commands locally and in CI.</p>
"""),
            ("What I learned", """
<p>The point of the project was the delivery path, not the model: once deployment is automatic, improving the model is just a commit. I'd add tests that run before the deploy step, and pin a specific model version so a change on the model hub can't change the app's output.</p>
"""),
        ],
        "links": [("View the code on GitHub", GH + "mlops-hf-text-summarizer")],
    },
    # ------------------------------------------------------------------ Scraper
    {
        "slug": "news-scraper-api",
        "title": "News Scraper API",
        "kicker": "Case study · Data ingestion · 2024",
        "description": "A Flask API that scrapes the latest Nigerian business news from Premium Times and returns structured JSON, with tests and CI.",
        "og": "Scrape Nigerian business news into structured JSON through a Flask API, with tests and CI.",
        "lead": "A small ingestion service that turns a news website into data. It scrapes the latest business news from Premium Times and returns each article's title, link, summary, author, date and image as JSON, ready to load into a database or feed a dashboard.",
        "facts": [
            ("2", "endpoints: latest news and article details"),
            ("4", "automated tests, run by CI on every push"),
        ],
        "flow": "Source::News website::Premium Times|Extract::Requests · BeautifulSoup::parse articles|Serve::Flask API::JSON",
        "orch": "pytest · GitHub Actions",
        "note": "",
        "sections": [
            ("How it works", """
<div class="case__table-wrap">
  <table class="case__table">
    <thead><tr><th>Endpoint</th><th>Returns</th></tr></thead>
    <tbody>
      <tr><td><code>GET /api/news</code></td><td>The latest articles: title, link, summary, author, date and image</td></tr>
      <tr><td><code>GET /api/news/details/&lt;url&gt;</code></td><td>The full details of one article</td></tr>
    </tbody>
  </table>
</div>
<p>The scraper is a separate module from the API, so it can also run as a scheduled job that writes to a database. Errors return clear JSON messages and HTTP status codes rather than crashing.</p>
"""),
            ("What I'd add next", """
<ul>
  <li>A scheduled job that stores each day's articles, so the service builds a history instead of only showing the front page.</li>
  <li>Caching, so repeated requests don't hit the website.</li>
  <li>A test that fails loudly when the site's HTML changes, since that is how scrapers usually break.</li>
</ul>
"""),
        ],
        "links": [("View the code on GitHub", GH + "premium-times-news-web-scraper")],
    },
]
