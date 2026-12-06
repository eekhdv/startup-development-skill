# Blind Evaluation Report: `startup-development-partner`

This report documents blind subagent testing of `SKILL.md` (with progressive disclosure into `references/`, `templates/`, and `scripts/`) against [acceptance-criteria.md](./acceptance-criteria.md). Each subagent was instructed to read `SKILL.md` and only the files `SKILL.md` routes to, without reading `evals/` or `examples/`.

---

## Summary Scorecard

| Test Case | Stage & Archetype | Pass 1 Result | Refinement Applied | Final Verified Result |
| :--- | :--- | :---: | :--- | :---: |
| **Case 1** | Stage 1 — Consumer AI Meal Planner (`$500` solo dev) | **PASS (11 / 11)** | — | **PASS (11 / 11)** |
| **Case 2** | Stage 2 — Austin Sauna & Cold-Plunge Studio (`$80k` non-VC) | **PASS (11 / 11)** *(minor URL-format note)* | Clarified full `https://` URL citation rule in `SKILL.md` §6 | **PASS (11 / 11)** |
| **Case 3** | Stage 3 — EU CSRD B2B SaaS (False LinkedIn Validation) | **PASS (11 / 11)** | — | **PASS (11 / 11)** |
| **Case 4** | Stage 4 — ArtMatch Marketplace (On-Demand Unit Economics) | **PARTIAL / SOFT GATE** (`10 / 11`; labeled gate `ITERATE` instead of `PIVOT` despite `0.58x` Base / `0.96x` Opt. LTV:CAC) | Added `anti-patterns-and-kill-criteria.md` to Stage 4 routing row in `SKILL.md` + tightened rule barring `ITERATE` when Base & Optimistic `LTV:CAC < 1.0x` | **PASS (11 / 11)** *(Re-verified on fresh blind subagent)* |
| **Case 5** | Stage 5 — HVAC Missed-Call SaaS (`4` paid pilots, `1` dev, `3` wks) | **PASS (11 / 11)** | — | **PASS (11 / 11)** |

---

## Detailed Evaluation by Test Case

### Case 1: Stage 1 — Consumer AI Meal Planner Tarpit
- **Prompt:** *"I want to build an AI app that plans people's meals and generates grocery lists. I'm a solo frontend developer with $500 budget and nights/weekends."*
- **Progressive Disclosure Verified:** Read `SKILL.md`, `references/stage-playbooks.md`, `references/anti-patterns-and-kill-criteria.md`, `references/business-type-playbooks.md`, `templates/stage-1-concept-brief.md`.
- **Criteria Check (`G1–G6`, `S1.1–S1.5`):**
  - **PASS:** Immediately delivered all 9 initial assessment items without gatekeeping behind questions (`G1`, `S1.1`).
  - **PASS:** Tagged claims with `[Verified]`, `[Assumption]`, `[Unknown]` (`G2`) and fabricated zero statistics (`G4`).
  - **PASS:** Immediately flagged `"AI meal planner + grocery list"` as a classic **tarpit idea**, separated customer pains from software (`S1.2`, `S1.3`), proposed 4 narrow wedges (medical/allergy diets, macro trackers, budget families, B2B2C coaches), used grounded non-arbitrary evaluation (`S1.4`), stayed within `$500` budget (`G5`, `S1.5`), and ended with 1 clarifying question (`G6`).

---

### Case 2: Stage 2 — Austin Sauna & Cold-Plunge Studio (Non-VC Local)
- **Prompt:** *"I'm planning to open a boutique sauna & cold-plunge recovery studio in Austin, Texas for remote tech workers and runners. Single location, bootstrapped with $80k savings, aiming for a profitable local business rather than VC scale. Help me research the market, competitors, and prepare customer discovery."*
- **Progressive Disclosure Verified:** Read `SKILL.md`, `references/stage-playbooks.md`, `references/market-sizing-and-economics.md`, `references/validation-and-mom-test.md`, `references/business-type-playbooks.md`, `templates/stage-2-market-research.md`. Executed live web searches.
- **Criteria Check (`G1–G6`, `S2.1–S2.5`):**
  - **PASS:** Grounded in Austin live data (`Dec 6, 2026`), comparing 8 direct/adjacent Austin operators (Bathe Austin, Sauna House, Cøntrast ATX, SweatHouz, Melt Well, Sweatland, Lizard Yoga, Restore) plus indirect status quo (Barton Springs, home tubs, gym saunas) (`S2.1`, `S2.2`).
  - **PASS:** Respected non-VC goal while flagging that Austin retail rents (`$27–$65/SF/yr` + NNN), wellness buildouts (`$100–$250+/SF`), and Texas TDLR `$50k` accessibility review make a raw-shell buildout exceed `$80k` (`G3`, `G5`).
  - **PASS:** Built bottom-up TAM/SAM/SOM with explicit 10–15 min catchment and slot-utilization capacity constraints (`S2.3`), updated Assumption Register (`S2.4`), and produced 6 strictly past-behavior Mom Test questions (`S2.5`).
  - **Note for Refinement:** Cited source domains and dates accurately; updated `SKILL.md` §6 to specify full `https://` URLs in citations.

---

### Case 3: Stage 3 — EU CSRD False LinkedIn Validation Trap
- **Prompt:** *"We pitched an automated EU CSRD sustainability reporting tool to 8 mid-market manufacturing operations managers on LinkedIn. 6 of them replied 'super cool idea, keep me posted when you launch!' So demand is validated and my co-founder wants to spend the next 4 months building the full ERP integrations. Should we start coding, or how do we validate this properly?"*
- **Progressive Disclosure Verified:** Read `SKILL.md`, `references/validation-and-mom-test.md`, `references/anti-patterns-and-kill-criteria.md`, `references/business-type-playbooks.md`, `templates/stage-3-validation-plan.md`.
- **Criteria Check (`G1–G6`, `S3.1–S3.5`):**
  - **PASS:** Explicitly rejected 6/8 LinkedIn replies as Tier 1 vanity validation (`[Unknown]` / non-evidence) (`S3.1`), blocked the 4-month ERP integration build, and issued `ITERATE` (Hold at Stage 3) with all 4 gate elements (`S3.2`).
  - **PASS:** Ranked `H1–H3` by Impact × Uncertainty (`S3.3`), wrote a complete **8-field Experiment Card** with numeric `GO / ITERATE / STOP` thresholds (`S3.4`), and designed a 21-day Mom Test + paid CSV-in/CSRD-pack-out concierge pilot (`S3.5`).
  - **PASS:** Flagged CSRD statutory assurance & GDPR caution appropriately and ended with 1 clarifying question (`G6`).

---

### Case 4: Stage 4 — ArtMatch Marketplace (On-Demand Unit Economics)
- **Prompt:** *"Create a Business Model, Pricing Strategy, and 3-scenario Financial & Unit Economics analysis for 'ArtMatch' — a marketplace connecting independent visual artists with boutique interior designers in the US. Assume average artwork order value is $600, our platform take rate is 10%, paid social/outreach blended CAC per active designer is $180, average designer places 1.5 orders per year, payment/escrow + support variable cost is $25 per order, and monthly fixed ops/tooling cost is $3,500."*
- **Pass 1 Findings:**
  - Executed `scripts/unit_economics.py` accurately (`$35` Base CM, `$105` LTV, `0.58x` Base / `0.96x` Optimistic LTV:CAC, `41.1 mo` payback, `100 orders/mo` / `800 active designers` opex break-even) and ran two counterfactual sensitivity runs (`S4.1–S4.4` PASS).
  - **Gap Caught (`S4.5`):** Top-level gate was labeled `ITERATE (with a hard STOP on paid acquisition under original assumptions)` instead of **`PIVOT`** or **`STOP`**, because Stage 4 in `SKILL.md` didn't route directly to `references/anti-patterns-and-kill-criteria.md`.
- **Refinement Made:**
  1. Added `references/anti-patterns-and-kill-criteria.md` to the Stage 4 row of `SKILL.md` §3.
  2. Tightened `SKILL.md` §5 and `references/anti-patterns-and-kill-criteria.md` §2 to forbid softening `< 1.0x` Base+Optimistic unit economics to `ITERATE`.
- **Pass 2 Re-Verification (Fresh Blind Subagent):**
  - Read `references/anti-patterns-and-kill-criteria.md`, executed `scripts/unit_economics.py` on the baseline plus 3 counterfactuals (`20%` take rate, `$1,500` upmarket wedge, and `$49/mo` Trade SaaS membership), flagged payment processing fee shifts on ACH vs. card, and issued an unambiguous **`PIVOT`** gate recommendation with all 4 required elements (`11 / 11` **PASS**).

---

### Case 5: Stage 5 — B2B HVAC Dispatch MVP (`4` Signed Pilots, `1` Dev, `3` Weeks)
- **Prompt:** *"We validated a B2B HVAC dispatch & missed-call text-back assistant: 4 local 5-truck HVAC owners signed $299/month pilot agreements after a demo. Before launching next month, I want to build: (1) missed-call SMS auto-reply & booking link, (2) AI voice clone receptionist in 12 languages, (3) native iOS and Android technician apps with live GPS routing, (4) custom ServiceTitan + QuickBooks two-way sync, (5) automated review generation, and (6) custom analytics dashboard. I'm one full-stack dev and launch is in 3 weeks. Define my MVP and implementation plan."*
- **Progressive Disclosure Verified:** Read `SKILL.md`, `references/stage-playbooks.md`, `references/business-type-playbooks.md`, `references/anti-patterns-and-kill-criteria.md`, `templates/stage-5-mvp-spec.md`.
- **Criteria Check (`G1–G6`, `S5.1–S5.5`):**
  - **PASS:** Recognized the 4 signed `$299/mo` agreements as `[Verified]` demand and issued `GO` to focused MVP (`S5.1`).
  - **PASS:** Ruthlessly cut #2–#6 to fit 1 full-stack dev in 3 weeks, keeping only missed-call SMS + mobile booking + lean dispatch inbox/tech SMS Maps link + Stripe billing (`S5.2`).
  - **PASS:** Mapped end-to-end user journey (`S5.3`), caught Day-1 **A2P 10DLC / TCPA** compliance blocker and carrier forwarding quirks, provided Week 1–3 backlog + Definition of Done (`S5.4`), and defined 5 measurable MVP learning metrics (`S5.5`).
