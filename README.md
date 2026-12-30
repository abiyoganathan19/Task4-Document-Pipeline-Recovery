# Task 4 – Document Pipeline Recovery

## Project Overview

This project focuses on recovering and validating a data processing pipeline using Python. The pipeline processes a synthetic dataset containing 24 records and ensures data quality through schema validation, input checks, and constraint verification.

## Objectives

- Recover the data processing pipeline.
- Validate the supplied input dataset.
- Preserve the original source data.
- Generate a recovered output file.
- Perform validation testing for different input scenarios.
- Maintain recovery logs and validation evidence.

## Technologies Used

- Python 3
- Pandas
- CSV
- JSON
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Task4-Document-Pipeline-Recovery/
│
├── practice-data.csv
├── data-dictionary.csv
├── document_pipeline_recovery.py
├── recovered_output.csv
├── recovery_checkpoint.json
├── recovery_log.txt
├── recovery-summary.json
├── task4-report.docx
├── validation-evidence.txt
├── validation-results.csv
└── README.md
```

## Dataset Details

- Total Records: 24
- Dataset Type: Synthetic Practice Data
- Input Format: CSV
- Original dataset preserved during recovery.

## Implementation

The pipeline performs the following operations:

1. Reads the supplied CSV dataset.
2. Validates the input structure.
3. Checks numeric constraints.
4. Handles empty input scenarios.
5. Rejects invalid negative values.
6. Recovers and generates the output dataset.
7. Records execution details and validation evidence.

## Validation Results

Three test cases were performed successfully.

| Test Case | Description | Result |
|---|---|---|
| T01 | Normal input (24 records) | PASS |
| T02 | Empty input | PASS |
| T03 | Negative requests value | PASS |

## Execution

Install the required library:

```bash
py -m pip install pandas
```

Run the recovery pipeline:

```bash
py document_pipeline_recovery.py
```

## Project Outcome

- Successfully recovered 24 records.
- Generated the recovered output CSV.
- Completed all three validation test cases.
- Preserved the original input dataset.
- Generated recovery logs and validation evidence.

## Conclusion

This project demonstrates a basic data pipeline recovery workflow using Python. It highlights the importance of data validation, error handling, checkpoint management, and maintaining reliable recovery evidence.

---

**Project:** Task 4 – Document Pipeline Recovery  
**Domain:** Data Engineering / Python  
**Status:** Completed
