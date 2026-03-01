import pandas as pd
import plotly.graph_objects as go
from visualizations.theme import CHART_THEME, COLORS

def render_hrv_chart(hrv_df):
    df = hrv_df.copy()
    df['value'] = pd.to_numeric(df['value'])
    # Convert and ensure timezone consistency
    df['startDate'] = pd.to_datetime(df['startDate'], utc=True)
    df = df.sort_values('startDate').reset_index(drop=True)
    
    df = df[df['startDate'] > '2025-10-25']
    df['rolling_avg'] = df['value'].rolling(window=7).mean()

    fig = go.Figure()

    # Raw HRV line (faint/secondary)
    fig.add_trace(go.Scatter(
        x=df['startDate'], 
        y=df['value'],
        mode='lines', 
        name='Daily HRV',
        line=dict(color=COLORS['secondary'], width=1.5),
        opacity=0.4,
        hovertemplate='%{y:.0f} ms<extra></extra>'
    ))

    # Rolling average line (Main focus)
    fig.add_trace(go.Scatter(
        x=df['startDate'], 
        y=df['rolling_avg'],
        mode='lines', 
        name='7-day Trend',
        line=dict(color=COLORS['line'], width=3.5),
        hovertemplate='Trend: %{y:.1f} ms<extra></extra>'
    ))

    # training Start Marker 
    training_start = pd.Timestamp('2026-01-03', tz='UTC')
    fig.add_vline(
        x=training_start.timestamp() * 1000, 
        line_dash='dash', 
        line_color='red', 
        line_width=2,
        annotation_text='Training Program Start',
        annotation_position="top left",
        annotation_font=dict(family='Inter', color='red')
    )

    # baseline average before training starts
    baseline = df[df['startDate'] < training_start]['value'].mean()
    fig.add_hline(
        y=baseline, 
        line_dash='dot', 
        line_color=COLORS['text'],
        line_width=2,
        annotation_text=f'Pre-Training Baseline: {baseline:.0f} ms',
        annotation_position="bottom right",
        annotation_font=dict(family='Inter', color=COLORS['text'])
    )

    fig.update_layout(
        **CHART_THEME,
    )

    fig.update_layout(
        title='Heart Rate Variability Trend',
        xaxis_title=None, 
        yaxis_title='ms',
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    return fig