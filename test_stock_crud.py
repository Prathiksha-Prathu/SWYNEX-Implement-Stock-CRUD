"""Repeatable validation tests for the stock CRUD service."""
import tempfile
from pathlib import Path
from stock_crud import StockService

def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        service = StockService(Path(tmp) / "test_stock.db")
        results = []

        # T01: valid create, read, update and delete
        item = service.create_stock({
            "sku": "TEST-001", "name": "Synthetic Test Item",
            "quantity": 5, "reorder_level": 2, "role": "owner"
        })
        created_ok = item["quantity"] == 5
        read_ok = service.get_stock(item["record_id"])["sku"] == "TEST-001"
        updated = service.update_stock(item["record_id"], {"quantity": 7})
        update_ok = updated["quantity"] == 7
        delete_ok = service.delete_stock(item["record_id"]) is True
        results.append(("T01", created_ok and read_ok and update_ok and delete_ok,
                        "Create, read, update and delete completed successfully."))

        # T02: missing required field / empty input
        try:
            service.create_stock({})
            missing_ok = False
            missing_observed = "Unexpectedly accepted empty input."
        except ValueError as exc:
            missing_ok = True
            missing_observed = f"Rejected empty input: {exc}"
        results.append(("T02", missing_ok, missing_observed))

        # T03: negative stock quantity
        try:
            service.create_stock({
                "sku": "TEST-NEG", "name": "Synthetic Negative Test",
                "quantity": -1, "reorder_level": 0, "role": "agent"
            })
            negative_ok = False
            negative_observed = "Unexpectedly accepted negative quantity."
        except ValueError as exc:
            negative_ok = True
            negative_observed = f"Rejected negative quantity: {exc}"
        results.append(("T03", negative_ok, negative_observed))

        for test_id, passed, observed in results:
            print(f"{test_id}: {'PASS' if passed else 'FAIL'} - {observed}")
        if not all(row[1] for row in results):
            raise SystemExit("One or more tests failed.")
        print("All 3 validation tests passed.")

if __name__ == "__main__":
    run_tests()
