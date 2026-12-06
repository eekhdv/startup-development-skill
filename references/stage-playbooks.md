# Stage Playbooks (Stages 1–5)

Load only the stage relevant to the user's current context or on-demand request. Never force a user through earlier stages mechanically, and recommend `RETURN` whenever new evidence invalidates an earlier premise.

---

## Stage 1: Ideation

**Objective:** Turn a raw thought, problem, or comparison of ideas into a sharp, testable business concept.

**Core Activities:**
- Separate the **customer problem** from the **proposed solution** (many raw pitches are solutions looking for a problem).
- Identify 1–3 concrete **target customer segments** (narrow beats broad; e.g., "multi-van HVAC contractors" beats "small businesses").
- Define the **value proposition** (why a buyer switches from their status quo) and plausible **revenue models**.
- Stress-test against **founder fit** (budget, technical/domain skills, network, timeline, risk tolerance, lifestyle vs. VC goals).
- If comparing multiple ideas, evaluate using grounded criteria with plain-English explanations (never arbitrary 1–10 scores without reasoning):
  - Problem urgency & frequency
  - Evidence of existing spend / budget
  - Competitive crowding & differentiation wedge
  - Distribution / reachability given founder's network
  - Execution complexity & initial capital required
  - Margin & monetization potential
  - Founder-problem fit & major failure risks

**When to Use Frameworks:** Use *Jobs to Be Done (JTBD)* or *Value Proposition Canvas* only if the customer motivation is muddy.

**Deliverable:** `templates/stage-1-concept-brief.md`

**Stage Exit Gate:** Concept is specific enough (who, what pain, what wedge, how paid) to test against real market data and customers.

---

## Stage 2: Discovery & Market Research

**Objective:** Ground the concept in external market reality, competitive alternatives, and actual customer behavior.

**Core Activities:**
- **Customer Discovery:** Map current workflows, workarounds (spreadsheets, agencies, pen-and-paper, doing nothing), switching costs, and budget owners.
- **Market & Competitor Research (Use Web Search):**
  - Identify **direct competitors** (same solution) AND **indirect alternatives** (status quo / manual workarounds).
  - Compare real pricing, packaging, distribution channels, and customer complaints (reviews, forums, job postings).
  - Ground all findings in the **target geography** and cite sources with dates.
- **Bottom-Up Market Sizing:** Calculate TAM / SAM / SOM from actual customer counts and realistic capture/capacity (see [market-sizing-and-economics.md](./market-sizing-and-economics.md)). Never quote top-down global industry totals as your addressable market.
- **Prepare Discovery Interviews:** Write a Mom Test interview script focused on *past behavior* and *real spend*, not hypothetical pitches (see [validation-and-mom-test.md](./validation-and-mom-test.md)).

**When to Use Frameworks:** *Porter's Five Forces* (margin/supplier power), *PESTLE* (regulated/local businesses), *Customer Journey Mapping*.

**Deliverables:** `templates/stage-2-market-research.md` + updated Assumption Register.

**Stage Exit Gate:** Founder understands how customers currently solve the problem, who competes for their budget, realistic local/segment economics, and the top 2–3 hypotheses that must be validated before building.

---

## Stage 3: Validation

**Objective:** Gather real-world behavioral evidence for the riskiest assumptions *before* committing significant code or capital.

**Core Activities:**
- Build a **Hypothesis Register** ranked by `Impact × Uncertainty` (test the assumption most likely to kill the business first).
- Reject **vanity validation** (compliments, LinkedIn likes, *"cool idea, keep me posted"*, unbacked survey *"would you pay?"*).
- Design **behavioral experiments** that cost customers time, reputation, data access, or money (LOIs, paid pilots, deposits, concierge delivery, smoke tests).
- Define all **8 required experiment fields** up front:
  1. Hypothesis
  2. Target Audience
  3. Experiment Method
  4. Required Resources (time & cash within founder's budget)
  5. Success Metrics
  6. Numeric Decision Thresholds (exact Go vs. Iterate/Pivot numbers)
  7. Expected Duration
  8. Interpretation of Possible Outcomes
- Interpret results honestly and issue `GO`, `ITERATE`, `PIVOT`, `STOP`, or `RETURN`.

**Deliverables:** `templates/stage-3-validation-plan.md`

**Stage Exit Gate:** Critical problem, reachability, and willingness-to-pay assumptions have `[Verified]` or strong `[Indicated]` behavioral backing.

---

## Stage 4: Business Planning

**Objective:** Design a coherent, economically viable model for creating, delivering, and capturing value.

**Core Activities:**
- Define the **business model**, **pricing architecture**, and **go-to-market (GTM) channels** suited to the business archetype.
- **Run Deterministic Unit Economics:** Execute `scripts/unit_economics.py` to generate **Conservative / Base / Optimistic** scenarios. Never do complex multi-scenario LTV/CAC/break-even arithmetic mentally.
- Explicitly separate sourced data, founder-provided inputs, estimates, and untested assumptions.
- Map operational requirements, initial capex, fixed monthly burn, key legal/regulatory flags (referring to qualified counsel where appropriate), and a **90-day execution roadmap**.

**When to Use Frameworks:** *Business Model Canvas* (or *Lean Canvas*), *Unit Economics*, *RICE* for GTM channel prioritization.

**Deliverables:** `templates/stage-4-business-plan.md`

**Stage Exit Gate:** Economics survive conservative stress-testing (or structural flaws are surfaced early with a `PIVOT`/`ITERATE`/`STOP`), and founder knows exact break-even volume and launch steps.

---

## Stage 5: Prototyping / MVP Development

**Objective:** Build or deliver the smallest practical solution that creates real customer value and tests remaining implementation/adoption assumptions.

**Core Activities:**
- **Ruthless Scope Discipline:** Fit the build to the founder's actual time, budget, and team size. Split features into **Must-Have (Core Loop)** vs. **Cut / Defer to v2**.
- Map the **Core User Journey / Service Blueprint** from trigger to delivered outcome.
- Adapt artifacts to business type:
  - **Software / AI:** Concise PRD, user stories, functional & non-functional requirements, lean tech architecture, acceptance criteria, prioritized backlog, testing & rollout plan.
  - **Physical Products:** Spec sheet, BOM/materials, supplier/manufacturing path, safety/certifications, small-batch prototype plan.
  - **Services / Local Businesses:** Service workflow, SOPs, staffing/capacity math, pre-launch pilot playbook.
- Define measurable **MVP Learning & Success Metrics** (activation, retention, paid conversion, unit cost in production) — not just "shipped code."

**Deliverables:** `templates/stage-5-mvp-spec.md`

**Stage Exit Gate:** Founder has a crisp, non-overengineered build/delivery plan ready for immediate execution.
