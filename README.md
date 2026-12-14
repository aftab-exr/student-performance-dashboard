# Student Performance Analytics Dashboard

An interactive data analytics web application built with **Python**, **Pandas**, **Streamlit**, and **Matplotlib** to explore academic performance drivers, compare outcomes across student groups, and visualize score distributions.

## Live Demo
- **Live Dashboard:** https://student-performance-dashboard-rus5smpfzh58dczowm6pg6.streamlit.app/
- **Dataset:** `data/StudentPerformanceFactors.csv` (bundled for immediate exploration, with optional sidebar CSV upload)

## Key Features
1. **KPI Overview & Dynamic Filtering**
   - Real-time metrics for total students, mean exam score, median exam score, and average study hours.
   - Multi-attribute sidebar filters across key categorical factors (`Parental_Involvement`, `Access_to_Resources`, `Extracurricular_Activities`, `Motivation_Level`).
2. **Data Exploration**
   - Interactive dataset preview, descriptive numerical summary statistics, and column-level missing-value diagnostics.
3. **Factor Comparison**
   - Group-by aggregation table (student count, mean, median, and standard deviation) alongside bar charts comparing exam outcomes across student segments.
4. **Performance Visualization**
   - Exam score distribution histograms and interactive scatter plots examining numerical drivers (`Hours_Studied`, `Attendance`, `Previous_Scores`, `Tutoring_Sessions`).

## Tech Stack
- **Language:** Python 3
- **Data Manipulation:** Pandas, NumPy
- **Visualization:** Matplotlib
- **Web Framework & Deployment:** Streamlit, Streamlit Community Cloud

## Project Structure
```text
student-performance-dashboard/
├── data/
│   └── StudentPerformanceFactors.csv
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Local Setup (Linux / macOS / Zsh)
```zsh
git clone [https://github.com/](https://github.com/)<your-username>/student-performance-dashboard.git
cd student-performance-dashboard
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
