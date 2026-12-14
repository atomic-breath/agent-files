---
name: shopping
description: Explicitly research a purchase in depth, compare live offers and stock, and assess price history and buy-versus-wait timing. Invoke manually as $shopping.
disable-model-invocation: true
---

# Shopping

Find what suits the buyer, shop for an offer they can actually get, and decide whether this is the right time to buy. Research afresh each run.

```text
                     Needs
                       |
Research -- Follow discoveries -- Live offers
                 /           \
           Shortlist     History & timing
```

Start wherever the request gives you traction and move freely between any of these areas as evidence warrants. A review, price, alternative, or availability problem can reopen any other part of the search, including flexible requirements. Before recommending, meet the evidence and verification requirements below.

## Understand the purchase

Establish the use, existing equipment, must-haves, budget, buying region, acceptable condition, and deadline from the conversation. Ask only for missing details that would change the decision. Don't guess the shipping destination from the machine's location.

Respect firm limits. Otherwise, consider cheaper compromises, modest budget stretches, previous generations, or a different product type. Explain the requirement being relaxed, the money saved or added, and what the buyer would notice. Unused bandwidth or premium features may not justify their cost; keeping existing equipment may be the best choice.

## Research beyond the obvious picks

Explore brands, approaches, and price tiers before choosing favorites. Read manufacturer documentation, independent tests and specialist reviews, retailer reviews, substantive Reddit threads, and other owner forums. Include comments and long-term experience, looking for recurring problems and use cases like the buyer's.

For a competitive category, expect several serious candidates, multiple substantive reviews, several owner discussions across communities, and at least three credible retailers per finalist where available. Explain gaps in a sparse market. Counts alone don't establish depth: follow promising alternatives, investigate disagreements, and check the leading choice's strongest criticism and closest cheaper competitor.

Prefer actual testing to roundups that repeat specifications. Distinguish measurements, owner reports, and your judgment; repeated articles aren't independent evidence, and complaints don't establish failure rates. Check dates, firmware, revisions, and variants. Keep enough notes to connect important claims to sources.

Finish when these sources have meaningful coverage and another focused pass yields nothing that would change the decision. Disclose unresolved gaps; don't claim an exhaustive search or the lowest price everywhere.

## Use the browser and keep trying

Discover available tools and follow their instructions. Prefer the in-app browser; use another browser or machine tool, including `playwright-cli`, when useful. No particular browser, paid API, or account is required.

If `curl` or text extraction fails, change methods: navigate the site, use its search, select options, read rendered text or screenshots, or inspect public product data loaded by the page when permitted. Search exact model identifiers and regional names; try other retailers, review sources, and deal archives. A blocked scraper or empty result doesn't establish missing data or stock.

Keep trying materially different, permitted routes while they could resolve an important question. When useful routes are exhausted, explain what remains unknown and continue with what you can verify. Use another source or an authorized handoff for login or access barriers. Research doesn't authorize cart changes, purchases, account creation, or paid services. Close task-created tabs and sessions when finished.

## Verify the offer

For every buy-now recommendation, open the live merchant listing and check:

- The exact model, capacity/size, pack count, regional version, condition, and quantity.
- Price and currency, actual seller and fulfillment party, explicit stock, and shipping or pickup eligibility in the buyer's region. Check delivery against the deadline; a generic purchase button isn't enough.
- Shipping, taxes, duties, mandatory fees, accessories, and ongoing costs. Label unknown charges.
- Seller credibility, warranty, returns, and meaningful authenticity concerns.
- Coupon eligibility and stacking, membership, trade-in, subscription, financing, or minimum-spend conditions. Show the ordinary price alongside conditional offers; untested discounts remain unverified.

Compare like-for-like offers by the amount payable. Separate new, refurbished, used, and open-box prices; keep future cashback and rewards separate. Small savings may not outweigh worse returns or an unreliable seller. Don't call an offer cheapest if missing costs or unverified discounts could change the result.

Re-open winning listings near the end and record the check time and time zone. Snippets, feeds, and old deals cannot confirm current stock. Unavailable, backordered, preorder, region-ineligible, or unverified offers belong in a clearly labeled wait/lead category. If nothing is confirmed available, say so.

## Price history and sale timing, every time

For **every recommended product**, including cheaper, stretch, and wait options, seek exact-variant history. Record dates, seller, region, condition, and eligibility. Use trackers such as Keepa or CamelCamelCamel, comparison sites, deal archives, or official promotions; usually examine 6–12 months or since launch.

"Seen at" needs a dated observation; "recurring sale" needs separate dated occurrences; "typical price" needs representative coverage. Prefer "lowest recorded in [window]" unless all-time coverage is established. A recorded price doesn't prove buyers could obtain it; mark historical availability unknown when unconfirmed. Retain coupon, membership, and trade-in conditions. Crossed-out list prices aren't history; other variants are only context.

Show documented history before forecasts. For each product, assess today's deal, the next plausible sale window and price range, and whether to wait. Favor exact-model patterns over general holiday assumptions. Verify event dates for the buying market. Explain evidence and uncertainty; weigh likely savings against urgency and stock risk. A holiday or replacement announcement alone doesn't establish a discount.

After meaningful attempts, say when history, timing, or price is unknown and name attempted sources. Never invent an estimate. Distinguish a buying target from a prediction.

## Give a concise, supported answer

Lead with the best fit and buy-or-wait verdict. Use a compact table: product, fit, best verified offer, main drawback, and deal verdict. Judge product fit and deal quality separately. State any relaxed requirements and cost difference.

For each finalist, separate:

- **Verified offer:** direct link, exact variant and seller, checked price and what it includes, stock/delivery, conditions, and check time.
- **Documented history:** dated, linked observations and the period covered.
- **Outlook:** likely sale window and price range, evidence, uncertainty, and why to buy or wait.

Cite tests and owner discussions beside claims. Ask what evidence would change the recommendation and investigate it. Briefly note actual coverage, material disagreements, and gaps. Keep the report in chat unless asked to save it, and private shopping details out of the skill repository.
