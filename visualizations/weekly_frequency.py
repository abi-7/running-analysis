import pandas as pd
import plotly.express as px
from visualizations.theme import CHART_THEME, COLORS

def render_weekly_frequency(strava_df):
    df = strava_df.copy()
    # Filter for active runs to keep the data clean
    df = df[df['Average Speed'] > 1.5].copy()
    df['Activity Date'] = pd.to_datetime(df['Activity Date'], errors='coerce')
    df['week'] = df['Activity Date'].dt.isocalendar().week

    # Aggregate by week
    runs_per_week = df.groupby('week').agg(
        run_count=('Distance', 'count'),
        total_km=('Distance', 'sum')
    ).reset_index()
    runs_per_week['total_km'] = runs_per_week['total_km'].round(2)

    colors = []
    for w in runs_per_week['week']:
        if w == 2:
            colors.append(COLORS['danger'])   
        elif w in [7, 8]:
            colors.append(COLORS['accent'])    
        else:
            colors.append(COLORS['primary'])   

    fig = px.bar(runs_per_week,
                 x='week',
                 y='run_count',
                 hover_data={'total_km': True, 'week': False},
                 title='Weekly Training Frequency',
                 labels={'week': 'Week Number', 'run_count': 'Number of Runs'})

    fig.update_traces(
        marker_color=colors,
        marker_line_width=0, 
        hovertemplate="<b>Week %{x}</b><br>Runs: %{y}<br>Total: %{customdata[0]} km<extra></extra>"
    )

    fig.update_layout(**CHART_THEME)

    fig.update_layout(
        title='Weekly Training Frequency',
        xaxis=dict(
            tickmode='linear', 
            dtick=1,
            title='Week Number'
        ),
        bargap=0.3
    )

    return fig