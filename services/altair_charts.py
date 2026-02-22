# services/altair_charts.py
import pandas as pd
import altair as alt
from config.db import engine

def plot_claim_status_counts():
    claims = pd.read_sql("SELECT * FROM claims", engine)
    
    counts = claims['match_status'].value_counts().reset_index()
    counts.columns = ['match_status', 'count']

    chart = alt.Chart(counts).mark_bar().encode(
        x='match_status',
        y='count',
        color='match_status'
    ).properties(title='Claims Match Status Distribution')

    return chart