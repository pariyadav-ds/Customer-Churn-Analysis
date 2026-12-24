import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/Telco-Customer-Churn.csv")
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )
    df.dropna(subset=["TotalCharges"], inplace=True)
    return df

df = load_data()

# Dashboard title
st.title("📊 Customer Churn Analytics Dashboard")
st.markdown("### Telecom Customer Retention Analysis")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

contract_options = ["All"] + sorted(df["Contract"].unique().tolist())

selected_contract = st.sidebar.selectbox(
    "Select Contract Type",
    contract_options
)

filtered_df = df.copy()

if selected_contract != "All":
    filtered_df = filtered_df[
        filtered_df["Contract"] == selected_contract
    ]

# KPI calculations
total_customers = len(filtered_df)
churned_customers = len(
    filtered_df[filtered_df["Churn"] == "Yes"]
)

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers > 0 else 0
)

avg_monthly_charges = filtered_df["MonthlyCharges"].mean()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_customers:,}")
col3.metric("Churn Rate", f"{churn_rate:.2f}%")
col4.metric("Avg Monthly Charges", f"${avg_monthly_charges:.2f}")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    churn_data = filtered_df["Churn"].value_counts().reset_index()
    churn_data.columns = ["Churn", "Customers"]

    fig1 = px.pie(
        churn_data,
        names="Churn",
        values="Customers",
        title="Customer Churn Distribution",
        hole=0.45
    )

    st.plotly_chart(fig1, use_container_width=True)

with right:
    contract_data = (
        filtered_df.groupby(["Contract", "Churn"])
        .size()
        .reset_index(name="Customers")
    )

    fig2 = px.bar(
        contract_data,
        x="Contract",
        y="Customers",
        color="Churn",
        barmode="group",
        title="Churn by Contract Type"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Monthly charges analysis
fig3 = px.histogram(
    filtered_df,
    x="MonthlyCharges",
    color="Churn",
    title="Monthly Charges Distribution",
    nbins=30
)

st.plotly_chart(fig3, use_container_width=True)

# Tenure analysis
fig4 = px.box(
    filtered_df,
    x="Churn",
    y="tenure",
    color="Churn",
    title="Customer Tenure vs Churn"
)

st.plotly_chart(fig4, use_container_width=True)

# Footer
st.divider()
st.caption("Customer Churn Analysis | Python • Pandas • Plotly • Streamlit")