import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Expense Dashboard", layout="wide")

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #1e293b, #0f172a);
    color: white;
}
h1 {
    text-align: center;
    color: #38bdf8;
}
.card {
    padding: 20px;
    border-radius: 15px;
    color: white;
    text-align: center;
    font-size: 18px;
}
.blue { background: linear-gradient(45deg, #3b82f6, #06b6d4); }
.green { background: linear-gradient(45deg, #10b981, #22c55e); }
.orange { background: linear-gradient(45deg, #f97316, #facc15); }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("data/cleaned_expenses.csv")
df['Date'] = pd.to_datetime(df['Date'])

# -----------------------------
# SIDEBAR FILTERS 🔥
# -----------------------------
st.sidebar.title("🔍 Filters")

# Category filter
selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Type filter
selected_type = st.sidebar.selectbox(
    "Transaction Type",
    ["All", "Expense", "Income"]
)

# DATE FILTER 🔥
date_option = st.sidebar.selectbox(
    "Select Time Range",
    ["All Time", "Last 7 Days", "Last 30 Days", "Custom"]
)

# Apply date filter
df['Date'] = pd.to_datetime(df['Date'])

if date_option == "Last 7 Days":
    filtered_df = df[df['Date'] >= (df['Date'].max() - pd.Timedelta(days=7))]
elif date_option == "Last 30 Days":
    filtered_df = df[df['Date'] >= (df['Date'].max() - pd.Timedelta(days=30))]
elif date_option == "Custom":
    start_date = st.sidebar.date_input("Start Date", df['Date'].min())
    end_date = st.sidebar.date_input("End Date", df['Date'].max())
    filtered_df = df[(df['Date'] >= pd.to_datetime(start_date)) &
                     (df['Date'] <= pd.to_datetime(end_date))]
else:
    filtered_df = df.copy()

# Apply other filters
filtered_df = filtered_df[filtered_df['Category'].isin(selected_categories)]

if selected_type != "All":
    filtered_df = filtered_df[filtered_df['Type'] == selected_type]

# Fix warning
filtered_df = filtered_df.copy()
# -----------------------------
# TITLE
# -----------------------------
st.markdown("<h1>💰 Expense Tracker Dashboard</h1>", unsafe_allow_html=True)

# -----------------------------
# KPI CARDS
# -----------------------------
total = filtered_df['Amount'].sum()
avg = filtered_df['Amount'].mean()
count = filtered_df.shape[0]

col1, col2, col3 = st.columns(3)

col1.markdown(f'<div class="card blue">💰 Total<br><b>₹{total:.0f}</b></div>', unsafe_allow_html=True)
col2.markdown(f'<div class="card green">📊 Avg<br><b>₹{avg:.0f}</b></div>', unsafe_allow_html=True)
col3.markdown(f'<div class="card orange">🧾 Count<br><b>{count}</b></div>', unsafe_allow_html=True)

# -----------------------------
# CHARTS
# -----------------------------
st.markdown("## 📊 Insights")

col1, col2 = st.columns(2)

# Category Chart
category = filtered_df.groupby('Category')['Amount'].sum().reset_index()
fig1 = px.bar(category, x='Category', y='Amount', color='Category',
              color_discrete_sequence=px.colors.sequential.Tealgrn)
col1.plotly_chart(fig1, use_container_width=True)

# Monthly Trend
filtered_df['Month'] = filtered_df['Date'].dt.month
monthly = filtered_df.groupby('Month')['Amount'].sum().reset_index()
fig2 = px.line(monthly, x='Month', y='Amount', markers=True,
               color_discrete_sequence=['#38bdf8'])
col2.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# PIE CHART
# -----------------------------
st.markdown("## 🥧 Expense Distribution")

expense_df = filtered_df[filtered_df['Type'] == 'Expense']
pie = expense_df.groupby('Category')['Amount'].sum().reset_index()

fig3 = px.pie(pie, names='Category', values='Amount',
              color_discrete_sequence=px.colors.sequential.RdBu)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# DATA TABLE
# -----------------------------
st.markdown("## 📋 Data")
st.dataframe(filtered_df)