# Techniques from award-winning FTC portfolios

Collected from the Hivemind portfolio library (portfolios.hivemindrobotics.net/ftc), a video review of 46 portfolios, and
pages from Worlds/Regional Think, Inspire, Design and Control winners. Team numbers are given so you can look up examples.

## The pattern behind every winner
Numbers on almost every claim · versions with dates · an explicit "why" for every choice · lessons learned per iteration ·
team pages that show outcomes, not lists.

See also `case-study-23511.md`: five versions of one Worlds team's portfolio and pit banners, showing what to change
between events.

## How judges read
- About 10 minutes between interviews for forms, notes and up to 15 pages: **under a minute per page.**
- Judges may be teachers, software engineers, college students, parents — many are non-technical. A page must make sense to
  someone who has never seen an FTC robot.
- Think is decided by the portfolio alone. Inspire needs every award covered.

## Navigation (Think "easy to read and easy to find")
- **Judging Highlights box** on page 1–2: one cell per award with its pages and 2–3 bold claims, so a judge can copy
  claims straight onto that award's form (23511 Worlds). Stronger than a page map alone.
- **Page map / judges' guide** on page 1 or 2: award → pages (22105, 31663).
- **Award tags in each page header** ("Design · Innovate", "Control") (22105, 3747).
- **One-line takeaway under each title**, written as a result ("The passive delivery reliably deposits pixels") (19706).
- One consistent header, color and grid on every page.

## Engineering pages (Think A–D, Design, Innovate)
- **A named design philosophy** used in every decision, e.g. "CLUE: Complexity Limited Until Essential" or KISS (23511).
  Easy for students to quote in the interview.
- **Strategy page first:** goals → advancement/ranking-point math → robot archetypes → KPIs derived from them (23511).
- **Design requirements, then "requirement revisions" after a meet** from match review, driving the next version (23511).
- **Risk mitigation inside decisions:** fallback drivetrain mounts, a bypassable mechanism so its failure can't stop
  scoring, building v2 in parallel so v1 can still compete (23511).
- **GOAL / KPI line** at the top of each subsystem page: "GOAL: 3-ball intake in < 0.25 s · KPI: intake time" (22105).
- **Iteration grid**: image + Key features + Areas to improve per version, then Key updates = what changed and why (19706).
- **Version cards V1 → V2 → V3** with green pros / red cons and a **failure rate per version** ("2% → 0% skips per match")
  — writing down how often each version failed is one of the strongest "math" signals (22105).
- **Dated CAD timeline** (Sep 21 → Oct 10 → Dec 7) with what changed (31663).
- **Lessons learned per version** ("hood unnecessary → fixed hood") (31663).
- **Comparing choices**: options with ✅/❌ and why each was rejected; a **weighted decision matrix** (criteria such as accuracy,
  simplicity, points per second, reliability, with weights) (24331, 31663). Keep rejected ideas (e.g. swerve) for the pit.
- **Math that decides something**: cycle-time math (28 pieces in 2:00 → carrying 1 needs ≤ 3.36 s cycles, carrying 2 allows
  ≤ 7.86 s → must carry 2) (19706); points-vs-cycle-time curves showing a strategy was a red herring (31663); points per second
  (22105); gear ratio / force / speed graphs; regression compared by R² (31663, 516).
- **Challenge → solution → quantified result** ("extends 300% faster, in 300 ms") plus a "What's innovative?" box (12635).
- **Robot overview**: subsystems boxed on one image, each linked to its page with motor/servo/sensor/custom-part counts; a
  game piece's path in photo steps (19706). Key features each with a number (320° turret, 42 custom wheels) (22105).
- **Risk management**: FMEA table, RPN = Severity × Occurrence × Detection, with mitigation (22105). Satisfies Innovate
  "risks reduced" and Sustain "risk management".
- **Data-driven iteration**: KPI chart per meet (accuracy Meet 1 → pre-Worlds) backed by test volume ("14,000 shots") (22105).
- Stress analysis told as problem → investigation → result (19706). Labeled callouts, notebook refs (EN-135).

## Control pages
- One-line control strategy at the top.
- Problem → Solution V1/V2/V3 (e.g. RoadRunner → Pedro Pathing → custom + Pedro) with the problem that forced each switch, and a
  dated score per version (3747, 31663, 24331 "why we migrated").
- **Fail-safes drawn as if → then flows** (sensor triggered / time limit passed / path done → next action) (3747).
- Sensors: exact specs and what each enables; external feedback is required for Control.
- Lessons learned and reliability numbers (auto success %, matches without failure).
- No code listings — diagrams and plain-language explanations.

## Team pages (Connect, Reach, Sustain, Inspire)
- **Mentor cards**: "Name · Role / Connected through: X / Assisted with: Y" — shows how mentors are found AND what they taught
  (22105). Name the problem brought to each expert and the advice that solved it (16021). Avoid bare mentor lists.
- **Member development plan**: goals + steps (week 1 stations, week 2 build challenge, week 3 pick sub-team) (24331).
- **Outreach dashboard**: events, person-hours, teams mentored, people reached; split by type (19706, 22105).
- **Outreach lessons learned**: early demos had low retention → turned the robot into a claw-machine game → worked (3747).
  This hits Reach "continually improving materials".
- **Recruiting**: feeder FLL teams, homeroom presentations, teams started (31663).
- **Sustain**: budget in $ by category, summarized balance sheet (516), dated sustainability timeline, leadership succession
  process, roles with what each person learned (23511), last year's goals marked "accomplished" with numbers (19706).
- **Open-source sharing with reach numbers** (CAD doc 230+ copies) (23511).
- **Goals with status** (Ongoing / REACHED! / new goal) and a "first time in our team's history we…" list (23511).
- **Process iterations:** "last year our schedule/training failed → this year we changed it to…" (23511). Applying the
  engineering process to the team itself scores Sustain and Think.
- **Learning levels** for members (Level 1 simple tasks → Level 4 curriculum design) with per-member tracking (23511).
- **Feeder loop:** classes → feeder FLL team → recruits → alumni mentors (23511).
- **Counters:** mentors retained/new, sponsors retained/new, people met, teams mentored, reach online (23511).
- **One-line testimonials** from a mentor, a coached team, a rookie, a parent: evidence, not decoration (23511).
- **Marketing that iterates:** brand kit, before/after social media, tracking links to see which channel worked (23511).

## Pit banners
- Robot photo with callouts, iteration strips with photos, KPI table, accuracy-over-time chart, outreach impact,
  strategy/field-path diagram (23511 Worlds). Same claims as the portfolio, big enough to point at while talking.
- Put "see it in our pit" notes in the portfolio for things that don't fit (old versions, swerve module, claw library).

## Writing for non-technical judges
- Lead with the result, then the how. Replace jargon with plain words, or define it once in a few words.
- Every number gets a unit and a comparison ("1.2 s, down from 2.0 s").
- Short bullets over paragraphs; no dense text blocks.
- Use the reader's language consistently (pick American or British spelling and stick to it).
- Captions say what the picture proves, not what it is.
