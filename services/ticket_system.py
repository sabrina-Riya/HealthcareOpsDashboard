import pandas as pd
from config.db import engine
from utils.logger import logger

def run_ticket_system():
    tickets = pd.read_sql("SELECT * FROM tickets", engine)
    rules = pd.read_sql("SELECT * FROM escalation_rules", engine)

    print("Tickets columns:", tickets.columns)
    print("Rules columns:", rules.columns)

    # rename columns to match merge key
    rules = rules.rename(columns={"priority_level": "priority"})

    open_tickets = tickets[tickets["status"] == "open"]

    # merge based on priority only
    escalated = open_tickets.merge(
        rules,
        on="priority",
        how="left"
    )

    logger.info("Open & Escalated Tickets:\n%s", escalated)
    print("\nOpen Tickets:")
    print(escalated[["ticket_id", "issue_type", "priority", "status", "escalated_to"]])
    return escalated