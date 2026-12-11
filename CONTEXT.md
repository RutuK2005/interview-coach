# About me: context for the interviewer

Everything an interviewer would see on my CV, plus my projects and the facts I must say correctly. Personal details (contact, marks) are left out on purpose: if a question needs them, the interviewer should ask me.

## Who I am

- **Rutuparn Kulkarni**, Pune, India.
- **B.Tech, Computer Science & Engineering (Data Science)**, D Y Patil International University, Pune, 2023 – 2027 (final year).
- **Looking for:** a 6-month final-semester internship from January 2027 that can turn into a full-time offer, and campus placement roles. Order of preference: **Data Engineering > Backend > AI/ML**. Also sitting service-company and analyst drives.
- Coursework that comes up in interviews: Data Structures, Design and Analysis of Algorithms, Database Systems, Computer Networks, Big Data Analytics & Ecosystems, Data Wrangling and Preprocessing, Advanced Probability & Statistics, Foundations of AI and ML.
- Outside work: hardware and electronics tinkering; fitness and marathon running.

## Experience

**AutomateIQ**, Co-Founder & AI Automation Architect, an AI automation agency (Jan 2025 – May 2026)
- Co-founded the agency; our client automation projects earned over **US$8,000** in revenue.
- Built **n8n** workflows and **REST API** integrations that automate client business processes.
- Studied how each client's team worked, found the repetitive tasks and automated them.
- Used **LLMs** to classify and route incoming client requests automatically.

**Freelance clinic consulting**, Automation & Growth Consultant for a healthcare clinic (Feb 2026 – present)
- Supported **300% revenue growth** by automating the clinic's lead generation with Python, n8n and webhooks.
- Built the lead pipeline: webhook intake, Python cleaning and de-duplication, CRM sync, instant follow-up.
- Wrote Python Requests scripts that transform API payloads between services.

## Awards and roles

- **Smart India Hackathon 2025:** my team (X86) won the **college internal round** with a low-cost driving-simulator rig. (Not the national final.)
- **ISRO hackathon:** built the image-preprocessing pipeline for my team's super-resolution model.
- **Technical Mentor, Code Decode coding club:** taught beginner and intermediate Python in hands-on workshops.

## Certifications (Coursera)

IBM: AI Systems, Automation, CI/CD and Data Engineering Workflows · Google Cloud: Cloud Developer Professional Certificate (preparation) · IBM: Introduction to Cloud Computing · Google: Foundations of Cybersecurity · University of Virginia: Fundamentals of Project Planning and Management · Engineering Data Ecosystems: Pipelines, ETL, Spark · Data Storytelling with Power BI · Smart Data Cleaning with Generative AI

## Skills

- **Comfortable:** Python, SQL (PostgreSQL, SQLite, DuckDB), FastAPI, pandas, pytest, Git and GitHub Actions, REST APIs and webhooks, n8n, LLM APIs, basic networking.
- **Still building:** data-structures and algorithms practice, cloud data platforms (AWS, Azure, Spark, Databricks), front-end frameworks. I don't use Java or Spring.

## Projects on my CV

Each one has its own file in `projects/` with 30-second, 2-minute and 5-minute versions, its limits and the things not to say.

| Project | One line | Numbers to get right | File |
|---|---|---|---|
| **sim-telemetry** | Telemetry pipeline for our Smart India Hackathon driving-sim rig: CRC-checked serial frames, resync after corruption, a live WebSocket dashboard | Rig about **₹6,700** vs **₹33,749** for a Logitech G29 · parser **130K+ frames/s** · 49 tests · my part at the hackathon was the Python telemetry capture | `projects/sim-telemetry.md` |
| **lead-router** | FastAPI webhook service for sales leads: checks signatures, rejects stale or unsigned requests, flags duplicates, scores leads with an LLM (rule-based fallback), sends them on through an outbox | A public, generalised version of problems from my clinic work, not the clinic's production system | `projects/lead-router.md` |
| **delhi-bus-reliability** | Measures bus bunching on two Delhi routes and predicts arrival times | **924K stop-arrival records** (never "GPS data") · **8.3 min = median observed headway**, not a timetable · 30 tests | `projects/delhi-bus-reliability.md` |
| **satellite-tile-prep** | Turns satellite scenes into training pairs for a super-resolution model | Hackathon preprocessing, later an open-source rebuild · **there is no model in the repo** | `projects/satellite-tile-prep.md` |
| **sanctions-screener** | Screens names against the OFAC and UN sanctions lists with fuzzy matching, cases and an audit log | Precision **0.974**, recall **0.968**, F1 **0.971** on 2,000 synthetic test names · 88 tests | `projects/sanctions-screener.md` |
| **noc-pulse** | A small network operations centre (NOC) / service-assurance toolkit: probes, alarm correlation, tickets, SLA | 5 services · 19 probes · fault demo: 3 alarms collapse into 1 P1 ticket, detected in 8 s, resolved 14 s after the ticket opened | `projects/noc-pulse.md` |

## Other things I've built (good for "what do you build for fun?")

- **Keyboard Deck:** turns a spare USB keyboard into a Stream Deck-style macro pad (C#, WebView2). Public on GitHub.
- **MyBookSpace:** a PDF book reader for my Android tablet with page curl, shelves and highlights, plus a PC version.
- **Memories:** a Windows photo gallery in the style of Google Photos, with an Android companion app for backups.
- **A chant-counter app for my father**, now growing into a daily prayer app for elderly users in Marathi, Hindi and English.
- **ReviewHelp (reviewhelp.in):** a small live product that helps local businesses collect Google reviews through QR codes.
- **DCL Labs:** a startup idea I'm testing: recording skilled hand work in Indian workshops as training data for robot learning.

## Interview prep notes

- My usual weak spots: explaining in order, saying what *my* part was, too many fillers, long answers.
- Next interview I'm preparing for: _(edit this line before a mock interview: company, role, date)_
