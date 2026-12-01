from datetime import date

import pytest

from sales.periods import dollars, month_bounds, week_bounds


def test_a_month_is_half_open():
    assert month_bounds(2026, 3) == (date(2026, 3, 1), date(2026, 4, 1))


def test_december_ends_in_the_next_year():
    assert month_bounds(2026, 12) == (date(2026, 12, 1), date(2027, 1, 1))


def test_a_bad_month_is_refused():
    with pytest.raises(ValueError):
        month_bounds(2026, 13)


def test_a_week_starts_on_monday():
    assert week_bounds(date(2026, 3, 5)) == (date(2026, 3, 2), date(2026, 3, 9))


def test_money_from_cents():
    assert dollars(17890) == "178.90"
    assert dollars(None) == "0.00"
