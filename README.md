# Atelier Desk

*Three objects. One quiet desk. Zero mystery totals.*

## Run
    python3 backend/server.py
Open http://127.0.0.1:8000. Opening `web/index.html` directly runs a demo mode.

## Structure
    web/index.html        storefront (HTML, CSS, JavaScript)
    backend/server.py     API and order rules
    client/orders.ts      typed API client
    java/OrderTotal.java  pricing check in Java
    data/catalog.json     inventory and discount codes

## Design choices
- Money is calculated in integer cents to avoid binary floating-point drift.
- The server validates the whole order before changing stock, and owns the final price.
- Discount codes are single-use while the server runs.
- Felt green, bone and brass evoke a physical desk mat and receipt.

## Before going live
This is a prototype: no payments, accounts, database or HTTPS. State resets on restart, and demo codes are visible in the page source.

## References
Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. *ACM Computing Surveys, 23*(1), 5–48. https://doi.org/10.1145/103162.103163

Python Software Foundation. (n.d.). *http.server: HTTP servers*. https://docs.python.org/3/library/http.server.html

World Wide Web Consortium. (2024). *Web content accessibility guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/
