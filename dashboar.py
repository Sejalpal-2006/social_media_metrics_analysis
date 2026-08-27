import streamlit as st
import pandas as pd
from chatbot import render_floating_chatbot

st.set_page_config(page_title="Marketing Dashboard", layout="wide", initial_sidebar_state="expanded")

st.title("📊 Social Media Performance Dashboard")
st.markdown("Transforming multi-channel campaign rows into executive insights.")

# 1. DATA LOAD KARNA
@st.cache_data # Isse data baar-baar load nahi hoga aur app fast chalegi
def load_data():
    data = pd.read_csv("C:\\Users\\Sejal Pal\\OneDrive\\Desktop\\social_media_metics\\social_media_metrics_dataset2.csv")
    data['metric_date'] = pd.to_datetime(data['metric_date'])
    data=data.drop('id',axis=1)
    return data

df = load_data()

# ==========================================
# 🎛️ SIDEBAR FILTERS (Drop-downs)
# ==========================================
st.sidebar.header("Filter Analytics")

# Platform filter karne ke liye
selected_platforms = st.sidebar.multiselect(
    "Select Platforms:",
    options=df['platform'].unique(),
    default=df['platform'].unique()
)

# Date filter karne ke liye
min_date = df['metric_date'].min().to_pydatetime()
max_date = df['metric_date'].max().to_pydatetime()
selected_date_range = st.sidebar.slider(
    "Select Date Range:",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date)
)

# Data ko user ke filters ke hisab se filter karna
filtered_df = df[
    (df['platform'].isin(selected_platforms)) & 
    (df['metric_date'] >= selected_date_range[0]) & 
    (df['metric_date'] <= selected_date_range[1])
]

# ==========================================
# 📈 PART 1: KEY PERFORMANCE CARDS (KPIs)
# ==========================================
st.subheader("Core Metrics Summary")

col1, col2, col3 = st.columns(3)
with col1:
    total_impressions = filtered_df['impressions'].sum()
    st.metric("Total Impressions", f"{total_impressions:,}")
with col2:
    total_clicks = filtered_df['clicks'].sum()
    st.metric("Total Clicks", f"{total_clicks:,}")
with col3:
    # CTR Formula: (Clicks / Impressions) * 100
    if total_impressions > 0:
        avg_ctr = (total_clicks / total_impressions) * 100
    else:
        avg_ctr = 0.0
    st.metric("Average Click-Through Rate (CTR)", f"{avg_ctr:.2f}%")

st.write("") # Blank space

# ==========================================
# 📊 PART 2: GRAPH VISUALIZATIONS
# ==========================================
st.markdown("---")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Total Impressions by Platform")
    platform_impressions = filtered_df.groupby('platform')['impressions'].sum().reset_index()
    st.bar_chart(data=platform_impressions, x='platform', y='impressions')

with chart_col2:
    st.subheader("Audience Growth Trend Over Time")
    trend_data = filtered_df.groupby(['metric_date', 'platform'])['followers'].sum().unstack(fill_value=0)
    st.line_chart(trend_data)
st.markdown("---")
chart_col1, chart_col2 = st.columns(2)


with chart_col1:
    st.subheader("Average CTR by Platform")
    platform_ctr = filtered_df.groupby('platform').apply(lambda x: (x['clicks'].sum() / x['impressions'].sum()) * 100 if x['impressions'].sum() > 0 else 0).reset_index(name='avg_ctr')
    st.bar_chart(data=platform_ctr, x='platform', y='avg_ctr')

with chart_col2:
    st.subheader("Followers Growth")
    platform_growth=filtered_df.groupby('platform')['followers'].sum().reset_index()
    st.bar_chart(data=platform_growth, x='platform', y='followers')
# ==========================================
# 📄 PART 3: RAW DATA INSPECTOR
# ==========================================
st.markdown("---")
st.subheader("Filtered Raw Dataset")
st.dataframe(filtered_df, use_container_width=True)

with st.sidebar:
    render_floating_chatbot(filtered_df)