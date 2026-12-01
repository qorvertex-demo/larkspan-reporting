import csv
from datetime import date

from django.http import HttpResponse, JsonResponse

from .models import ReportRun
from .periods import dollars, month_bounds
from .queries import monthly_revenue, orders_by_status, top_products, unpaid_orders


def revenue(request, year: int, month: int):
    start, end = month_bounds(year, month)
    rows = monthly_revenue(start, end)
    ReportRun.objects.create(report="revenue", period_start=start, period_end=end,
                             requested_by=request.headers.get("X-Remote-User", "unknown"), row_count=len(rows))
    if request.GET.get("format") == "csv":
        res = HttpResponse(content_type="text/csv")
        res["Content-Disposition"] = f'attachment; filename="revenue-{year}-{month:02d}.csv"'
        w = csv.writer(res)
        w.writerow(["channel", "orders", "ordered", "captured"])
        for r in rows:
            w.writerow([r["channel"], r["orders"], dollars(r["ordered_cents"]), dollars(r["captured_cents"])])
        return res
    return JsonResponse({"from": start.isoformat(), "to": end.isoformat(), "rows": rows})


def best_sellers(request, year: int, month: int):
    start, end = month_bounds(year, month)
    return JsonResponse({"rows": top_products(start, end)})


def unpaid(request):
    return JsonResponse({"rows": unpaid_orders(), "asOf": date.today().isoformat()})


def status_counts(request):
    return JsonResponse(orders_by_status())
