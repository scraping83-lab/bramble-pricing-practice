"""Build the pricing page from pricing.json."""
import json
from pathlib import Path
from string import Template

PRICING = json.load(open("pricing.json"))
SITE = Path("site")
PAGE = Template(Path("templates/pricing.html").read_text())


def card(plan):
    klass = "plan highlight" if plan["highlight"] else "plan"
    monthly = plan["monthly"]
    yearly = plan["yearly"]
    features = "".join(f"<li>{feature}</li>" for feature in plan["features"])
    return ('<div class="' + klass + '" data-monthly="' + str(monthly) + '" data-yearly="' + str(yearly) + '">'
            '<h3>' + plan["name"] + '</h3>'
            '<p class="price"><span class="amount">$' + str(monthly) + '</span><span class="per">/mo</span></p>'
            '<a class="cta" href="#">' + plan["cta"] + '</a><ul>' + features + '</ul></div>')


def main():
    cards = "".join(card(plan) for plan in PRICING["plans"])
    product = PRICING["product"]
    body = ("<h1>" + product + ' pricing</h1>'
            '<p class="lead">Simple plans for freelance bookkeepers. Switch to yearly to save 20%.</p>'
            '<div class="toggle"><button id="monthly" class="on">Monthly</button>'
            '<button id="yearly">Yearly</button></div>'
            '<div class="grid">' + cards + '</div>')
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body, product=product))
    page = (SITE / "index.html").read_text()
    missing = [plan["name"] for plan in PRICING["plans"] if plan["name"] not in page]
    if missing:
        raise SystemExit("Pricing page is missing plans: " + ", ".join(missing))
    print("Built the pricing page: " + str(len(PRICING["plans"])) + " plans")


if __name__ == "__main__":
    main()
