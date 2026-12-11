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
