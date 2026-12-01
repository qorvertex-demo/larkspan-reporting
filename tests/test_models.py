"""The ORM models stay unmanaged: if Django ever thought it owned commerce or
payments tables, `migrate` would try to create or alter another team's schema."""
import django
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "reporting.settings")
django.setup()

from django.apps import apps  # noqa: E402


def test_only_our_own_model_is_managed():
    managed = sorted(m.__name__ for m in apps.get_app_config("sales").get_models() if m._meta.managed)
    assert managed == ["ReportRun"]


def test_the_storefront_tables_are_the_ones_other_teams_own():
    tables = {m.__name__: m._meta.db_table for m in apps.get_app_config("sales").get_models()}
    assert (tables["Order"], tables["OrderLine"], tables["Product"], tables["Payment"]) == (
        "orders", "order_lines", "products", "payments")
