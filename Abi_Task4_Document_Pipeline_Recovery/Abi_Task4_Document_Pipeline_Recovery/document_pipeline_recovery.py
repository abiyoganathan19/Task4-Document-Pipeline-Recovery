"""
Retail ETL (simulated) — Task 4: Document Pipeline Recovery
Run: python document_pipeline_recovery.py
Requires: pandas

This is a local recovery demonstration. It does not connect to a cloud account
or production system. The supplied source CSV is never modified.
"""
from pathlib import Path
import json
import pandas as pd

INPUT = Path("practice-data.csv")
OUTPUT = Path("recovered_output.csv")
CHECKPOINT = Path("recovery_checkpoint.json")
LOG = Path("recovery_log.txt")
BATCH_SIZE = 6

REQUIRED = ["component", "environment", "requests", "storage_gb", "unit_cost"]

def log(message):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(message + "\n")
    print(message)

def validate_input(data):
    if data is None or data.empty:
        raise ValueError("Input is empty; recovery cannot continue.")
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    for col in ["requests", "storage_gb", "unit_cost"]:
        values = pd.to_numeric(data[col], errors="coerce")
        if values.isna().any():
            raise ValueError(f"{col} contains missing or non-numeric values.")
        if (values < 0).any():
            raise ValueError(f"{col} must contain non-negative values.")
    return True

def load_checkpoint():
    if CHECKPOINT.exists():
        return json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    return {"next_row": 0}

def save_checkpoint(next_row):
    CHECKPOINT.write_text(
        json.dumps({"next_row": next_row}, indent=2), encoding="utf-8"
    )

def recover(simulate_interruption=False):
    if not INPUT.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT}")

    data = pd.read_csv(INPUT)
    validate_input(data)

    # Start a fresh run only when no checkpoint exists.
    state = load_checkpoint()
    start = int(state["next_row"])

    if start == 0 and OUTPUT.exists():
        OUTPUT.unlink()

    log(f"Recovery started. Source rows={len(data)}; resume row={start}.")

    processed = 0
    for begin in range(start, len(data), BATCH_SIZE):
        batch = data.iloc[begin:begin + BATCH_SIZE]
        # Append each batch; write header only for the first batch.
        batch.to_csv(OUTPUT, mode="a", index=False, header=not OUTPUT.exists())
        next_row = begin + len(batch)
        save_checkpoint(next_row)
        processed += len(batch)
        log(f"Checkpoint saved: {next_row}/{len(data)} rows recovered.")

        if simulate_interruption and next_row >= 12:
            log("SIMULATED INTERRUPTION after checkpoint. Safe to rerun.")
            return "INTERRUPTED"

    # Final integrity check.
    recovered = pd.read_csv(OUTPUT)
    if len(recovered) != len(data):
        raise RuntimeError("Recovery row-count check failed.")
    if list(recovered.columns) != list(data.columns):
        raise RuntimeError("Recovery schema check failed.")
    if not recovered.equals(data):
        raise RuntimeError("Recovered output differs from supplied input.")

    log(f"Recovery completed successfully: {len(recovered)} rows.")
    return "COMPLETED"

if __name__ == "__main__":
    # Default execution completes recovery. To demonstrate interruption first,
    # run: python document_pipeline_recovery.py --interrupt
    import sys
    interrupt = "--interrupt" in sys.argv
    result = recover(simulate_interruption=interrupt)
    print("STATUS:", result)
