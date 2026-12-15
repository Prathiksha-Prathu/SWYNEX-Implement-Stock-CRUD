# SWYNEX Technologies – Backend Development Internship
## Task 02: Implement Stock CRUD

### 1. Project overview
This project implements a local stock CRUD service using Python and SQLite. It uses the supplied fictional practice dataset. It demonstrates persistent stock records and rejects negative stock quantities.

### 2. Tools
- Python 3
- SQLite (included with Python)
- CSV and JSON files
- Any Python editor or terminal (VS Code is suitable)

### 3. Input files and fields
- `practice-data-original.csv`: unchanged supplied practice input (24 records).
- `data-dictionary.csv`: supplied field descriptions.
- `mock-input.json`: supplied sample JSON input.
- Fields: `sku`, `name`, `quantity`, `reorder_level`, `role`.

### 4. Important data assumption
The supplied CSV contains repeated SKU values (each SKU appears more than once). Therefore, this implementation preserves every input row and assigns a separate internal `record_id` as the database primary key. CRUD operations identify a row by `record_id`; the original SKU value is retained unchanged. This avoids silently dropping supplied rows.

### 5. CRUD operations
The `StockService` class in `stock_crud.py` provides:
- `create_stock(data)` – add a record.
- `get_stock(record_id)` – retrieve one record.
- `list_stock()` – retrieve all records.
- `update_stock(record_id, changes)` – update supplied fields.
- `delete_stock(record_id)` – delete a record.
- `import_csv(path)` – import records from CSV.
- `export_csv(path)` – export persisted records to CSV.

### 6. Validation rules and assumptions
- All five fields are required when creating a record.
- `sku`, `name` and `role` must be non-empty text.
- `quantity` and `reorder_level` must be whole numbers.
- Negative `quantity` is rejected. Negative `reorder_level` is also rejected as a non-negative stock threshold assumption.
- Updates may contain one or more supported fields.
- No role whitelist or unique-SKU rule is imposed because the supplied task documents do not specify either rule.
- Input data is fictional/synthetic.

### 7. Setup and execution
1. Install Python 3 if it is not already installed.
2. Open this folder in VS Code or a terminal.
3. Run `python stock_crud.py` (Windows may use `py stock_crud.py`).
4. The program imports the 24 original rows into `stock.db` if the database is empty and exports `stock_records_output.csv`.
5. Run `python test_stock_crud.py` (Windows may use `py test_stock_crud.py`) to repeat the three validation tests.

### 8. Validation evidence
See `validation-template-completed.csv` and `test-results.txt`. The test script checks:
- T01: normal CRUD operations.
- T02: empty/missing input is rejected.
- T03: negative quantity is rejected.

### 9. Original-to-output workflow
`practice-data-original.csv` → Python CSV import → SQLite database (`stock.db`) → CRUD operations → `stock_records_output.csv`.

### 10. Limitations
- This is a local demonstration service, not a deployed web API.
- It has no authentication, network endpoint, user interface or production hosting.
- SQLite is used for local persistence.
- Record IDs are local database identifiers; they are not supplied business identifiers.
- Test evidence applies to the included local test script and environment.

### 11. Files in this repository
- `stock_crud.py` – CRUD implementation.
- `test_stock_crud.py` – repeatable validation tests.
- `practice-data-original.csv` – unchanged original input.
- `stock_records_output.csv` – exported persisted records.
- `stock.db` – SQLite database.
- `validation-template-completed.csv` – completed test template.
- `test-results.txt` – observed test output.
- `data-dictionary.csv`, `mock-input.json` – supplied reference inputs.
