# Task 3 — Test Sensor Logic

## Assignment
Embedded Systems Internship, Curriculum V2 / Task 03. The supplied practice dataset is fictional/synthetic.
The task brief asks to test missing samples and out-of-range values and provide test results, validation evidence,
a README/report, and an original-to-output workflow.

## Files
- `practice-data.csv`: original supplied input (24 rows, 6 fields); unchanged.
- `data-dictionary.csv`: supplied field definitions/examples; unchanged.
- `mock-input.json`: supplied JSON mock input; unchanged.
- `task3-working-output.csv`: separate output preserving all six input fields and adding `logic_result`.
- `task3-validation-results.csv`: 3 validation cases with expected, observed, pass/fail and evidence.
- `README-task3.txt`: this report.

## Tools and steps
1. Python 3 with pandas was used to read the CSV and create a separate working output.
2. The original file was not overwritten.
3. Each sample was checked for required fields, supported sensor/status labels, numeric values, and a documented test range.
4. `logic_result` is `ABOVE_THRESHOLD` when value > threshold; otherwise `WITHIN_THRESHOLD`.
5. Three validation scenarios were recorded: normal record, empty input, and synthetic out-of-range value.

## Assumptions and limitations
- The provided data dictionary describes `value` and `threshold` as fictional practice values but gives no engineering units or physical sensor-specific limits.
- Therefore 0..100 is an explicitly chosen generic test constraint, not a real sensor specification.
- Sensor labels used in this test are voltage, current, temperature; status labels are open, pending, closed, based on supplied data.
- The threshold comparison is a simple test rule, not an asserted production alarm policy.
- Empty input is tested separately; the supplied original dataset itself has 24 records and no missing rows.
- This is a local/sandbox exercise only; no production systems or real user data were accessed.

## Reproduction
Run with Python 3 and pandas:
`python task3_test_sensor_logic.py`
The script reads `practice-data.csv`, creates `task3-working-output.csv`, and writes `task3-validation-results.csv`.
