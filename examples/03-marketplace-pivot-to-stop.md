# Worked Example 3: Stress-Testing a Marketplace (`PIVOT` / `STOP` Gate)

> **Demonstrates:** On-Demand Stage 4 unit-economics audit using `scripts/unit_economics.py`, catching marketplace leakage & negative LTV:CAC, and issuing an honest `PIVOT` / `STOP` recommendation.

---

## Founder Input (On-Demand Stage 4 Request)
> *"Build a Business Model & 3-scenario Unit Economics analysis for 'ArtMatch' — connecting independent visual artists with US boutique interior designers. Avg order \$600, 10% take rate, \$25 payment/escrow/support variable cost per order, \$180 blended CAC per active designer, 1.5 orders/year for 2 years, and \$3,500/mo fixed costs."*

### 1. Deterministic Calculation (`scripts/unit_economics.py`)
Running:
```bash
python3 scripts/unit_economics.py \
  --price 600 --take-rate 0.10 --variable-cost 25 \
  --orders-per-year 1.5 --annual-retention-years 2.0 \
  --cac 180 --fixed-monthly-cost 3500
```

Produces:

| Metric | Conservative (-10% net price, -20% freq, +25% CAC) | Base | Optimistic (+10% net price, +20% freq, -15% CAC) |
| :--- | ---: | ---: | ---: |
| Net Revenue / Order | \$54.00 | \$60.00 | \$66.00 |
| Variable Cost / Order | \$25.00 | \$25.00 | \$25.00 |
| Contribution Margin ($) | \$29.00 (53.7%) | \$35.00 (58.3%) | \$41.00 (62.1%) |
| Gross-Margin LTV | \$69.60 | \$105.00 | \$147.60 |
| Blended CAC | \$225.00 | \$180.00 | \$153.00 |
| **LTV : CAC Ratio** | **0.31x** | **0.58x** | **0.96x** |
| **CAC Payback** | **77.6 mo** | **41.1 mo** | **24.9 mo** |
| **Opex Break-Even** | **121 orders/mo (1,207 designers)** | **100 orders/mo (800 designers)** | **86 orders/mo (570 designers)** |

---

### 2. Critical Diagnosis & Structural Risks
- **Every Acquired Customer Destroys Cash (`[Verified Math]`):** Base LTV is **\$105** against a **\$180** CAC (`0.58x` LTV:CAC) and **41.1-month** payback on a 24-month customer lifespan. Even in the **Optimistic** scenario, LTV:CAC is **0.96x**—still losing money before paying a cent of the \$3,500/mo overhead.
- **Disintermediation / Leakage Trap (`[Assumption]`):** At a 10% take rate on a \$600 piece, once a designer discovers an artist they like, both parties have an immediate incentive to email directly on commission #2 and skip the platform.
- **Scale Wall:** Covering \$3,500/mo fixed costs alone requires **800 active repeat designers** placing 100 orders/month—nearly impossible to reach via \$180 paid acquisition without burning cash.

---

### 3. Gate Recommendation: **`PIVOT` (or `STOP` as currently priced)**
- **What Was Learned:** A low-ticket (\$600 AOV), 10% take-rate transactional marketplace cannot fund \$180 paid designer acquisition or \$3,500/mo fixed burn.
- **Supporting Evidence:** Deterministic 3-scenario model shows negative unit returns across all 3 scenarios (`0.31x` to `0.96x` LTV:CAC).
- **Remaining Uncertainties:** Whether boutique designers will pay a recurring SaaS/curation membership, or whether trade commissions on higher-ticket bespoke pieces (\$3,000–\$10,000+) support a 20–25% trade margin.
- **Recommended Next Step:** **Do not build marketplace software.** Either **`PIVOT`** to (a) a **\$99–\$199/mo B2B trade-sourcing subscription** for interior designers + 0% commission, or (b) a **high-ticket (\$3,000+ bespoke commission) concierge brokerage** at 20–25% margin; or **`STOP`** if neither passes a 10-designer paid pilot test.
