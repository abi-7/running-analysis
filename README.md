# The Running Lab 🏃‍♀️

**The Running Lab** is a personal data story dashboard that visualizes 8 weeks of the start of my training journey using real Strava and Apple Health data — built to answer one honest question: *is my training actually working?*

**Live Demo:** [https://the-running-lab.streamlit.app/](https://the-running-lab.streamlit.app/)

## ✨ Features

- **Training Calendar Heatmap:** A visual overview of every run, rest day, and long run across 8 weeks of training.
- **Heart Rate Trend Analysis:** Resting heart rate and HRV trends from October baseline through training, showing real cardiovascular adaptation over time.
- **Pace vs. Heart Rate Scatter Plot:** The key efficiency chart — same effort, different body. Early runs vs. recent runs plotted as proof of progress.
- **Before & After Summary:** A clean comparison of first 5 runs vs last 5 runs across pace, heart rate, aerobic efficiency, and HRV improvement.

## 🚀 Usage

- **Navigate by chapter** using the sidebar to jump between the five data story chapters.
- **Hover over charts** for interactive details on individual runs and data points.
- **Expand the calendar** using the icon in the top right of the heatmap for a full view.
- **Check the sidebar expanders** for plain-english explanations of HRV and Aerobic Efficiency if you're new to those metrics.

## 💡 Why This Project?

- **Personal accountability:** Raw data doesn't lie — this dashboard makes training progress impossible to ignore or misremember.
- **Health beyond pace:** Most running apps only show speed. This project cross-references Apple Health biometrics to tell the full fitness story.
- **Built for the Codedex February 2026 Monthly Challenge** — the theme was data storytelling, and running felt like the most honest dataset I had.

## 🛠️ Tech Stack

- **Dashboard:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualizations:** Plotly, Matplotlib
- **Data Sources:** Strava CSV export, Apple Health XML (converted to SQLite via `healthkit-to-sqlite`)
- **Hosting:** Streamlit Community Cloud

## 🏗️ Architecture
```
Strava CSV + Apple Health XML → SQLite (health.db) → Pandas DataFrames → Plotly & Matplotlib Charts → Streamlit Dashboard
```

> Data is exported manually from Strava and Apple Health, then parsed locally before being visualized through the Streamlit app.

---

## 🤝 Connect

Built by **Abi** with ❤️ — follow along for more projects content!

[![Instagram](https://img.shields.io/badge/Instagram-@devanddesigns-E4405F?style=flat&logo=instagram&logoColor=white)](https://www.instagram.com/devanddesigns)
