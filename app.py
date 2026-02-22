# app.py
import streamlit as st
import pandas as pd
import altair as alt
from config.db import engine

# Load and merge data
claims = pd.read_sql("SELECT * FROM claims", engine)
payments = pd.read_sql("SELECT * FROM payment", engine)
merged = claims.merge(payments[['claim_id','match_status']], on='claim_id', how='left')
merged['match_status'] = merged['match_status'].fillna('unmatched')

# KPIs
total_claims = len(merged)
matched_claims = len(merged[merged['match_status']=='matched'])
paid_percentage = (matched_claims / total_claims)*100 if total_claims>0 else 0

st.title("Healthcare Operations Dashboard")
st.metric("Total Claims", total_claims)
st.metric("Matched Claims", matched_claims)
st.metric("Paid Percentage", f"{paid_percentage:.2f}%")

# Table
st.subheader("Claim Details")
st.dataframe(merged)

# Altair chart
st.subheader("Match Status Distribution")
chart = alt.Chart(merged).mark_bar().encode(
    x='match_status',
    y='count()',
    color='match_status'
)
st.altair_chart(chart, use_container_width=True)