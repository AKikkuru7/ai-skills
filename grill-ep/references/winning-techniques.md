# Techniques that win judged awards

What strong Think, Inspire, Design and Control portfolios have in common. Examples below are illustrative; use the
team's own data, never numbers from these examples.

## The pattern behind strong portfolios
Numbers on almost every claim · versions with dates · an explicit "why" for every choice · lessons learned per iteration ·
team pages that show outcomes, not lists.

See also `between-events.md`: how to update the portfolio and pit display after every tournament.

## How judges read
- About 10 minutes between interviews for forms, notes and up to 15 pages: **under a minute per page.**
- Judges may be teachers, software engineers, college students, parents — many are non-technical. A page must make sense to
  someone who has never seen an FTC robot.
- Think is decided by the portfolio alone. Inspire needs every award covered.

## Navigation (Think "easy to read and easy to find")
- **Judging Highlights box** on page 1–2: one cell per award with its pages and 2–3 bold claims, so a judge can copy
  claims straight onto that award's form. Stronger than a page map alone.
- **Page map / judges' guide**: award → pages.
- **Award tags in each page header** ("Design · Innovate", "Control").
- **One-line takeaway under each title**, written as a result ("The intake picks up 3 game pieces in under a second").
- One consistent header, color and grid on every page.

## Engineering pages (Think A–D, Design, Innovate)
- **A named design philosophy** the team uses in every decision (for example, "add complexity only when the strategy needs
  it", or keep it simple). Easy for students to quote in the interview.
- **Strategy page first:** goals → advancement/ranking-point math → robot type that fits → targets (KPIs) derived from them.
- **Design requirements, then "requirement revisions" after a meet** from match review, driving the next version.
- **Risk mitigation inside decisions:** a fallback option, a mechanism that can be bypassed so its failure can't stop
  scoring, building v2 in parallel so v1 can still compete.
- **GOAL / KPI line** at the top of each subsystem page: "GOAL: intake 3 pieces in < 1 s · KPI: intake time".
- **Iteration grid**: image + key features + areas to improve per version, then what changed and why.
- **Version cards V1 → V2 → V3** with pros/cons and a **failure rate per version** (jams or misses per match) — writing
  down how often each version failed is one of the strongest "math" signals.
- **Dated CAD timeline** with what changed at each date.
- **Lessons learned per version**, stated as "we learned X, so we changed Y".
- **Comparing choices**: options with ✅/❌ and why each was rejected; a **weighted decision matrix** (criteria such as
  accuracy, simplicity, points per second, reliability, with weights). Keep rejected prototypes for the pit.
- **Math that decides something**: cycle-time math (how many pieces per cycle are needed to score enough in teleop),
  points-vs-cycle-time comparison of two strategies, points per second, gear ratio / force / speed, torque with a safety
  factor, regression or interpolation fits judged by how well they match the data.
- **Challenge → solution → quantified result**, plus a "What's innovative?" box.
- **Robot overview**: subsystems boxed on one image, each linked to its page with motor/servo/sensor/custom-part counts;
  a game piece's path in photo steps; key features each with a number.
- **Risk management**: FMEA table, RPN = Severity × Occurrence × Detection, with mitigation. Satisfies Innovate
  "risks reduced" and Sustain "risk management".
- **Data-driven iteration**: a KPI chart per event, backed by how much testing was done.
- **Material choice**: why each material where (aluminum, carbon fiber, 3D-printed plastic, polycarbonate, wood).
- **Electrical reliability**: wire retention, quick-swap connectors, ESD protection, each in one plain sentence.
- Stress analysis told as problem → investigation → result. Labeled callouts, notebook references.

## Control pages
- One-line control strategy at the top.
- Problem → Solution V1/V2/V3 (e.g. one path-following library → another → custom) with the problem that forced each
  switch, and a result per version.
- Localization iterations with pros/cons (camera → odometry → odometry corrected by camera).
- **Fail-safes drawn as if → then flows** (sensor triggered / time limit passed / path done → next action).
- Automations as cause → effect (robot position → turret angle; distance → flywheel speed; sensor → stop intake).
- Sensors: exact specs and what each enables; external feedback is required for Control.
- Lessons learned and reliability numbers (auto success %, loop time before/after, accuracy over the season).
- No code listings — diagrams and plain-language explanations.

## Team pages (Connect, Reach, Sustain, Inspire)
- **Mentor cards**: "Name · Role / Connected through: X / Assisted with: Y" — shows how mentors are found AND what they
  taught. Name the problem brought to each expert and the advice that solved it. Avoid bare mentor lists.
- **Member development plan**: goals + steps (training weeks, offseason projects, in-season ownership, leadership), with
  learning levels and per-member tracking.
- **Outreach dashboard**: events, person-hours, teams mentored, people reached; split by type.
- **Outreach lessons learned**: what didn't work at an early event and what the team changed at the next one. This hits
  Reach "continually improving materials".
- **Recruiting**: feeder teams, presentations, open applications, a trial training period, teams started.
- **Sustain**: budget in $ by category, income vs. expenses, dated sustainability timeline, leadership succession
  process, roles with what each person learned, last year's goals marked accomplished with numbers.
- **Goals with status** (Ongoing / Reached / new goal) and a "first time in our team's history we…" list.
- **Process iterations:** "last year our schedule/training failed → this year we changed it to…". Applying the
  engineering process to the team itself scores Sustain and Think.
- **Feeder loop:** classes → feeder FLL team → recruits → alumni mentors.
- **Counters:** mentors retained/new, sponsors retained/new, people met, teams mentored, reach online.
- **One-line testimonials** from a mentor, a coached team, a rookie, a parent: evidence, not decoration.
- **Open-source sharing with reach numbers** (copies, downloads, views).
- **Marketing that iterates:** brand kit, before/after social media, tracking which channel worked.

## Pit banners
- Robot photo with callouts, iteration strips with photos, KPI table, accuracy-over-time chart, outreach impact,
  strategy/field-path diagram. Same claims as the portfolio, big enough to point at while talking.
- Put "see it in our pit" notes in the portfolio for things that don't fit (old versions, prototypes).

## Writing for non-technical judges
- Lead with the result, then the how. Replace jargon with plain words, or define it once in a few words.
- Every number gets a unit and a comparison ("1.2 s, down from 2.0 s").
- Short bullets over paragraphs; no dense text blocks.
- Use the reader's language consistently (pick American or British spelling and stick to it).
- Captions say what the picture proves, not what it is.
