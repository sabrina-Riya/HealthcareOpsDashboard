import sys
import os

# Add the folder of main.py to sys.path
sys.path.append(os.path.dirname(__file__))
from services.reconciliation import run_reconciliation
from services.ticket_system import run_ticket_system
from services.kpi_report import generate_kpi_report
def main():
    print("Starting Healthcare Operations Workflow...\n")

    run_reconciliation()
    run_ticket_system()
    generate_kpi_report()

    print("\nWorkflow Completed Successfully.")

if __name__ == "__main__":
    main()