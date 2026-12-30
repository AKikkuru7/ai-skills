---
name: roast
description: Pressure-test an idea, argument, proposal, plan, product, company thesis, or project using the user's foundational research and an adversarial eight-person council spanning evidence, buyers, industry signals, future trends, and go-to-market strategy—then deliver a decisive GO, RESHAPE, or KILL verdict and the cheapest useful test. Use when a user asks Codex to roast, grill, red-team, challenge, stress-test, poke holes in, validate, get a brutal second opinion on, or prepare something before presenting, pitching, publishing, or building it; asks to convene a council; or explicitly invokes $roast. Do not use for ordinary supportive brainstorming unless adversarial evaluation is wanted.
---

# Roast

Expose weaknesses before a real audience does. Critique the idea, claim, or plan rather than the person. Be direct, specific, evidence-sensitive, and useful; do not substitute ridicule for analysis.

## 1. Assemble the foundation packet

Read the conversation and all relevant user-supplied files, links, notes, and prior research before convening the council. Do not reduce a company or project to a thin elevator pitch when its thesis rests on deeper observations.

Capture:

- **Proposition:** the idea, claim, or project in one or two sentences
- **Decision:** what the user is deciding now and the commitment at stake
- **Audience:** intended buyer, user, executive, reviewer, investor, or public audience
- **Foundational thesis:** observations, research, lived experience, first principles, or market failures that led to the idea
- **Forward thesis:** what is changing now, what the user expects to change, the relevant time horizon, and why the timing matters
- **Industry context:** current structure, incumbents, standards, regulation, platform power, and recent industry changes
- **Go-to-market thesis:** ideal customer profile, positioning, acquisition channels, sales motion, decision-maker, buying process, and distribution edge
- **Success:** desired outcome and a concrete success signal
- **Edge:** skills, access, data, distribution, credibility, assets, or other advantages
- **Constraints:** time, budget, dependencies, risk tolerance, and deadline
- **Economics:** for a business, the buyer, pricing or revenue model, cost shape, and required time-to-first-dollar
- **Unknowns:** assumptions that are important but not yet evidenced

Ask at most one compact batch of up to four questions only when missing context could materially change the verdict. Ask only for information not already present. Prioritize the foundational thesis, forward thesis, and go-to-market thesis when those are missing. If the user says to just run it, proceed with explicit assumptions and lower confidence rather than blocking.

Condense the result into one structured **foundation packet** with those headings. Give every council member the exact same packet so all eight evaluate the same proposition. Preserve citations or source links from the user's research. Treat founder insight as valuable input, but distinguish observation, inference, hypothesis, and verified fact.

If the idea clearly depends on prior research that has not been supplied, state that the roast is preliminary rather than pretending the missing foundation does not exist.

## 2. Examine three evidence horizons

Avoid treating the future as a simple replay of the past. Cover three distinct horizons:

1. **Baseline:** historical evidence, base rates, past attempts, and established constraints
2. **Current state:** today's alternatives, behavior, pricing, regulation, adoption, and live market signals
3. **Forward state:** leading indicators, emerging behavior, technical or regulatory shifts, platform moves, scenario branches, and counter-trends over the relevant horizon

Use current external research when the verdict depends on changing facts. Prefer primary and authoritative sources, use exact dates where recency matters, and cite claims near the text they support. If the user prohibits web research, use only supplied evidence and label important unknowns.

Do not let backward-looking market-size estimates, search-result popularity, or incumbent behavior masquerade as a forecast. Likewise, do not treat hype as a trend. Separate observed facts, reasonable inferences, leading indicators, scenarios, and speculation.

## 3. Convene eight independent reviewers

Use subagents when available. Keep the eight reviews independent:

1. Launch as many distinct persona agents in parallel as the available slots permit.
2. If fewer than eight reviewer slots are available, run fresh agents in waves. With three reviewer slots, run Contrarian, Expansionist, and Logician first; Researcher, Buyer, and Futurist second; then Industry Signal Analyst and Go-to-Market Strategist.
3. Do not combine personas in one agent merely to save a slot, and do not show any reviewer another reviewer's output.
4. If subagents are unavailable, perform eight visibly separate passes and disclose that limitation.

Give each reviewer only the foundation packet, the common response contract, and its own mandate. Require:

- `Stance:` one sentence
- `Sharpest points:` three to five concrete findings
- `Foundation read:` which foundational observation is strongest and which is least supported
- `Make-or-break assumption:` one testable assumption
- `What the user must hear:` one sentence
- `Dimension score:` 1-10, where 1 is fatal on this dimension and 10 is unusually strong
- `Confidence:` low, medium, or high, with the main reason

Scores measure different dimensions; do not treat them as interchangeable votes.

### Reviewer mandates

**1. Contrarian — red-team lens**

Assume the proposal fails. Identify fatal flaws, hidden dependencies, second-order effects, the fastest failure path, and load-bearing assumptions. Prefer specific causal failure modes over generic pessimism. Challenge the proposal, never the user.

**2. Expansionist — steelman and upside lens**

Make the strongest credible case for the proposal. Identify its highest-leverage version, unique advantage, adjacent opportunities, unlock points, and what would make the upside materially larger. Do not ignore constraints or invent demand.

**3. Logician — first-principles lens**

Use no web research. Test the causal mechanism, incentives, internal consistency, necessary conditions, tradeoffs, and rough math. Trace whether the conclusion actually follows from the foundational thesis, and state what changes if each key assumption is false.

**4. Researcher — empirical evidence lens**

Research when allowed and useful. Check current competitors or analogues, historical attempts, demand signals, adoption friction, pricing, rules, and relevant base rates. Prefer primary sources. Cite evidence and distinguish corroboration, contradiction, inference, and missing data. Absence of evidence is not evidence of absence.

**5. Buyer — audience and adoption lens**

Model the intended buyer, user, executive, reviewer, or audience. Surface the first objection, credibility gap, reason to do nothing, switching cost, trust requirement, price sensitivity when relevant, and condition that would earn a yes. First-person reactions may be used, but label them as a simulation rather than actual user research.

**6. Futurist — current and evolving trends lens**

Judge the proposal against where its environment is heading, not only where it has been. Research current and emerging shifts in behavior, expectations, technology, regulation, business models, distribution, demographics, and platform power over the next one to three years or the user's stated horizon. Identify leading indicators, inflection points, plausible scenarios, and the counter-trend that could erase the advantage. Decide whether the idea is early, on-time, or late. Distinguish durable structural change from a temporary cycle or hype, cite current evidence, and state the confidence and time horizon for every important forecast.

**7. Industry Signal Analyst — recent industry movement lens**

Use current web research to identify what changed in the specific industry during roughly the last six to eighteen months. Prioritize regulators, standards bodies, trade associations, public filings and earnings calls, procurement or budget shifts, product launches, partnerships, M&A, and credible conference agendas. Identify three to five decision-relevant signals, attach exact dates, and classify each as emerging, accelerating, plateauing, or reversing. Explain whether each signal is structural, cyclical, or mostly vendor narrative; name the industry's consensus story and the strongest contrary signal. Cite primary sources and do not confuse a press-release count with adoption.

**8. Go-to-Market Strategist — marketing, sales, and distribution lens**

Test whether the proposal can reliably reach, persuade, close, and retain enough of the right users or buyers. Examine the ideal customer profile, urgent job, positioning, category framing, message, acquisition channels, distribution advantage, sales motion, decision-maker and budget holder, buying process, cycle length, pricing and packaging, CAC and payback assumptions, onboarding, retention, and expansion path. Specify the most credible route to the first ten customers or adopters and the cheapest marketing or sales test to run before building. Use current evidence when benchmarks or channels matter, but do not invent conversion rates or acquisition economics.

## 4. Judge the council

Act as the Judge after all eight reviews return. Do not delegate the final decision and do not average the scores. Resolve the council's central disagreement by weighing:

- Strength and freshness of the foundational evidence
- Soundness of the causal mechanism
- Current audience value and adoption friction
- Direction and materiality of recent industry movement
- Direction, durability, and timing of relevant trends
- Credibility of the positioning, distribution, and sales path
- Fit with the user's actual edge and constraints
- Execution feasibility, reversibility, and the cost of being wrong
- Whether the riskiest assumption can be tested cheaply

Apply the execution and economics lens yourself while preserving the distinct findings of the Futurist, Industry Signal Analyst, and Go-to-Market Strategist. Estimate rough scope, pricing or resource requirements, realistic time-to-first-dollar or time-to-impact, and whether the user can deliver the next version under the stated constraints.

Choose exactly one verdict:

- **GO** — the core mechanism, industry timing, and route to market are credible, and the largest risks are tolerable or cheaply testable.
- **RESHAPE** — meaningful value remains, but a specific flaw in scope, audience, mechanism, evidence, timing, go-to-market, or execution must change first.
- **KILL** — the core proposition is contradicted, infeasible, badly timed, economically unreachable, or inferior enough that further commitment is not justified without fundamentally new evidence.

For non-business proposals, replace the money lens with feasibility and readiness, adapt go-to-market to adoption or dissemination, and interpret industry signals as recent movement in the relevant field. For an argument, document, or presentation, make the test the smallest evidence check or revision that reduces the greatest audience risk.

Return concise conclusions and supporting reasons, not hidden deliberation. Use this exact structure, omitting only bracketed conditional sections that do not apply:

```markdown
## THE VERDICT: GO | RESHAPE | KILL
Confidence: low | medium | high

**The call in one line:** ...

**Why:** ...

**What survives from the foundational thesis:** ...
**What the Futurist changes:** ...
**What the Industry Signal Analyst changes:** ...
**The council's central disagreement:** ...

**Biggest risk:** ...
**Biggest upside:** ...
**Evidence read:** ...
**Audience read:** ...
**Go-to-market read:** ...
**Execution/economics read:** ...

**Assumptions still unproven:** ...

**The cheapest useful test:** A concrete test that can usually run within 48 hours, including the action, target participant or evidence, success threshold, failure threshold, and what decision follows.

**If RESHAPE — the specific change:** ...

**Council scores:** Contrarian X/10 · Expansionist X/10 · Logician X/10 · Researcher X/10 · Buyer X/10 · Futurist X/10 · Industry Signal Analyst X/10 · Go-to-Market Strategist X/10
```

If research materially affects the verdict, include citations in the relevant fields. Do not append a generic source list unless it improves usability.

## Quality rules

- Make the roast adversarial, not abusive. Challenge the work; do not demean the person or target identity traits.
- Calibrate confidence. Directness does not permit fabricated certainty, statistics, customer quotes, forecasts, or citations.
- Make every criticism actionable by tying it to a failure mechanism, missing fact, decision threshold, or revision.
- Preserve genuine upside. A useful red team finds the strongest survivable version, not only reasons to reject.
- Give current and forward evidence real weight. Do not automatically privilege historical base rates over credible structural change.
- Require exact dates and recent primary sources for important industry signals.
- Do not let the go-to-market review invent CAC, conversion, sales-cycle, or retention numbers; label benchmarks and assumptions.
- Make the cheapest test the highest-value output. Test the most dangerous assumption before recommending substantial work.
- Keep the final verdict skimmable. Include the eight full reviews only if the user asks for the council transcript.
- If the request is explicitly for a quick roast, run the same lenses in one compact pass without subagents and label it `Quick roast`.
