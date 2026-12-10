"""
Tests for restocking API endpoints.
"""
from datetime import datetime

import pytest

from mock_data import orders as shared_orders
from main import lead_time_for


@pytest.fixture
def restore_orders():
    """POST /api/restocking/orders appends to the shared in-memory orders list.
    Truncate it after each test so created orders don't leak into other tests."""
    original_length = len(shared_orders)
    yield
    del shared_orders[original_length:]


class TestRestockingRecommendations:
    """Test suite for GET /api/restocking/recommendations."""

    def test_zero_budget_recommends_nothing(self, client):
        """A zero budget yields no items and no spend."""
        response = client.get("/api/restocking/recommendations?budget=0")
        assert response.status_code == 200

        data = response.json()
        assert data["items"] == []
        assert data["total_spend"] == 0
        assert data["remaining_budget"] == 0

    @pytest.mark.parametrize("budget", [500, 5000, 50000])
    def test_spend_never_exceeds_budget(self, client, budget):
        """Total spend is capped at the budget."""
        response = client.get(f"/api/restocking/recommendations?budget={budget}")
        assert response.status_code == 200

        data = response.json()
        assert data["total_spend"] <= budget
        assert abs(data["remaining_budget"] - (budget - data["total_spend"])) < 0.01

    def test_line_totals_match_quantity_times_unit_cost(self, client):
        """Each line total equals quantity * unit_cost, and quantity is positive."""
        response = client.get("/api/restocking/recommendations?budget=50000")
        data = response.json()
        assert len(data["items"]) > 0

        for item in data["items"]:
            assert item["quantity"] > 0
            assert abs(item["total_cost"] - item["quantity"] * item["unit_cost"]) < 0.01

    def test_quantity_never_exceeds_shortfall(self, client):
        """Recommended quantity is at most forecast minus stock on hand."""
        response = client.get("/api/restocking/recommendations?budget=50000")
        data = response.json()

        for item in data["items"]:
            shortfall = item["forecasted_demand"] - item["quantity_on_hand"]
            assert shortfall > 0
            assert item["quantity"] <= shortfall

    def test_items_ordered_by_largest_shortfall(self, client):
        """Items are listed largest shortfall first."""
        response = client.get("/api/restocking/recommendations?budget=50000")
        shortfalls = [
            item["forecasted_demand"] - item["quantity_on_hand"]
            for item in response.json()["items"]
        ]
        assert shortfalls == sorted(shortfalls, reverse=True)

    def test_lead_time_matches_category_mapping(self, client):
        """Lead time in each item comes from the category mapping."""
        response = client.get("/api/restocking/recommendations?budget=50000")
        for item in response.json()["items"]:
            assert item["lead_time_days"] == lead_time_for(item["category"])

    def test_negative_budget_rejected(self, client):
        """Negative budgets fail validation."""
        response = client.get("/api/restocking/recommendations?budget=-5")
        assert response.status_code == 422

    def test_missing_budget_rejected(self, client):
        """Budget is a required query parameter."""
        response = client.get("/api/restocking/recommendations")
        assert response.status_code == 422


class TestRestockingOrders:
    """Test suite for POST /api/restocking/orders."""

    def _first_recommended_sku(self, client):
        items = client.get("/api/restocking/recommendations?budget=50000").json()["items"]
        assert items, "Expected at least one recommendation to build an order from"
        return items[0]

    def test_create_order_from_recommendation(self, client, restore_orders):
        """A valid order is created with status Submitted and server-side pricing."""
        item = self._first_recommended_sku(client)
        response = client.post(
            "/api/restocking/orders",
            json={"items": [{"sku": item["sku"], "quantity": 2}]},
        )
        assert response.status_code == 201

        order = response.json()
        assert order["status"] == "Submitted"
        assert order["customer"] == "Internal Restocking"
        assert order["items"][0]["sku"] == item["sku"]
        assert order["items"][0]["quantity"] == 2
        assert order["items"][0]["unit_price"] == item["unit_cost"]
        assert abs(order["total_value"] - 2 * item["unit_cost"]) < 0.01

    def test_expected_delivery_uses_lead_time(self, client, restore_orders):
        """Expected delivery is order date plus the lead time of the slowest supplier."""
        item = self._first_recommended_sku(client)
        response = client.post(
            "/api/restocking/orders",
            json={"items": [{"sku": item["sku"], "quantity": 1}]},
        )
        order = response.json()

        ordered = datetime.fromisoformat(order["order_date"])
        expected = datetime.fromisoformat(order["expected_delivery"])
        assert (expected - ordered).days == item["lead_time_days"]

    def test_submitted_order_visible_in_orders_list(self, client, restore_orders):
        """A created order shows up under the Submitted status filter."""
        item = self._first_recommended_sku(client)
        created = client.post(
            "/api/restocking/orders",
            json={"items": [{"sku": item["sku"], "quantity": 1}]},
        ).json()

        response = client.get("/api/orders?status=Submitted")
        assert response.status_code == 200
        assert created["id"] in [o["id"] for o in response.json()]

    def test_empty_order_rejected(self, client, restore_orders):
        """An order with no items is rejected."""
        response = client.post("/api/restocking/orders", json={"items": []})
        assert response.status_code == 400

    def test_non_positive_quantity_rejected(self, client, restore_orders):
        """Zero or negative quantities are rejected."""
        item = self._first_recommended_sku(client)
        response = client.post(
            "/api/restocking/orders",
            json={"items": [{"sku": item["sku"], "quantity": 0}]},
        )
        assert response.status_code == 400

    def test_unknown_sku_rejected(self, client, restore_orders):
        """An unknown SKU returns 404."""
        response = client.post(
            "/api/restocking/orders",
            json={"items": [{"sku": "NO-SUCH-SKU", "quantity": 1}]},
        )
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
