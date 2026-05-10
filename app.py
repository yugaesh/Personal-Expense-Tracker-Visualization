import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# -------------------------------------
# PAGE CONFIG
# -------------------------------------

st.set_page_config(
    page_title="Smart Expense Analytics Dashboard",
    page_icon="💰",
    layout="wide"
)

# -------------------------------------
# CUSTOM CSS
# -------------------------------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #333333;
    padding: 15px;
    border-radius: 15px;
}

.stDataFrame {
    background-color: white;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------
# TITLE
# -------------------------------------

st.title("💰 Smart Personal Expense Analytics Dashboard")

st.markdown("""
Analyze personal expenses using interactive visualizations and financial insights.
""")

# -------------------------------------
# LOAD DATA
# -------------------------------------

df = pd.read_csv("data/expenses.csv")

# DATE CONVERSION
df['Date'] = pd.to_datetime(df['Date'])

# EXTRA COLUMNS
df['Month'] = df['Date'].dt.strftime('%B')
df['Day'] = df['Date'].dt.day_name()

# -------------------------------------
# SIDEBAR
# -------------------------------------

st.sidebar.header("🔍 Filter Expenses")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    options=df['Payment_Method'].unique(),
    default=df['Payment_Method'].unique()
)

# FILTER DATA
filtered_df = df[
    (df['Category'].isin(category_filter)) &
    (df['Payment_Method'].isin(payment_filter))
]

# -------------------------------------
# KPI CALCULATIONS
# -------------------------------------

total_spending = filtered_df['Amount'].sum()

average_spending = filtered_df['Amount'].mean()

highest_expense = filtered_df['Amount'].max()

top_category = (
    filtered_df.groupby('Category')['Amount']
    .sum()
    .idxmax()
)

# -------------------------------------
# KPI CARDS
# -------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💵 Total Spending",
    f"₹{total_spending:,.0f}"
)

col2.metric(
    "📊 Average Expense",
    f"₹{average_spending:,.0f}"
)

col3.metric(
    "🔥 Highest Expense",
    f"₹{highest_expense:,.0f}"
)

col4.metric(
    "🏆 Top Category",
    top_category
)

st.divider()

# -------------------------------------
# TABS
# -------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Expense Analysis",
    "📅 Monthly Trends",
    "💳 Payment Insights",
    "🧾 Dataset"
])

# -------------------------------------
# TAB 1
# -------------------------------------

with tab1:

    st.subheader("📊 Category-wise Expense Analysis")

    category_data = (
        filtered_df.groupby('Category')['Amount']
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        category_data,
        x='Category',
        y='Amount',
        color='Category',
        text_auto=True,
        title="Total Spending by Category"
    )

    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("🥧 Expense Distribution")

    fig2 = px.pie(
        category_data,
        names='Category',
        values='Amount',
        hole=0.5
    )

    st.plotly_chart(fig2, use_container_width=True)

# -------------------------------------
# TAB 2
# -------------------------------------

with tab2:

    st.subheader("📅 Monthly Expense Trend")

    monthly_data = (
        filtered_df.groupby('Month')['Amount']
        .sum()
        .reset_index()
    )

    fig3 = px.line(
        monthly_data,
        x='Month',
        y='Amount',
        markers=True,
        title="Monthly Spending Trend"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("📈 Daily Expense Trend")

    daily_data = (
        filtered_df.groupby('Date')['Amount']
        .sum()
        .reset_index()
    )

    fig4 = px.area(
        daily_data,
        x='Date',
        y='Amount',
        title="Daily Spending Pattern"
    )

    st.plotly_chart(fig4, use_container_width=True)

# -------------------------------------
# TAB 3
# -------------------------------------

with tab3:

    st.subheader("💳 Payment Method Analysis")

    payment_data = (
        filtered_df.groupby('Payment_Method')['Amount']
        .sum()
        .reset_index()
    )

    fig5 = px.bar(
        payment_data,
        x='Payment_Method',
        y='Amount',
        color='Payment_Method',
        text_auto=True
    )

    st.plotly_chart(fig5, use_container_width=True)

    st.subheader("📌 Smart Financial Insights")

    st.info(f"""
    ✔ Total Spending Recorded: ₹{total_spending:,.0f}

    ✔ Highest Expense Category: {top_category}

    ✔ Average Expense Amount: ₹{average_spending:,.0f}

    ✔ Maximum Single Expense: ₹{highest_expense:,.0f}
    """)

# -------------------------------------
# TAB 4
# -------------------------------------

with tab4:

    st.subheader("🧾 Expense Dataset Preview")

    st.dataframe(filtered_df)

    # DOWNLOAD BUTTON
    csv = filtered_df.to_csv(index=False)

    st.download_button(
        label="⬇ Download Expense Data",
        data=csv,
        file_name='filtered_expenses.csv',
        mime='text/csv'
    )

# -------------------------------------
# FOOTER
# -------------------------------------

st.divider()

st.success("✅ Smart Expense Analytics Dashboard Generated Successfully")