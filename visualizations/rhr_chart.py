import pandas as pd
import plotly.graph_objects as go
from visualizations.theme import CHART_THEME, COLORS

def render_rhr_chart(rhr_df):
    df = rhr_df.copy()
    df['value'] = pd.to_numeric(df['value'])
    df['startDate'] = pd.to_datetime(df['startDate'], utc=True)
    df = df.sort_values('startDate').reset_index(drop=True)
    
    # filtering for the training period
    df = df[df['startDate'] > '2025-10-25']
    
    # calculate a 7-day rolling average for a smoother "trend" line
    df['rolling_avg'] = df['value'].rolling(window=7).mean()

    fig = go.Figure()

    # daily RHR points (subtle)
    fig.add_trace(go.Scatter(
        x=df['startDate'], 
        y=df['value'],
        mode='markers', 
        name='Daily RHR',
        marker=dict(color=COLORS['secondary'], size=4, opacity=0.5),
        hovertemplate='%{y} bpm<extra></extra>'
    ))

    # smoothed Trend Line (Main focus)
    fig.add_trace(go.Scatter(
        x=df['startDate'], 
        y=df['rolling_avg'],
        mode='lines', 
        name='7-day Trend',
        line=dict(color=COLORS['line'], width=3, shape='spline'), 
        hovertemplate='Trend: %{y:.1f} bpm<extra></extra>'
    ))

    # training Start Marker 
    training_date = pd.Timestamp('2026-01-03', tz='UTC')
    fig.add_vline(
        x=training_date.timestamp() * 1000, 
        line_dash='dash', 
        line_color='red',
        line_width=2,
        annotation_text='Training Program Start',
        annotation_position="top left",
        annotation_font=dict(family='Inter', color='red')
    )

    # baseline average before training starts
    baseline = df[df['startDate'] < training_date]['value'].mean()
    fig.add_hline(
        y=baseline, 
        line_dash='dot', 
        line_color=COLORS['text'],
        line_width=2,
        annotation_text=f'Pre-Training Baseline: {baseline:.0f} bpm',
        annotation_position="bottom right",
        annotation_font=dict(family='Inter', color=COLORS['text'])
    )

    fig.update_layout(
        **CHART_THEME
    )

    fig.update_layout(
        title='Resting Heart Rate Trend',
        xaxis_title=None,
        yaxis_title='BPM',
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    return fig