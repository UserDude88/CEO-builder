# CEO Personal Operating System

**A private productivity system for founders, CEOs, and operators who want clarity without complexity.**

This is not productivity software. This is a reflection and operating system designed to help you think clearly, set meaningful goals, track what matters, and design the life and business you actually want—without bureaucracy, dashboards, or self-optimization theater.

## What This System Does

- **Daily check-ins** (5 minutes): Track energy, wins, friction, and priorities
- **Weekly reviews** (20 minutes): Separate signal from noise, adjust course
- **Quarterly reviews** (90 minutes): Evaluate goals, detect misalignment, correct trajectory
- **Annual reviews** (3-4 hours): Deep reflection, pattern analysis, vision refresh, year design
- **Guided interviews**: Coach-style prompts to surface insights you already have
- **Framework library**: Tools like Vivid Vision, Life Map, Ideal Lifestyle Costing—explained clearly
- **Pattern memory**: Upload past reviews and notes; the system extracts recurring themes, blind spots, and strengths

## How to Use This System

### First-Time Setup (15 minutes)

1. **Personalize the placeholders** throughout the system:
   - `[YOUR NAME]` → Your actual name
   - `[YOUR COMPANY]` → Your company name
   - `[YOUR ROLE]` → CEO, Founder, Operator, etc.
   - `[YOUR STAGE OF LIFE]` → Early stage founder, scaling CEO, second-time operator, etc.
   - `[YOUR CURRENT PRIORITIES]` → 2-3 sentence summary of what matters most right now

2. **Read these three files** (10 minutes total):
   - `principles.md` — How this system works and why
   - `north_star.md` — Your personal compass (edit this after your first annual review)
   - `frameworks/life_map.md` — The six life domains this system tracks

3. **Optional: Upload past context**
   - Drop any past annual reviews into `uploads/past_annual_reviews/`
   - Drop performance reviews, old journals, or reflection docs into `uploads/notes/`
   - Ask Claude to summarize them and extract patterns → it will update `memory.md` automatically

### Daily Rhythm (5 minutes, end of day)

1. Open `reviews/daily/YYYY-MM-DD.md` (create a new file with today's date)
2. Copy the template from `reviews/daily/template.md`
3. Answer the five prompts—quick bullets, no polish needed
4. Save and close

**When:** End of workday, before you switch contexts. Not morning—reflection works better with real data.

### Weekly Rhythm (20 minutes, Friday afternoon or Sunday evening)

1. Open `reviews/weekly/YYYY-WXX.md` (e.g., `2026-W01.md`)
2. Copy the template from `reviews/weekly/template.md`
3. Review your daily check-ins from the week
4. Answer the five reflection prompts
5. Save and close

**When:** Friday 4pm (transition to weekend) or Sunday evening (design next week).

### Quarterly Rhythm (90 minutes, last week of quarter)

1. Open `reviews/quarterly/YYYY-QX.md` (e.g., `2026-Q1.md`)
2. Copy the template from `reviews/quarterly/template.md`
3. Review your weekly summaries from the quarter
4. Complete the goal audit, energy analysis, and misalignment check
5. Update `goals/1_year.md` if needed
6. Save and close

**When:** Final week of March, June, September, December. Block 90 uninterrupted minutes.

### Annual Rhythm (3-4 hours, end of year)

This is the deepest work. Block a full morning or afternoon in late December or early January.

1. **Complete the three guided interviews** (90 minutes):
   - `interviews/past_year_reflection.md`
   - `interviews/identity_and_values.md`
   - `interviews/future_self_interview.md`

2. **Work through the annual review** (90 minutes):
   - Open `reviews/annual/YYYY.md`
   - Follow the Gustin-style framework step by step
   - Update your Life Map, Vivid Vision, and Ideal Lifestyle Costing

3. **Set goals for the next year** (30 minutes):
   - Update `goals/1_year.md`, `goals/3_year.md`, `goals/10_year.md`
   - Make them vivid, specific, and non-negotiable

4. **Update your North Star** (15 minutes):
   - Revise `north_star.md` based on what you learned
   - This becomes your compass for daily decisions

**When:** Between Christmas and New Year's, or first week of January. Offline, undistracted, alone.

## What Makes This Different

- **High trust, single user**: No privacy concerns, no positioning, no performance. Just you and the truth.
- **Calm and direct**: No hustle culture, no therapy speak, no productivity porn. Executive-level reflection.
- **Pattern memory**: The system remembers your recurring themes, failures, and strengths across years.
- **Editable in plain text**: Markdown files you can edit in any text editor, version control with git, search with grep.
- **Framework-driven but not dogmatic**: Borrows from Gustin, Ferriss, Robbins, Lieberman—but adapts to you.

## Folder Structure

```
ceo-personal-os/
├── README.md                          ← You are here
├── principles.md                      ← How and why this system works
├── north_star.md                      ← Your personal compass (update annually)
├── frameworks/                        ← Mental models and tools, explained simply
│   ├── annual_review.md               ← Gustin-style reflection framework
│   ├── vivid_vision.md                ← Robbins-style future design
│   ├── ideal_life_costing.md          ← Ferriss-style lifestyle math
│   └── life_map.md                    ← Lieberman's six life domains
├── interviews/                        ← Guided self-interview scripts
│   ├── past_year_reflection.md        ← What happened, what it meant
│   ├── identity_and_values.md         ← Who you are, what you stand for
│   └── future_self_interview.md       ← Who you're becoming
├── reviews/                           ← Your check-ins and reviews
│   ├── daily/                         ← Daily check-ins (5 min)
│   │   └── template.md
│   ├── weekly/                        ← Weekly reviews (20 min)
│   │   └── template.md
│   ├── quarterly/                     ← Quarterly reviews (90 min)
│   │   └── template.md
│   └── annual/                        ← Annual reviews (3-4 hours)
│       └── template.md
├── goals/                             ← Your 1, 3, and 10-year goals
│   ├── 1_year.md
│   ├── 3_year.md
│   └── 10_year.md
├── uploads/                           ← Drop past docs here
│   ├── past_annual_reviews/
│   └── notes/
└── memory.md                          ← System memory: patterns, themes, insights
```

## Assumptions Built Into This System

1. **You are time-poor and decision-fatigued.** This system respects that. Everything is designed for clarity, not more work.

2. **You value honesty over comfort.** The prompts are direct. They surface avoidance, misalignment, and hard truths.

3. **You are the only user.** No team dashboards, no stakeholder updates, no performance signaling. This is for you.

4. **You want strategy, not tactics.** This system does not track tasks or projects. It tracks energy, alignment, and whether you're building the life you want.

5. **You prefer frameworks to blank pages.** Structured prompts make reflection faster and deeper.

6. **You are willing to revisit past failures.** The system will remind you of patterns. That's the point.

## Quickstart

If you just want to start without reading everything:

1. Run a **daily check-in** today using `reviews/daily/template.md`
2. Run a **weekly review** this weekend using `reviews/weekly/template.md`
3. Read `frameworks/life_map.md` to understand the six domains
4. Schedule your first **quarterly review** for the end of this quarter

The system will teach itself to you as you use it.

## Who This Is For

- Founders and CEOs who want clarity, not more complexity
- Operators building something meaningful who need a thinking partner
- Leaders who are tired of productivity theater and want real reflection
- Anyone designing a life and business worth living, not just running

## Who This Is Not For

- Teams (this is single-user only)
- People looking for task management or project tracking
- Anyone wanting public accountability or social features
- Those seeking therapy or clinical mental health support

---

**You now have a complete personal operating system. Start with today's daily check-in.**
