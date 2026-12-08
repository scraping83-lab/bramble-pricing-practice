# bramble-pricing

Bramble Books is a bookkeeping app for freelancers. The pricing page is rendered from `pricing.json` into `templates/pricing.html` (the brand page with the Monthly/Yearly toggle) and published as a static site from this repository.

Last quarter a plan went live showing a yearly price that did not match twelve months at the advertised 20% discount, and two plans were highlighted as "most popular" at the same time. From now on no pricing change merges unless every plan has its name, monthly price, yearly price, call to action, highlight flag and at least three features; the yearly price equals twelve months at the discount; and exactly one plan is highlighted. The page is rebuilt from the data on every change.
