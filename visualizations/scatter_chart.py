import pandas as pd
import plotly.express as px
from visualizations.theme import CHART_THEME, COLORS

def render_scatter_chart(strava_df):
    df = strava_df.copy()
    df['Activity Date'] = pd.to_datetime(df['Activity Date'], errors='coerce')
    df = df.dropna(subset=['Activity Date'])

    # determine "Early" vs "Recent" to show progression over time
    midpoint = df['Activity Date'].median()
    df['Period'] = df['Activity Date'].apply(
        lambda x: 'Early Training' if x <= midpoint else 'Recent Progress'
    )

    # Filter out walks and calculate Pace
    df = df[df['Average Speed'] > 1.5].copy()
    df['Pace (min/km)'] = ((1000 / df['Average Speed']) / 60).round(2)

    fig = px.scatter(df,
                     x='Pace (min/km)',
                     y='Average Heart Rate',
                     color='Period',
                     color_discrete_map={
                         'Early Training': COLORS['Early Runs'],
                         'Recent Progress': COLORS['Recent Runs']  
                     },
                     hover_data={
                         'Activity Date': '|%b %d, %Y',
                         'Distance': ':.2f km',
                         'Period': False
                     },
                     title='Efficiency: Pace vs. Heart Rate')

    fig.update_traces(
        marker=dict(
            size=14, 
            opacity=0.6, 
            line=dict(width=1.5, color='white') 
        ),
        hovertemplate="<b>%{x} min/km</b><br>%{y} BPM<br>%{customdata[0]}<extra></extra>"
    )

    fig.update_layout(
        **CHART_THEME
    )

    fig.update_layout(
        xaxis_title="Pace (min/km)",
        yaxis_title="Average Heart Rate (BPM)",
        legend_title=None,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    return fig