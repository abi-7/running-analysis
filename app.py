import sqlite3
import pandas as pd
import streamlit as st
import os
import plotly.express as px
import io
from PIL import Image

from visualizations.rhr_chart import render_rhr_chart
from visualizations.hrv_chart import render_hrv_chart
from visualizations.calendar_heatmap import render_calendar_heatmap
from visualizations.scatter_chart import render_scatter_chart
from visualizations.weekly_frequency import render_weekly_frequency
from visualizations.theme import COLORS, CHART_THEME

# config set up for streamlit
st.set_page_config(
    page_title="8 Weeks of Running", 
    page_icon="🏃‍♂️", 
    layout="wide", 
    initial_sidebar_state="expanded")

def load_css():
    css_path = os.path.join(os.path.dirname(__file__), 'styles.css')
    with open(css_path) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css()

@st.cache_data
def load_all_data():
    strava = pd.read_csv('activities.csv')
    strava['Activity Date'] = pd.to_datetime(strava['Activity Date'], errors='coerce', utc=True)
    strava['Activity Date'] = strava['Activity Date'].dt.tz_convert('America/Winnipeg')  # ← add this
    strava['date_only'] = strava['Activity Date'].dt.date
    # Filter for project dates
    strava = strava[(strava['Activity Type'] == 'Run') & (strava['Activity Date'] >= '2025-10-01')]
    strava['Pace'] = ((1000 / strava['Average Speed']) / 60)
    strava['week'] = strava['Activity Date'].dt.isocalendar().week.astype(int)
    strava['Day'] = strava['Activity Date'].dt.day_name()
    
    conn = sqlite3.connect('health.db')
    rhr = pd.read_sql("SELECT * FROM rRestingHeartRate", conn)
    hrv = pd.read_sql("SELECT * FROM rHeartRateVariabilitySDNN", conn)
    conn.close()

    # convert 'value' columns to numeric, forcing errors to NaN
    rhr['value'] = pd.to_numeric(rhr['value'], errors='coerce')
    hrv['value'] = pd.to_numeric(hrv['value'], errors='coerce')
    
    rhr = rhr.dropna(subset=['value'])
    hrv = hrv.dropna(subset=['value'])
    return strava, rhr, hrv

# load data
strava_df, rhr_df, hrv_df = load_all_data()

# sidenar navigation + content
with st.sidebar:
    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
    st.title("The Running Lab")
    st.markdown("---")

    # navigation Chapters
    st.header("Chapter 1: Did I Show Up?")
    st.caption("Consistency & Calendar Heatmap")
    
    st.header("Chapter 2: The Dip")
    st.caption("Weekly Frequency & Recovery Gaps")
    
    st.header("Chapter 3: Health")
    st.caption("RHR & HRV Biometrics")
    with st.expander("💡 Understanding HRV", expanded=False):
        st.write("""
        **HRV:** Variation in time between each heartbeat.
        - **Higher HRV:** Your nervous system is recovering well and adapting to stress.
        - **Lower HRV:** Your body is under stress, fatigued, or not recovering properly.
        """)
    
    st.header("Chapter 4: Proof")
    st.caption("Pace vs. Heart Rate Analysis")

    st.header("Chapter 5: The Verdict")
    st.caption("What the data actually shows about my fitness progress.")
    with st.expander("🫀 Aerobic Efficiency", expanded=False):
        st.write("""
        **Aerobic Efficiency:** This measures how much physical "work" your body does for every single heartbeat.
        - **The Concept:** Think of it as your heart's miles-per-gallon.
        - **High Efficiency:** You are running faster at the same heart rate, or maintaining the same speed at a lower heart rate.
        - **The Sign:** It proves your heart is becoming a stronger pump and your muscles are getting better at using oxygen.
        """)

    st.markdown("---")
    
    st.info("Baseline: Oct - Dec | Training: Jan - Present")
    st.info("Goal: 10km Run in 50 minutes")

st.markdown('<div class="chapter-label">Personal Project · 2025–2026</div>', unsafe_allow_html=True)
st.markdown("# 8 Weeks of Running")
st.markdown("*A data story about starting my running journey — and what the numbers actually showed.*")
st.markdown("---")

# stats calculations
total_runs = len(strava_df)
total_km = (strava_df['Distance'].sum()).round(1)
avg_hr = int(strava_df['Average Heart Rate'].mean())
avg_pace = strava_df['Pace'].mean().round(2)

st.markdown(f"""
<div class="stat-row">
    <div class="stat-card">
        <span class="stat-number">{total_runs}</span>
        <span class="stat-label">Total Runs</span>
    </div>
    <div class="stat-card">
        <span class="stat-number">{total_km} km</span>
        <span class="stat-label">Distance Covered</span>
    </div>
    <div class="stat-card">
        <span class="stat-number">{avg_hr} bpm</span>
        <span class="stat-label">Avg Heart Rate</span>
    </div>
    <div class="stat-card">
        <span class="stat-number">{avg_pace}</span>
        <span class="stat-label">Avg Pace (min/km)</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="callout">
The core question: <strong>Is my training actually working? & how is it affecting my health? </strong> This is what eight weeks of Strava and Apple Health data has to say.
</div>
""", unsafe_allow_html=True)

# Chapter 1
st.header("Chapter 1 — Did I Show Up?")
# load in matplot lib chart and convert to image for streamlit
fig_heatmap = render_calendar_heatmap(strava_df)
buf = io.BytesIO()
fig_heatmap.savefig(buf, format='png', bbox_inches='tight', dpi=150, transparent=True)
buf.seek(0)
st.image(buf, use_container_width=True)

st.markdown("""
<div class="finding">
    <div class="finding-label">Finding</div>
    <p>Before we talk pace, heart rate, or race predictions — the first question is the most honest one: <strong>did I actually do the thing?</strong></p>
    <p>The answer, according to seven weeks of data, is mostly yes. The calendar above tells the real story — a patchwork of easy runs, long runs, and rest days, and what stands out isn't perfection. There are gaps. There are strings of rest days that probably had a reason behind them. But there's also something that looks <em>unmistakably like a habit</em> — purple squares showing up week after week, even when they're inconsistent.</p>
    <p>The long runs are the ones I'm most proud of. Those don't happen by accident. You have to plan for them, protect the time, and actually go. And looking at the calendar, they kept showing up — scattered but present, like a stubborn little reminder that the <strong>commitment was real even when motivation wasn't.</strong></p>
</div>
""", unsafe_allow_html=True)

# Chapter 2
st.header("Chapter 2 — The Week I Almost Lost It")
col1, col2 = st.columns([1, 2])
with col1:
    st.markdown("Fatigue met a lack of recovery here. The data shows a clear breakdown in late January.")

    # legend to explain colors on charts
    st.header("Status Legend")
    
    st.markdown(f"""
    <div style="line-height: 2;">
        <span style="color:{COLORS['primary']};">●</span> <b>Consistent:</b> Solid training habit<br>
        <span style="color:{COLORS['accent']};">●</span> <b>Fatigue:</b> High volume / Burnout risk<br>
        <span style="color:{COLORS['danger']};">●</span> <b>Warning:</b> Overtraining detected<br>
        <span style="color:{COLORS['success']};">●</span> <b>Recovery:</b> Active rest period
    </div>
    """, unsafe_allow_html=True)

with col2:
    with st.container(border=True):
        st.plotly_chart(render_weekly_frequency(strava_df), use_container_width=True)

st.markdown("""
    <div class="finding">
        <div class="finding-label">Finding</div>
        <p>Every training arc has one. The week where enthusiasm outpaces <em>common sense.</em></p>
        <p>For me, that was Week 2. While most weeks settled into a rhythm of 3 runs, Week 2 had me logging 6 — double the usual volume, flagged pink for a reason. At the time it probably felt like dedication. The data calls it what it actually was: <strong>a burnout risk.</strong></p>
        <p>Weeks 7 and 8 tell the other half of the story, frequency dropping to 2 runs, then just 1. 
        That's not laziness <em>(like I thought it was at the time)</em>. That's a nervous system quietly requesting a refund for Week 2's <strong>overenthusiasm.</strong> 
        Fatigue doesn't show up the same week you earn it. It shows up later, quieter, and dressed like a busy schedule or a bad mood.</p>
        <p>The interesting thing though? Weeks 3 through 6 held steady at 3 runs each. 
        That's actually solid consistency, the kind that builds a real base. 
        The drop-off at the end wasn't a character flaw, it was a very predictable physiological response to going too hard too early. (which I definitely have a habit of doing and have learnt my lesson lol)</p>
        <p>The lesson the data is quietly teaching: the week that felt the most productive was probably <em>the most costly one.</em></p>
    </div>
    """, unsafe_allow_html=True)

# Chapter 3 
st.header("Chapter 3 — Heart Rate Trends")
c1, c2 = st.columns(2)
with c1: st.plotly_chart(render_rhr_chart(rhr_df), use_container_width=True)
with c2: st.plotly_chart(render_hrv_chart(hrv_df), use_container_width=True)
st.markdown("""
<div class="finding">
    <div class="finding-label">Finding</div>
    <p>This is the chapter where the data gets quietly <em>impressive.</em></p>
    <p>While I was focused on hitting my runs and not dying on the treadmill, 
    my cardiovascular system was doing its own thing in the background, and the two charts above are proof. 
    Both start at the same red dashed line: January 3rd, the day training officially began. 
    Everything to the left is baseline. Everything to the right is adaptation.</p>
    <p>The <strong>Resting Heart Rate</strong> chart is the one that surprised me most. My pre-training baseline sat at 72 bpm — totally average, nothing alarming. But after that red line, the 7-day trend quietly dropped and <em>stayed</em> below it. A lower resting heart rate means your heart is becoming more efficient, pumping the same amount of blood with less effort. It didn't happen overnight, and it's not dramatic — but it's real, and it's consistent.</p>
    <p>The <strong>Heart Rate Variability (HRV)</strong> chart tells the same story from a different angle. 
    <em>(If you're not sure what HRV means there's a breakdown in the sidebar, but the short version is: <strong>higher HRV = your body is recovering well.)</em> </strong> My baseline was 48ms before training started. 
    Post-January, the 7-day trend climbed above that baseline and has largely stayed there, even with the natural daily variation you'd expect.</p>
    <p>What strikes me about both of these charts is that I never once <em>felt</em> these changes happening. No notification, no milestone, no moment where my body announced "hey, you're adapting." The data just quietly accumulated proof while I was busy showing up for runs I didn't always feel like doing.</p>
    <p>That's what eight weeks of consistency actually looks like, not a transformation, but a <em>trend.</em></p>
</div>
""", unsafe_allow_html=True)

# Chapter 4
st.header("Chapter 4 — Same Effort, Different Body")
st.plotly_chart(render_scatter_chart(strava_df), use_container_width=True)
st.markdown("""
<div class="finding">
    <div class="finding-label">Finding</div>
    <p>This is the chart that makes everything <em>click.</em></p>
    <p>Each dot represents a single run (purple for early training, pink for recent progress) 
    The x-axis is pace (how fast), the y-axis is average heart rate (how hard). 
    And the story the scatter plot tells is this: <strong>my heart is working less to do the same job.</strong></p>
    <p>Look at where the pink dots are clustering compared to the purple ones. 
    Recent runs are pushing further right on the pace axis, meaning <em>slower, longer efforts</em>, 
    while the heart rate on those runs is actually coming down. That bottom-right pink dot? 
    A 6.5 min/km pace at only 158 bpm. Early training couldn't do that.</p>
    <p>This project helped me see for my own eyes what cardiovascular adaptation actually looks like. 
    It's not "I feel fitter" — it's <strong>same effort, measurably different body.</strong> 
    Kinda like an engine is becoming more efficient. It doesn't need to rev as hard to cover the same ground. (probably not how cars work but it's the best analogy I could think of LOL)</p>
    <p>Chapters 2 and 3 showed the habit and the heart rate trends. 
    This chart is the <em>confirmation</em>. The proof that those trends translated into real, 
    on-the-ground performance. Eight weeks of showing up, plotted as evidence.</p>
</div>
""", unsafe_allow_html=True)

# Chapter 5
st.header("Chapter 5 — What 8 Weeks Actually Built")

# Pace vs HR
early_runs = strava_df.sort_values('Activity Date').head(5)
recent_runs = strava_df.sort_values('Activity Date').tail(5)

# Speed (m/s) divided by HR = "Meters per Heartbeat"
early_efficiency = (early_runs['Average Speed'] / early_runs['Average Heart Rate']).mean()
recent_efficiency = (recent_runs['Average Speed'] / recent_runs['Average Heart Rate']).mean()
efficiency_improvement = ((recent_efficiency / early_efficiency) - 1) * 100

# Pace Improvement (Seconds Shaved)
early_pace_secs = early_runs['Pace'].mean() * 60
recent_pace_secs = recent_runs['Pace'].mean() * 60
seconds_shaved = int(early_pace_secs - recent_pace_secs)

# HRV % Gain
hrv_early = hrv_df.head(10)['value'].mean()
hrv_recent = hrv_df.tail(10)['value'].mean()
hrv_gain = ((hrv_recent / hrv_early) - 1) * 100

st.markdown(f"""
<div class="stat-row">
    <div class="stat-card" style="border-top: 5px solid #A2D2FF;">
        <span class="stat-label">Aerobic Efficiency</span>
        <span class="stat-number">+{efficiency_improvement:.1f}%</span>
        <span class="stat-label">More distance covered per heartbeat</span>
    </div>
    <div class="stat-card" style="border-top: 5px solid #FFC8DD;">
        <span class="stat-label">Pace Progress</span>
        <span class="stat-number">{seconds_shaved}s</span>
        <span class="stat-label">Shaved off average pace per KM</span>
    </div>
    <div class="stat-card" style="border-top: 5px solid #CAFFBF;">
        <span class="stat-label">Recovery Capacity</span>
        <span class="stat-number">+{hrv_gain:.1f}%</span>
        <span class="stat-label">Avg HRV Improvement</span>
    </div>
</div>
""", unsafe_allow_html=True)

# comparison table
st.subheader("The Comparison: Weeks 1-3 vs. Weeks 6-8")
weeks = sorted(strava_df['week'].unique())
first_p = strava_df[strava_df['week'].isin(weeks[:3])]
last_p = strava_df[strava_df['week'].isin(weeks[-3:])]

comparison_df = pd.DataFrame({
    "Metric": ["Avg Pace (min/km)", "Avg Heart Rate (bpm)"],
    "Start (Wks 1-3)": [f"{first_p['Pace'].mean():.2f}", f"{int(first_p['Average Heart Rate'].mean())}"],
    "Finish (Wks 6-8)": [f"{last_p['Pace'].mean():.2f}", f"{int(last_p['Average Heart Rate'].mean())}"]
})
st.table(comparison_df)

st.markdown("""
<div class="finding">
    <div class="finding-label">Finding</div>
    <p>Sooooo <strong>is my training actually working?</strong></p>
    <p>That was the question at the start of all this. And after eight weeks of data, 
    the answer is sitting right there in three numbers: </p>
    <p><strong>+6.3% aerobic efficiency, 
    21 seconds shaved off my average pace per km, and a +22.6% improvement in HRV.</strong> </p>
    <p>The comparison table is almost <em>annoyingly</em> clean. Heart rate stayed basically the same, 
    170 bpm down to 169, while pace improved from 6.14 to 5.99 min/km. (pretty proud of the pace improvement honestly since that was one of my goals) </p>
    <p>This data analysis process taught me that one bpm difference with a faster pace is exactly what efficiency looks like in practice. </p>
    <p>Eight weeks ago I was a person who said she was going to start training for a 10k maybe even a half-marathon in the future. 
    Now I have a dataset that proves she actually did. 
    The habit was real, the hard weeks were real, and the adaptation was real — 
    even when I couldn't feel it happening.</p>
    <p>The data doesn't care about motivation or bad weeks or the runs that almost didn't happen. 
    It just records the truth. </p>
    <p>And the truth is: <strong>something is being built here.</strong></p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")
st.markdown('<p style="color: #9ca3af; font-size: 0.8rem; text-align: center;">Data sourced from Strava & Apple Health · Built for Codedex Monthly Challenge Feb 2026</p>', unsafe_allow_html=True)