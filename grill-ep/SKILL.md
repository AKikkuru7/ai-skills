---
name: grill-ep
description: Grill an FTC (FIRST Tech Challenge) engineering portfolio the way judges will, then help fix it. Checks it against the Inspire, Think, Connect, Reach, Sustain, Innovate, Control and Design criteria and rule A201, rewrites for non-technical judges, and runs a print QA script for consistent fonts, text under 10 pt, overlapping or clipped text, clipped/cropped pictures and blurry low-dpi images. Also guides updating the portfolio between events and pit banners. Use this whenever someone mentions an engineering portfolio, EP, pit banner, FTC/FIRST judging, Inspire or Think award, judges' feedback forms, or wants a robotics portfolio page reviewed, written, laid out or print-checked, even if they don't say "grill".
---

# GrillEP — make an FTC engineering portfolio award-ready

Judges spend under a minute per page, many are non-technical, and Think is decided by the portfolio alone. This skill
grills the portfolio the way they will, fixes what it finds, and proves the printed result is clean.

Reference files (read when the step needs them):
- `references/award-criteria.md` — every judged award, rule A201, the feedback-form scale
- `references/winning-techniques.md` — techniques that win judged awards, page by page
- `references/between-events.md` — what to change after every tournament, and a checklist for a mature portfolio
- `references/layout-and-print.md` — type scale, px↔pt, image dpi, Fusion 360 capture, file size, print check
- `scripts/ep_qa.py` — automated print QA for a PDF or HTML pages

## Ground rule: show the change, get a yes, then edit
The portfolio belongs to the team, and judges will question students about every word in it. So never change the
portfolio (text, numbers, images, layout, page order, fonts, colors) without the user's permission. Before any edit:

1. **Show each change as before → after**, grouped by page, in a table the user can scan:

   | # | Page | What | Before | After | Why |
   |---|---|---|---|---|---|
   | 1 | 12 Transfer | Caption | "position tracking" (clipped) | "Physics aiming + tracking" | Text was cut off in print |
   | 2 | 9 CAD | Image | hook render, 355 px (118 dpi) | recaptured render, 2400 px | Blurry in print |
   | 3 | 2 Team | New box | (none) | Judging Highlights box, pages + 2 claims per award | Think "easy to find" |

   Quote the exact current text and the exact new text. For images and layout, name the file or element and give its
   size, position or crop before and after (or show a preview). For anything removed, show what disappears.
2. **Ask which changes to make**: all, some by number, or none. Let them edit the wording. Put the question last, on its
   own line.
3. **Make only the approved changes**, exactly as approved. If while editing you find something else that should change,
   stop and propose it the same way; don't slip it in.
4. **Report what was changed**, by number, and anything you couldn't do.

Approval covers only the changes it names, not later ones. Checking, measuring and proposing need no permission; editing
does. If the user is away (an unattended or scheduled run), prepare the proposal table and stop; edit nothing. If they say
"just fix it" or "don't ask", still show the before → after table of what you changed when you finish, so they can
undo anything.

## 1. Get the facts first
- Season and game name (criteria and award names change; check the current manual if unsure).
- Which award is the target and when the event is. Inspire means evidence for **every** award.
- The portfolio itself (PDF, HTML/canvas pages, Canva/Slides export) and any judge feedback forms from earlier events.
- Who the team is: page count used, what they won before, what data they actually have.
Never invent team data (scores, failure counts, hours, dollars, names). When a technique needs data the team hasn't given,
leave a clearly marked placeholder or ask for the number.

## 2. Grill against the rubric
Build a table: award → criterion → page(s) that prove it → strength (missing / weak / solid / exemplary) → fix.
- Think: show A process, B lessons learned, C comparing choices, D math — each several times, with numbers.
- Control: components, problem each solves, how each works, external feedback (sensors), reliability, lessons; no code dumps.
- Connect / Reach / Sustain: plans with goals + steps + how progress is measured; outcomes, not lists.
- Innovate / Design: how the design evolved, why it's creative, how risk was reduced, how it fits strategy.
- "Easy to read and easy to find": a Judging Highlights box (award → pages → 2–3 bold claims), award tags in headers,
  one takeaway line per page.
Then check the A201 rules (cover + ≤ 15 pages, Letter/A4, < 15 MB, ≥ 10 pt, first names + last initials, no reliance on links,
AI credit footnote if AI helped). Flag rule problems even if the team didn't ask — they can cost the award — but let the team
decide wording (e.g. of the AI credit).

## 3. Fix the content
Use the techniques in `references/winning-techniques.md`. The highest-value ones:
- GOAL / KPI line at the top of each subsystem page; one-line takeaway under every title.
- Version cards V1 → V2 → V3 with dates, what changed, why, and a failure rate or measured result per version.
- Decision matrix or ✅/❌ options for every major choice; math that actually decided something (cycle time, points per
  second, gear ratio, regression).
- If → then fail-safe diagrams for autonomous; problem → solution V1/V2/V3 for software.
- FMEA (RPN = S × O × D) for risk; mentor cards "connected through / assisted with"; outreach dashboard + lessons learned;
  leadership succession and budget by category for Sustain.
- A game-strategy page before the robot pages (goals → ranking-point math → robot archetype → KPIs), and a named design
  philosophy (e.g. "complexity only when essential") that every later decision points back to.
- Risk mitigation written into decisions (fallback option, bypassable mechanism, building v2 in parallel).
- Team-process iterations ("last year X failed, so this year we changed Y"), goals marked Ongoing/Reached,
  learning levels for members, feeder loop, retained/new counts for mentors and sponsors, one-line testimonials.
Write for a smart 12-year-old: result first, plain words, a unit and a comparison on every number, short bullets.
Keep the team's voice, spelling convention and color scheme; propose every fix as before → after and change only what the
user approves (see the ground rule).

## 4. Run the print QA (every time the layout changes)
```bash
pip install pymupdf --break-system-packages        # PDF mode
python3 scripts/ep_qa.py portfolio.pdf --json qa.json
# HTML pages (each page one A4/Letter-shaped element; needs playwright + chromium):
python3 scripts/ep_qa.py pages/ --shots shots/ [--selector .page] [--page-width-px 816]
```
It reports FAIL / WARN for: page count, page size, file size; font families and sizes (inconsistency, < 10 pt);
text off the page or too close to the edge; text overlapping text (glyph-level, ignoring hidden leftovers); text spilling out
of its box or hidden by `overflow:hidden` (HTML); low contrast (HTML); images below 150 dpi (FAIL) or 220 dpi (WARN) at printed
size; images cut off by the page or container; heavy `object-fit: cover` crops; stretched or broken images; hidden text
leftovers (INFO). Exit code 1 means there is at least one FAIL.

Then **look** at every page yourself (render the PDF pages to PNG, or use `--shots`). The script can't judge whether a crop
cut off a face, whether a CAD render is too dark to print, or whether a page reads well. Report what you checked.

Fix rules: never shrink fonts below 10 pt or squeeze margins to make content fit — cut words or move content. For a blurry
image, the fix is recapturing it larger (see the Fusion 360 guide in `layout-and-print.md`), not sharpening it. When a crop
hides something important, make a collage or change the box's aspect ratio instead of cropping harder.

## 5. Between events: update, don't restart
Winning teams revise the same portfolio after every tournament (see `between-events.md`). After each event:
- replace every placeholder or estimate with a measured number; never ship "~x" or an unmeasured "3× faster";
- add a "design requirements revisions" note from match review and the version it led to;
- update goal status, impact counters, KPI charts (add the new event's data point) and the "firsts" list;
- add what judges' feedback said was weak, as a portfolio element and an interview sentence;
- state honestly what's unfinished ("as of <date>, v2 is being tested");
- refresh pit banners with the same claims in large type.

## 6. Feedback forms and interview prep
- The interview feedback form judges the conversation, not the portfolio. A "Developing"/N/A row means students didn't say it.
- For each weak row give: a portfolio element judges can point at, one sentence a named student will say, and the data to collect.
- Prep: a 1-minute team intro, each student owns pages they can explain, one-sentence game strategy, three numbers everyone
  knows, and a story of a failure and what was changed because of it.

## 7. Working on a live artifact (Claude Design canvas, shared doc)
Other people edit the portfolio too. Before every publish: fetch the current version, read the files you're changing, diff
against your copy, and merge — never overwrite someone's newer edit. Edit only the version the team says is the real one; leave
other copies alone. Keep backups of pages you remove.

## Output
Give the team: the rubric table (award → evidence → gap → fix), the proposed fixes as a before → after table in priority
order with what data each needs (waiting for approval, per the ground rule above), after approval the list of what was
changed, the QA result (FAIL/WARN counts and what was fixed), and a dated plan to the event (content changes →
data from team → integrate → full rubric + print check → interview practice).
