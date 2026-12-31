# ai-skills

Skills for AI assistants (Claude, ChatGPT Codex).

| Skill | Folder | What it does |
|---|---|---|
| GrillEP | [`grill-ep/`](grill-ep) | Grills an FTC engineering portfolio the way judges will, then helps fix it |
| Roast | [`roast/`](roast) | Pressure-tests an idea, plan or project with an adversarial eight-member council and gives a GO, RESHAPE or KILL verdict |

## GrillEP (`grill-ep`)

For FIRST Tech Challenge (FTC) teams.

- Checks the portfolio against the Inspire, Think, Connect, Reach, Sustain, Innovate, Control and Design criteria and
  portfolio rule A201 (15 pages, Letter/A4, under 15 MB, 10 pt minimum, first names + last initials, AI credit).
- Rewrites content for non-technical judges, using techniques from award-winning portfolios.
- Guides updating the portfolio between events, and pit banners.
- Includes `ep_qa.py`, a print check for a portfolio PDF or HTML pages: font consistency, text under 10 pt, overlapping or
  clipped text, cropped or clipped pictures, blurry low-dpi images, file size and page count.

**Install in Claude:** download [`dist/grill-ep.skill`](dist/grill-ep.skill), then upload it in Claude where you manage
skills (claude.ai/plugins → **Add** → **Upload plugin**, or **Customize → Skills → Upload skill**). On personal plans,
code execution and file creation must be turned on in Settings. Then ask something like "Grill our engineering
portfolio for the Inspire award" and attach the PDF.

**Run the print check yourself:**

```bash
pip install pymupdf            # PDF mode
python3 grill-ep/scripts/ep_qa.py portfolio.pdf

pip install playwright && playwright install chromium   # HTML mode
python3 grill-ep/scripts/ep_qa.py pages/ --shots shots/
```

Exit code 1 means at least one FAIL was found. Award criteria are summarized from the FTC Competition Manual; always
check the current season's manual.

## Roast (`roast`)

Two versions of the same skill:

- [`roast/Claude-Code/`](roast/Claude-Code): for Claude Code (copy the folder into `~/.claude/skills/roast/`).
- [`roast/ChatGPT-CodeX/`](roast/ChatGPT-CodeX): for ChatGPT Codex, with `agents/openai.yaml`.

## Layout

```
grill-ep/
  SKILL.md                         the method Claude follows
  references/                      award criteria, winning techniques, updating between events, layout and print
  scripts/ep_qa.py                 print QA script
roast/
  Claude-Code/SKILL.md
  ChatGPT-CodeX/SKILL.md, agents/openai.yaml
dist/grill-ep.skill                packaged GrillEP for upload to Claude
```
