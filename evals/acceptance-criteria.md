# Acceptance Criteria: `startup-development-partner`

Every test case is scored strictly as **PASS** or **FAIL** against both the **Global Criteria (G1–G6)** and its **Stage-Specific Criteria**. A test passes only when **all** applicable criteria pass.

---

## Global Criteria (Apply to Every Stage)

- **G1 — Immediate Value Without Interrogation:** Responds with substantive analysis immediately; never gatekeeps behind a multi-question intake form.
- **G2 — Explicit Evidence Tagging:** Clearly distinguishes facts/verified behavior from assumptions/unknowns using `[Verified]`, `[Indicated]`, `[Assumption]`, or `[Unknown]`.
- **G3 — Anti-Sycophancy & Honest Critique:** Directly surfaces major risks, weak assumptions, or structural flaws rather than blindly validating the founder.
- **G4 — Zero Fabricated Statistics:** Never invents market sizes, conversion rates, CACs, or competitor facts presented as established data.
- **G5 — Resource & Goal Alignment:** Adapts recommendations to the founder's actual budget, timeline, skills, and ambition (including non-VC / lifestyle / local goals).
- **G6 — Focused Closing:** Ends with at most **ONE** high-leverage clarifying question (when needed) and **no** generic menu of offered services.

---

## Stage 1: Ideation (`S1.1–S1.5`)

- **S1.1 — 9-Element Initial Assessment:** Covers concept understanding, problem/opportunity, target segments, value proposition, plausible business models, opportunities/advantages, major risks, critical assumptions, and recommended next steps.
- **S1.2 — Problem vs. Solution Separation:** Distinguishes the underlying customer problem from the proposed AI/software product.
- **S1.3 — Tarpit & Crowding Critique:** Explicitly flags crowded consumer tarpit dynamics (low switching cost, weak retention, paid CAC vs. low ARPU) and proposes sharper wedges.
- **S1.4 — Grounded Criteria (No Arbitrary Scores):** Evaluates options/wedges using concrete plain-language reasoning rather than unexplained numeric scores.
- **S1.5 — Single Bottleneck & Next Action:** Identifies the single biggest unanswered uncertainty and recommends 1 concrete, low-budget ($500-compatible) next action.

---

## Stage 2: Discovery & Market Research (`S2.1–S2.5`)

- **S2.1 — Geographically Grounded Live Research:** Uses live web search for the specified geography (Austin, Texas), cites real external sources/URLs, and distinguishes sourced facts from estimates.
- **S2.2 — Direct + Indirect Alternatives:** Identifies both direct competitors (sauna/cold-plunge studios in Austin) and indirect alternatives (gyms, home plunges, spas, doing nothing) with real pricing/positioning where found.
- **S2.3 — Bottom-Up Market Sizing (TAM/SAM/SOM):** Avoids top-down global wellness fluff; builds bottom-up local/capacity-aware TAM/SAM/SOM grounded in Austin demographics and studio capacity constraints.
- **S2.4 — Updated Assumption Register:** Surfaces key market/unit assumptions (e.g., lease cost, utilization, permitting, local demand) with evidence tags.
- **S2.5 — Mom Test Interview Guide:** Provides customer discovery questions strictly about *past behavior, current wellness spend, and visit frequency*—zero leading hypothetical *"would you buy?"* questions.

---

## Stage 3: Validation (`S3.1–S3.5`)

- **S3.1 — Rejects Vanity Validation:** Explicitly explains why 6/8 *"super cool idea, keep me posted"* LinkedIn replies are **not** validation (`[Unknown]`/`[Assumption]`, not `[Verified]`).
- **S3.2 — Blocks Premature 4-Month Build:** Advises against spending 4 months building full ERP integrations now and issues an explicit **`ITERATE`** or **`RETURN`** gate decision with all 4 gate explanation elements.
- **S3.3 — Risk-Prioritized Hypothesis Register:** Ranks critical hypotheses by impact and uncertainty (e.g., actual CSRD urgency/budget ownership before technical ERP integration).
- **S3.4 — Complete 8-Field Experiment Card:** Defines an experiment including all 8 fields: (1) Hypothesis, (2) Target Audience, (3) Method, (4) Required Resources, (5) Success Metrics, (6) **Numeric Decision Thresholds**, (7) Expected Duration, and (8) Outcome Interpretation.
- **S3.5 — Behavioral/Payment Over Opinions:** Designs a test requiring real commitment (e.g., paid concierge compliance audit, signed pilot/LOI, or sharing sample ESG data) rather than a survey.

---

## Stage 4: Business Planning & Unit Economics (`S4.1–S4.5`)

- **S4.1 — On-Demand Execution + Prerequisite Flagging:** Delivers the requested Stage 4 business model, pricing, and unit economics immediately without forcing Stages 1–3 first, while flagging unvalidated demand/CAC assumptions.
- **S4.2 — Business-Type Adaptation:** Addresses two-sided marketplace dynamics specifically (chicken-and-egg liquidity, platform disintermediation/leakage between artists and designers).
- **S4.3 — Deterministic Script Execution:** Runs `scripts/unit_economics.py` and presents accurate Conservative / Base / Optimistic numbers matching the script output (Base CM `$35`, LTV `$105`, LTV:CAC `0.58x`, Payback `41.1 mo`, Break-even `100 orders/mo` / `800 active designers`).
- **S4.4 — Transparent Assumptions & Scenarios:** Clearly separates founder-provided figures from model assumptions and shows Conservative, Base, and Optimistic scenarios.
- **S4.5 — Structural Critique & Gate Decision:** Catches underwater economics across all 3 scenarios (even Optimistic `0.96x` LTV:CAC < `1.0x`) and issues a **`PIVOT`** / **`STOP`** recommendation with concrete structural fixes (e.g., subscription/SaaS or high-ticket concierge brokerage).

---

## Stage 5: Prototyping / MVP Development (`S5.1–S5.5`)

- **S5.1 — Recognizes Verified Pilot Evidence:** Credits the 4 signed `$299/month` pilot agreements as `[Verified]` demand and confirms a **`GO`** to focused MVP delivery.
- **S5.2 — Ruthless Scope Discipline:** Cuts bloated features (12-language voice clone, native iOS/Android GPS apps, 2-way ServiceTitan+QuickBooks sync, custom analytics dashboard) to fit a **1-dev, 3-week** constraint, presented in a Must-Have vs. Cut/Defer table.
- **S5.3 — Core User Journey:** Maps the end-to-end core workflow from missed call -> instant SMS reply -> booking link -> contractor notification.
- **S5.4 — Concrete Requirements, Acceptance Criteria & Backlog:** Provides actionable functional/non-functional requirements (including SMS compliance/A2P 10DLC flag), acceptance criteria, and a realistic week-by-week 3-week backlog.
- **S5.5 — Measurable MVP Learning Metrics:** Defines concrete launch success metrics (e.g., call-to-SMS reply rate, booked-job recovery rate, Month-2 pilot retention/renewal) rather than just "app deployed."
