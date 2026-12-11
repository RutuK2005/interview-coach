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
