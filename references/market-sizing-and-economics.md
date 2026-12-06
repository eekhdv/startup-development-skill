# Market Sizing & Unit Economics Guide

---

## 1. Bottom-Up TAM / SAM / SOM Rules

**Never** quote a top-down global industry report (*"Global wellness is a $5T market; capturing just 0.1% = $5B"*) as a credible startup market size. Always build **bottom-up** and explicitly tag assumptions vs. sourced counts:

- **TAM (Total Addressable Market):** All buyers globally/nationally who fit the broad problem category × realistic annual spend on this category.
- **SAM (Serviceable Available Market):** The subset you can actually serve given geography, language, regulation, channel, and product scope.
- **SOM (Serviceable Obtainable Market — Years 1–3):** What your team, budget, or physical capacity can realistically capture.
  - *B2B SaaS example:* `Reachable target accounts in wedge × realistic conversion rate × ACV`.
  - *Local Studio example:* `Hourly/daily slot capacity × realistic utilization % × average ticket × operating days` (capacity-capped!).

Label every input in your market math as `[Verified]`, `[Indicated]`, or `[Assumption]`.

---

## 2. Deterministic Unit Economics (`scripts/unit_economics.py`)

Whenever a user provides (or asks you to model) pricing, variable costs, CAC, churn/frequency, or fixed overhead, **execute `scripts/unit_economics.py`** instead of doing multi-scenario math in your head.

### Key Definitions
- **Net Revenue per Unit:** `Price × Take Rate` (for direct SaaS/service/e-com, `take_rate = 1.0`; for marketplaces, `take_rate` is your commission %, e.g., `0.10` on `$600` AOV = `$60` net revenue).
- **Contribution Margin ($):** `Net Revenue per Unit - Variable Cost per Unit` (payment fees, COGS, shipping, direct support, AI inference, escrow).
- **Gross-Margin-Adjusted LTV:**
  - *Recurring:* `Contribution Margin/mo × (1 / Monthly Churn)`. (Never calculate LTV using gross revenue when variable costs are material!)
  - *Transactional:* `Contribution Margin/order × Orders/Year × Active Retention Years`.
- **LTV : CAC Ratio:** Healthy paid-acquisition baseline is `>= 3.0x`. Below `1.0x` means every new customer destroys cash.
- **CAC Payback (Months):** `CAC / Monthly Contribution Margin per Customer`. Bootstrapped ventures generally need `< 6–12 months`; payback longer than customer lifespan is unsustainable.
- **Opex Break-Even Volume:** `Fixed Monthly Cost / Contribution Margin per Unit`.

### Exact CLI Invocations

**Mode A — Recurring (SaaS / Subscription / Membership):**
```bash
python3 scripts/unit_economics.py \
  --price 99 \
  --variable-cost 12 \
  --monthly-churn 0.05 \
  --cac 350 \
  --fixed-monthly-cost 2000
```

**Mode B — Transactional (Marketplace / E-Commerce / Local Studio):**
```bash
python3 scripts/unit_economics.py \
  --price 600 \
  --take-rate 0.10 \
  --variable-cost 25 \
  --orders-per-year 1.5 \
  --annual-retention-years 2.0 \
  --cac 180 \
  --fixed-monthly-cost 3500
```

Optional flags: `--initial-investment <capex>` and `--monthly-new-customers <count>` to estimate upfront capex recovery time.

Present the script's exact **Conservative / Base / Optimistic** output table and explicitly explain which inputs are `[Verified]` vs. `[Assumption]`.
