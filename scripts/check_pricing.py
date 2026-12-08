"""Every plan's yearly price must match 12 months at the discount, and exactly one plan is highlighted."""
import json
import sys

PRICING = json.load(open("pricing.json"))
DISCOUNT = PRICING["yearly_discount"]
REQUIRED = ("name", "monthly", "yearly", "cta", "highlight", "features")


def main():
    plans = PRICING["plans"]
    failures = []
    highlighted = 0
    for plan in plans:
        name = plan.get("name", "unnamed plan")
        for key in REQUIRED:
            if key not in plan:
                failures.append(f'{name}: missing "{key}"')
        if "monthly" in plan and "yearly" in plan:
            expected = round(plan["monthly"] * 12 * DISCOUNT)
            if plan["yearly"] != expected:
                failures.append(f"{name}: yearly price ${plan['yearly']} does not match "
                                f"12 x ${plan['monthly']} at {int(DISCOUNT * 100)}% (${expected})")
        if plan.get("highlight"):
            highlighted += 1
        if len(plan.get("features") or []) < 3:
            failures.append(f"{name}: fewer than 3 features")
    if highlighted != 1:
        failures.append(f"{highlighted} plans are highlighted, exactly 1 should be")

    if failures:
        print("Pricing failures:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"All {len(plans)} plans pass the pricing checks")


if __name__ == "__main__":
    main()
