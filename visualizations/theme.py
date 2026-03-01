COLORS = {
    'primary': '#BDE0FE',   # Pastel Blue 
    'secondary': '#9B9B9B', # Solid Gray
    'accent': '#FFC8DD',    # Pastel Pink 
    'danger': '#FFADAD',    # Pastel Rose 
    'success': '#CAFFBF',   # Pastel Green 
    'neutral': '#F8FBFF',   # Light Gray-Blue 
    'text': '#1a1a1a',      # Dark Gray 
    'grid': '#E0E7FF',      # Very Light Blue 
    'line': '#374151',
    'Early Runs': '#a78bfa',   # Purple 
    'Recent Runs': '#f472b6'   # Pink
}


CHART_THEME = dict(
    template='plotly_white',
    font=dict(
        family='Inter, sans-serif', 
        size=13, 
        color=COLORS['text']
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    margin=dict(t=50, b=50, l=50, r=30),
    hoverlabel=dict(
        bgcolor="white",
        font_size=13,
        font_family="Inter"
    ),
    xaxis=dict(
        showgrid=True, 
        gridcolor=COLORS['grid'],
        linecolor=COLORS['grid'],
        zeroline=False
    ),
    yaxis=dict(
        showgrid=True, 
        gridcolor=COLORS['grid'],
        linecolor=COLORS['grid'],
        zeroline=False
    )
)