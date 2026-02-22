from config.db import engine
import pandas as pd
import os  # <-- add this

def generate_excel_report():
    # Ensure 'reports' folder exists
    os.makedirs("reports", exist_ok=True)

    # Load data
    claims = pd.read_sql("SELECT * FROM claims", engine)
    deposits = pd.read_sql("SELECT * FROM bank_deposits", engine)

    # Merge for reconciliation
    merged = claims.merge(deposits, on="amount", how="left", suffixes=("_claim","_deposit"))
    merged["match_status"] = merged["deposit_id"].apply(lambda x: "matched" if pd.notnull(x) else "unmatched")

    # Create Excel file
    with pd.ExcelWriter("reports/RCM_report.xlsx", engine="xlsxwriter") as writer:
        merged.to_excel(writer, sheet_name="Reconciliation", index=False)
        workbook  = writer.book
        worksheet = writer.sheets["Reconciliation"]

        # Highlight unmatched
        worksheet.conditional_format('G2:G1000', {
            'type':'text',
            'criteria':'containing',
            'value':'unmatched',
            'format':workbook.add_format({'bg_color':'#FFC7CE'})
        })

        # Pivot summary sheet
        pivot_data = merged.pivot_table(index='match_status', values='claim_id', aggfunc='count')
        pivot_data.to_excel(writer, sheet_name="Pivot Summary")

    return "Excel report generated!"



if __name__ == "__main__":
    print(generate_excel_report())