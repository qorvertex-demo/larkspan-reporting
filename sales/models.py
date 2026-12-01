"""The storefront's tables, read through the ORM. UNMANAGED: commerce-db and
payment-service own them, and Django must never migrate them. They are found
through the connection's search_path (see settings), as the finance team's
analysts write them in the Django shell."""
from django.db import models


class Product(models.Model):
    sku = models.CharField(max_length=32, primary_key=True)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=64)
    price_cents = models.IntegerField()
    active = models.BooleanField()

    class Meta:
        managed = False
        db_table = "products"


class Order(models.Model):
    order_number = models.CharField(max_length=20, unique=True)
    customer_ref = models.CharField(max_length=20)
    channel = models.CharField(max_length=16)
    status = models.CharField(max_length=16)
    total_cents = models.IntegerField()
    currency = models.CharField(max_length=3)
    placed_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "orders"


class OrderLine(models.Model):
    pk = models.CompositePrimaryKey("order_id", "line_no")
    order = models.ForeignKey(Order, on_delete=models.DO_NOTHING, db_column="order_id")
    line_no = models.SmallIntegerField()
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING, db_column="sku", to_field="sku")
    quantity = models.IntegerField()
    unit_price_cents = models.IntegerField()

    class Meta:
        managed = False
        db_table = "order_lines"


class Payment(models.Model):
    id = models.CharField(max_length=40, primary_key=True)
    order_number = models.CharField(max_length=20, unique=True)
    amount_cents = models.IntegerField()
    currency = models.CharField(max_length=3)
    status = models.CharField(max_length=16)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "payments"


class ReportRun(models.Model):
    """Our own table: which report was run, by whom, for what period."""

    report = models.CharField(max_length=40)
    period_start = models.DateField()
    period_end = models.DateField()
    requested_by = models.CharField(max_length=80)
    created_at = models.DateTimeField(auto_now_add=True)
    row_count = models.IntegerField(default=0)
