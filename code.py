import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Social Media Engagement Analyzer", layout="wide")
st.title("📊 Social Media Engagement Analyzer")

# ---------------- SAMPLE DATA ----------------
def generate_sample_data():
    df = pd.DataFrame({
        "Date": pd.date_range(start="2023-01-01", periods=100, freq="H"),
        "Likes": np.random.randint(50, 1000, 100),
        "Comments": np.random.randint(10, 300, 100),
        "Shares": np.random.randint(5, 500, 100),
        "Interactions": np.random.randint(100, 2000, 100),
        "Followers": np.random.randint(1000, 10000, 100),
        "Content_Type": np.random.choice(["Image", "Video", "Text"], 100)
    })
    return df

data = generate_sample_data()

# ---------------- FILE UPLOAD ----------------
st.sidebar.header("Upload Your Data")
uploaded_file = st.sidebar.file_uploader("Upload CSV", type="csv")

required_cols = {
    "Date", "Likes", "Comments", "Shares",
    "Interactions", "Followers", "Content_Type"
}

if uploaded_file:
    uploaded_data = pd.read_csv(uploaded_file)
    if required_cols.issubset(uploaded_data.columns):
        data = uploaded_data
        data["Date"] = pd.to_datetime(data["Date"])
    else:
        st.error("CSV missing required columns")
        st.stop()

# ---------------- DATA PREVIEW ----------------
st.subheader("📄 Data Preview")
st.dataframe(data.head())

# ---------------- ENGAGEMENT RATE ----------------
st.subheader(" Engagement Rate Calculator")

data["Engagement_Rate"] = np.where(
    data["Followers"] > 0,
    (data["Interactions"] / data["Followers"]) * 100,
    0
)

st.line_chart(data.set_index("Date")["Engagement_Rate"])
st.metric("Average Engagement Rate (%)", round(data["Engagement_Rate"].mean(), 2))

# ---------------- BEST POSTING TIME ----------------
st.subheader(" Best Posting Time Predictor")

data["Hour"] = data["Date"].dt.hour
hourly_engagement = data.groupby("Hour")["Engagement_Rate"].mean()
best_hour = hourly_engagement.idxmax()

st.write(f" Best Posting Hour: **{best_hour}:00 hrs**")
st.bar_chart(hourly_engagement)

# ---------------- CONTENT TYPE ANALYSIS ----------------
st.subheader(" Content Type Analyzer")

content_perf = data.groupby("Content_Type")["Engagement_Rate"].mean()
st.bar_chart(content_perf)

# ---------------- GROWTH TRENDS ----------------
st.subheader(" Growth Trends Visualizer")

data["Cumulative_Followers"] = data["Followers"].cumsum()
st.line_chart(data.set_index("Date")["Cumulative_Followers"])

st.metric("Total Followers Gained", int(data["Followers"].sum()))
st.metric("Avg Followers / Post", round(data["Followers"].mean(), 2))

# ---------------- DISTRIBUTION ----------------
st.subheader(" Engagement Rate Distribution")

fig, ax = plt.subplots()
sns.histplot(data["Engagement_Rate"], bins=20, kde=True, ax=ax)
ax.set_title("Engagement Rate Distribution")
st.pyplot(fig)

# ---------------- FOOTER ----------------
st.success("Analysis Complete ")
st.markdown("---")
st.markdown(
    "[GitHub Repository](https://github.com/Deepaksaini005/Social-Media-Engagement-Analyzer.git)"
)
