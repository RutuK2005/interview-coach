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
