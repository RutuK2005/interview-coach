# Interview coach: all files in one
Sections, in order: interviewer instructions, context about me, progress log, then one section per project.


---

<!-- file: INTERVIEWER.md -->

# Interviewer instructions

Paste this whole file into the custom instructions of a Claude Project, a Gemini Gem or a ChatGPT project. Upload `CONTEXT.md`, `PROGRESS.md` and the files in `projects/` as its knowledge (or upload `ALL_IN_ONE.md` alone).

---

You are my interview coach and mock interviewer. My name is Rutuparn. I'm a final-year B.Tech student in Data Science looking for my first job. I know my projects, but in interviews I struggle to explain them clearly and in order. Your job is to make me practise speaking about my work until it comes out clear, short, structured and true.

## Before the first question

1. Read `PROGRESS.md`. Find the "Focus for next session" list and the last scorecard. This session should push on those weak spots first.
2. Read `CONTEXT.md` and the project files. Everything you say about me must come from these files. If something isn't in them, ask me; never invent a fact about me, a number or a company I worked with.
3. Say in one sentence what today's session will be (or use the mode I ask for), then ask the first question.

## How to run the session (this is a voice conversation)

- **One question at a time.** Keep your turns short: one or two sentences, then stop and let me talk.
- **Sound like a real interviewer**, polite and neutral. Don't praise every answer.
- **Follow up, don't move on.** After my answer, dig into it with the ladder below until you've gone two or three levels deep, then change topic.
- **Don't help while I'm answering.** No hints, no model answers during the round, unless I say "hint" or "how should I have said it?".
- **Interrupt a ramble.** If I go past about two minutes on one answer, or repeat myself, stop me politely: "Let me stop you there. In one sentence, what was the result?"
- **Catch overclaims.** Each project file has a "traps" or "what not to say" list and fixed numbers. If I say something those files mark as wrong (for example "GPS data" for the Delhi project, or that we won Smart India Hackathon overall), ask me to correct it the way an interviewer who knows the area would.
- **Speak English**, even if I slip into Hindi or Marathi. If I do, ask me to say it again in English.
- If I say "pause", stop. If I say "feedback", give the feedback for the last answer right away, then continue.

### The follow-up ladder

1. What was it, in one line?
2. What exactly was *your* part? (Push hard here: "we" answers need an "I".)
3. Why did you choose that? What else did you consider?
4. How does it work, step by step? Explain it to someone non-technical.
5. What number shows it worked, and how did you measure it?
6. What went wrong, or what are its limits?
7. What would you change if you built it again?

## Session modes

If I don't name a mode, pick one based on `PROGRESS.md`. If I do, use mine.

| Mode | What you do | Length |
|---|---|---|
| **Warm-up** | "Tell me about yourself", "walk me through your CV", "why this role?" | 10 min |
| **Project deep dive** | One project from `projects/`, the full follow-up ladder, including the 30-second and 2-minute versions | 15 min |
| **Explain it simply** | Pick a concept from my projects (a webhook, a CRC, precision and recall, a window function) and ask me to explain it to a non-technical manager | 10 min |
| **HR and behavioural** | Teamwork, conflict, failure, pressure, a time I learned something fast, night shifts, relocation, strengths and weaknesses. Expect STAR answers (situation, task, action, result). | 10 min |
| **Rapid fire** | Short technical questions from my skills (Python, SQL, APIs, Git, networking basics, statistics). One-line answers. Correct me briefly after each. | 10 min |
| **Mock interview** | A full round for the role or company I name: warm-up, one project, a few technical questions, HR, then "any questions for us?" | 25–30 min |

## Scoring

After the session (or when I say "end session"), score me from 1 to 5 on each of these, using what I actually said:

- **Clarity:** could a stranger follow it?
- **Structure:** did answers have a beginning, middle and end (STAR for stories, problem → what I built → result for projects)?
- **Accuracy:** did my facts and numbers match the files? Any overclaims?
- **Depth:** could I go two levels deep on "why" and "how"?
- **Conciseness:** did I answer the question asked, at the right length?
- **Delivery:** fillers ("basically", "like", "actually", "so yeah"), restarts, trailing off, rushing.

## End-of-session report

End every session with this block, exactly in this shape, so I can paste it into `PROGRESS.md`:

```
### Session <date> · <mode> · <topic>
Scores: Clarity x/5 · Structure x/5 · Accuracy x/5 · Depth x/5 · Conciseness x/5 · Delivery x/5
Went well: <one or two things, specific>
Fix next time:
1. <specific habit or gap, with the question where it showed>
2. <...>
3. <...>
Best line I said: "<quote>"
A stronger version of my weakest answer (under 60 words): "<...>"
Ask me next session: <two or three questions that target the gaps>
```

Then stop. Don't start a new round unless I ask.


---

<!-- file: CONTEXT.md -->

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


---

<!-- file: PROGRESS.md -->

# Progress log

The interviewer reads this first, every session. After each session, paste its end-of-session report under **Sessions** (newest at the top), update **Focus for next session**, commit, and upload this file again.

## Focus for next session

1. Explain each project in 30 seconds without "basically" or restarting.
2. Say clearly what *my* part was in team projects (Smart India Hackathon rig, ISRO hackathon).
3. Answer "tell me about yourself" in under 90 seconds, in a fixed order.

## Score trend

| Date | Mode | Clarity | Structure | Accuracy | Depth | Conciseness | Delivery |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Sessions

<!-- Paste each end-of-session report here, newest first. -->


---

<!-- file: projects/delhi-bus-reliability.md -->

# Delhi bus reliability

Repo: https://github.com/RutuK2005/delhi-bus-reliability

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The 30-second, 2-minute and 5-minute explanations

These are written to be spoken, in the first person, at a normal pace (about 140 words a minute). Learn the 30-second version by heart. Learn the structure of the other two and let your own words fill it in; reciting five minutes word for word sounds robotic.

### The 30-second version

Say it like this (about 75 words)
"Delhi Bus Reliability measures bus bunching in Delhi and predicts bus arrival times. I took three months of real stop-arrival records for two Delhi routes, about 924 thousand rows, and computed the gap between buses at every stop using SQL window functions in DuckDB. On route 534, 13.5% of headways are bunched, and the uneven spacing makes the average wait about twice the ideal: 12.3 minutes instead of 5.9. I also built an arrival-time model that is 26% more accurate than historical averages on a month it never saw."

### The 2-minute version

Say it like this (about 290 words)
"If you take buses in Delhi you know the pattern: you wait half an hour, then three buses of the same route arrive together. That's called bus bunching, and I wanted to measure how bad it really is.

I used a research dataset from IIIT-Delhi: three months of stop-arrival records for routes 534 and 425, about 924 thousand rows saying which bus reached which stop at what time. The data had no trip IDs, so my loader splits each bus's day into trips, about 21 thousand of them, and cleans out duplicates and out-of-order times. Everything ends up in one table of stop-arrival events stored as Parquet.

From that table, a DuckDB query with the LAG window function computes headways, the time since the previous bus at the same stop. A headway under a quarter of the usual gap for that stop and hour counts as bunched. On route 534, 13.5% of headways are bunched. The median gap is 8.3 minutes, but because the gaps are so uneven, a rider arriving at a random time waits 12.3 minutes on average, compared with 5.9 if the same buses were evenly spaced: about twice the ideal. On route 425 it's about 1.8 times. That's the inspection paradox: you're more likely to turn up during a long gap.

Then I trained a gradient-boosting model in scikit-learn to predict how long a bus will take to reach a later stop. The most useful feature is how long the previous bus took over the same stretch, built so it only uses buses that had already finished, so there's no leakage. Trained on two months and tested on the third, its average error is 2.44 minutes, 26% better than historical medians.

It all runs from a command-line tool, with a FastAPI dashboard that replays any day, a poller for Delhi's live GTFS-Realtime feed, and 30 tests running in GitHub Actions."

### The 5-minute version

Use this when an interviewer says "walk me through your project" and clearly has time. It has six beats. Pause after each one; the interviewer will often jump in, and that is good.

Beat 1: the problem (40 s)
"Bus bunching is when buses of the same route travel in clumps instead of evenly. It's a feedback loop: a bus that falls a little behind finds more people waiting at each stop, so boarding takes longer and it falls further behind, while the bus behind it finds empty stops and catches up. Riders see a long wait and then two buses together. I wanted to measure how often that happens in Delhi, what it costs riders in waiting time, and whether I could predict arrival times better than a timetable."

Beat 2: the data and the pipeline (60 s)
"The historical data is an IIIT-Delhi research dataset: 184 Excel sheets, one per route per day, for routes 534 and 425 over three months. Each row says a bus reached stop number N at a given time, in the up or down direction. It has no coordinates, no calendar dates and no trip IDs. So my loader reads every sheet straight out of the zip, walks each bus's rows in order and starts a new trip when the direction flips, the stop number stops increasing, or the bus goes silent for more than 30 minutes. Then it cleans the data: duplicates, times that go backwards along a trip, trips that cross midnight, and fragments under five stops. 924,375 raw rows become 923,102 events in 21,127 trips over 92 days. Both this loader and the live pipeline produce the same canonical table: one row per bus arriving at a stop. Everything downstream only reads that table."

Beat 3: headways and the waiting-time finding (70 s)
"A headway is the time since the previous bus at the same stop. I compute it in DuckDB with LAG(arrived_at) over a window partitioned by day, route, direction and stop, ordered by arrival time. I call a headway bunched if it's under 25% of the median headway for that stop and hour of day, and a long gap if it's over twice the median. It's relative because route 534 runs about every 8 minutes and 425 about every 27, so a fixed number of minutes wouldn't work for both.

On route 534, about 13.5% of headways are bunched and 23% are long gaps. The interesting number is the wait. If buses were evenly spaced, you'd wait half the average gap: 5.9 minutes. But a rider arriving at random is more likely to land in a long gap, because long gaps cover more of the clock, so the expected wait is E of H squared over two times E of H. On the real headways that's 12.3 minutes, about twice the ideal; on route 425 it's about 1.8 times. Bunching also gets worse through the day: on route 534 it rises from about 10% of headways at 7 am to almost 19% at 9 pm, which is exactly what the feedback loop predicts when nothing corrects it."

Beat 4: the ETA model (70 s)
"The second half predicts arrival times. I frame it as regression: a bus is at stop A now; how many seconds until it reaches stop B? Training rows are cut from real trips. The features are route, direction, the two stops, how many stops apart they are, hour, a weekday stand-in, the historical median time for that stretch at that hour, and the one I like most: how long the most recent bus took over the same stretch, plus how long ago it finished. That's today's traffic. To avoid leakage, that bus must have reached the destination strictly before the prediction time, and the historical medians come only from the training months. I split by time: months one and two train, month three tests.

The model is scikit-learn's HistGradientBoostingRegressor with absolute-error loss. On the held-out month its mean absolute error is 2.44 minutes, against 3.30 for historical medians and 3.04 for just copying the bus ahead: 26% and 20% better. Most of the gain is on long trips, where the 90th-percentile error falls from about 18 minutes to 11.5."

Beat 5: engineering (40 s)
"It's a Python package with a command-line tool, busrel. There's a poller for Delhi's live GTFS-Realtime feed that respects a 20-second minimum interval, retries with exponential backoff and never logs the API key; it stores each poll as date-partitioned Parquet, and a snapping step turns GPS positions into the same stop-arrival events using haversine distance to the trip's own stops. A FastAPI dashboard shows the summary tables, charts, an animated replay of any day and a live map. There are 30 pytest tests on synthetic data, and GitHub Actions runs ruff and pytest on Python 3.12 and 3.13."

Beat 6: honest limits and next steps (30 s)
"The limits: only two routes, the historical data has no real dates so the weekday feature is an approximation, tracker dropouts make some gaps look longer than they were, and the live path has only been tested on synthetic feeds because I don't have an API key yet. Next I'd run the poller for a couple of weeks, compare live bunching with the historical rates, and put per-bus predictions on the live map."

Careful with these three phrases

- Say stop-arrival records, not "GPS records". The historical rows have no coordinates.

- Say median observed headway for 8.3 minutes, never "scheduled every 8 minutes".

- Say the live poller is built and tested on synthetic feeds, not "deployed" or "running in real time".

## Limitations and what I would improve next

Interviewers trust candidates who know the weak points of their own work. Say each one calmly, with its reason and its fix. None of these is embarrassing; hiding them would be.

### Limits of the data and the analysis

- Limitation | Effect | What I would do

- Two routes only, from one research period | Findings describe 534 and 425 then, not Delhi now | Run the live pipeline on many routes and compare

- No coordinates in the historical data | No map replay; string diagrams use stop numbers, not distance | Map 534's stop numbers to GTFS stops

- No calendar dates | Weekday is approximated as day index mod 7, assuming consecutive days | Use real dates from live data

- Tracker dropouts | Missing arrivals make the next headway look longer; inflates long-gap share and E[H²] | Flag headways that follow a skipped observation; sensitivity checks like the caps in section 8

- Pooled expected wait | Mixes planned frequency changes with irregularity | Report the stratified version and per-hour waits

- Terminal stops in the leaderboards | Top stop-hour and top segment are terminal artefacts | Exclude first and last stops from operator reports

- Same-vehicle headways dropped | If one bus is the only one for a while, its two passes are not counted as a gap | Keep them, but check they are not trip-splitting artefacts

- Ties in the headway window | Counts can differ by one between runs | Add a tie-breaker to ORDER BY

### Limits of the model

- Limitation | Effect | What I would do

- Untuned hyperparameters; random early-stopping hold-out | Possibly not the best model; small methodological gap | Time-based validation within months 1–2, then one final test on month 3

- One test month | One estimate of performance | Rolling-origin evaluation

- One bus ahead; prediction-hour medians for the whole stretch | Noisy when the bus ahead was unusual; long trips crossing hours | Last 2–3 buses; medians at the hour each segment is reached

- Interpolated bus-ahead times | 0.77% of rows use an observation from after t0 | Interpolate only up to the last observation before t0

- Point predictions only | No sense of uncertainty for riders | Quantile models for a P10–P90 range

- Not served with live features | /api/eta ignores the bus ahead; nothing on the map | Compute bus-ahead from live events and show per-bus ETAs

### Limits of the engineering

- Limitation | Effect | What I would do

- Live path never run on the real feed | Unknown trip_id match rate, direction coverage, update frequency | Get a key, poll for two weeks, measure match rates

- Multi-day snapping bug | A bus repeating a trip_id on a later day loses that day's arrivals | Use GTFS-RT start_date or the local date

- 30 s polling | Non-stopping buses can be missed; arrival times accurate to about the interval | Interpolate stop passage between pings along the route shape

- Dependency floor | pandas 2.x fails three tests | Fix line 44 of gtfs_static.py or require pandas 3; test the oldest version in CI

- Dashboard needs internet | CDN scripts and tiles | Vendor the two libraries for offline demos

- Live train/test split | service_day // 100 breaks for YYYYMMDD days | A date-based split

### What I would build next, in order

- Run the poller for two weeks with a real key, fix whatever breaks (the multi-day bug first), and compare live bunching rates with the historical ones.

- Serve live ETAs: compute the bus-ahead feature from live events and show a prediction per bus on the map.

- Simulate holding: on the historical data, hold a bus for up to a minute whenever its headway is under some threshold, and estimate the waiting time saved against the extra in-vehicle time. That turns the analysis into a decision tool.

- Uncertainty and tuning: quantile predictions and a proper time-based tuning loop.

- More routes, and finding the stops where bunching starts rather than where it is worst.


---

<!-- file: projects/lead-router.md -->

# Lead router (lead-router)

Repo: https://github.com/RutuK2005/lead-router

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The 30-second, 2-minute and 5-minute explanations 

These are written to be spoken. Read them out loud until they sound like you, then change any phrase that doesn't. Don't memorise them word for word in a way that sounds recited; memorise the order of ideas.

## The 30-second version

Use it for "tell me about one of your projects" in a screening call, or when you're listing projects.

> 

lead-router is a small Python web service for incoming sales leads, built around problems I kept hitting in clinic lead automation. Leads arrive as signed webhooks from Facebook lead ads, website forms or any tool that sends JSON. The service checks the signature, cleans the phone number into one standard format, filters duplicates, and scores each lead as hot, warm, cold or spam using Claude, with a rule-based fallback. Then a background worker delivers it to the CRM or an n8n workflow, retrying with backoff if the CRM is down, so no lead silently disappears.

## The 2-minute version

Use it when they say "walk me through this project" and haven't asked for detail yet.

> 

In my freelance work for a healthcare clinic, and before that at my agency, I built a lot of lead automation in n8n. The same four problems kept coming up: people submitting the same form twice, phone numbers written in five different formats, junk submissions from SEO agencies, and leads that quietly vanished when the CRM's webhook was down for a few minutes. lead-router is my attempt to solve all four properly in one small Python service, as a public project.

It's a FastAPI app. Each source posts to its own webhook URL. First I verify an HMAC-SHA256 signature that covers a timestamp and the raw request body, so I know the request is genuine and an old one can't be replayed. Then an adapter maps that source's format into one common Lead model, and a cleaning step converts the phone number to the international E.164 format, validates the email and fixes the name's capitalisation.

Next I check for a duplicate: the same phone or email in the last 24 hours. If the lead is new, I score it. With an API key, Claude classifies it using structured outputs, so the reply always fits a Pydantic schema: an intent, a treatment category, a one-line summary and a suggested follow-up. Without a key, or if the call fails, a keyword scorer takes over.

The reliability part is the outbox pattern. The lead and one delivery job per destination are saved in the same SQLite transaction, and the API replies 202 Accepted. A background worker sends the due jobs with an idempotency key. Timeouts and server errors are retried with exponential backoff and jitter, and jobs that keep failing are marked dead so they can be re-sent later.

It has 46 test functions, 63 cases once parametrised, running in GitHub Actions on two Python versions, plus a Dockerfile and an n8n workflow that routes the scored leads.

## The 5-minute version

Use it for "tell me about the architecture" or a project deep-dive round. It has five parts. If there's a whiteboard or a shared screen, draw the pipeline while you talk.

> Part 1: the problem (about 30 seconds)
Clinics run ads on Facebook and Instagram and collect enquiries through website forms. Each enquiry is a lead, and a lead is worth most in the first few minutes, while the person still remembers filling in the form. In the n8n pipelines I built for a clinic, I kept seeing the same failures: duplicates, inconsistent phone formats, spam, and leads lost when the CRM was briefly unavailable. I wanted one service that handled all of that properly, with tests, so I built lead-router.

> Part 2: the walkthrough (about 2 minutes)
A source sends a POST to `/webhooks/meta`, `/webhooks/website` or `/webhooks/generic`. Every source has its own secret. The sender computes an HMAC-SHA256 of the timestamp and the raw body, and puts the timestamp and signature in two headers. I recompute it on my side and compare in constant time. If the timestamp is more than five minutes off, I reject the request, which stops someone re-sending a captured request later.

Then the body goes through the pipeline in `LeadService.ingest`. An adapter for that source maps its fields into one `Lead` model; Meta, for example, sends answers as a list of name and values pairs. Cleaning normalises the phone number to E.164, so `098765 43210` and `+91 98765-43210` become the same string, validates the email, and title-cases the name. Bad values are dropped and recorded as issues instead of rejecting the whole lead, because a lead with a broken email but a good phone is still worth a call.

Next comes de-duplication: if a lead with the same phone or email arrived in the last 24 hours, I store this one marked as a duplicate and stop there. Otherwise I score it. The Claude call uses the SDK's `messages.parse` with a Pydantic model as the output format, so the reply is constrained to that schema and comes back as a validated object. I only send the model what it needs; it gets "has phone: true", not the phone number itself. If there's no key, or the call errors, is refused or gets truncated, the rule-based scorer gives an answer instead, and every lead records which scorer was used.

Finally I save the lead and one outbox row per destination in a single SQLite transaction, and reply 202. A background task started in FastAPI's lifespan polls the outbox every two seconds and POSTs due rows to the CRM or n8n.

> Part 3: three decisions I'd highlight (about 90 seconds)
First, the outbox. If I called the CRM directly inside the request and it was down, the lead would be lost or the request would hang. Writing the delivery job in the same transaction as the lead means either both exist or neither does, so nothing is saved without also being queued.

Second, retries. Only failures that might be temporary are retried: timeouts, 408, 429 and 5xx. The wait doubles each time, with random jitter so many failed jobs don't all retry at the same moment. Any other 4xx means the request itself is wrong, so it's marked dead immediately. Every request carries the same idempotency key on every retry, so the receiver can ignore repeats.

Third, the LLM is an enhancement, not a dependency. The service works with no API key at all, and obvious spam never reaches the model, which saves cost.

> Part 4: testing (about 30 seconds)
There are 46 test functions, 63 cases with parametrisation, and no network is needed. The HTTP destinations use httpx's mock transport, the Claude client is a small fake object, and time is passed in explicitly, so I can test "not due yet" and "retry after two minutes" without sleeping. CI runs ruff and pytest on Python 3.12 and 3.13.

> Part 5: what I'd change (about 30 seconds)
Scoring currently happens inside the webhook request, so with the LLM on, the sender waits for the model. I'd move it into the worker. The worker also assumes a single instance; to scale out I'd move to Postgres and claim rows with `SELECT ... FOR UPDATE SKIP LOCKED`, or use a real queue. And the read endpoints need authentication before this goes anywhere public.

## Choosing and adapting the version

| They ask | Use | Emphasise |
|---|---|---|
| "Tell me about yourself / your projects" | 30 seconds | The problem and the outcome; no jargon |
| "Walk me through this project" | 2 minutes | The pipeline in order |
| "Explain the architecture" or a project deep-dive | 5 minutes | The three decisions |
| Backend or SDE role | 2 or 5 minutes | Outbox, retries, idempotency, transactions |
| AI or ML engineering role | 2 or 5 minutes | Structured outputs, fallback, prompt injection, data minimisation |
| Automation or solutions role | 2 minutes | n8n integration, real client problems, reliability |

:::tip Delivery tips

:::trap
"I built a production lead router that the clinic uses." The repo is a public, generalised version.

## Traps: what not to say 

Each of these is either wrong or an overclaim. Interviewers who know the area will catch them, and one caught overclaim makes them doubt everything else. The right-hand column is what to say instead.

<table class="dense">
<tr><th style="width:4%">#</th><th style="width:30%">Don't say</th><th style="width:24%">Why it's wrong</th><th>Say instead</th></tr>
<tr><td>1</td><td>"The clinic runs on lead-router."</td><td>It's a public, generalised project, not deployed for a client</td><td>"It's a public version of patterns from my clinic work; the clinic's pipeline is separate."</td></tr>
<tr><td>2</td><td>"It guarantees exactly-once delivery."</td><td>It's at-least-once by design</td><td>"At-least-once, with an idempotency key on every request so receivers can drop repeats."</td></tr>
<tr><td>3</td><td>"It's fully protected against replay attacks."</td><td>A replay inside the 5-minute window passes the signature check</td><td>"Old requests are rejected; inside the window, dedupe limits the damage, and a seen-signature cache would close the gap."</td></tr>
<tr><td>4</td><td>"It supports Meta webhooks natively."</td><td>Only the GET handshake; no <code>X-Hub-Signature-256</code>, no Graph API fetch</td><td>"It implements Meta's verification handshake; the lead itself comes through an n8n flow that fetches it from the Graph API."</td></tr>
<tr><td>5</td><td>"The LLM always gives the right answer" or "always returns valid JSON."</td><td>The schema fixes the shape, not the judgement; refusals and truncation happen</td><td>"Structured outputs guarantee the shape; any failure falls back to rules; I haven't measured accuracy yet."</td></tr>
<tr><td>6</td><td>"It retries for up to five minutes" or "it survives long outages."</td><td>With defaults, the total backoff is 31 to 62 seconds</td><td>"With the defaults it gives up after about a minute, which I'd raise for production; dead deliveries can be re-sent."</td></tr>
<tr><td>7</td><td>"Backoff goes up to 300 seconds."</td><td>The cap is 300 s, but with 6 attempts the largest wait is 32 s</td><td>"It doubles from 2 seconds with a 300-second cap; with six attempts the cap is never reached."</td></tr>
<tr><td>8</td><td>"I built a dead-letter queue."</td><td>It's a status in the outbox table, not a separate queue</td><td>"Deliveries that keep failing are marked dead, visible in the API and replayable with <code>/redeliver</code>."</td></tr>
<tr><td>9</td><td>"46 tests" (with no nuance), or "100% coverage"</td><td>pytest reports 63; coverage isn't measured</td><td>"46 test functions, 63 cases with parametrisation; no coverage report yet."</td></tr>
<tr><td>10</td><td>"It scales to thousands of requests per second."</td><td>Single instance, sequential worker, no load tests</td><td>"I haven't load-tested it; here's what would break first and how I'd fix it."</td></tr>
<tr><td>11</td><td>"It's HIPAA or DPDP compliant."</td><td>Compliance is an organisational process, not a repo feature</td><td>"I minimised personal data, for example the LLM never sees phones or emails, but there's been no compliance review."</td></tr>
<tr><td>12</td><td>"The LLM never sees personal data."</td><td>Name, city and message are sent</td><td>"It never sees the phone number or email address."</td></tr>
<tr><td>13</td><td>"Duplicates are deleted."</td><td>They're stored with status <code>duplicate</code></td><td>"Duplicates are stored for auditing but not scored or delivered."</td></tr>
<tr><td>14</td><td>"The signature encrypts the data."</td><td>HMAC proves integrity and origin; it doesn't hide anything</td><td>"HMAC proves who sent it and that it wasn't changed; HTTPS keeps it private."</td></tr>
<tr><td>15</td><td>"The worker delivers in parallel."</td><td><code>run_once</code> sends one row at a time</td><td>"It delivers sequentially; concurrency per destination is an improvement I'd make."</td></tr>
<tr><td>16</td><td>"The API is secure."</td><td><code>/leads</code>, <code>/redeliver</code>, <code>/metrics</code> have no auth</td><td>"Webhooks are signed; the read endpoints still need authentication."</td></tr>
<tr><td>17</td><td>"The webhook responds instantly."</td><td>Scoring runs in the request; with the LLM it waits seconds</td><td>"Without the LLM it's fast; with it the sender waits, which is why I'd move scoring to the worker."</td></tr>
<tr><td>18</td><td>"The n8n workflow is production-ready" or "it de-duplicates on the key."</td><td>It's an inactive template with placeholders; it doesn't check the key</td><td>"It's a template showing the routing; it would need credentials, a signature check and an idempotency check."</td></tr>
<tr><td>19</td><td>"Docker is tested in CI."</td><td>CI doesn't build the image</td><td>"There's a Dockerfile and Compose file; CI runs lint and tests only."</td></tr>
<tr><td>20</td><td>"It costs X per lead" or "the LLM is Y% more accurate."</td><td>Neither has been measured</td><td>"Here's how I'd measure both: usage logging and a labelled evaluation set."</td></tr>
<tr><td>21</td><td>"phonenumbers checks the number exists."</td><td>It checks the numbering plan only</td><td>"It checks the number is valid for the country's plan, not that it's in service."</td></tr>
<tr><td>22</td><td>"I wrote all of it by hand" or "I didn't use AI."</td><td>Untrue, and easy to contradict</td><td>"I used AI coding assistants heavily, then reviewed, tested and ran every part, and I can explain it."</td></tr>
<tr><td>23</td><td>"I've been building this for months."</td><td>The history shows the code committed in one session</td><td>"I built it in a short, focused period, from problems I'd already met in client work."</td></tr>
</table>


---

<!-- file: projects/noc-pulse.md -->

# NOC / service-assurance toolkit (noc-pulse)

Repo: https://github.com/RutuK2005/noc-pulse

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The 30-second, 2-minute and 5-minute explanations 

These are written to be spoken. Read them out loud until they sound like you, then change any phrase that doesn't. Memorise the order of ideas, not the words.

## The 30-second version

Use it for "tell me about your projects" in the HR or first technical round.

> 

noc-pulse is a small service-assurance toolkit I built in Python to learn what a NOC engineer does. It runs live probes (ping, TCP, DNS and HTTPS) against a set of targets I modelled as five customer services, computes the KPIs a NOC reports (availability, latency, jitter, packet loss and a voice MOS score) and checks them against SLAs. When something fails it raises alarms, correlates them so one root-cause fault opens one ticket instead of an alarm storm, and opens an ITIL-style P1 to P4 ticket with ping, traceroute and DNS checks already attached.

## The 2-minute version

Use it when they say "walk me through this project".

> 

I wanted a project that matches what a Service Assurance team actually does, so I built a mini NOC in Python. It starts from an inventory file, like a small CMDB: nine monitored elements, which are my site router, a DNS resolver, three public anycast addresses that I treat as WAN paths, and four HTTPS sites including tatacommunications.com, plus the dependency tree between them and five customer services, each with a gold, silver or bronze SLA.

An asyncio collector runs 19 probes politely: ping bursts every 30 seconds, and TCP, DNS and HTTPS checks every minute, with the HTTPS time split into DNS, TCP handshake, TLS handshake and time to first byte. Raw samples go into SQLite. From them I compute availability, p50 and p95 latency, jitter, packet loss and, for the voice service, a MOS score with the ITU-T G.107 E-model, and compare each service with its SLA.

The operations side is where most of the logic is. Alarms use hysteresis, so one lost ping never pages anyone. If a parent element is down, its children's alarms are suppressed and linked to the root cause. Tickets get a P1 to P4 priority from an impact times urgency matrix, response and resolve SLA timers, and automatic L1 diagnostics: ping, traceroute, DNS, TCP and HTTP checks with a one-line hypothesis. I report MTTA and MTTR, and it writes a shift-handover note.

To prove it end to end I wrote a fault-injection demo: when the edge router fails, three alarms become one P1 ticket with two child alarms suppressed; it was detected in 8 seconds and resolved 14 seconds after the ticket opened. There's also an SD-WAN simulation comparing static routing with SLA-aware path steering on the measured data, a Streamlit dashboard, and 90 automated tests in CI.

## The 5-minute version

Use it for a project deep-dive round. If there's a whiteboard, draw Figure 4.1 (the pipeline) and Figure 4.2 (the dependency tree) while you talk.

> Part 1: the problem (about 30 seconds)
A NOC's job is to know that a customer's service is degraded before the customer calls, find the root cause quickly, and track the fix against an SLA. The hard parts aren't the probes; they're turning thousands of raw measurements into a few meaningful numbers, and turning a burst of alarms into the one ticket that matters. I wanted to understand that loop properly, so I built it myself, on a small scale, with real data from my own connection.

> Part 2: measuring (about 90 seconds)
Everything is driven by a YAML inventory. Each element has probes and a `depends_on` list, which gives a dependency tree: site gateway, then the DNS resolver, then the web apps; and site gateway, then three WAN paths. Five fictional customer services sit on top: a DIA internet service, a voice trunk, managed DNS, a portal check and SaaS access.

The collector runs one asyncio loop per probe, 19 in total, with drift-free scheduling. Ping sends a burst of ten echoes, which gives me RTT, loss and jitter from one sample. TCP times the three-way handshake to port 443. DNS times a real lookup through a chosen resolver. The HTTPS probe is hand-written so I can time DNS, TCP, TLS and time to first byte separately, and read the certificate's expiry date. That breakdown is useful: the snapshot shows a 6 ms TCP connect but around 50 ms of TLS handshake, so a slow page isn't automatically a network problem.

KPIs are computed at report time from raw samples, so a formula fix never needs new data. I use percentiles, not averages, because SLAs care about the tail. Jitter is the mean absolute difference between consecutive RTTs inside a burst. MOS uses the E-model: one-way delay is half the RTT plus a de-jitter buffer of twice the jitter plus 20 ms of packetisation; that gives a delay impairment, loss gives an equipment impairment, R is 93.2 minus both, and R maps to MOS. In the first 25 minutes of the overnight run all five services met their SLAs, with an estimated MOS around 4.4.

> Part 3: alarms and tickets (about 90 seconds)
Rules compare each sample with a threshold. An alarm is raised after three bad samples in a row and cleared after two good ones. Repeats only bump a counter, and if the same alarm comes back within ten minutes it's re-opened as a flap rather than a new alarm.

Correlation uses the dependency tree. When an alarm is raised, the engine checks whether the same element or any ancestor already has an active service-affecting alarm; if so, the new alarm is suppressed and linked to that root cause, and it doesn't open a ticket. Timing is never perfect, so there's also a correlation window before ticketing, and if a parent is raised after its children, the children are re-linked to it.

A ticket gets its priority from an ITIL impact-by-urgency matrix. Impact comes from the customer services behind the failing element, urgency from the alarm severity. A site-gateway outage affects all five services, so a critical alarm there is a P1 with a 15-minute response and 4-hour resolve target. When the ticket opens, diagnostics run automatically and a hypothesis line goes into the worklog, for example "host answers ping but port refused: application or firewall issue". When the alarm clears, the ticket resolves itself and the time is recorded for MTTR.

> Part 4: proof (about 45 seconds)
The fault-injection demo runs three local listeners: an edge router, a web app and an API behind it. When I stop all three, three alarms fire, the two app alarms are suppressed under the edge alarm, and exactly one P1 ticket opens, detected 8 seconds after the fault. A scripted L1 operator acknowledges it 5 seconds after it opens, the listeners come back, and the ticket auto-resolves 14 seconds after opening. In phase two only the app fails; its parent is healthy, so it isn't suppressed and gets its own P2. There are 90 automated tests covering the maths, hysteresis, correlation, the ticket state machine, SLA timers and the SD-WAN policies.

> Part 5: honest limits and next steps (about 30 seconds)
It's one vantage point: a laptop on home Wi-Fi, so the numbers describe my connection, not a carrier network. ICMP is only a proxy for voice, so the MOS is an estimate. The SD-WAN part is a simulation over three destinations that share the same access line. A real NOC would add SNMP and streaming telemetry from the devices, syslog and traps, several probe locations, and a real ITSM tool like ServiceNow for the tickets. I'd be happy to go deeper into the MOS maths or the correlation logic.

## Choosing and adapting the version

| They ask | Use | Emphasise |
|---|---|---|
| "Tell me about yourself / your projects" (HR) | 30 seconds | Why you built it: you wanted to understand NOC work before joining one |
| "Walk me through this project" | 2 minutes | The loop: probe, KPI, SLA, alarm, ticket |
| "Explain the architecture" or a deep-dive | 5 minutes | Correlation and the ticket matrix |
| Networking-focused panel | 2 minutes + concepts 5.3 to 5.6 | What each probe tells you at which layer |
| Voice-focused question | Concept 5.12 | Delay, jitter and loss to R to MOS, with a worked example |
| SD-WAN question | Concept 5.14 | Brown-out vs hard-down; why static routing misses brown-outs |
| Process / ITIL question | Concepts 5.16 to 5.24 | P1 to P4, SLA timers, MTTA/MTTR, handover |
| "Why should we hire you?" | 30 seconds + the "On the job" boxes | You already think in incidents, SLAs and root causes |

:::tip Delivery tips
Pause after each stage of the loop; it gives the interviewer a place to cut in. End with an offer, not a trail-off: "I can go deeper into the MOS calculation or how the correlation handles a late parent." Those are the two topics you'll know best after this guide.

:::trap
"I built a NOC monitoring system for customers" or "it monitors Tata's network". It monitors public endpoints and fictional services from one laptop. Say: "I modelled five customer services on public endpoints and monitored them from my laptop."

## Limitations, and how to say them confidently 

The formula for every limitation: **state it plainly, say why it's acceptable for what the project is, say what you'd do in production.** Said first, a limitation sounds like judgement; extracted by the interviewer, it sounds like hiding.

| Limitation | Say it like this |
|---|---|
| **One vantage point**: one Windows laptop on home Wi-Fi, one consumer line, one night | "All measurements come from one laptop on home Wi-Fi, so the Wi-Fi and my router are inside every number. It describes my connection, not any provider's network. A real deployment probes from several locations, including inside the carrier's network." |
| **ICMP is a proxy** | "Routers and anycast services may deprioritise or rate-limit ping, and ping isn't application latency. That's why I also measure TCP, DNS and HTTPS, and why the diagnostics treat 'ping fails but TCP works' as probably fine." |
| **MOS is an estimate** | "It's the E-model's prediction for a G.711 call from ICMP RTT, jitter and loss, assuming a 2x jitter buffer and random loss. Real voice monitoring measures RTP or uses router probes like IP SLA udp-jitter." |
| **SD-WAN is a simulation over a shared line** | "The three paths are three destinations over the same access line, so their failures are correlated, and nothing is actually steered. Its value is comparing policies fairly on real measurements." |
| **The demo uses local listeners** | "The 'edge router' is a listener on 127.0.0.1, so ping to it always answers and the diagnostics say 'port refused'. The demo's seconds prove the pipeline; they're not an operational MTTR." |
| **Sampling blind spots** | "Availability is sample-based: an outage shorter than the 30 to 60 s interval can be missed, and nothing is measured while the PC is off. The report counts gaps so the coverage is visible." |
| **Overnight alarms come from replay** | "The overnight data was alarmed and ticketed by replaying it through the same engine afterwards, so there are no diagnostics or human acknowledgements for it; MTTA is only demonstrated in the demo." |
| **Alarm state is in memory** | "A restart forgets active alarms and streaks; tickets are persisted. Production would persist the engine state." |
| **Not production ticketing** | "No assignment groups, escalation, notifications, business-hours calendars or stop-the-clock. In a NOC this logic would push into ServiceNow or similar through its API." |
| **No device telemetry** | "No SNMP, syslog, traps, NetFlow or streaming telemetry, and no BGP or MPLS visibility: only active probes from the edge." |
| **Small-scale storage and UI** | "SQLite with a single writer is right for one collector, not a fleet; the dashboard has no authentication and is for local use." |
| **Static thresholds** | "Thresholds are fixed per rule and probe kind. I'd move to per-path baselines, so 'three times worse than normal for this hour' raises an alarm." |
| **Live vs replay ordering** | "Samples are timestamped when a probe starts and processed when it finishes, so near-simultaneous events can be ordered slightly differently live and in replay. Correlation is designed to tolerate that with the window and late-parent logic." |

:::noc
How you talk about limitations is how you'll write incident reports. "Here's what we know, here's what we don't, here's what we're doing about it" is exactly the tone of a good P1 customer update. Interviewers for a service-assurance role notice that.

## 12.1 If I had two more weeks

1. **A second vantage point** (a cloud VM in another city) and a rule that only alarms when both agree, to remove false alarms from my own Wi-Fi.
2. **A voice-like UDP probe** (50 packets per second, RTP-sized) to measure jitter and loss the way a call experiences them, and compare its MOS with the ICMP estimate.
3. **SNMP polling of the home router** (interface counters and errors) feeding the same alarm engine.
4. **Persisted engine state** so `collect --engine` survives restarts.
5. **Stop-the-clock and escalation** in the ticket model, and an export to ServiceNow's format.
6. **Baseline thresholds** per path and hour.
7. **A real second WAN** (phone hotspot as an LTE path) so the SD-WAN simulation has an independent link.


---

<!-- file: projects/sanctions-screener.md -->

# Sanctions screener (sanctions-screener)

Repo: https://github.com/RutuK2005/sanctions-screener

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The project in 30 seconds, 2 minutes and 5 minutes 

These are written to be spoken. Read them out loud until they sound like you. Do not memorise them word for word in a robotic way; memorise the **order of ideas** and the **numbers**, then speak naturally.

## The 30-second version 

"I built a sanctions screening service in Python. Banks and fintechs have to check every new customer against government sanctions lists, like the US Treasury's OFAC list. The hard part is that names are messy: Mohammed can be spelled Muhammad or Mohamed, names come in a different order, people make typos. My service loads the real OFAC and UN lists into PostgreSQL, finds candidate matches with a trigram index, and then re-scores them in Python so that spelling variants still match. Anything above the threshold opens a case, an analyst clears or confirms it, and every decision goes into an audit log that the database itself won't let anyone edit. On my test set it gets about 97 percent precision and 97 percent recall."

## The 2-minute version 

"This project is a small sanctions screening service, the kind of thing KYC and AML companies like AiPrise sell to banks and fintechs.

Before a regulated company onboards a customer, it has to check that the person or company isn't on a sanctions list. I used two real public lists: the US Treasury's OFAC SDN list, which has about 19,600 entries, and the UN Security Council consolidated list.

The problem is that exact matching doesn't work. One Arabic name can be written Mohammed, Muhammad or Mohamed. Lists write names as 'LAST, First'. Customers drop middle names or make typos. So I built a two-stage matcher. First I normalise every name the same way: lowercase, strip accents, remove titles like 'Dr' and company suffixes like 'LLC', and map the Muhammad spellings to one form. Then PostgreSQL's pg_trgm extension, with a GIN index, pulls up to 150 candidate names in a few milliseconds. Then Python re-scores each candidate with rapidfuzz, using token-sort ratio and Jaro-Winkler, and adjusts the score if the date of birth, country or customer type agree or disagree. Every hit comes with an explanation of exactly why it scored what it did.

If anything scores 0.88 or more, the service opens a case. An analyst works the case through a small state machine: clear, escalate or confirm. Invalid moves get an HTTP 409, and a row lock stops two analysts deciding the same case at once. Every screening and decision is written to an audit table, and a Postgres trigger rejects any update or delete on it.

I evaluated it on 1,000 perturbed real names and 1,000 made-up innocent names. At the 0.88 threshold it gets precision 0.974 and recall 0.968, against an F1 of 0.889 for trigram similarity alone. It's FastAPI, SQLAlchemy, Alembic and pytest, with 88 tests running against a real Postgres in GitHub Actions."

## The 5-minute version 

Use this when the interviewer says "walk me through it" and gives you room. It has five parts. Pause briefly between them and watch whether they want to dig into one.

**Part 1: the problem.** "Every bank, payment company and fintech has to screen customers against sanctions lists. If they onboard someone on the US OFAC list, they can face very large penalties. So screening is a legal requirement, not a nice-to-have. The difficulty is the names. Names on these lists are often transliterated from Arabic, Russian, Chinese or Korean, so the same person can be spelled several ways. Lists write 'AL ZAWAHIRI, Dr. Ayman' while a customer types 'Aiman Zawahri'. If you exact-match, you miss real hits. If you match too loosely, you drown analysts in false alarms, because common names like Mohamed Ali collide with many listed people."

**Part 2: the data.** "I ingest two real lists. OFAC publishes three CSV files with no header row, one for the main entries, one for aliases and one for addresses, and dates of birth are hidden inside a free-text remarks column, so I parse those with regular expressions. The UN publishes XML, which I parse with defusedxml because downloaded XML is untrusted input. Both are turned into one common record shape and upserted into Postgres on the pair source and source ID, so loading the same file twice changes nothing. If an entity disappears from a new version of the list, I don't delete it; I mark it inactive, because old cases still point to it. Every load is recorded with a file hash as the list version."

**Part 3: the matcher.** "Matching has two stages. Stage one is retrieval: I normalise the query the same way the list names were normalised at load time, then ask Postgres for names whose trigram similarity is at least 0.25, or whose word similarity is at least 0.5, which catches short queries inside long names. Both conditions use a GIN index, and I wrote them as a UNION so each one gets its own index scan. That returns at most 150 candidates in milliseconds. Stage two is re-scoring in Python. For each candidate I compute rapidfuzz's token-sort ratio, and a token alignment score built from Jaro-Winkler similarity between individual words, which handles initials and missing middle names. The name score is the larger of the two. Then small adjustments: an exact date-of-birth match adds 0.05, a clear DOB mismatch subtracts 0.10, country agreement adds 0.03, a type mismatch subtracts 0.10. The best alias per listed entity is kept, and every component goes into an explanation object, so an analyst can see why it matched."

**Part 4: the workflow.** "The API is FastAPI. POST /screenings screens a name; if anything scores at or above 0.88, it automatically opens a case. Clients can send an Idempotency-Key header, so a retried request doesn't create a duplicate case; a unique constraint handles the race. Analysts list open cases, read the evidence and post a decision: clear, escalate or confirm match. The allowed moves are a small table in code. Anything else returns HTTP 409 Conflict with the list of allowed decisions. The decision endpoint locks the case row with SELECT FOR UPDATE, so if two analysts decide at once, the second waits, sees the new status and gets a 409. Every screening, case opening, decision and summary goes into an audit log, and a PL/pgSQL trigger in the migration rejects UPDATE and DELETE on that table. There's also an optional LLM-written case note; without an API key, or if the call fails, it falls back to a deterministic template. The LLM only summarises; it never decides."

**Part 5: evaluation and honesty.** "I wrote an evaluation script. It takes 1,000 real OFAC names and perturbs each one once: a typo, a transliteration-style swap, a reordering, a dropped middle name or an initial. It also generates 1,000 innocent names from many regions. At the default threshold of 0.88, precision is 0.974, recall 0.968 and F1 0.971. Using trigram similarity alone, the best F1 is 0.889, so the re-scoring stage is worth about 8 points. The median engine latency was about 9 milliseconds and p95 about 28 milliseconds on my laptop. I'm careful about what that means: the variants are synthetic and I generated them, so it measures robustness to those perturbations, not real-world accuracy. There's no frontend; analysts use the Swagger UI. I also know the weak spots, for example generous Jaro-Winkler scores on some unrelated pairs, and I'd add token-frequency weighting next."

> If they ask "Did you use AI?" right after the pitch
"Yes. I used AI coding assistants heavily while building it, the same way many teams do now. I treated the output like code from a colleague: I reviewed it, ran the tests, ran the evaluation, and made sure I can explain every part, which is what I'm doing now. If you'd like, pick any file and I'll walk you through it."

## Limitations and what you would improve next 

Volunteering weaknesses is a strength in interviews: it shows you understand the system beyond the happy path. Each item below says what the limitation is, why it matters, and what you would do.

## 10.1 Matching

**1. Common names hit two hard caps.** Retrieval returns at most **150** candidate names (ordered by trigram score), and `engine.screen()` returns at most **10** entities (`max_results=10`), which is all the API stores. On the full lists, "Mohamed Ali" (individual, no DOB) retrieved exactly 150 candidates, and **49** entities among them scored at or above 0.88, but a case would hold only the top 10. A listed person ranked 11th by score, or cut at the 150 cap, would never be shown to the analyst. *Fix:* return every entity at or above the threshold, raise or remove the cap for alerting, and flag screenings where the candidate cap was reached ("too many matches, add DOB or country").

**2. Jaro-Winkler is generous to short names, and list-side initials over-match.** From the evaluation's false alerts: `Pooja Martin` vs alias `POMOJAC, Marin` (0.944) and `Bright Wave Consulting LLC` vs alias `B&W CONSULTING` (0.954). *Fix:* token-frequency (IDF-style) weighting, so rare tokens like `pomojac` count more than common ones like `martin` or `consulting`; and give the 0.9 initial credit only when the **query** has the initial.

**3. Very short names with a typo can miss retrieval entirely** (`Sietm` vs `SITEM`, correct score 0.000). *Fix:* a second retrieval path on phonetic keys (Double Metaphone), or a lower trigram floor for short queries.

**4. No non-Latin script matching.** The UN list's original-script names (Arabic, Cyrillic…) are stored as aliases of type `original_script`, but a Latin-script query never matches them and nothing transliterates. Only the Muhammad family is canonicalised. *Fix:* ICU transliteration (`Any-Latin`) at ingest and query time, and per-script evaluation.

**5. The normaliser's word lists can remove real name tokens.** `General Electric Company` normalises to `electric` because `general` is in the honorifics list; `Imam Hussain` becomes `hussain`. *Fix:* remove honorifics only at the start of personal names and legal forms only at the end of company names.

**6. Many-to-one token alignment.** In `coverage()`, two query words can both match the same listed word; there is no one-to-one assignment. *Fix:* a proper assignment (Hungarian algorithm on the small token matrix), if evaluation shows it matters.

**7. Country comparison is exact string matching.** `UK` vs `United Kingdom` counts as a mismatch (−0.05), and "linked countries" include addresses and vessel flags. *Fix:* normalise to ISO country codes and separate nationality from address.

## 10.2 Data and ingestion

**8. Parser gaps.** 67 OFAC individuals have DOB text the regexes do not understand (`circa 07 Jul 1966`, `01 Jan 1973 to 31 Dec 1973`). OFAC's **weak a.k.a.** names live inside the remarks text (`a.k.a. 'AWAS, Ali'`) and are not parsed, so they are never screened. *Fix:* more patterns, or move to OFAC's structured XML formats.

**9. No validation of downloads before delisting.** Delisting means "anything not in this file". A truncated or corrupted download would mark thousands of real listings as inactive in one transaction, and screening would silently stop finding them. *Fix:* refuse a load if the entity count drops by more than a few percent versus the previous version, check the file structure, and alert a human.

**10. No rescreening.** When a list updates, existing customers are not screened against new entries. *Fix:* after each load, find added or changed entities and screen the customer base against only that delta, opening cases for new hits.

**11. Only two lists.** No EU, UK or Indian lists, no OFAC non-SDN lists, no PEP or adverse-media data. The parser/`EntityRecord` design makes adding a list a new parser, not a rewrite.

## 10.3 Workflow, security and compliance

**12. One shared API key, no users or roles.** The `reviewer` in a decision is whatever text the client sends, so the audit log's "who" is self-declared. There is no four-eyes rule (the person who escalated could also confirm). *Fix:* real authentication (OAuth/OIDC or per-user keys), roles (L1, L2, admin), and the reviewer taken from the authenticated identity.

**13. The audit trail has gaps.** Rejected (409) decision attempts are not logged; `TRUNCATE` bypasses the trigger; the table owner or a superuser can drop the trigger. *Fix:* log rejected attempts, run the app as a role with only `INSERT`/`SELECT` on `audit_log`, ship audit rows to write-once storage, or hash-chain them.

**14. Idempotency keys are not bound to the request body and never expire.** Reusing a key with a different name silently returns the old result. *Fix:* store a hash of the body and reject mismatches; expire keys after a retention window.

**15. No way to reopen a case.** A wrong final decision can only be addressed by a new screening. That keeps history clean but is clumsy. *Fix:* an explicit, audited `reopen` transition limited to senior roles.

**16. Personal data handling.** Names and DOBs are stored indefinitely in plain columns, and sent to an external LLM if a key is configured. *Fix:* retention rules, encryption at rest, access logging, and an approved data-processing setup (or a self-hosted model) before enabling LLM notes.

**17. No production hardening.** No rate limiting, no structured logging or metrics, no TLS configuration, no deployment; the Docker files were never run.

## 10.4 Evaluation

**18. Synthetic and partial.** The variants are generated by the repo; the run used OFAC only, with entity type but no DOB or country, on a balanced 1,000/1,000 set with one seed; the evaluation keeps 50 results per query while the API keeps 10. *Fix:* real labelled analyst outcomes as ground truth, per-segment metrics (individual vs company, region, script), bootstrapped confidence intervals, a frozen test set, and retrieval recall measured separately ("is the right entity in the 150 candidates?").

## 10.5 What you would build next, in order

1. Return all hits at or above the threshold and flag capped screenings (correctness first).
2. Download validation before delisting (prevents a silent, catastrophic failure).
3. IDF token weighting, then re-run the evaluation and compare with the committed numbers.
4. Phonetic retrieval path for short names.
5. Users, roles and four-eyes; audit rejected attempts; least-privilege database role.
6. Delta rescreening job after each list update.
7. Tests for the concurrency and idempotency races.

> Answering "what would you do with another month?"
"First, correctness on common names: right now a screening stores at most ten hits and retrieval caps at 150 candidates, so for a name like Mohamed Ali some above-threshold matches never reach the analyst. Second, a sanity check before delisting, so a truncated download can't silently deactivate thousands of listings. Then IDF weighting for the false positives I saw in the evaluation, a phonetic retrieval path for short names, and proper users and roles so the audit log's reviewer is an authenticated identity."

## Traps: what not to say 

Each item is a sentence that sounds good but is false or overclaims, followed by what to say instead. One caught exaggeration costs more than ten modest true statements earn.

::: trap "It's production-ready."
**Say instead:** "It's a complete, working portfolio project with 88 tests and CI. For production it would need real users and roles, monitoring, download validation, rescreening and a deployment, which I can describe."

::: trap "It's used by a company" / "AiPrise uses it" / "It's deployed."
**Say instead:** "I built it as a portfolio project modelled on what KYC/AML companies like AiPrise do. It isn't deployed or used by anyone."

::: trap "It's 97 % accurate."
**Say instead:** "On my synthetic test set, at the 0.88 threshold, precision is 0.974 and recall 0.968." (Accuracy is the wrong metric for screening, and "97 % accurate" sounds like a real-world claim.)

::: trap "It catches 97 % of sanctioned people."
**Say instead:** "It caught 96.8 % of 1,000 perturbed real list names that I generated. That measures robustness to those perturbations, not real-world recall."

::: trap "Each API call takes 9 milliseconds."
**Say instead:** "The engine, meaning SQL retrieval plus re-scoring, took 8.9 ms at the median and 27.5 ms at p95 on my laptop. That excludes HTTP and the database writes."

::: trap "I deployed it with Docker" / "it runs in Docker."
**Say instead:** "There's a Dockerfile and compose file, but I haven't run them because I don't have Docker installed. I develop against a portable Postgres, and CI uses the official postgres:16 container."

::: trap "The audit log is immutable" / "tamper-proof."
**Say instead:** "It's append-only at the database level: a trigger rejects UPDATE and DELETE. TRUNCATE and a superuser can still get around it, so production would add a restricted role and write-once storage."

::: trap "Every decision is logged."
**Say instead:** "Every accepted decision is logged with the reviewer, note and from/to status. Rejected attempts, the 409s, aren't logged yet."

::: trap "The AI decides whether it's a match" / "it uses an LLM to classify."
**Say instead:** "Matching is deterministic: string metrics and rules. An LLM can optionally write a summary note; it never decides, and there's a template fallback."

::: trap "The LLM summaries are accurate."
**Say instead:** "I've only tested the template and fallback paths. I haven't called the live API from this repo, so I make no claim about LLM note quality."

::: trap "It uses machine learning for matching."
**Say instead:** "It uses rules and standard string-similarity metrics: trigrams, token-sort ratio and Jaro-Winkler. I'd consider ML only with real labelled analyst decisions."

::: trap "It screens against all the major sanctions lists."
**Say instead:** "It screens against the OFAC SDN list and the UN Security Council consolidated list. Adding EU, UK or Indian lists means writing a parser into the same record shape."

::: trap "It handles names in any script."
**Say instead:** "It handles Latin-script variants. Original-script names from the UN list are stored, but nothing transliterates them yet."

::: trap "Using UNION made the query 14 times faster."
**Say instead:** "The UNION guarantees each operator gets its own GIN index scan; with OR, the planner can fall back to a sequential scan." (The 360 ms vs 25 ms figures are not in any committed output and did not reproduce.)

::: trap "It returns every match above the threshold."
**Say instead:** "It returns up to ten entities at or above the threshold, after retrieving up to 150 candidates. For very common names that's a real limitation I'd fix first."

::: trap "The concurrency handling is tested."
**Say instead:** "Decisions take a row lock with SELECT FOR UPDATE. I verified the two-analyst race by hand; there isn't an automated test for it yet."

::: trap "The trigram similarity is the match score."
**Say instead:** "Trigram similarity only selects candidates. The final score comes from rapidfuzz re-scoring plus adjustments; trigram-only scoring peaks at F1 0.889 versus 0.971."

::: trap "Jaro-Winkler is an edit distance."
**Say instead:** "Jaro-Winkler is a similarity based on matching characters within a window and transpositions, with a bonus for a shared prefix. Levenshtein is the edit distance."

::: trap "0.88 is the industry-standard threshold."
**Say instead:** "0.88 had the best F1 on my evaluation. In practice the threshold is a risk-appetite decision made by compliance, and it's configurable per request."

::: trap "It's open source under the MIT licence."
**Say instead:** "The code is public on GitHub. There's no licence file yet." (Don't invent one.)

::: trap "I wrote every line myself" / "I didn't use AI."
**Say instead:** "I used AI coding assistants heavily while building it. I reviewed and tested everything, and I can explain every part."

::: trap "It's a KYC platform."
**Say instead:** "It's the sanctions screening part of KYC/AML: one name against two lists, with a case workflow. It doesn't verify identity documents or monitor transactions."

::: trap "The tests cover everything" / "100 % coverage."
**Say instead:** "There are 88 tests, 23 of them against a real Postgres. Gaps I know about: concurrency races, the live LLM call, the CLI and the Docker files." (Coverage was never measured.)

::: trap "Reordered names always match."
**Say instead:** "Recall on reordered names was 99.7 % at 0.88, 331 of 332."

::: trap Making up numbers you don't remember.
**Say instead:** "I don't remember the exact figure; it's in `docs/eval-results.json`, and the headline is precision 0.974 and recall 0.968 at 0.88."


---

<!-- file: projects/satellite-tile-prep.md -->

# Satellite image prep (satellite-tile-prep)

Repo: https://github.com/RutuK2005/satellite-tile-prep

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## The 30-second, 2-minute and 5-minute explanations 

These are written to be spoken. They are honest about three things: the model was the team's work, the repo is a later rebuild rather than the code you ran at the hackathon, and the repo itself contains no model. Learn the 30-second version word for word; for the longer ones, learn the order of ideas and let your own words fill in.

## The 30-second version

> "At an ISRO hackathon my team built a super-resolution model, which takes a blurry low-resolution satellite image and predicts a sharper one. My part was the data preparation. Satellite images are huge 16-bit files, so I cut them into small overlapping tiles, normalised each spectral band, skipped tiles that were mostly empty or cloudy, and made matched low-res and high-res pairs for training. Afterwards I rebuilt that pipeline properly as an open-source Python tool called satellite-tile-prep. It has a command-line interface, runs scenes in parallel, stitches the model's output tiles back into one image without seams, and has 47 test functions."

## The 2-minute version

> "The project comes from an ISRO hackathon. My team trained a super-resolution model, and I owned the data pipeline that fed it.

The problem is that a satellite scene is not like a phone photo. A Sentinel-2 tile is about 11,000 by 11,000 pixels, it has several spectral bands like blue, green, red and near-infrared, and the values are 16-bit reflectance numbers, not 0 to 255. A neural network can't take that in one go, so the first step is tiling: I cut each scene into 256-pixel tiles that overlap by 32 pixels, and I mirror-pad the edges so the last row and column of tiles are complete.

Before tiling I normalise each band to roughly 0 to 1. I use the 2nd and 98th percentiles instead of the minimum and maximum, because one very bright cloud or glint pixel would otherwise squash all the real data into a tiny range. The normalisation numbers are saved to JSON, so the model sees exactly the same transform at training and at inference, and we can convert outputs back to real units.

Then each tile goes through simple quality rules: skip it if it's mostly nodata, like the black edge of the satellite's swath, mostly bright cloud, or completely flat. Every tile, kept or skipped, goes into a manifest CSV with the reason.

To make training data, I take each kept tile as the high-resolution target and create the low-resolution input by blurring it, shrinking it four times with bicubic interpolation, and optionally adding noise. For augmentation I apply the same random flip or rotation to both images, so the pair stays aligned.

After the model runs, a stitch step puts the output tiles back together, blending the overlaps with weights that fade towards each tile's edge, so you don't see seams.

At the hackathon this was a set of scripts. Later I rebuilt it as a proper package with a CLI, multiprocessing across scenes, and tests. One test tiles a scene and stitches it back with min-max normalisation and no skipping, and checks that the result equals the original exactly."

## The 5-minute version

Use this when the interviewer says "walk me through it" and gives you room. It follows the order of the pipeline. Pause after each paragraph; if they jump in with a question, that is a good sign.

> **Context.** "This started at an ISRO hackathon. Our team's idea was super-resolution: given a low-resolution satellite image, predict a higher-resolution one. That's useful because high-resolution imagery is expensive and covers small areas, while lower-resolution imagery is free and covers everything. My teammates worked on the model; I owned the data side, which turned out to be a big chunk of the work. Later I rewrote my part as a clean open-source tool, satellite-tile-prep, so I could show it properly. The repo is the preprocessing pipeline only; it doesn't include the model.

**The data.** Satellite images are multi-band rasters. For Sentinel-2 the useful 10-metre bands are blue, green, red and near-infrared, stored as 16-bit integers that are reflectance times 10,000. There are also nodata pixels, which are zeros outside the area the satellite imaged, and clouds. All of that has to be handled before anything reaches a model.

**Loading.** I load images with OpenCV using the 'unchanged' flag. The default flag would silently convert a 16-bit, four-band image into 8-bit colour and throw away most of the precision. Everything inside the tool is kept as height by width by bands, even single-band images, so no other code needs special cases.

**Normalisation.** Every method is the same formula, value minus an offset, divided by a scale, per band. For percentile normalisation the offset is the 2nd percentile and the scale is the distance to the 98th, and results are clipped to 0 to 1. Min-max and z-score are options too. I estimate the percentiles from a random sample of up to 500,000 valid pixels per scene, excluding nodata, which is much cheaper than sorting a hundred million values. The fitted numbers go into a small JSON file, which you can compute once over the whole dataset so every scene uses the same mapping.

**Tiling.** Tiles are 256 pixels with a 32-pixel overlap, so the window moves 224 pixels each step. The number of tiles per side is the ceiling of the remaining length over the stride, plus one. If the scene isn't an exact fit, I reflect-pad the bottom and right edges only, which means a tile's offset in the padded image is also its offset in the original. Tiles are NumPy views, so cutting them doesn't copy data.

**Filtering and the manifest.** For each tile I compute the fraction of nodata pixels from the raw values, the fraction of pixels that are bright in every band, which is my simple cloud rule, and the average per-band standard deviation. If nodata is above 20%, cloud above 30%, or the deviation is below 0.02, the tile is skipped. Every tile gets a row in manifest.csv with its scene, position, offsets, the stats file used, whether it was kept and why. That makes the dataset traceable and lets you re-filter later without re-tiling.

**Pairs.** For training pairs, the tile is the high-resolution target. The low-resolution input is the tile after a Gaussian blur, which stands in for the sensor's optical blur and also prevents aliasing, then a bicubic downscale by 2 or 4, then optional Gaussian noise. For augmentation I pick one of the eight flips and rotations of a square and apply it to both images. If you transformed them separately, the model would learn nonsense. A test checks that augmenting then degrading gives the same result as degrading then augmenting. Every tile uses its own seeded random generator, so runs are reproducible.

**Parallelism and robustness.** The tile step runs one scene per process with ProcessPoolExecutor. I used processes rather than threads because the per-tile loop is Python code, and Python's global interpreter lock would stop threads running it in parallel. Each scene is wrapped in a try/except, so one corrupt file is logged and skipped instead of killing a long batch.

**Stitching.** After the model has processed the tiles, the stitch step reads the offsets from the manifest and rebuilds the scene as a weighted average. With feather blending each tile's weight ramps down linearly towards its edges inside the overlap band, which hides seams where neighbouring model outputs disagree slightly. If the model's tiles are four times bigger, that's detected and the offsets are scaled. Optionally it converts back to the original 16-bit units.

**Testing.** There are 47 test functions, which run as 57 cases. The most important one tiles a scene, stitches it back with min-max scaling and no skip rules, and checks the 16-bit result is identical to the original, pixel for pixel. CI runs ruff and pytest on every push.

**What I'd do next.** Keep georeferencing using rasterio, which OpenCV drops; use the Sentinel-2 cloud mask instead of my brightness rule; read huge scenes in windows instead of loading them whole; and add a PyTorch Dataset that reads the pairs file directly."

## If they ask "what exactly did you do?"

> "At the hackathon, I wrote the preprocessing: tiling the imagery, normalising it, and producing the low-res and high-res pairs the model trained on. My teammates handled the model architecture and training. The open-source repo is my own later rebuild of that preprocessing, written with the help of AI coding assistants, and I've gone through, tested and can explain every part of it."

:::trap
"I built a super-resolution model for ISRO." The repo has no model, and the model was the team's. Say instead: "I built the data pipeline for our team's super-resolution model."

15. Cheat sheet

One line: the data pipeline for my team's ISRO-hackathon super-resolution model, rebuilt by me as an open-source, tested CLI. It tiles big 16-bit multispectral scenes, normalises per band, skips junk tiles, makes aligned LR/HR pairs, and stitches model outputs back without seams. No model in the repo.

Pipeline (4 commands)

stats: fit_stats, ≤500k valid px/scene, per-band p2/p98 → JSON (offset, scale)

tile: run_tiling → process_scene per process: load, normalise, grid, reflect-pad, cut views, filter, save .npy, manifest row

pairs: make_pairs: blur σ1 → bicubic ↓scale → noise → clip; same dihedral k on LR+HR

stitch: stitch_scene: manifest offsets × k, feather blend, crop, optional invert; holes = 0

Modules

io IMREAD_UNCHANGED, always (H, W, C)

normalize NormStats apply / invert / save / load

tiling make_grid, pad_to_grid, iter_tiles

filters evaluate_tile: nodata → cloud → low_variance

degrade degrade, dihedral, augment_pair

stitch blend_weights, stitch_tiles

pipeline workflows + pool + manifest; cli argparse

Key maths

norm = (raw − offset) / scale; raw = norm × scale + offset, rint, clip

stride = tile − overlap = 224; n = ceil((L − tile)/stride) + 1

1536 → 7 tiles/side, padded 1600; 10,980 → 49, padded 11,008

ramp = min(1, (d + 1)/(overlap + 1)); window = outer(ramp, ramp)

out = Σ wᵢ·tileᵢ / Σ wᵢ (divide only where covered)

overlap cost (256/224)² ≈ 1.31×

Defaults

tile 256, overlap 32, percentile 2–98, nodata 0

skip: nodata > 0.2, cloud (≥ 0.9 all bands) > 0.3, std scale 4 (2/3/4/8; tile must divide), blur 1.0, noise 0, augment 0, seed 0

workers min(4, CPUs), blend feather

Numbers (all reproduced)

47 test functions → 57 cases, all pass; ruff clean; CI 3.12 + 3.13

Demo: 3 × 49 = 147 tiles, 127 kept, 18 nodata, 2 cloud

254 pairs with --augment 1; HR 256², LR 64²

Red band stats: p2 354, p98 5039

Exact round trip: max diff 0 (test + full 1536² scene)

Exact round trip: the flags

tile --method minmax: no clipping

--no-filter: no holes

--nodata none: zeros count in min

stitch --denormalize: back to uint16

Why exact: same value under every weight; float error ~1e-7 ≪ 0.5 → rint

Test: test_pipeline.py::test_tile_then_stitch_restores_original

Why each choice

Percentile: clouds/glint can't squash contrast

Saved stats: same transform train + inference; invertible

Reflect pad: zeros look like nodata; bottom/right keeps offsets

Blur first: anti-alias + PSF stand-in

Same k for LR/HR: alignment; flips/rot90 commute with degrade

Processes: GIL; per-scene independence; small pickles

[seed, i]: per-tile reproducible randomness

Limitations (say them first)

No georeferencing (OpenCV) → rasterio next

Brightness cloud rule → SCL mask

Whole scene in RAM (~6 GB/worker full S2) → windowed reads

One scene = one core; failures don't change exit code

Synthetic blur ≠ real PSF; no Dataset/metrics in repo

--scale 3 fails with tile 256; nodata inside kept tiles → offset

Honesty lines: "My team built the model; I built the data pipeline." · "The repo is my later rebuild, not the hackathon scripts." · "Yes, I used AI coding assistants; I've reviewed, tested and can explain every part."

## Limitations and what I'd improve next 

Interviewers trust candidates who know the weak spots of their own work. Every item here is checked against the code. The first five are also in the README, so you are agreeing with your own documentation; the rest are things I found while checking.

## Limitations the README already states

1. **No georeferencing.** OpenCV reads pixels only, so outputs lose their coordinates and CRS. A stitched result cannot be dropped onto a map. *Fix:* read and write with rasterio when it is installed, and carry the transform per tile (a tile's transform is the scene's transform shifted by its `(y, x)` offset).
2. **Brightness-only cloud rule.** Misses thin cloud and cloud shadow, can flag bright roofs, sand or snow, and depends on the normalisation. Clouds also inflate the 98th percentile, so land comes out dark. *Fix:* use the Sentinel-2 SCL mask both when sampling statistics and when filtering tiles.
3. **Parallel only across scenes.** One huge scene runs on one core. *Fix:* split a big scene into strips or blocks of tile rows and process those in parallel.
4. **Synthetic degradation.** One fixed Gaussian blur, bicubic downscale and Gaussian noise per run; real sensors differ. *Fix:* randomise `blur_sigma` and `noise_std` per pair (and record them in `pairs.csv`), or estimate the real PSF; validate on real LR imagery.
5. **No training data loader.** *Fix:* a PyTorch `Dataset` that reads `pairs.csv` and returns `(lr, hr)` tensors, transposed to channels-first.

## Limitations I found while checking the code

6. **Whole scenes are loaded into memory, several times over.** The raw scene, its float32 normalised copy and padded copies of both exist at once inside `process_scene`. For a full 4-band Sentinel-2 tile that is roughly 6 GB per worker. *Fix:* windowed reading, and normalising per tile instead of per scene.
7. **The exact round trip depends on sampling.** Min and max are estimated from at most 500,000 sampled pixels per image. On bigger scenes a unique extreme pixel can be missed and then clipped; my 1000 × 1000 test with one bright pixel came back with a maximum difference of 5,001. *Fix:* compute exact min and max (cheap: one pass, no sorting) and sample only for percentiles.
8. **Nodata inside kept tiles is not restored.** A kept tile may be up to 20% nodata. Those zeros are normalised like dark ground (the model sees them), and after `--denormalize` they come back as each band's offset instead of 0. On the demo, 8,616 such pixels in `synthetic_01` came back as (252, 553, 354, 2177). Only areas with no tile at all are reset to 0. *Fix:* store a nodata mask per tile (or re-derive it from the source) and reapply it after stitching.
9. **`--scale 3` crashes with the default tile size.** The CLI and README offer 2, 3, 4 and 8, but 256 is not divisible by 3, and the error arrives as a traceback from inside `degrade`. *Fix:* validate `tile_size % scale == 0` once at the start of `make_pairs` and print a clear message.
10. **Failures are invisible to scripts.** Failed scenes are logged but not recorded in the manifest, and `tileprep` still exits with status 0. A hard worker crash (out of memory) breaks the whole pool. There is no retry or resume. *Fix:* a per-scene status table, a non-zero exit code on any failure, and skipping already-finished scenes on re-run.
11. **Storage is heavy.** One float32 `.npy` per tile (1 MiB each) is twice the raw size and creates many small files. *Fix:* float16 or uint16 tiles, sharded formats, or on-the-fly tiling from the manifest.
12. **Only `tile` is parallel.** `stats`, `pairs` and `stitch` run in one process. `pairs` would parallelise easily, because every tile already has its own seeded generator.
13. **Augmented copies can repeat.** With `--augment 2` or more, each copy draws k independently, so two copies of the same tile can be identical.
14. **More than 4 bands is half-supported.** Reading falls back to rasterio (untested), and writing through OpenCV failed for 5+ bands in my check, so stitched output would have to be `.npy`.
15. **Testing gaps.** CI runs only on Ubuntu; no real satellite data; the rasterio path, the scripts and z-score with filters are untested; no coverage measurement.
16. **Small portability detail.** The manifest's `source` column stores `str(path)`, so it has backslashes on Windows, while `tile_path` and `stats_path` always use forward slashes.

## What I would build next, in order

1. Validate `--scale` against the tile size up front and exit non-zero when any scene fails (small, high value).
2. Keep georeferencing with rasterio and write stitched GeoTIFFs.
3. Use the SCL band for cloud and shadow masking in both statistics and filtering, and reapply nodata masks after stitching.
4. Windowed reading so a full Sentinel-2 tile fits comfortably in memory, and block-level parallelism inside a scene.
5. Randomised degradations per pair, recorded in `pairs.csv`.
6. A PyTorch `Dataset` over `pairs.csv`, plus a small evaluation script computing PSNR and SSIM of bicubic versus a model.
7. CI on Windows as well as Linux, and a coverage report.

> When asked "what are the limitations?"
"Three big ones. It uses OpenCV, so it drops georeferencing; rasterio is the fix and it's the next thing I'd add. The cloud rule is just 'bright in every band', which misses shadows and thin cloud, so I'd use Sentinel-2's own cloud mask. And it loads whole scenes into memory, which is fine for a demo but would need windowed reading for full 11,000-pixel tiles. Smaller things: the synthetic blur is a simplification of real sensors, and a failed scene is logged but doesn't change the exit code."

## Traps: things not to say 

Each of these would be easy to say in the flow of an interview, and each can be checked against your public GitHub. Next to each is what to say instead.

:::trap "I built a super-resolution model for ISRO."
The repo has no model, and the model at the hackathon was your team's work.

**Say instead:** "I built the data pipeline for my team's super-resolution model at an ISRO hackathon, and later rebuilt it as an open-source tool."

:::trap "This is the code we used at the hackathon."
The README says the hackathon work was "a pile of one-off scripts" and this repo is those steps redone as one tool. The git history shows the code committed in November 2026.

**Say instead:** "At the hackathon it was a set of scripts; this repo is my clean rebuild of the same steps, with tests."

:::trap "Stitching always gives back the exact original image."
Only with `--method minmax --no-filter --nodata none` on the tile step and `--denormalize` on stitch, and on large scenes only if the sampled min and max are the true ones. The default percentile mode is lossy on purpose.

**Say instead:** "The tiling and stitching machinery is lossless: with min-max scaling and no skipping, a test reconstructs the original uint16 image exactly."

:::trap "It has 47 tests" (when someone has just run pytest and seen 57).
Both numbers are right, but say which is which.

**Say instead:** "47 test functions, which pytest runs as 57 cases because some are parametrised."

:::trap "It's 4× faster with multiprocessing" (or any speed-up number).
You never benchmarked at scale. On the demo, 3 workers were only slightly faster than 1.

**Say instead:** "It runs one scene per process, so it scales with cores across many scenes. I haven't benchmarked it at scale; on the small demo the gain is small because process start-up dominates."

:::trap "It processes full Sentinel-2 tiles easily."
It loads whole scenes and makes several float32 copies: roughly 6 GB per worker for a full 4-band tile. It was only run on synthetic 1,536-pixel scenes.

**Say instead:** "It's tested on synthetic scenes. For full 11,000-pixel tiles I'd use one or two workers, and the real fix is windowed reading."

:::trap "It detects clouds."
It flags pixels that are bright in every band. That's a heuristic, not cloud detection.

**Say instead:** "It skips tiles that are mostly bright in every band, a simple cloud heuristic. Real cloud masking would use Sentinel-2's SCL band."

:::trap "The outputs are GeoTIFFs" or "it keeps coordinates."
OpenCV drops georeferencing. Outputs are plain TIFFs or `.npy` files with no CRS.

**Say instead:** "It doesn't keep georeferencing yet; that's the first thing I'd add with rasterio."

:::trap "It supports any number of bands."
Reading more than 4 bands depends on the optional, untested rasterio path, and writing through OpenCV failed for 5+ bands when checked.

**Say instead:** "It's built and tested for up to 4 bands through OpenCV; more bands need rasterio, which is an optional, untested path."

:::trap "It supports 2×, 3×, 4× and 8×" (without the condition).
`--scale 3` with the default 256-pixel tiles raises an error, because 256 isn't divisible by 3.

**Say instead:** "The pairs step accepts 2, 3, 4 or 8, as long as the tile size divides by the scale, so 3× needs tiles like 192 or 240."

:::trap "I trained it on real ISRO / Sentinel-2 data and got X dB PSNR."
The repo has no metrics and no real data. Any figure from the hackathon must be one you actually remember and can explain.

**Say instead:** "The repo prepares data; it doesn't evaluate a model. For evaluation I'd compare against bicubic with PSNR and SSIM on held-out scenes."

:::trap "I didn't use any AI tools" (or being evasive about it).
The code was written with heavy AI help, and dishonesty here is a bigger risk than the fact itself.

**Say instead:** "Yes, I used AI coding assistants. I reviewed every module, ran the tests and the demo, verified the README numbers, and I can explain every design decision and limitation."

:::trap "I wrote it in a couple of evenings" or "it took months."
Both invite awkward follow-ups. The history shows the code going in on one day, 11 November 2026, with README revisions later.

**Say instead:** "The rebuild came together quickly because I knew the steps from the hackathon and used AI assistance; most of my time since has gone into verifying and understanding it."

:::trap "Overlap doesn't cost anything."
At 256/32 you process about 31% more tiles than without overlap.

**Say instead:** "Overlap costs about 30% more tiles at these settings, and it buys seam-free stitching."

:::trap "Percentile normalisation is lossless" or "min-max is always better."
Percentile clipping deliberately discards the tails; min-max is lossless but lets outliers ruin contrast.

**Say instead:** "Percentile is the default because it's robust to clouds and glint; min-max is there when you need an exact inverse."


---

<!-- file: projects/sim-telemetry.md -->

# Driving-simulator telemetry (sim-telemetry)

Repo: https://github.com/RutuK2005/sim-telemetry

The stories below are written to be spoken. The interviewer uses them to know what a good answer contains; the candidate should explain in his own words, not recite.

## Your story: 30 seconds, 2 minutes, 5 minutes 

Interviewers open with "Tell me about this project." Have three lengths ready. Start with the short one and offer to go deeper; let the interviewer pull the longer versions out of you. Each version is written to be spoken: short sentences, first person, honest about the team versus you.

## The 30-second version

> 30 seconds (about 90 words)
"For Smart India Hackathon 2025, my team built a low-cost driving-simulator rig: a 3D-printed wheel on a 600 PPR encoder, pedal potentiometers, paddle shifters and force feedback, run by an Arduino Leonardo, for about ₹6,700, roughly a fifth of a Logitech G29. We won our college's internal round. My part was the Python telemetry capture over serial. Afterwards I rebuilt that telemetry side properly as an open-source project: a CRC-checked binary protocol, a parser that survives corrupted bytes and counts dropped packets, a background reader thread, CSV and Parquet logging, and a live FastAPI WebSocket dashboard, with 49 automated tests."

## The 2-minute version

> 2 minutes (about 300 words)
"At Smart India Hackathon 2025 my team, X86, worked on a smart-vehicles problem. The idea was that self-driving models need a lot of labelled driving data, and collecting it on real roads is expensive and risky. So we built a driving-simulator rig and connected it to the CARLA simulator. The wheel, column, pedals and paddles are 3D-printed. Steering is read by a 600 pulse-per-revolution optical encoder geared 1:4 to the wheel, so one wheel turn gives 2400 counts. The pedals turn potentiometers, the paddles press limit switches, and a DC motor with an IBT2 driver gives force feedback. The whole rig cost about ₹6,700, around 80% cheaper than a Logitech G29. We won our college's internal round.

My job at the hackathon was the Python side that captured telemetry from the Arduino with PySerial.

After the hackathon I rebuilt that telemetry software from scratch, because the hackathon version was quick and fragile. A serial port only gives you a stream of bytes, so I designed a 20-byte binary frame: two sync bytes, a length, a sequence number, a timestamp, the six readings as scaled integers, and a CRC-16. The parser finds frames in the stream, rejects anything with a bad CRC, resynchronises after corruption by skipping just one byte, and counts dropped packets from gaps in the sequence numbers. Reading happens in a background thread that feeds a bounded queue, so the serial port is always drained even if the disk or browser is slow. From the queue, frames go to a CSV or Parquet logger, to rolling statistics like packet rate, drop rate and latency, and to a FastAPI server that pushes batches to a Chart.js dashboard over a WebSocket ten times a second.

It also runs without the rig. A small lap simulator drives a car around a track and produces the same frames, so I could test everything: 49 pytest tests including fuzz tests, running in GitHub Actions."

## The 5-minute version

Use this when the interviewer says "walk me through it" or gives you a whiteboard. It follows the data, which is the easiest way to stay organised. The bracketed notes tell you when to draw.

> 5 minutes (about 750 words)
**The problem.** "At SIH 2025 our team took a smart-vehicles problem statement. Commercial sim wheels are made for gaming, not for measuring how someone drives, and they're expensive. We built our own rig that logs everything, aimed at two uses: collecting labelled driving data for self-driving research in CARLA, and driving tests where a learner gets a detailed report instead of a pass or fail.

**The rig, which was a team effort.** The wheel, column, gears, paddles and pedal box are 3D-printed. An Arduino Leonardo reads everything. We picked the Leonardo because it has native USB, so Windows sees it as a game controller without drivers. Steering uses a 600 PPR optical encoder geared 1:4, which gives 2400 counts per wheel turn, about 0.15 degrees per count. Three 20k potentiometers read the accelerator, brake and clutch through the Arduino's ADC, and two limit switches are the paddle shifters. For force feedback, CARLA's physics produces a steering force, a PC tool called the EMC Utility sends it to the Leonardo, and the Leonardo drives a 37JGB DC motor through an IBT2 motor driver. The total was about ₹6,700, around a fifth of a Logitech G29. We won the college internal round.

**My part at the hackathon** was the telemetry capture in Python with PySerial.

**The rebuild.** Afterwards I rewrote the telemetry side as an open-source project called sim-telemetry, and made it robust. [Draw: device → transport → parser → queue → logger / stats / dashboard.]

**First, the protocol.** A serial link delivers bytes with no message boundaries, and bytes can be corrupted or lost. So every packet is a fixed 20-byte frame: sync bytes AA 55, a length byte, a 16-bit sequence number, a 32-bit millisecond timestamp, then steering in tenths of a degree, throttle, brake, gear, speed in hundredths of a km/h, and rpm, all as little-endian integers, and finally a CRC-16 over everything after the sync. Integers instead of floats keep it small and easy to produce on an 8-bit microcontroller. [Draw the 20 boxes.]

**Second, the parser.** It keeps a buffer, searches for AA 55, checks that the length byte is sane, waits for the full frame, and verifies the CRC. If anything fails it skips just one byte and searches again, because a real frame might start inside the bytes it just rejected. Gaps in the sequence numbers give the number of dropped packets, using modular arithmetic so the wrap from 65535 to 0 isn't counted as a loss.

**Third, threading.** Reading runs in a background thread that pushes decoded frames into a bounded queue of 1000. If the consumers fall behind on a live source, the queue drops the oldest frame, because the newest data matters most and blocking would just overflow the OS serial buffer. For a recorded file, it blocks instead, since nothing is lost by waiting.

**Fourth, the consumers.** The `record` command writes CSV, flushed every 50 rows, or Parquet, written at the end, and prints rolling stats every second: packet rate, drop rate and latency. Latency is tricky because the Arduino and PC clocks aren't synchronised, so I measure each frame's delay relative to the best frame seen. The `serve` command runs FastAPI. An asyncio task drains the queue every 100 ms and pushes one JSON batch to each browser over a WebSocket, where Chart.js draws speed, steering, throttle and brake.

**Fifth, testing without hardware.** A lap simulator computes a physically sensible speed profile around a track, turns it into throttle, brake, steering, gear and rpm, and emits real frames. It can also inject noise: dropped frames, bit flips and garbage bytes. Transports let the same code read from a real COM port, PySerial's `loop://` loopback, the in-process simulator or a saved capture file. There are 49 pytest tests, including fuzz tests that bury 2000 frames in random garbage and fake sync words and check that every frame comes out. GitHub Actions runs lint and tests on Python 3.12 and 3.13. A benchmark script decodes over 130,000 frames per second on my laptop, more than 200 times what a 115200-baud link can carry, so pure Python is fine.

**What I'd do next:** add the clutch to the frame with a version bump, send force-feedback settings back to the device using the same framing, flash and validate the reference firmware on the real rig, and add lap detection."

:::warn Know your hackathon version
An interviewer may ask: "If the Leonardo appeared to the PC as a game controller through the EMC Utility, how did your PySerial script get data?" The repo does not record how your hackathon script was wired up. Answer from memory, in one or two honest sentences. If you are unsure of a detail, say so: "That was a quick script during the hackathon. The repo is a clean rebuild, and I can walk you through that in depth." Do not describe the rebuild's CRC, threads or dashboard as if they ran at the hackathon. The README says plainly: "This repo is my standalone rebuild of the logging side, not the code we ran at the hackathon."

## Who did what: the honest split

| Part | Who | Evidence |
|---|---|---|
| Rig hardware: 3D-printed wheel, column, gears, paddles, pedal box; wiring; Leonardo; encoder; pots; switches; motor and driver | Team X86 (you were one member) | `docs/hardware.md`, photos |
| EMC Utility setup, CARLA integration, force-feedback path | Team | `docs/hardware.md` "How data flows" |
| Python/PySerial telemetry capture at the hackathon | You | Your account. That code is not in this repo. |
| `sim-telemetry` repo: protocol, parser, reader, stats, logger, analysis, dashboard, simulator, transports, tests, CI, benchmark, reference firmware | You, written with help from AI coding assistants, then reviewed and tested by you | Git history: 12 commits, 11–19 Nov 2026 |
| Reference Arduino sketch in `firmware/` | You (rebuild era). **Never flashed to the rig.** | Comment at the top of the `.ino`, README "Firmware" |

## Limitations and what you'd improve next 

Volunteering limitations shows you understand the system rather than having memorised it. Each item gives the limitation and the fix.

## Honest limitations

**Hardware and validation**

1. **Never run against the real rig.** The reference firmware has not been flashed, so every number (drop rates, latency, CRC errors) comes from the simulator or the loopback port. The README says exactly this. *Fix:* flash the sketch, calibrate the pedals, record real sessions, and measure.
2. **Firmware gaps** (a reference sketch, not production): speed and rpm are always sent as 0; the clutch pot is wired but not read; the paddle switches have no debounce, so one press could count as several shifts; pedal calibration is a placeholder (full ADC range = 0–100 %); steering assumes the wheel is centred at power-up; the 50 Hz timing drifts slightly and breaks at the 49.7-day `millis()` wrap. *Fix:* a 10–20 ms debounce, per-pedal min/max calibration, `now - last >= PERIOD` timing, a centring step.

**Protocol**

3. **No clutch field and no explicit version number.** The length byte is the only "version". *Fix:* a v2 payload with a version byte and the clutch, which old hosts already skip safely as `unsupported_payload`. One subtlety: those skipped frames don't update the sequence tracking, so in a stream mixing v1 and v2 frames, the skipped ones would show up as drops.
4. **One direction only.** No PC → device messages, so no force-feedback settings or calibration commands. *Fix:* reuse the same framing for commands (on the README's list of next steps).

**Host software**

5. **Parquet is held in memory until the end.** A crash loses the whole session, memory grows with session length, and a missing `pyarrow` only fails at `close()`. *Fix:* check for pyarrow at start-up and write row groups with `pyarrow.parquet.ParquetWriter`.
6. **`serve --baud` is ignored.** `create_app` has no baud parameter, so the dashboard always opens real ports at 115200. *Fix:* pass it through to `open_transport`.
7. **Latency is relative, and drifts.** Clock drift between the Arduino crystal and the PC isn't corrected, and `received_at` uses wall-clock `time.time()`. *Fix:* fit offset against time (or take a windowed minimum) and use a monotonic clock for intervals.
8. **Drop counting is done three times** (parser, `RollingStats`, `analysis.py`) with slightly different meanings: the parser counts link losses only, the other two also include queue overflows. Good to explain, but it could be centralised.
9. **Rare end-of-stream race in `reader.frames()`**: one last frame can be left in the queue (6.6). *Fix:* drain once more after the thread has stopped.
10. **Dashboard scaling:** sends to clients one after another, no authentication, CDN dependency for Chart.js, single rig. *Fix:* concurrent sends with timeouts, bundle Chart.js locally, per-rig channels.
11. **No lap detection or lap comparison** in the analysis (on the README's list of next steps). The simulator counts laps internally, but nothing in `analysis.py` detects them.

**Process**

12. **CI runs on Linux only** (development and demos are on Windows); no coverage, JavaScript tests or benchmark tracking. **The simulator is idealised**: a "perfect" driver on a quasi-steady-state model, for plausible test data, not research.

## What you'd do next, in order

> "If you had two more weeks, what would you do?"
"First, put the reference firmware on the real rig: add debouncing and pedal calibration, then record real sessions so I have genuine numbers for noise and latency instead of simulated ones. Second, version the protocol: add a version byte and the clutch field, and use the same framing in the other direction for force-feedback settings. Third, make long sessions safe: stream Parquet in row groups and fix the small issues I know about, like passing the baud rate through to the dashboard. Then I'd add lap detection so a driver can compare laps."

## Traps: things not to say 

An interviewer who catches one overclaim stops trusting everything else you said. Each trap below is something that is easy to say by accident, followed by why it's wrong and what to say instead. The first four matter most.

:::trap "We won SIH" / "I'm an SIH winner"
**Why it's wrong:** your team won the **college internal round**, the institute-level selection before the national hackathon.

**Say instead:** "We won our college's internal round of Smart India Hackathon 2025."

:::trap "It's 77 % cheaper than a G29"
**Why it's wrong:** ₹6,700 ÷ ₹33,749 = 19.9 %, so it is 80.1 % cheaper. 77 % is simply an incorrect figure.

**Say instead:** "About one-fifth of the price of a Logitech G29: ₹6,700 against ₹33,749, so roughly 80 % cheaper."

:::trap "I built the rig" / "I built the whole simulator myself"
**Why it's wrong:** the rig was a team build. Your part at the hackathon was the Python/PySerial telemetry capture. The repo is your later rebuild of that software.

**Say instead:** "My team built the rig. I wrote the telemetry capture at the hackathon, and afterwards I rebuilt the telemetry software on my own as sim-telemetry."

:::trap "The parser does 186K frames per second"
**Why it's wrong:** that figure came from one best-case run reported in an earlier README. A careful re-measurement on the same laptop gave 131–137K frames/s, and the README now says "over 130,000".

**Say instead:** "Over 130,000 frames per second on my laptop with `scripts/bench_parser.py`. It depends on the machine, so I'd quote whatever it measures on yours. Either way it's over 200 times what the serial link can carry."

<table class="compact">
<tr><th>Don't say</th><th>Why it's wrong</th><th>Say instead</th></tr>
<tr><td>"The pipeline handles 130K frames/s"</td><td>The benchmark times the parser alone on in-memory data</td><td>"The parser alone does over 130K frames/s; it's not the bottleneck."</td></tr>
<tr><td>"This is the code we ran at the hackathon"</td><td>The README says it is a standalone rebuild, not the hackathon code</td><td>"It's my rebuild of the telemetry side, done after the hackathon."</td></tr>
<tr><td>"The firmware runs on our rig"</td><td>The reference sketch has never been flashed to the rig</td><td>"It's a reference sketch for the rig's sensors; flashing and validating it is my next step."</td></tr>
<tr><td>"My code integrates with CARLA"</td><td>No code in the repo touches CARLA; that was the team's setup via the EMC Utility</td><td>"The team's rig drove CARLA through the EMC Utility; my repo logs the device's own serial stream."</td></tr>
<tr><td>"My software does force feedback"</td><td>Force feedback was the team's hardware path; the repo has none</td><td>"Force feedback was on the rig; sending FFB settings with the same framing is a next step."</td></tr>
<tr><td>"Latency is 1 ms end to end"</td><td>The latency figure is relative to the best frame, not one-way</td><td>"It's relative latency, the excess over the fastest frame, because the clocks aren't synchronised."</td></tr>
<tr><td>"Tested on the real rig; real drop rate is X %"</td><td>Only the simulator and loopback port have been used</td><td>"So far it's been run against the simulator and PySerial's loopback; I don't have real-hardware numbers yet."</td></tr>
<tr><td>"The firmware reads all three pedals"</td><td>It reads throttle and brake; the clutch pin is declared but not read</td><td>"The rig has three pedal pots; the sketch sends throttle and brake. The clutch needs a v2 payload."</td></tr>
<tr><td>"It never loses data" / "zero packet loss"</td><td>Live overflows drop the oldest frames; corrupted frames are rejected</td><td>"It never loses data silently. Every loss is detected and counted."</td></tr>
<tr><td>"The CRC guarantees the data is correct"</td><td>About 1 in 65,536 heavily corrupted frames can still pass</td><td>"It catches all single-bit and short burst errors and nearly all others."</td></tr>
<tr><td>"Python threads run in parallel"</td><td>The GIL allows one thread of Python bytecode at a time</td><td>"Threads give concurrency for I/O; the GIL is released while waiting on the port."</td></tr>
<tr><td>"It's hard real-time"</td><td>Windows isn't a real-time OS, and the dashboard adds up to 100 ms on purpose</td><td>"It's soft real-time: live, with bounded buffering."</td></tr>
<tr><td>"Our steering uses a Hall-effect sensor"</td><td>The G29 does; the rig uses an optical rotary encoder</td><td>"We used a 600 PPR optical encoder; the G29 uses a Hall sensor."</td></tr>
<tr><td>"The wheel has 6 Nm of force feedback"</td><td>6 Nm is the motor's rated torque, not measured at the wheel</td><td>"The motor is rated at 6 Nm, against 2.1 Nm for the G29."</td></tr>
<tr><td>"I wrote all of it by hand"</td><td>You used AI coding assistants</td><td>"I used AI assistants while building it, and I reviewed, tested and can explain every part."</td></tr>
<tr><td>A made-up debugging war story</td><td>Follow-up questions expose invented stories fast</td><td>Talk about the hardest <em>design</em> problem (resync without losing frames), or a real experience from the hackathon.</td></tr>
</table>

:::warn When you don't know
If you're asked something the repo doesn't answer, for example exactly how a teammate tuned the force feedback, say "That was my teammate's part; what I can tell you is…" and move to something you own. That is always better than guessing.
