"""SQLite-backed Stock CRUD service - SWYNEX Internship Task 2."""

import csv
import sqlite3
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path(__file__).with_name("stock.db")
INPUT_CSV = Path(__file__).with_name("practice-data-original.csv")
OUTPUT_CSV = Path(__file__).with_name("stock_records_output.csv")


class StockService:

    def __init__(self, db_path=DB_PATH):
        self.db_path = str(db_path)
        self._initialize()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row

        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _initialize(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS stock (
                    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sku TEXT NOT NULL,
                    name TEXT NOT NULL,
                    quantity INTEGER NOT NULL CHECK(quantity >= 0),
                    reorder_level INTEGER NOT NULL CHECK(reorder_level >= 0),
                    role TEXT NOT NULL
                )
            """)

    @staticmethod
    def _validate(data, partial=False):
        allowed = {
            "sku", "name", "quantity",
            "reorder_level", "role"
        }

        if not isinstance(data, dict) or not data:
            raise ValueError("Input must be a non-empty object.")

        unknown = set(data) - allowed
        if unknown:
            raise ValueError("Unknown field(s): " + ", ".join(sorted(unknown)))

        required = {
            "sku", "name", "quantity",
            "reorder_level", "role"
        }

        if not partial:
            missing = required - set(data)
            if missing:
                raise ValueError(
                    "Missing required field(s): " + ", ".join(sorted(missing))
                )

        for field in ("sku", "name", "role"):
            if field in data:
                if not isinstance(data[field], str) or not data[field].strip():
                    raise ValueError(
                        f"{field} must be a non-empty string."
                    )

        for field in ("quantity", "reorder_level"):
            if field in data:
                value = data[field]

                if isinstance(value, bool) or not isinstance(value, int):
                    raise ValueError(
                        f"{field} must be a whole number."
                    )

                if value < 0:
                    raise ValueError(
                        f"{field} cannot be negative."
                    )

    # CREATE
    def create_stock(self, data):
        self._validate(data)

        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO stock
                (sku, name, quantity, reorder_level, role)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    data["sku"],
                    data["name"],
                    data["quantity"],
                    data["reorder_level"],
                    data["role"]
                )
            )

            new_id = cursor.lastrowid

        return self.get_stock(new_id)

    # READ ONE
    def get_stock(self, record_id):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM stock WHERE record_id = ?",
                (record_id,)
            ).fetchone()

            return dict(row) if row else None

    # READ ALL
    def list_stock(self):
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM stock ORDER BY record_id"
            ).fetchall()

            return [dict(row) for row in rows]

    # UPDATE
    def update_stock(self, record_id, changes):
        self._validate(changes, partial=True)

        if not self.get_stock(record_id):
            return None

        fields = list(changes)

        assignments = ", ".join(
            f"{field} = ?" for field in fields
        )

        values = [changes[field] for field in fields]
        values.append(record_id)

        with self._connect() as conn:
            conn.execute(
                f"UPDATE stock SET {assignments} WHERE record_id = ?",
                values
            )

        return self.get_stock(record_id)

    # DELETE
    def delete_stock(self, record_id):
        with self._connect() as conn:
            cursor = conn.execute(
                "DELETE FROM stock WHERE record_id = ?",
                (record_id,)
            )

            return cursor.rowcount == 1

    # IMPORT CSV
    def import_csv(self, csv_path=INPUT_CSV):
        count = 0

        with open(
            csv_path,
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                data = {
                    "sku": row["sku"].strip(),
                    "name": row["name"].strip(),
                    "quantity": int(row["quantity"]),
                    "reorder_level": int(row["reorder_level"]),
                    "role": row["role"].strip()
                }

                self.create_stock(data)
                count += 1

        return count

    # EXPORT CSV
    def export_csv(self, csv_path=OUTPUT_CSV):
        rows = self.list_stock()

        fields = [
            "record_id",
            "sku",
            "name",
            "quantity",
            "reorder_level",
            "role"
        ]

        with open(
            csv_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()
            writer.writerows(rows)

        return len(rows)


if __name__ == "__main__":

    service = StockService()

    if not service.list_stock():
        imported = service.import_csv()
        print(f"Imported {imported} stock records.")

    print(
        f"Total persisted stock records: "
        f"{len(service.list_stock())}"
    )

    exported = service.export_csv()

    print(f"Exported {exported} records.")
    print("Stock CRUD service is ready.")