#!/usr/bin/env python3
"""Deterministic 3-scenario unit economics and break-even calculator.

Zero external dependencies (Python 3 stdlib only). Supports both:
  - Mode A (Recurring SaaS / Subscription): provide --monthly-churn
  - Mode B (Transactional / Marketplace / E-com / Local): provide --orders-per-year
"""

from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class ScenarioSpec:
    name: str
    net_price_mult: float
    volume_mult: float
    cac_mult: float


SCENARIOS: List[ScenarioSpec] = [
    ScenarioSpec("Conservative", net_price_mult=0.90, volume_mult=0.80, cac_mult=1.25),
    ScenarioSpec("Base", net_price_mult=1.00, volume_mult=1.00, cac_mult=1.00),
    ScenarioSpec("Optimistic", net_price_mult=1.10, volume_mult=1.20, cac_mult=0.85),
]


def fmt_currency(value: float) -> str:
    if math.isinf(value) or math.isnan(value):
        return "N/A"
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.2f}"


def fmt_months(value: Optional[float]) -> str:
    if value is None or math.isinf(value) or math.isnan(value):
        return "Never (<=0 margin)"
    return f"{value:,.1f} mo"


def fmt_count(value: Optional[float], unit: str) -> str:
    if value is None or math.isinf(value) or math.isnan(value):
        return f"N/A (<=0 margin)"
    return f"{math.ceil(value):,} {unit}"


def compute_scenario(args: argparse.Namespace, spec: ScenarioSpec) -> dict:
    base_net_price = args.price * args.take_rate
    net_price = base_net_price * spec.net_price_mult
    variable_cost = args.variable_cost
    cm = net_price - variable_cost
    cm_pct = (cm / net_price * 100.0) if net_price > 0 else 0.0
    cac = args.cac * spec.cac_mult

    is_recurring = args.monthly_churn is not None

    if is_recurring:
        base_lifespan_months = 1.0 / args.monthly_churn
        lifespan_months = base_lifespan_months * spec.volume_mult
        ltv = cm * lifespan_months
        monthly_cm_per_customer = cm
        unit_label = "customers/mo"
        effective_freq_desc = f"{lifespan_months:.1f} mo avg lifespan"
    else:
        adj_orders_per_year = args.orders_per_year * spec.volume_mult
        lifetime_orders = adj_orders_per_year * args.annual_retention_years
        ltv = cm * lifetime_orders
        monthly_cm_per_customer = (adj_orders_per_year / 12.0) * cm
        unit_label = "orders/mo"
        effective_freq_desc = (
            f"{adj_orders_per_year:.2f} orders/yr x {args.annual_retention_years:.1f} yr"
        )

    ltv_cac = (ltv / cac) if cac > 0 else (math.inf if ltv > 0 else 0.0)

    if monthly_cm_per_customer > 0:
        payback_months: Optional[float] = cac / monthly_cm_per_customer
    else:
        payback_months = None

    if args.fixed_monthly_cost <= 0:
        breakeven_units: Optional[float] = 0.0
        breakeven_active_customers: Optional[float] = 0.0
    elif cm > 0:
        breakeven_units = args.fixed_monthly_cost / cm
        if is_recurring:
            breakeven_active_customers = breakeven_units
        else:
            orders_per_month_per_cust = (args.orders_per_year * spec.volume_mult) / 12.0
            breakeven_active_customers = (
                breakeven_units / orders_per_month_per_cust
                if orders_per_month_per_cust > 0
                else None
            )
    else:
        breakeven_units = None
        breakeven_active_customers = None

    # Optional initial investment recovery check
    recovery_months: Optional[float] = None
    if args.initial_investment > 0 and args.monthly_new_customers and args.monthly_new_customers > 0:
        # Steady-state monthly net contribution = new customers/mo * (ltv - cac) - fixed_monthly_cost
        # Approximation using cohort lifetime net value per month at steady run-rate:
        monthly_net_cash = (args.monthly_new_customers * (ltv - cac)) - args.fixed_monthly_cost
        if monthly_net_cash > 0:
            recovery_months = args.initial_investment / monthly_net_cash

    return {
        "name": spec.name,
        "net_price": net_price,
        "variable_cost": variable_cost,
        "cm": cm,
        "cm_pct": cm_pct,
        "cac": cac,
        "ltv": ltv,
        "ltv_cac": ltv_cac,
        "payback_months": payback_months,
        "breakeven_units": breakeven_units,
        "breakeven_active_customers": breakeven_active_customers,
        "unit_label": unit_label,
        "effective_freq_desc": effective_freq_desc,
        "recovery_months": recovery_months,
    }


def build_diagnostics(base: dict, optimistic: dict, is_recurring: bool, retention_years: float, monthly_churn: Optional[float]) -> List[str]:
    flags: List[str] = []
    if base["cm"] <= 0:
        flags.append(
            "CRITICAL (STOP/PIVOT): Base contribution margin per unit is <= $0. "
            "Every transaction loses money before fixed overhead or CAC."
        )
    if base["ltv_cac"] < 1.0:
        flags.append(
            f"CRITICAL (STOP/PIVOT): Base LTV:CAC is {base['ltv_cac']:.2f}x (< 1.0x). "
            "Customer acquisition destroys value; even optimistic economics fail unless pricing, take rate, retention, or organic CAC changes fundamentally."
        )
    elif base["ltv_cac"] < 3.0:
        flags.append(
            f"WARNING (ITERATE): Base LTV:CAC is {base['ltv_cac']:.2f}x (< 3.0x healthy benchmark). "
            "Growth via paid channels is fragile; improve retention/frequency, pricing, or shift to lower-CAC distribution."
        )

    if base["payback_months"] is None:
        flags.append("CRITICAL: CAC never pays back due to non-positive monthly contribution.")
    else:
        lifespan_months = (1.0 / monthly_churn) if (is_recurring and monthly_churn) else (retention_years * 12.0)
        if base["payback_months"] > lifespan_months:
            flags.append(
                f"CRITICAL (ITERATE/PIVOT): Base CAC payback ({base['payback_months']:.1f} mo) "
                f"exceeds average customer lifespan ({lifespan_months:.1f} mo)."
            )
        elif base["payback_months"] > 12.0:
            flags.append(
                f"WARNING (CASH FLOW): Base CAC payback is {base['payback_months']:.1f} months (> 12 mo), "
                "creating heavy working-capital strain for a bootstrapped venture."
            )

    if optimistic["ltv_cac"] < 1.5 and base["ltv_cac"] < 1.5:
        flags.append(
            "STRUCTURAL RISK: Even in the Optimistic scenario (+10% net price, +20% volume, -15% CAC), "
            f"LTV:CAC only reaches {optimistic['ltv_cac']:.2f}x."
        )

    if not flags:
        flags.append(
            f"PASS (HEALTHY BASELINE): Base LTV:CAC is {base['ltv_cac']:.2f}x (>= 3.0x) "
            f"with {base['payback_months']:.1f} mo CAC payback and {base['cm_pct']:.1f}% contribution margin."
        )
    return flags


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deterministic 3-scenario unit economics and break-even calculator."
    )
    parser.add_argument("--price", type=float, required=True, help="Unit price, AOV, or monthly ARPU ($).")
    parser.add_argument(
        "--take-rate",
        type=float,
        default=1.0,
        help="Revenue share retained (default: 1.0; e.g., 0.10 for a 10%% marketplace take rate).",
    )
    parser.add_argument(
        "--variable-cost",
        type=float,
        required=True,
        help="Variable cost per order (Mode B) or per customer-month (Mode A) ($).",
    )

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--monthly-churn",
        type=float,
        default=None,
        help="Mode A (Recurring): monthly customer churn rate as decimal (e.g., 0.05 for 5%%).",
    )
    mode.add_argument(
        "--orders-per-year",
        type=float,
        default=None,
        help="Mode B (Transactional): average orders per customer per year.",
    )

    parser.add_argument(
        "--annual-retention-years",
        type=float,
        default=2.0,
        help="Mode B only: expected active customer lifespan in years (default: 2.0).",
    )
    parser.add_argument("--cac", type=float, required=True, help="Blended Customer Acquisition Cost ($).")
    parser.add_argument(
        "--fixed-monthly-cost",
        type=float,
        default=0.0,
        help="Fixed monthly operating cost / overhead ($) (default: 0).",
    )
    parser.add_argument(
        "--initial-investment",
        type=float,
        default=0.0,
        help="Optional upfront capex / launch investment ($) (default: 0).",
    )
    parser.add_argument(
        "--monthly-new-customers",
        type=float,
        default=None,
        help="Optional new customers acquired per month (used to estimate initial investment recovery).",
    )
    args = parser.parse_args(argv)

    if args.price <= 0:
        parser.error("--price must be > 0")
    if not (0 < args.take_rate <= 1.0):
        parser.error("--take-rate must be in (0, 1.0]")
    if args.variable_cost < 0 or args.cac < 0 or args.fixed_monthly_cost < 0 or args.initial_investment < 0:
        parser.error("Costs and investment must be >= 0")
    if args.monthly_churn is not None and not (0 < args.monthly_churn <= 1.0):
        parser.error("--monthly-churn must be in (0, 1.0]")
    if args.orders_per_year is not None and args.orders_per_year <= 0:
        parser.error("--orders-per-year must be > 0")
    if args.annual_retention_years <= 0:
        parser.error("--annual-retention-years must be > 0")
    return args


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    is_recurring = args.monthly_churn is not None
    results = [compute_scenario(args, spec) for spec in SCENARIOS]

    print("### Unit Economics Input Summary")
    print(f"- **Model Mode:** {'Recurring (SaaS / Subscription)' if is_recurring else 'Transactional (Marketplace / E-com / Local)'}")
    print(f"- **Gross Price / AOV:** {fmt_currency(args.price)} | **Take Rate:** {args.take_rate * 100:.1f}% | **Base Net Revenue / Unit:** {fmt_currency(args.price * args.take_rate)}")
    print(f"- **Variable Cost / Unit:** {fmt_currency(args.variable_cost)} | **Base Blended CAC:** {fmt_currency(args.cac)}")
    if is_recurring:
        print(f"- **Base Monthly Churn:** {args.monthly_churn * 100:.2f}% ({1.0 / args.monthly_churn:.1f} mo lifespan)")
    else:
        print(f"- **Base Order Frequency:** {args.orders_per_year:.2f} orders/yr | **Customer Lifespan:** {args.annual_retention_years:.1f} yrs")
    print(f"- **Fixed Monthly Overhead:** {fmt_currency(args.fixed_monthly_cost)}")
    if args.initial_investment > 0:
        print(f"- **Initial Investment:** {fmt_currency(args.initial_investment)}")

    print("\n### Scenario Multipliers")
    print("- **Conservative:** -10% net price, -20% lifespan/frequency, +25% CAC")
    print("- **Base:** Input assumptions as provided")
    print("- **Optimistic:** +10% net price, +20% lifespan/frequency, -15% CAC")

    print("\n### 3-Scenario Financial & Unit Economics Table")
    headers = [
        "Metric",
        "Conservative",
        "Base",
        "Optimistic",
    ]
    rows = [
        ("Net Revenue / Unit", [fmt_currency(r["net_price"]) for r in results]),
        ("Variable Cost / Unit", [fmt_currency(r["variable_cost"]) for r in results]),
        ("Contribution Margin ($)", [fmt_currency(r["cm"]) for r in results]),
        ("Contribution Margin (%)", [f"{r['cm_pct']:.1f}%" for r in results]),
        ("Effective Volume / Lifespan", [r["effective_freq_desc"] for r in results]),
        ("Gross-Margin LTV", [fmt_currency(r["ltv"]) for r in results]),
        ("Blended CAC", [fmt_currency(r["cac"]) for r in results]),
        ("LTV : CAC Ratio", [f"{r['ltv_cac']:.2f}x" if not math.isinf(r['ltv_cac']) else "Inf" for r in results]),
        ("CAC Payback", [fmt_months(r["payback_months"]) for r in results]),
        ("Opex Break-Even Volume", [fmt_count(r["breakeven_units"], r["unit_label"]) for r in results]),
    ]
    if not is_recurring and args.fixed_monthly_cost > 0:
        rows.append(
            ("Active Customers for Opex Break-Even", [fmt_count(r["breakeven_active_customers"], "active customers") for r in results])
        )
    if args.initial_investment > 0 and args.monthly_new_customers:
        rows.append(
            (
                f"Initial Capex Payback (@ {args.monthly_new_customers:.0f} new/mo)",
                [fmt_months(r["recovery_months"]) for r in results],
            )
        )

    print("| " + " | ".join(headers) + " |")
    print("| :--- | ---: | ---: | ---: |")
    for label, vals in rows:
        print(f"| {label} | {vals[0]} | {vals[1]} | {vals[2]} |")

    diagnostics = build_diagnostics(
        results[1],
        results[2],
        is_recurring=is_recurring,
        retention_years=args.annual_retention_years,
        monthly_churn=args.monthly_churn,
    )
    print("\n### Diagnostic Flags")
    for flag in diagnostics:
        print(f"- {flag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
