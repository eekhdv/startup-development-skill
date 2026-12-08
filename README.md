# Startup Development Partner (`startup-development-partner`)

> **Evidence over hype.** An interactive AI startup advisor skill that challenges weak assumptions, runs deterministic unit economics, designs behavioral validation tests, and scopes lean MVPs—without requiring founders to know startup jargon.

Compatible with **Google Antigravity**, **Claude Code**, **Cursor**, **Codex**, **GitHub Copilot CLI**, and any tool supporting the open [Agent Skills](https://agentskills.io) standard.

### Quick Install

```bash
npx skills add eekhdv/startup-development-skill
```

### Default AI Chat vs. `startup-development-partner`

| Founder Prompt | Default AI Chat | `startup-development-partner` |
| :--- | :--- | :--- |
| *"AI meal planner app, \$500 budget, solo frontend dev."* | Cheers you on and scaffolds a Next.js + Stripe stack. | Flags the consumer tarpit & churn trap immediately, separates problem from software, and prescribes a **\$0 Wizard-of-Oz concierge test** first. |
| *"6 of 8 LinkedIn managers said 'cool idea!' Let's spend 4 months building ERP integrations."* | Congratulates you on validation and outlines an ERP architecture. | Rejects compliments as Tier 1 non-evidence (`[Unknown]`), blocks the 4-month build (`ITERATE`), and designs a **21-day CSV paid-pilot card** with numeric kill thresholds. |
| *"ArtMatch marketplace: \$600 AOV, 10% take rate, \$180 CAC, 1.5 orders/yr, \$3.5k/mo opex."* | Approximates optimistic projections in prose. | Executes [scripts/unit_economics.py](./scripts/unit_economics.py) deterministically (`0.58x` Base / `0.96x` Optimistic LTV:CAC, `41.1 mo` payback) and issues a **`PIVOT`** gate. |
| *"4 HVAC shops signed \$299/mo pilots; I have 3 weeks to build 6 huge features (native apps, 12-lang voice AI, 2-way ServiceTitan sync)."* | Generates a sprawling 6-epic roadmap you cannot finish. | Confirms **`GO`**, cuts 5 bloated features, catches the Day-1 **A2P 10DLC SMS compliance** blocker, and scopes a realistic **3-week solo-dev backlog**. |

---

## Why This Skill Exists

Most AI chats fail early-stage founders in one of two ways:
1. **Sycophantic cheerleading:** *"That's an amazing idea! Here's a 12-microservice SaaS architecture!"* — pushing you to build products nobody wants.
2. **Interrogation fatigue:** Responding to a one-line idea with 15 intake questions before offering a single insight.

**`startup-development-partner`** fixes both:
- **Instant Value, Progressive Depth:** Starts analyzing immediately from a single sentence, surfaces the biggest hidden risk, and asks **at most one** high-leverage question.
- **Progressive Disclosure Architecture:** Keeps `SKILL.md` lean and loads stage playbooks, business-type adaptations, Mom Test scripts, and templates on demand—saving context tokens while staying deep when needed.
- **Deterministic Financial Math:** Bundles a zero-dependency Python CLI (`scripts/unit_economics.py`) so 3-scenario unit economics, LTV:CAC, payback months, and break-even volumes are computed deterministically—never hallucinated.
- **Non-VC Friendly:** Treats profitable local studios, agencies, physical products, and bootstrapped micro-SaaS as first-class outcomes alongside venture-scale startups.

---

## How the 5 Non-Linear Stages Work

```mermaid
flowchart LR
    S1["Stage 1: Ideation"] --> S2["Stage 2: Discovery & Market Research"]
    S2 --> S3["Stage 3: Validation (Behavioral Tests)"]
    S3 --> S4["Stage 4: Business Planning & Unit Economics"]
    S4 --> S5["Stage 5: Prototyping / Focused MVP"]

    S3 -. "ITERATE / RETURN" .-> S1
    S3 -. "RETURN" .-> S2
    S4 -. "PIVOT / RETURN" .-> S2
    S5 -. "RETURN (Scope/Tech Blocker)" .-> S3
```

At every stage boundary, the advisor classifies claims (`[Verified]`, `[Indicated]`, `[Assumption]`, `[Unknown]`) and recommends **`GO`**, **`ITERATE`**, **`PIVOT`**, **`STOP`**, or **`RETURN`**.

### Two Operating Modes
- **Guided Mode (Default):** Automatically detects which stage your idea is actually in (no need to start from Stage 1), guides you forward, and blocks premature coding until key assumptions are tested.
- **On-Demand Mode:** Jump straight to *"Analyze Austin sauna competitors," "Stress-test my marketplace unit economics,"* or *"Cut my 3-week MVP scope"* while transparently flagging unvalidated prerequisites.

---

## Repository Structure

```text
startup-development-skill/
├── SKILL.md                             # Resident core router & behavioral contract
├── README.md                            # Documentation & installation guide
├── LICENSE                              # MIT License
├── references/                          # Loaded on demand by stage or business type
│   ├── stage-playbooks.md               # Objectives, activities, frameworks & exit gates (Stages 1–5)
│   ├── business-type-playbooks.md       # Adaptations for SaaS, AI, Marketplaces, Local, Hardware, Services
│   ├── validation-and-mom-test.md       # Evidence hierarchy, Mom Test scripts & 8-field experiments
│   ├── market-sizing-and-economics.md   # Bottom-up TAM/SAM/SOM & unit_economics.py guide
│   └── anti-patterns-and-kill-criteria.md # Tarpit detection, vanity validation & GO/PIVOT/STOP rules
├── templates/                           # Standardized Markdown deliverable schemas
│   ├── venture-brief.md                 # Persistent single-source-of-truth Venture Context
│   ├── stage-1-concept-brief.md
│   ├── stage-2-market-research.md
│   ├── stage-3-validation-plan.md
│   ├── stage-4-business-plan.md
│   └── stage-5-mvp-spec.md
├── scripts/                             # Zero-dependency Python 3 stdlib helpers
│   ├── unit_economics.py                # Deterministic 3-scenario LTV/CAC & break-even calculator
│   └── init_venture.py                  # Scaffolds a persistent ./venture workspace
├── prompts/
│   └── starter-prompts.md               # Ready-to-use prompts for every stage
├── examples/
│   ├── 01-b2b-ai-saas-walkthrough.md    # Narrowing "AI for SMBs" -> HVAC missed-call pilot -> MVP
│   ├── 02-local-business-lisbon-studio.md # Non-VC local studio capacity math & pre-lease test
│   └── 03-marketplace-pivot-to-stop.md  # Catching underwater LTV:CAC & issuing PIVOT/STOP
└── evals/
    ├── draft-skill-review.md            # Candid scorecard of the original specification
    ├── acceptance-criteria.md           # Binary pass/fail rubric for Global + Stages 1–5
    └── evaluation-report.md             # Blind subagent test results & refinements
```

---

## Installation

### Option 1: Universal Skill Installer (`npx skills`)
```bash
npx skills add eekhdv/startup-development-skill
```

### Option 2: Google Antigravity
Install globally across all workspaces or locally inside one project:
```bash
# Global (available in all projects)
git clone https://github.com/eekhdv/startup-development-skill.git ~/.gemini/config/skills/startup-development-partner

# Project-local
git clone https://github.com/eekhdv/startup-development-skill.git .agents/skills/startup-development-partner
```

### Option 3: Claude Code / Cursor / Codex / Copilot CLI
```bash
# Claude Code (personal)
git clone https://github.com/eekhdv/startup-development-skill.git ~/.claude/skills/startup-development-partner

# Cursor (project-local)
git clone https://github.com/eekhdv/startup-development-skill.git .cursor/skills/startup-development-partner
```

---

## Quick Start

1. **Just describe your idea in plain English** (or copy one from [prompts/starter-prompts.md](./prompts/starter-prompts.md)):
   > *"I want to build an AI app that plans meals and generates grocery lists. I'm a solo frontend developer with \$500 and nights/weekends."*
2. **Track a venture across sessions** with the Venture Brief generator:
   ```bash
   python3 scripts/init_venture.py \
     --name "My Venture" \
     --type "B2B SaaS" \
     --geography "US" \
     --with-templates \
     --out ./venture
   ```
3. **Run deterministic 3-scenario unit economics** directly or let the agent invoke it:
   ```bash
   python3 scripts/unit_economics.py \
     --price 600 --take-rate 0.10 --variable-cost 25 \
     --orders-per-year 1.5 --annual-retention-years 2.0 \
     --cac 180 --fixed-monthly-cost 3500
   ```

---

## Worked Examples & Quality Evaluations

- Browse real end-to-end interactions in [examples/](./examples/):
  - [B2B AI SaaS Wedge Walkthrough](./examples/01-b2b-ai-saas-walkthrough.md)
  - [Local Creative Studio in Lisbon (Non-VC)](./examples/02-local-business-lisbon-studio.md)
  - [Marketplace Unit Economics & PIVOT/STOP Gate](./examples/03-marketplace-pivot-to-stop.md)
- Inspect the test rubric and blind agent evaluation results in [evals/acceptance-criteria.md](./evals/acceptance-criteria.md) and [evals/evaluation-report.md](./evals/evaluation-report.md).
