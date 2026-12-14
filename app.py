from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Student Performance Analytics Dashboard",
    layout="wide"
)

DATA_PATH = Path(__file__).resolve().parent / "data" / "StudentPerformanceFactors.csv"

@st.cache_data
def load_data(uploaded_file=None):
    if uploaded_file is not None:
        return pd.read_csv(uploaded_file)
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    return None

st.title("Student Performance Analytics Dashboard")
st.markdown("Explore academic outcomes, compare key student factors, and visualize performance trends.")

st.sidebar.header("Data & Filters")
uploaded_file = st.sidebar.file_uploader("Upload StudentPerformanceFactors.csv", type=["csv"])
df = load_data(uploaded_file)

if df is None:
    st.warning("Dataset not found at `data/StudentPerformanceFactors.csv`. Upload a CSV via the sidebar to begin.")
    st.stop()

df.columns = df.columns.str.strip()

categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
filtered_df = df.copy()

for col in categorical_cols[:4]:
    options = ["All"] + sorted(filtered_df[col].dropna().unique().tolist())
    choice = st.sidebar.selectbox(f"Filter by {col.replace('_', ' ')}", options)
    if choice != "All":
        filtered_df = filtered_df[filtered_df[col] == choice]

target_col = "Exam_Score" if "Exam_Score" in filtered_df.columns else filtered_df.select_dtypes(include="number").columns[-1]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Students", f"{len(filtered_df):,}")
col2.metric(f"Avg {target_col.replace('_', ' ')}", f"{filtered_df[target_col].mean():.2f}")
col3.metric(f"Median {target_col.replace('_', ' ')}", f"{filtered_df[target_col].median():.2f}")
if "Hours_Studied" in filtered_df.columns:
    col4.metric("Avg Hours Studied", f"{filtered_df['Hours_Studied'].mean():.1f} hrs")
else:
    col4.metric("Max Score", f"{filtered_df[target_col].max():.0f}")

tab1, tab2, tab3 = st.tabs([
    "1. Data Exploration",
    "2. Factor Comparison",
    "3. Performance Visualization"
])

with tab1:
    st.subheader("Dataset Preview & Summary Statistics")
    st.dataframe(filtered_df.head(20), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Numerical Summary**")
        st.dataframe(filtered_df.describe().T, use_container_width=True)
    with c2:
        st.markdown("**Missing Values Check**")
        missing = filtered_df.isnull().sum().reset_index()
        missing.columns = ["Column", "Missing Count"]
        st.dataframe(missing, use_container_width=True)

with tab2:
    st.subheader("Compare Outcomes Across Student Groups")
    if categorical_cols:
        group_col = st.selectbox(
            "Select Grouping Factor",
            categorical_cols,
            format_func=lambda x: x.replace("_", " ")
        )
        grouped = (
            filtered_df.groupby(group_col, dropna=False)[target_col]
            .agg(Student_Count="count", Mean_Score="mean", Median_Score="median", Std_Dev="std")
            .round(2)
            .reset_index()
            .sort_values("Mean_Score", ascending=False)
        )
        st.dataframe(grouped, use_container_width=True)

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar(grouped[group_col].astype(str), grouped["Mean_Score"], color="#2b6cb0")
        ax.set_title(f"Average {target_col.replace('_', ' ')} by {group_col.replace('_', ' ')}")
        ax.set_ylabel("Mean Score")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        st.pyplot(fig)
    else:
        st.info("No categorical columns available for group comparison.")

with tab3:
    st.subheader("Score Distribution & Numerical Drivers")
    v1, v2 = st.columns(2)

    with v1:
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        ax1.hist(filtered_df[target_col].dropna(), bins=20, color="#319795", edgecolor="white")
        ax1.set_title(f"Distribution of {target_col.replace('_', ' ')}")
        ax1.set_xlabel(target_col.replace("_", " "))
        ax1.set_ylabel("Frequency")
        plt.tight_layout()
        st.pyplot(fig1)

    with v2:
        numeric_cols = [c for c in filtered_df.select_dtypes(include="number").columns if c != target_col]
        if numeric_cols:
            x_col = st.selectbox("Select Numerical Factor (X-Axis)", numeric_cols, format_func=lambda x: x.replace("_", " "))
            fig2, ax2 = plt.subplots(figsize=(6, 4))
            ax2.scatter(filtered_df[x_col], filtered_df[target_col], alpha=0.5, color="#dd6b20")
            ax2.set_title(f"{x_col.replace('_', ' ')} vs. {target_col.replace('_', ' ')}")
            ax2.set_xlabel(x_col.replace("_", " "))
            ax2.set_ylabel(target_col.replace("_", " "))
            plt.tight_layout()
            st.pyplot(fig2)
