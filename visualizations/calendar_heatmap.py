import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd

def render_calendar_heatmap(strava_df):
    df = strava_df.copy()
    
    daily = df.groupby('date_only')['Distance'].sum().reset_index()
    daily['date_only'] = pd.to_datetime(daily['date_only'])
    daily['day_of_week'] = daily['date_only'].dt.dayofweek
    daily['week_start'] = daily['date_only'] - pd.to_timedelta(daily['date_only'].dt.dayofweek, unit='d')

    all_weeks = sorted(daily['week_start'].unique())

    z = np.zeros((7, len(all_weeks)))
    for _, row in daily.iterrows():
        week_idx = all_weeks.index(row['week_start'])
        day_idx = row['day_of_week']
        z[day_idx][week_idx] = row['Distance']

    def get_color(distance):
        if distance == 0:
            return '#f0ece8'
        elif distance < 4:
            return '#9b77c4'
        else:
            return '#5b2d8e'

    fig, ax = plt.subplots(figsize=(16, 6), dpi=150)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor('none')

    for week_idx in range(len(all_weeks)):
        for day_idx in range(7):
            color = get_color(z[day_idx][week_idx])
            rect = patches.FancyBboxPatch(
                (week_idx * 1.1, day_idx * 1.1),
                0.9, 0.9,
                boxstyle="round,pad=0.1",
                facecolor=color,
                edgecolor='white',
                linewidth=2
            )
            ax.add_patch(rect)

    ax.set_xlim(-0.1, len(all_weeks) * 1.1)
    ax.set_ylim(-0.1, 7 * 1.1)
    ax.axis('off')
    ax.set_title('Training Calendar', fontsize=27, pad=15, fontfamily='serif')

    legend_elements = [
        patches.Patch(facecolor='#f0ece8', edgecolor='white', label='Rest'),
        patches.Patch(facecolor='#9b77c4', edgecolor='white', label='Easy run'),
        patches.Patch(facecolor='#5b2d8e', edgecolor='white', label='Long run')
    ]
    ax.legend(handles=legend_elements, frameon=False, ncol=3, loc='upper center',
              bbox_to_anchor=(0.5, 0.0), fontsize=17)

    plt.tight_layout()
    return fig