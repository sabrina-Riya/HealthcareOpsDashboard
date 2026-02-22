# main.py
from services.reconciliation import run_reconciliation
from services.ticket_system import run_ticket_system
from services.kpi_report import generate_kpi_report
from services.excel_report import generate_excel_report

def main():
    print("Starting Healthcare Operations Workflow...\n")

    run_reconciliation()
    run_ticket_system()
    generate_kpi_report()
    generate_excel_report()  # Generates Excel report

    print("\nWorkflow Completed Successfully.")

if __name__ == "__main__":
    main()