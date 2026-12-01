> **Part of the [QorVertex live demo](https://qorvertex.com).** A small sample application that shows one part of Larkspan Outfitters, a fictional retailer whose repositories span two generations of technology, coupled through shared databases, message queues and API contracts. It is intentionally minimal and not production code.

# reporting

> **Larkspan Outfitters is a fictional company.** This repository is sample code
> written for the QorVertex demo; the business, its people and its data are invented.

The finance team's sales reports, a **Django** app. It reads the storefront's
database — tables owned by other teams — and keeps only its own report log.

| | |
|---|---|
| reads (ORM, unmanaged) | `commerce.products`, `commerce.orders`, `commerce.order_lines` (commerce-db), `payments.payments` (payment-service) — found through `search_path` |
| reads (SQL) | `commerce.orders` joined to `payments.payments` for revenue and unpaid orders |
| owns | `reporting.sales_reportrun` (Django migration) |
| exposes | `/reports/revenue/<year>/<month>/`, `/reports/best-sellers/…`, `/reports/unpaid/`, `/reports/status/` |

No team that owns those tables is told this app reads them; a column renamed in
`commerce.orders` breaks these reports first.

## Test

```sh
pip install -r requirements-test.txt
pytest                      # periods, money, and that only our model is managed
python manage.py check
```

Not run against the database for the demo.

## License

MIT
