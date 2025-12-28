import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# ===============================
# BASE DIRECTORY (VERY IMPORTANT)
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "youtube_ad_revenue_dataset.csv")

# ===============================
# LOAD RAW DATA (for dropdowns)
# ===============================
df_raw = pd.read_csv(RAW_DATA_PATH)

for col in ["video_id", "date"]:
    if col in df_raw.columns:
        df_raw.drop(columns=[col], inplace=True)

# ===============================
# LOAD MODEL
# ===============================
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

expected_features = list(model.feature_names_in_)

# ===============================
# STREAMLIT PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="YouTube Monetization Modeler",
    page_icon="📺",
    layout="wide"
)

# ===============================
# HEADER
# ===============================
st.markdown("""
<div style='padding:25px; border-radius:15px;
     background: linear-gradient(90deg, #4f46e5, #3b82f6);
     color:white; text-align:center;'>
<h1>📺 YouTube Monetization Modeler</h1>
<p style='font-size:18px;'>Predict YouTube Ad Revenue using Machine Learning</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===============================
# SIDEBAR INPUTS
# ===============================
st.sidebar.header("📌 Enter Video Details")

views = st.sidebar.number_input("Views", 0, value=10000)
likes = st.sidebar.number_input("Likes", 0, value=500)
comments = st.sidebar.number_input("Comments", 0, value=50)
watch_time = st.sidebar.number_input("Watch Time (minutes)", 0, value=2000)
video_length = st.sidebar.number_input("Video Length (minutes)", 0, value=10)
subscribers = st.sidebar.number_input("Subscribers", 0, value=50000)

category = st.sidebar.selectbox("Category", df_raw["category"].unique())
device = st.sidebar.selectbox("Device", df_raw["device"].unique())
country = st.sidebar.selectbox("Country", df_raw["country"].unique())

# ===============================
# FEATURE ENGINEERING
# ===============================
engagement_rate = (likes + comments) / (views + 1)
revenue_per_view = 0
log_views = np.log1p(views)

input_data = {
    "views": views,
    "likes": likes,
    "comments": comments,
    "watch_time_minutes": watch_time,
    "video_length_minutes": video_length,
    "subscribers": subscribers,
    "engagement_rate": engagement_rate,
    "revenue_per_view": revenue_per_view,
    "log_views": log_views,
    "category": category,
    "device": device,
    "country": country,
}

df_input = pd.DataFrame([input_data])

# ===============================
# ENCODING
# ===============================
df_encoded = pd.get_dummies(df_input)

for col in expected_features:
    if col not in df_encoded.columns:
        df_encoded[col] = 0

df_encoded = df_encoded[expected_features]

# ===============================
# PREDICTION
# ===============================
st.markdown("## 🔮 Revenue Prediction")

if st.button("Predict Revenue"):
    prediction_usd = model.predict(df_encoded)[0]
    prediction_inr = prediction_usd * 83

    st.success(f"💰 Estimated Revenue: ${prediction_usd:,.2f} USD | ₹{prediction_inr:,.2f} INR")

# ===============================
# INPUT SUMMARY
# ===============================
st.markdown("### 📋 Input Summary")
st.dataframe(df_input)

# ===============================
# DATA INSIGHTS
# ===============================
st.markdown("---")
st.markdown("## 📊 Dataset Insights")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌍 Top Countries by Avg Revenue")
    st.bar_chart(df_raw.groupby("country")["ad_revenue_usd"].mean().sort_values(ascending=False).head(5))

with col2:
    st.subheader("🎭 Top Categories by Avg Revenue")
    st.bar_chart(df_raw.groupby("category")["ad_revenue_usd"].mean().sort_values(ascending=False).head(5))

# ===============================
# FOOTER
# ===============================
st.markdown("""
<hr>
<center>
<p style="color:gray;">Built with ❤️ using Streamlit & Machine Learning</p>
</center>
""", unsafe_allow_html=True)
