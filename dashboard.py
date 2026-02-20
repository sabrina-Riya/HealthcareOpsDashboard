# dashboard.py
import streamlit as st
import pandas as pd
import altair as alt

# Services imports
from services.reconciliation import run_reconciliation
from services.ticket_system import run_ticket_system
from services.kpi_report import generate_kpi_report

# Title
st.title("🏥 Healthcare Operations Dashboard")

# =========================
# Run Services
# =========================
claims_df = run_reconciliation()
tickets_df = run_ticket_system()
kpi_df = generate_kpi_report()

# =========================
# Layout: Two Columns
# =========================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Reconciliation Result")
    if not claims_df.empty:
        st.dataframe(claims_df.style.format({"claim_id": "{:,.0f}", "amount": "{:,.2f}"}))
    else:
        st.info("No claims found.")

with col2:
    st.subheader("KPI Report")
    if not kpi_df.empty:
        st.table(kpi_df.style.format({
            "Total Claims": "{:,.0f}",
            "Matched Claims": "{:,.0f}",
            "Paid Percentage": "{:.2f}%"
        }))
    else:
        st.info("No KPI data found.")

# =========================
# Claims Payment Status Chart
# =========================
st.subheader("Claims Payment Status")
if not kpi_df.empty:
    matched = kpi_df["Matched Claims"].values[0]
    unmatched = kpi_df["Total Claims"].values[0] - matched

    claims_chart_df = pd.DataFrame({
        "Status": ["Matched", "Unmatched"],
        "Count": [matched, unmatched]
    })

    chart = alt.Chart(claims_chart_df).mark_bar().encode(
        x="Status",
        y="Count",
        color="Status"
    )
    st.altair_chart(chart, use_container_width=True)
else:
    st.info("No claim payment data to chart.")

# =========================
# Open Tickets Table & Chart
# =========================
st.subheader("Open Tickets")
if not tickets_df.empty:
    st.dataframe(tickets_df.style.format({"ticket_id": "{:,.0f}"}))
    
    st.subheader("Open Tickets by Priority")
    ticket_counts = tickets_df["priority"].value_counts().reset_index()
    ticket_counts.columns = ["Priority", "Count"]

    ticket_chart = alt.Chart(ticket_counts).mark_bar().encode(
        x="Priority",
        y="Count",
        color="Priority"
    )
    st.altair_chart(ticket_chart, use_container_width=True)
else:
    st.info("No open tickets found.")