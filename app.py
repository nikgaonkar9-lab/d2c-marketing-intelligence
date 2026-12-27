
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="D2C Marketing Intelligence",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("📊 D2C Marketing Intelligence")
st.subheader("Performance Marketing & Revenue Analytics")
st.caption("An interactive analytics toolkit for D2C brands")

st.divider()

# Sidebar inputs
st.sidebar.header("Business Inputs")

ad_spend = st.sidebar.number_input(
    "Advertising Spend (₹)",
    min_value=0.0,
    value=100000.0,
    step=10000.0
)

revenue = st.sidebar.number_input(
    "Attributed Revenue (₹)",
    min_value=0.0,
    value=500000.0,
    step=10000.0
)

cogs = st.sidebar.number_input(
    "Product Cost / COGS (₹)",
    min_value=0.0,
    value=200000.0,
    step=10000.0
)

other_costs = st.sidebar.number_input(
    "Other Variable Costs (₹)",
    min_value=0.0,
    value=50000.0,
    step=5000.0
)

# Calculations
gross_profit = revenue - cogs
contribution_profit = gross_profit - other_costs

roas = revenue / ad_spend if ad_spend > 0 else 0
poas = contribution_profit / ad_spend if ad_spend > 0 else 0

gross_margin = (gross_profit / revenue * 100) if revenue > 0 else 0
contribution_margin = (
    contribution_profit / revenue * 100
) if revenue > 0 else 0

break_even_roas = (
    100 / contribution_margin
    if contribution_margin > 0 else 0
)

# Currency formatting
def inr(value):
    return f"₹{value:,.0f}"

# KPI Dashboard
st.header("Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Advertising Spend", inr(ad_spend))
col2.metric("Attributed Revenue", inr(revenue))
col3.metric("ROAS", f"{roas:.2f}x")
col4.metric("POAS", f"{poas:.2f}x")

st.divider()

# Profitability
st.header("Profitability Analysis")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Gross Profit", inr(gross_profit))
col2.metric("Contribution Profit", inr(contribution_profit))
col3.metric("Gross Margin", f"{gross_margin:.2f}%")
col4.metric("Contribution Margin", f"{contribution_margin:.2f}%")

st.divider()

# Break-even analysis
st.header("Marketing Efficiency")

col1, col2 = st.columns(2)

with col1:
    st.metric("Break-even ROAS", f"{break_even_roas:.2f}x")

with col2:
    st.metric(
        "Contribution After Ad Spend",
        inr(contribution_profit - ad_spend)
    )

# Interpretation
st.subheader("Performance Diagnosis")

if ad_spend == 0:
    st.info("Enter advertising spend to evaluate marketing efficiency.")
elif contribution_profit - ad_spend > 0:
    st.success(
        "Your campaign is generating positive contribution after "
        "advertising costs."
    )
elif contribution_profit - ad_spend < 0:
    st.warning(
        "Your campaign is operating below contribution break-even. "
        "Review acquisition costs and product margins."
    )
else:
    st.info("Your campaign is at contribution break-even.")

# Revenue and cost breakdown
st.divider()
st.header("Revenue & Cost Breakdown")

breakdown = pd.DataFrame({
    "Component": [
        "Advertising Spend",
        "Product Cost (COGS)",
        "Other Variable Costs",
        "Contribution After Ad Spend"
    ],
    "Amount (₹)": [
        ad_spend,
        cogs,
        other_costs,
        contribution_profit - ad_spend
    ]
})

st.dataframe(
    breakdown,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Note: This is a simplified contribution model. "
    "Enter consistent revenue and cost figures for meaningful results. "
    "Taxes, fixed overheads and other excluded costs are not included."
)
