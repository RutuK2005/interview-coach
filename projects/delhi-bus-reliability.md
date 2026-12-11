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
