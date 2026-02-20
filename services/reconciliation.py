import pandas as pd
from sqlalchemy import text
from config.db import engine
from utils.logger import logger  # import logger from utils

def run_reconciliation():

    # Load data
    claims = pd.read_sql("SELECT * FROM claims", engine)
    deposits = pd.read_sql("SELECT * FROM bank_deposits", engine)

    if claims.empty:
        logger.info("No claims found.")
        return
    if deposits.empty:
        logger.info("No deposits found.")
        return

    # Merge claims and deposits on amount
    merged = claims.merge(
        deposits,
        on="amount",
        how="left",
        suffixes=("_claim", "_deposit")
    )

    merged["match_status"] = merged["deposit_id"].apply(
        lambda x: "matched" if pd.notnull(x) else "unmatched"
    )

    # Idempotent insert
    stmt = text("""
        INSERT INTO payment (claim_id, deposit_id, amount_claim, amount_deposit, match_status)
        VALUES (:claim_id, :deposit_id, :amount_claim, :amount_deposit, :match_status)
        ON CONFLICT (claim_id)
        DO UPDATE SET
            deposit_id = EXCLUDED.deposit_id,
            amount_deposit = EXCLUDED.amount_deposit,
            match_status = EXCLUDED.match_status
    """)

    for _, row in merged.iterrows():
        with engine.begin() as conn:
            conn.execute(
                stmt,
                {
                    "claim_id": int(row["claim_id"]),
                    "deposit_id": int(row["deposit_id"]) if pd.notnull(row["deposit_id"]) else None,
                    "amount_claim": float(row["amount"]),
                    "amount_deposit": float(row["amount"]) if pd.notnull(row["deposit_id"]) else 0.0,
                    "match_status": row["match_status"]
                }
            )

    logger.info("Reconciliation Completed. Result:\n%s", merged[["claim_id", "amount", "match_status"]])

    return merged[["claim_id", "amount", "match_status"]]

if __name__ == "__main__":
    result = run_reconciliation()
    print(result)