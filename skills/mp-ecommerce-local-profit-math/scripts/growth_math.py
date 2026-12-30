#!/usr/bin/env python3
"""Zero-dependency marketing unit economics, local lead ROI, and A/B test calculator."""

from __future__ import annotations

import argparse
import json
import math
import sys


def calc_ecom_margin(args: argparse.Namespace) -> dict:
    discounted_aov = args.aov * (1.0 - args.discount_pct / 100.0)
    payment_fee = discounted_aov * (args.payment_fee_pct / 100.0) + args.payment_fee_fixed
    contribution = discounted_aov - args.cogs - args.shipping - payment_fee
    margin_pct = (contribution / discounted_aov * 100.0) if discounted_aov > 0 else 0.0
    breakeven_roas = (discounted_aov / contribution) if contribution > 0 else None

    base_fee = args.aov * (args.payment_fee_pct / 100.0) + args.payment_fee_fixed
    base_contrib = args.aov - args.cogs - args.shipping - base_fee
    base_be_roas = (args.aov / base_contrib) if base_contrib > 0 else None
    volume_multiplier = (base_contrib / contribution) if (contribution > 0 and base_contrib > 0) else None

    return {
        "original_aov": round(args.aov, 2),
        "discount_pct": args.discount_pct,
        "effective_aov": round(discounted_aov, 2),
        "payment_fee": round(payment_fee, 2),
        "contribution_profit_per_order": round(contribution, 2),
        "contribution_margin_pct": round(margin_pct, 2),
        "max_breakeven_cpa": round(max(0.0, contribution), 2),
        "breakeven_roas": round(breakeven_roas, 2) if breakeven_roas else "UNPROFITABLE",
        "base_breakeven_roas_no_discount": round(base_be_roas, 2) if base_be_roas else "UNPROFITABLE",
        "extra_orders_needed_for_same_profit_pct": (
            round((volume_multiplier - 1.0) * 100.0, 1) if volume_multiplier and args.discount_pct > 0 else 0.0
        ),
    }


def calc_local_roi(args: argparse.Namespace) -> dict:
    profit_per_job = args.avg_job * (args.gross_margin_pct / 100.0)
    close_rate = args.close_rate_pct / 100.0
    expected_jobs = args.leads * close_rate
    expected_revenue = expected_jobs * args.avg_job
    expected_gross_profit = expected_jobs * profit_per_job
    net_after_ads = expected_gross_profit - args.ad_spend
    cpl = (args.ad_spend / args.leads) if args.leads > 0 else 0.0
    max_breakeven_cpl = profit_per_job * close_rate
    roas = (expected_revenue / args.ad_spend) if args.ad_spend > 0 else 0.0
    roi_pct = (net_after_ads / args.ad_spend * 100.0) if args.ad_spend > 0 else 0.0

    return {
        "leads": args.leads,
        "expected_booked_jobs": round(expected_jobs, 2),
        "expected_revenue": round(expected_revenue, 2),
        "expected_gross_profit": round(expected_gross_profit, 2),
        "ad_spend": round(args.ad_spend, 2),
        "net_profit_after_ads": round(net_after_ads, 2),
        "actual_cpl": round(cpl, 2),
        "max_breakeven_cpl": round(max_breakeven_cpl, 2),
        "roas": round(roas, 2),
        "net_roi_pct": round(roi_pct, 1),
    }


def calc_ab_test(args: argparse.Namespace) -> dict:
    if args.visitors_a <= 0 or args.visitors_b <= 0:
        raise ValueError("Visitor counts must be > 0.")
    if args.conversions_a > args.visitors_a or args.conversions_b > args.visitors_b:
        raise ValueError("Conversions cannot exceed visitors.")

    p_a = args.conversions_a / args.visitors_a
    p_b = args.conversions_b / args.visitors_b
    pooled = (args.conversions_a + args.conversions_b) / (args.visitors_a + args.visitors_b)
    se = math.sqrt(pooled * (1.0 - pooled) * (1.0 / args.visitors_a + 1.0 / args.visitors_b))
    z = (p_b - p_a) / se if se > 0 else 0.0
    p_value = math.erfc(abs(z) / math.sqrt(2.0))
    rel_lift = ((p_b - p_a) / p_a * 100.0) if p_a > 0 else 0.0
    confidence = (1.0 - p_value) * 100.0

    return {
        "conversion_rate_a_pct": round(p_a * 100.0, 2),
        "conversion_rate_b_pct": round(p_b * 100.0, 2),
        "relative_lift_pct": round(rel_lift, 2),
        "z_score": round(z, 3),
        "p_value": round(p_value, 4),
        "confidence_pct": round(confidence, 2),
        "statistically_significant_95": p_value < 0.05,
        "winner": ("Variant B" if p_b > p_a else "Control A") if p_value < 0.05 else "Inconclusive (keep running)",
    }


def calc_b2b_funnel(args: argparse.Namespace) -> dict:
    mqls = args.leads * (args.mql_rate_pct / 100.0)
    customers = mqls * (args.close_rate_pct / 100.0)
    cac = (args.spend / customers) if customers > 0 else None
    monthly_gross_profit = (args.acv / 12.0) * (args.gross_margin_pct / 100.0)
    ltv = monthly_gross_profit * args.retention_months
    ltv_cac = (ltv / cac) if (cac and cac > 0) else None
    payback_months = (cac / monthly_gross_profit) if (cac and monthly_gross_profit > 0) else None
    pipeline_revenue = customers * args.acv
    return {
        "leads": args.leads,
        "expected_qualified_opps": round(mqls, 2),
        "expected_new_customers": round(customers, 2),
        "spend": round(args.spend, 2),
        "cac": round(cac, 2) if cac is not None else "NO_CLOSES",
        "ltv_gross_profit": round(ltv, 2),
        "ltv_to_cac_ratio": round(ltv_cac, 2) if ltv_cac is not None else "N/A",
        "cac_payback_months": round(payback_months, 1) if payback_months is not None else "N/A",
        "first_year_revenue": round(pipeline_revenue, 2),
        "first_year_roas": round(pipeline_revenue / args.spend, 2) if args.spend > 0 else 0.0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Marketing unit economics, local ROI, and A/B test calculator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    em = sub.add_parser("ecom-margin", help="E-commerce contribution margin & break-even ROAS")
    em.add_argument("--aov", type=float, required=True)
    em.add_argument("--cogs", type=float, required=True)
    em.add_argument("--shipping", type=float, default=0.0)
    em.add_argument("--payment-fee-pct", type=float, default=2.9)
    em.add_argument("--payment-fee-fixed", type=float, default=0.30)
    em.add_argument("--discount-pct", type=float, default=0.0)

    lr = sub.add_parser("local-roi", help="Local business lead-to-job ad ROI")
    lr.add_argument("--avg-job", type=float, required=True)
    lr.add_argument("--gross-margin-pct", type=float, required=True)
    lr.add_argument("--close-rate-pct", type=float, required=True)
    lr.add_argument("--ad-spend", type=float, required=True)
    lr.add_argument("--leads", type=int, required=True)

    ab = sub.add_parser("ab-test", help="Two-proportion A/B test statistical significance")
    ab.add_argument("--visitors-a", type=int, required=True)
    ab.add_argument("--conversions-a", type=int, required=True)
    ab.add_argument("--visitors-b", type=int, required=True)
    ab.add_argument("--conversions-b", type=int, required=True)

    b2b = sub.add_parser("b2b-funnel", help="B2B/SaaS/Enterprise CAC, LTV, payback months, and pipeline ROI")
    b2b.add_argument("--spend", type=float, required=True)
    b2b.add_argument("--leads", type=int, required=True)
    b2b.add_argument("--mql-rate-pct", type=float, default=30.0)
    b2b.add_argument("--close-rate-pct", type=float, default=20.0)
    b2b.add_argument("--acv", type=float, required=True, help="Annual contract value or annual client spend")
    b2b.add_argument("--gross-margin-pct", type=float, default=75.0)
    b2b.add_argument("--retention-months", type=float, default=24.0)

    args = parser.parse_args()
    try:
        if args.cmd == "ecom-margin":
            res = calc_ecom_margin(args)
        elif args.cmd == "local-roi":
            res = calc_local_roi(args)
        elif args.cmd == "b2b-funnel":
            res = calc_b2b_funnel(args)
        else:
            res = calc_ab_test(args)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
