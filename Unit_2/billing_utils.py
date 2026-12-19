# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 2
# Question Number: 2.1 (Helper Module) - Modular Retail Inventory & Billing System

"""Helper functions for retail discount tiers, GST computation, set-based
promotional category analysis, and timestamped invoice generation."""

import datetime
import math

GST_RATE = 0.18
PROMOTIONAL_CATEGORIES = {"Electronics", "Stationery", "Accessories"}
PROMOTIONAL_CODES = {"E101", "S202", "A301"}


def get_discount_rate(subtotal: float) -> float:
    """Return tiered discount fraction based on subtotal amount."""
    if subtotal >= 5000.0:
        return 0.15
    if subtotal >= 2000.0:
        return 0.10
    if subtotal >= 1000.0:
        return 0.05
    return 0.0


def analyze_promotions(
    purchased_categories: set[str],
    purchased_codes: set[str],
) -> dict[str, set[str]]:
    """Compare purchased sets against promotional sets using set operations."""
    return {
        "matched_categories": purchased_categories & PROMOTIONAL_CATEGORIES,
        "missed_promo_categories": PROMOTIONAL_CATEGORIES - purchased_categories,
        "all_tracked_categories": purchased_categories | PROMOTIONAL_CATEGORIES,
        "matched_promo_codes": purchased_codes & PROMOTIONAL_CODES,
    }


def calculate_bill_totals(
    cart: list[dict],
    promo_codes_matched: set[str],
) -> dict[str, float]:
    """Compute subtotal, tiered + promo discount, GST, and rounded grand total."""
    subtotal = sum(item["price"] * item["qty"] for item in cart)
    tier_rate = get_discount_rate(subtotal)
    promo_bonus_rate = 0.03 if promo_codes_matched else 0.0
    total_discount_rate = tier_rate + promo_bonus_rate

    discount_amount = round(subtotal * total_discount_rate, 2)
    taxable_amount = round(subtotal - discount_amount, 2)
    gst_amount = round(taxable_amount * GST_RATE, 2)
    exact_total = taxable_amount + gst_amount
    # Round payable amount to nearest rupee using math.ceil for fractional >= 0.5
    grand_total = float(math.ceil(exact_total)) if (exact_total % 1) >= 0.5 else float(math.floor(exact_total))

    return {
        "subtotal": round(subtotal, 2),
        "tier_rate_pct": round(tier_rate * 100, 1),
        "promo_bonus_pct": round(promo_bonus_rate * 100, 1),
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "gst_amount": gst_amount,
        "exact_total": round(exact_total, 2),
        "grand_total": grand_total,
    }


def format_invoice(
    cart: list[dict],
    totals: dict[str, float],
    promo_analysis: dict[str, set[str]],
    timestamp: datetime.datetime | None = None,
) -> str:
    """Build a formatted, timestamped invoice string."""
    now = timestamp or datetime.datetime.now()
    lines = [
        "\n" + "=" * 68,
        "                  MODULAR RETAIL STORE - TAX INVOICE",
        f"  Timestamp: {now.strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 68,
        f"{'Code':<8} {'Item':<22} {'Category':<13} {'Qty':>4} {'Price':>9} {'Total':>9}",
        "-" * 68,
    ]
    for item in cart:
        line_total = item["price"] * item["qty"]
        lines.append(
            f"{item['code']:<8} {item['name']:<22} {item['category']:<13} "
            f"{item['qty']:>4} {item['price']:>9.2f} {line_total:>9.2f}"
        )

    lines.extend([
        "-" * 68,
        f"{'Subtotal':<52} Rs. {totals['subtotal']:>10.2f}",
        f"{'Tier Discount (' + str(totals['tier_rate_pct']) + '%) + Promo (' + str(totals['promo_bonus_pct']) + '%)':<52} -Rs.{totals['discount_amount']:>10.2f}",
        f"{'Taxable Amount':<52} Rs. {totals['taxable_amount']:>10.2f}",
        f"{'GST (18%)':<52} +Rs.{totals['gst_amount']:>10.2f}",
        f"{'Exact Total':<52} Rs. {totals['exact_total']:>10.2f}",
        f"{'Payable Grand Total (Rounded)':<52} Rs. {totals['grand_total']:>10.2f}",
        "=" * 68,
        f"Purchased Promo Categories : {sorted(promo_analysis['matched_categories']) or 'None'}",
        f"Missed Promo Categories    : {sorted(promo_analysis['missed_promo_categories']) or 'None'}",
        f"Matched Promo Item Codes   : {sorted(promo_analysis['matched_promo_codes']) or 'None'}",
        "=" * 68,
    ])
    return "\n".join(lines)
