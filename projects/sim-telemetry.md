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
