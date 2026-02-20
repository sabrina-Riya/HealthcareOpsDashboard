import pandas as pd
from config.db import engine

def generate_kpi_report():

    claims = pd.read_sql("SELECT * FROM claims", engine)
    payments = pd.read_sql("SELECT * FROM payment", engine)

    total_claims = len(claims)
    matched_claims = len(payments[payments["match_status"] == "matched"])

    paid_percentage = (matched_claims / total_claims) * 100 if total_claims > 0 else 0

    kpi_data = {
        "Total Claims": [total_claims],
        "Matched Claims": [matched_claims],
        "Paid Percentage": [paid_percentage]
    }

    kpi_df = pd.DataFrame(kpi_data)

    kpi_df.to_csv("reports/kpi_summary.csv", index=False)

    print("\nKPI Report Generated:")
    print(kpi_df)

    return kpi_df

if __name__ == "__main__":
    generate_kpi_report()
