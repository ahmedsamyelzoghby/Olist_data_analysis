import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Olist E-commerce Business",
    page_icon="🛍️",
    layout="wide"
)

# 2. Optimized Data Loading
@st.cache_data
def load_data():
    df = pd.read_csv(r'clean data\final_df.csv')
    return df


# Load data
try:
    df = load_data()

    # 3. Header Section
    st.title("🛍️ Olist Business Performance Dashboard")
    st.markdown("""
    Welcome to the **Olist E-commerce Analytics** platform. This dashboard provides a 360-degree view 
    of business operations, customer satisfaction, and logistics performance across Brazil.
    """)

    st.divider()

    # 4. Key Performance Indicators (KPIs)
    st.subheader("Business Snapshot (Total Period)")

    # حساب بعض الأرقام الأساسية
    total_orders = df['order_id'].nunique()
    total_revenue = df['price'].sum()
    avg_rating = df['review_score'].mean()
    total_customers = df['customer_unique_id'].nunique()

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        st.metric(label="Total Orders", value=f"{total_orders:,}")

    with kpi2:
        st.metric(label="Total Revenue", value=f"R$ {total_revenue:,.0f}")

    with kpi3:
        st.metric(label="Avg. Review Score", value=f"{avg_rating:.2f} / 5.0")

    with kpi4:
        st.metric(label="Unique Customers", value=f"{total_customers:,}")

    st.divider()

    # 5. Main Content Tabs
    tab_summary, tab_preview = st.tabs(["📌 Project Scope", "📋 Data Preview"])

    with tab_summary:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            ### 🎯 Project Objectives
            - **Logistics Optimization:** Analyze delivery delays and their causes.
            - **Customer Satisfaction:** Correlate shipping speed with review scores.
            - **Revenue Growth:** Identify top-performing categories and regions.
            """)

    with tab_preview:
        st.write("A glimpse of the integrated and cleaned dataset:")
        st.dataframe(df.head(10), use_container_width=True)
        st.caption(f"Showing 10 of {len(df):,} total records.")

except FileNotFoundError:
    st.error("❌ Error: 'final_df.csv' not found. Please make sure the file is in the same directory.")

# 6. Sidebar Info
st.sidebar.success("Select a page above .")
