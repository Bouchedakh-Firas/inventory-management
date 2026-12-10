"""
Tests for reports API endpoints (quarterly and monthly trends) and their global filters.

Expected values are cross-checked against /api/orders with the same filters,
which is the source of truth for which orders a filter selects.
"""
from urllib.parse import urlencode

import pytest


def _query(filters):
    return f"?{urlencode(filters)}" if filters else ""


def _orders(client, filters):
    response = client.get(f"/api/orders{_query(filters)}")
    assert response.status_code == 200
    return response.json()


def _quarterly(client, filters=None):
    response = client.get(f"/api/reports/quarterly{_query(filters)}")
    assert response.status_code == 200
    return response.json()


def _total_orders(quarters):
    return sum(q["total_orders"] for q in quarters)


def _total_revenue(quarters):
    return sum(q["total_revenue"] for q in quarters)


class TestQuarterlyReportFilters:
    """Global filters applied to GET /api/reports/quarterly."""

    def test_get_quarterly_by_warehouse(self, client):
        """Warehouse filter narrows quarterly totals to that warehouse's orders."""
        filters = {"warehouse": "San Francisco"}
        expected = _orders(client, filters)
        assert len(expected) > 0

        unfiltered = _quarterly(client)
        filtered = _quarterly(client, filters)

        assert _total_orders(filtered) == len(expected)
        assert _total_orders(filtered) < _total_orders(unfiltered)
        assert abs(_total_revenue(filtered) - sum(o["total_value"] for o in expected)) < 0.01

    @pytest.mark.parametrize(
        "filters",
        [
            {"category": "Sensors"},
            {"status": "Delivered"},
            {"month": "2025-03"},
            {"month": "Q2-2025"},
            {"warehouse": "Tokyo", "category": "Circuit Boards", "status": "Shipped"},
        ],
    )
    def test_get_quarterly_filter_narrows_results(self, client, filters):
        """Each filter (and a combination) narrows quarterly totals to matching orders."""
        expected = _orders(client, filters)
        assert len(expected) > 0

        filtered = _quarterly(client, filters)

        assert _total_orders(filtered) == len(expected)
        assert _total_orders(filtered) < _total_orders(_quarterly(client))
        assert abs(_total_revenue(filtered) - sum(o["total_value"] for o in expected)) < 0.01

    def test_get_quarterly_month_limits_quarters(self, client):
        """A single-month filter yields only the quarter containing that month."""
        filtered = _quarterly(client, {"month": "2025-03"})
        assert [q["quarter"] for q in filtered] == ["Q1-2025"]

    def test_get_quarterly_all_equals_unfiltered(self, client):
        """'all' for every filter is the same as no filters."""
        all_filters = {"warehouse": "all", "category": "all", "status": "all", "month": "all"}
        assert _quarterly(client, all_filters) == _quarterly(client)

    def test_get_quarterly_unknown_warehouse_is_empty(self, client):
        """An unknown warehouse matches no orders, so no quarters are returned."""
        assert _quarterly(client, {"warehouse": "Atlantis"}) == []

    def test_quarterly_structure_unchanged(self, client):
        """Filtered response keeps the original quarterly shape."""
        filtered = _quarterly(client, {"warehouse": "London"})
        assert len(filtered) > 0
        for q in filtered:
            for key in (
                "quarter",
                "total_orders",
                "total_revenue",
                "delivered_orders",
                "avg_order_value",
                "fulfillment_rate",
            ):
                assert key in q


def _trends(client, filters=None):
    response = client.get(f"/api/reports/monthly-trends{_query(filters)}")
    assert response.status_code == 200
    return response.json()


class TestMonthlyTrendsFilters:
    """Global filters applied to GET /api/reports/monthly-trends."""

    @pytest.mark.parametrize(
        "filters",
        [
            {"warehouse": "San Francisco"},
            {"category": "Sensors"},
            {"status": "Delivered"},
            {"month": "Q2-2025"},
            {"warehouse": "Tokyo", "category": "Circuit Boards", "status": "Shipped"},
        ],
    )
    def test_get_trends_filter_narrows_results(self, client, filters):
        """Each filter (and a combination) narrows monthly counts to matching orders."""
        expected = _orders(client, filters)
        assert len(expected) > 0

        filtered = _trends(client, filters)
        unfiltered = _trends(client)

        assert sum(m["order_count"] for m in filtered) == len(expected)
        assert sum(m["order_count"] for m in filtered) < sum(m["order_count"] for m in unfiltered)
        assert abs(sum(m["revenue"] for m in filtered) - sum(o["total_value"] for o in expected)) < 0.01

    def test_get_trends_month_returns_single_month(self, client):
        """A single-month filter yields exactly that month."""
        assert [m["month"] for m in _trends(client, {"month": "2025-03"})] == ["2025-03"]

    def test_get_trends_quarter_returns_its_months(self, client):
        """A quarter filter yields only that quarter's months."""
        months = [m["month"] for m in _trends(client, {"month": "Q2-2025"})]
        assert len(months) > 0
        assert set(months) <= {"2025-04", "2025-05", "2025-06"}

    def test_get_trends_all_equals_unfiltered(self, client):
        """'all' for every filter is the same as no filters."""
        all_filters = {"warehouse": "all", "category": "all", "status": "all", "month": "all"}
        assert _trends(client, all_filters) == _trends(client)

    def test_get_trends_unknown_warehouse_is_empty(self, client):
        """An unknown warehouse matches no orders, so no months are returned."""
        assert _trends(client, {"warehouse": "Atlantis"}) == []

    def test_trends_structure_unchanged(self, client):
        """Filtered response keeps the original monthly-trends shape."""
        filtered = _trends(client, {"warehouse": "London"})
        assert len(filtered) > 0
        for m in filtered:
            for key in ("month", "order_count", "revenue", "delivered_count"):
                assert key in m
