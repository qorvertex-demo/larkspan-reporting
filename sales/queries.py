"""The reports. Revenue needs orders AND payments, which live in two schemas
owned by two teams, so those are written as SQL rather than through the models."""
from __future__ import annotations

from datetime import date

from django.db import connection
from django.db.models import Count, Sum

from .models import Order, OrderLine

MONTHLY_REVENUE = """
    SELECT o.channel,
           count(*)                                       AS orders,
           sum(o.total_cents)                             AS ordered_cents,
           sum(p.amount_cents) FILTER (WHERE p.status = 'CAPTURED') AS captured_cents
      FROM commerce.orders o
      LEFT JOIN payments.payments p ON p.order_number = o.order_number
     WHERE o.placed_at >= %s AND o.placed_at < %s
       AND o.status <> 'CANCELLED'
     GROUP BY o.channel
     ORDER BY o.channel
"""

UNPAID_OVER_A_DAY = """
    SELECT o.order_number, o.customer_ref, o.total_cents, o.placed_at
      FROM commerce.orders o
     WHERE o.status = 'PLACED'
       AND o.placed_at < now() - interval '1 day'
       AND NOT EXISTS (SELECT 1 FROM payments.payments p
                        WHERE p.order_number = o.order_number AND p.status = 'CAPTURED')
     ORDER BY o.placed_at
"""


def monthly_revenue(start: date, end: date) -> list[dict]:
    with connection.cursor() as cur:
        cur.execute(MONTHLY_REVENUE, [start, end])
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]


def unpaid_orders() -> list[dict]:
    with connection.cursor() as cur:
        cur.execute(UNPAID_OVER_A_DAY)
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]


def top_products(start: date, end: date, limit: int = 20) -> list[dict]:
    """Best sellers by units, through the ORM."""
    return list(
        OrderLine.objects.filter(order__placed_at__gte=start, order__placed_at__lt=end)
        .exclude(order__status="CANCELLED")
        .values("product__sku", "product__name")
        .annotate(units=Sum("quantity"), orders=Count("order", distinct=True))
        .order_by("-units")[:limit]
    )


def orders_by_status() -> dict[str, int]:
    return dict(Order.objects.values_list("status").annotate(n=Count("id")).order_by())
