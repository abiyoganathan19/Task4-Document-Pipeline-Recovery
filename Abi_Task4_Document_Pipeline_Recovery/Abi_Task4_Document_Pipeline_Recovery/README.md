# Retail ETL (Simulated) — Task 4: Document Pipeline Recovery

**Prepared for:** Abi (Abinaya Sri Y S)

## Objective
Demonstrate recovery of a small document/data-processing pipeline after an interruption, using the same supplied practice data. The original input is preserved. A checkpoint records the next row to process so a rerun resumes without reprocessing completed batches.

## Files
- `practice-data.csv` — original supplied practice input, copied unchanged.
- `data-dictionary.csv` — supplied field descriptions.
- `validation-template.csv` — supplied validation template.
- `recovered_output.csv` — recovered output after the interruption-and-resume demonstration.
- `document_pipeline_recovery.py` — reproducible recovery program.
- `recovery_checkpoint.json` — final checkpoint position.
- `recovery_log.txt` — interruption, checkpoint and completion log.
- `validation-results.csv` — three validation cases.
- `recovery-summary.json` — concise machine-readable result.
- `task4-report.docx` — task report.

## Run locally
1. Install Python 3 and pandas: `python -m pip install pandas`
2. Keep all files in the same folder.
3. Demonstrate an interruption: `python document_pipeline_recovery.py --interrupt`
4. Resume recovery: `python document_pipeline_recovery.py`
5. Confirm `recovered_output.csv` contains 24 rows and matches `practice-data.csv`.

## Recovery design
- Input is validated before processing.
- Rows are written in batches of six.
- After each batch, `recovery_checkpoint.json` stores the next row number.
- If interrupted, running the script again resumes from the saved row.
- The final output is checked for row count, column order and exact value equality with the source.

## Assumptions and decisions
- The user requested use of the same data previously uploaded. The supplied file has 24 rows and five fields: `component`, `environment`, `requests`, `storage_gb`, and `unit_cost`.
- `requests`, `storage_gb`, and `unit_cost` must be numeric and non-negative, following the previous supplied task guidance.
- No unit, currency, cloud vendor, production storage, or business cost formula is inferred.
- The pipeline preserves field names, row order and source values. It does not invent or impute data.
- The interruption is deliberately simulated after a saved checkpoint; it is not a real infrastructure failure.

## Validation
- T01 Normal input: accept all 24 records.
- T02 Empty input: reject with a clear message.
- T03 Constraint violation: reject a negative `requests` value.
- Negative test cases use in-memory copies only; the supplied source remains unchanged.

## Limitations
This is a local simulation of checkpoint-based recovery. It does not demonstrate a live cloud orchestration service, distributed processing, production monitoring, or recovery from hardware/network failure. The uploaded Task 4 screenshot does not include a detailed Task 4 brief; therefore, this implementation follows the visible requirements and uses the same supplied dataset as requested.
