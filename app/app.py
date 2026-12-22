import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Hotel Booking Analytics",
    page_icon="🏨",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

DATA_PATH = os.path.join(
    "data",
    "processed",
    "hotel_bookings_cleaned.csv"
)

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["lead_time_group"] = pd.cut(
        data["lead_time"],
        bins=[-1, 7, 30, 90, 180, 365, float("inf")],
        labels=[
            "0-7 Days",
            "8-30 Days",
            "31-90 Days",
            "91-180 Days",
            "181-365 Days",
            "More than 365 Days"
        ]
    )

    return data

df = load_data()

# ==========================================
# HEADER
# ==========================================

st.title("🏨 Hotel Booking Analytics Dashboard")

st.markdown(
    """
    ### Hotel Booking Cancellation Analysis

    An interactive dashboard for exploring hotel booking patterns,
    cancellation behavior, and important business insights.
    """
)

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

hotel_options = ["All"] + sorted(df["hotel"].dropna().unique().tolist())

selected_hotel = st.sidebar.selectbox(
    "Hotel Type",
    hotel_options
)

customer_options = ["All"] + sorted(
    df["customer_type"].dropna().unique().tolist()
)

selected_customer = st.sidebar.selectbox(
    "Customer Type",
    customer_options
)

deposit_options = ["All"] + sorted(
    df["deposit_type"].dropna().unique().tolist()
)

selected_deposit = st.sidebar.selectbox(
    "Deposit Type",
    deposit_options
)

# ==========================================
# APPLY FILTERS
# ==========================================

filtered_df = df.copy()

if selected_hotel != "All":
    filtered_df = filtered_df[
        filtered_df["hotel"] == selected_hotel
    ]

if selected_customer != "All":
    filtered_df = filtered_df[
        filtered_df["customer_type"] == selected_customer
    ]

if selected_deposit != "All":
    filtered_df = filtered_df[
        filtered_df["deposit_type"] == selected_deposit
    ]

# ==========================================
# KPI METRICS
# ==========================================

total_bookings = len(filtered_df)

canceled_bookings = filtered_df["is_canceled"].sum()

cancellation_rate = (
    canceled_bookings / total_bookings * 100
    if total_bookings > 0 else 0
)

avg_lead_time = (
    filtered_df["lead_time"].mean()
    if total_bookings > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Bookings", f"{total_bookings:,}")

col2.metric("Canceled Bookings", f"{canceled_bookings:,}")

col3.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")

col4.metric("Average Lead Time", f"{avg_lead_time:.1f} Days")

st.divider()

# ==========================================
# BOOKING ANALYSIS
# ==========================================

st.header("📊 Booking Analysis")

col1, col2 = st.columns(2)

with col1:

    hotel_counts = (
        filtered_df["hotel"]
        .value_counts()
        .reset_index()
    )

    hotel_counts.columns = ["Hotel", "Bookings"]

    fig = px.pie(
        hotel_counts,
        names="Hotel",
        values="Bookings",
        title="Bookings by Hotel Type",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    customer_counts = (
        filtered_df["customer_type"]
        .value_counts()
        .reset_index()
    )

    customer_counts.columns = ["Customer Type", "Bookings"]

    fig = px.bar(
        customer_counts,
        x="Customer Type",
        y="Bookings",
        title="Bookings by Customer Type",
        color="Bookings"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# CANCELLATION ANALYSIS
# ==========================================

st.header("❌ Cancellation Analysis")

col1, col2 = st.columns(2)

with col1:

    hotel_cancellation = (
        filtered_df.groupby("hotel", observed=True)
        .agg(
            Total_Bookings=("is_canceled", "count"),
            Canceled_Bookings=("is_canceled", "sum")
        )
        .reset_index()
    )

    hotel_cancellation["Cancellation Rate"] = (
        hotel_cancellation["Canceled_Bookings"]
        / hotel_cancellation["Total_Bookings"] * 100
    )

    fig = px.bar(
        hotel_cancellation,
        x="hotel",
        y="Cancellation Rate",
        title="Cancellation Rate by Hotel Type",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    lead_cancellation = (
        filtered_df.groupby("lead_time_group", observed=True)
        .agg(
            Total_Bookings=("is_canceled", "count"),
            Canceled_Bookings=("is_canceled", "sum")
        )
        .reset_index()
    )

    lead_cancellation["Cancellation Rate"] = (
        lead_cancellation["Canceled_Bookings"]
        / lead_cancellation["Total_Bookings"] * 100
    )

    fig = px.bar(
        lead_cancellation,
        x="lead_time_group",
        y="Cancellation Rate",
        title="Cancellation Rate by Lead Time",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# DEPOSIT ANALYSIS
# ==========================================

deposit_analysis = (
    filtered_df.groupby("deposit_type")
    .agg(
        Total_Bookings=("is_canceled", "count"),
        Canceled_Bookings=("is_canceled", "sum")
    )
    .reset_index()
)

deposit_analysis["Cancellation Rate"] = (
    deposit_analysis["Canceled_Bookings"]
    / deposit_analysis["Total_Bookings"] * 100
)

fig = px.bar(
    deposit_analysis,
    x="deposit_type",
    y="Cancellation Rate",
    title="Cancellation Rate by Deposit Type",
    text_auto=".2f",
    color="Cancellation Rate"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# RAW DATA
# ==========================================

st.header("📋 Booking Records")

st.dataframe(
    filtered_df.head(1000),
    use_container_width=True
)

st.caption(
    "Showing up to 1,000 records based on the selected filters."
)

st.divider()

st.markdown(
    """
    **Hotel Booking Cancellation Prediction**

    Data Science Project | Python | Pandas | Plotly | Streamlit
    """
)
