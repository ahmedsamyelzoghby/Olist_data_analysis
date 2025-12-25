
import streamlit as st
import plotly.express as px 
import pandas as pd

st.set_page_config(layout="wide")
st.title('Visualizations')

@st.cache_data
def load_and_prep_data():
    # قراءة البيانات
    final_df = pd.read_csv(r'clean data\final_df.csv')
    date_columns = [
        'order_purchase_timestamp', 'order_approved_at',
        'order_delivered_carrier_date', 'order_delivered_customer_date',
        'order_estimated_delivery_date', 'shipping_limit_date',
        'review_creation_date', 'review_answer_timestamp'
    ]

    for col in date_columns:
        final_df[col] = pd.to_datetime(final_df[col], errors='coerce')
    return final_df


final_df = load_and_prep_data()

tab1, tab_sales, tab_logistics, tab_reviews, tab_geo = st.tabs([
    'All charts',
    '💰 Sales & Trends', 
    '🚚 Logistics Performance', 
    '⭐ Customer Satisfaction', 
    '🌎 Geographic Analysis'])

with tab1:
    col1,col2,col3 = st.columns([20,1,20])
    with col1 :
        fig1 = px.bar(
            final_df['order_status'].value_counts().reset_index(),
            x='order_status',
            y='count',
            text_auto='.2s', 
            title='Distribution of Order Statuses (Success vs. Failures)',
            color='order_status', 
            color_discrete_map={ 
                'delivered': '#2ecc71',   
                'canceled': '#e74c3c',    
                'unavailable': '#f1c40f'  
            },
            template='plotly_white'
        )

        fig1.update_yaxes(type="log", title="Count (Log Scale)")

        fig1.update_layout(
            title_x=0.5, 
            showlegend=False, 
            xaxis_title="Status",
            font=dict(size=14)
        )
        st.plotly_chart(fig1)

        final_df['order_month'] = final_df['order_purchase_timestamp'].dt.to_period('M').dt.to_timestamp()
        monthly_orders  = final_df.groupby('order_month')['order_id'].nunique().reset_index()

        fig2 = px.area(
            monthly_orders,
            x='order_month',
            y='order_id',
            title='Monthly Orders Growth Trend (2016 - 2018)',
            markers=True,
            template='plotly_white',
            labels={'order_month': 'Month', 'order_id': 'Number of Orders'}
        )

        fig2.update_traces(
            line_color='#3498db',
            marker=dict(size=8, color='#2c3e50'),
            fill='tozeroy'
        )

        fig2.update_layout(
            title_x=0.5,
            hovermode='x unified'
        )

        fig2.add_annotation(
            x='2017-11-01',
            y=7500,
            text='Rapid growth phase',
            showarrow=True,
            arrowhead=2
        )
        st.plotly_chart(fig2)

        monthly_revenue = final_df.groupby('order_month')['price'].sum().reset_index()
        monthly_revenue = monthly_revenue[monthly_revenue['price'] > 0]

        fig3 = px.area(
            monthly_revenue,
            x='order_month',
            y='price',
            title='Analysis of monthly revenue trends (2016 - 2018)',
            markers=True,
            labels={'order_month': 'month', 'price': 'Total revenue'},
            template='plotly_white'
        )

        fig3.update_traces(line_color='#27ae60') 
        fig3.update_layout(
            title_x=0.5,
            yaxis_tickformat='.2s', 
            hovermode='x unified'
        )

        fig3.add_annotation(
            x=monthly_revenue.loc[monthly_revenue['price'].idxmax(), 'order_month'],
            y=monthly_revenue['price'].max(),
            text="Peak Revenue",
            showarrow=True,
            arrowhead=2
        )

        fig3.update_xaxes(tickangle=45)
        st.plotly_chart(fig3)

        top_categories = (
        final_df.groupby('product_category_name')['price']
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

        fig4 = px.bar(
            top_categories,
            x='product_category_name',
            y='price',
            title='Top 10 Product Categories by Revenue',
            text_auto='.3s',
            labels={'product_category_name': 'Product Category', 'price': 'Total Revenue'},
            color='price',
            color_continuous_scale='Viridis',
            template='plotly_white'
        )

        fig4.update_layout(
            title_x=0.5,
            xaxis_tickangle=-45 
        )
        st.plotly_chart(fig4)


        filtered_df = final_df[
        final_df['delay_vs_estimated_days'].between(-60, 60)
    ]

        fig5 = px.histogram(
            filtered_df,
            x='delay_vs_estimated_days',
            nbins=60,
            title='Delivery Delay vs Estimated Date Distribution',
            template='plotly_white',
            opacity=0.8
        )

        fig5.add_vline(x=0, line_dash="dash", line_color="red",
                    annotation_text="Promised Date")

        fig5.update_layout(title_x=0.5)
        st.plotly_chart(fig5)


        state_delivery = (
        final_df.groupby('customer_state')['delivery_to_customer_days']
        .mean()
        .sort_values()
        .reset_index()
    )

        fig6 = px.bar(
            state_delivery,
            x='customer_state',
            y='delivery_to_customer_days',
            text_auto='.1f', 
            title='Average Delivery Time by Customer State',
            labels={'customer_state': 'Customer State', 'delivery_to_customer_days': 'Avg Delivery Days'},
            color='delivery_to_customer_days',
            color_continuous_scale='Reds',
            template='plotly_white'
        )

        fig6.update_layout(
            title_x=0.5,
            xaxis_title='State Code',
            yaxis_title='Average Days to Deliver'
        )
        st.plotly_chart(fig6)

    with col3:
        review_counts = final_df['review_score'].value_counts().sort_index().reset_index()

        fig7 = px.bar(
            review_counts,
            x='review_score',
            y='count',
            text_auto='.2s',
            title='Overall Customer Review Score Distribution',
            labels={'review_score': 'Review Score (Stars)', 'count': 'Number of Reviews'},
            color='review_score',
            color_discrete_map={
                1:'#c0392b',
                2:'#e67e22',
                3:'#f1c40f',
                4:'#2ecc71',
                5:'#27ae60'
            },
            template='plotly_white'
        )


        fig7.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )
        st.plotly_chart(fig7)


        review_delivery = (
        final_df.groupby('review_score')['delivery_to_customer_days']
        .mean()
        .reset_index()
    )

        fig8 = px.bar(
            review_delivery,
            x='review_score',
            y='delivery_to_customer_days',
            text_auto='.1f',
            title='Average Delivery Time vs Customer Review Score',
            labels={'review_score': 'Review Score (Stars)', 'delivery_to_customer_days': 'Avg Days to Deliver'},
            color='delivery_to_customer_days',
            color_continuous_scale='Reds_r', 
            template='plotly_white'
        )

        fig8.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )
        st.plotly_chart(fig8)


        review_revenue = (
        final_df.groupby('review_score')['price']
        .sum()
        .reset_index()
    )

        fig9 = px.bar(
            review_revenue,
            x='review_score',
            y='price',
            text_auto='.3s', 
            title='Total Revenue by Review Score',
            labels={'review_score': 'Review Score (Stars)', 'price': 'Total Revenue'},
            color='price',
            color_continuous_scale='Greens', 
            template='plotly_white'
        )

        fig9.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )
        st.plotly_chart(fig9)


        state_revenue = final_df.groupby('customer_state')['price'].sum().reset_index().sort_values(by='price',ascending=False)

        top_states = state_revenue.iloc[:7].copy()

        other_states = state_revenue.iloc[7:].copy()

        others_row = pd.DataFrame({
            'customer_state':'Others',
            'price':[other_states['price'].sum()]
        })

        plot_data = pd.concat([top_states, others_row])

        fig10 = px.pie(
            plot_data,
            names='customer_state',
            values='price',
            title='Total Revenue Share by Customer State', 
            hole=0.4, 
            color_discrete_sequence=px.colors.qualitative.Prism 
        )

        fig10.update_traces(
            textposition='inside', 
            textinfo='percent+label', 
            hovertemplate = "State: %{label}<br>Total Revenue: R$ %{value:,.2f}<br>Share: %{percent}" 
        )

        fig10.update_layout(
            legend_title_text='States',
            title_x=0.5, 
            font=dict(size=14) 
        )
        st.plotly_chart(fig10)


        review_early = final_df.groupby('review_score')['delay_vs_estimated_days'].mean().reset_index()
        review_early['days_early'] = review_early['delay_vs_estimated_days'] * -1

        fig11 = px.bar(
            review_early,
            x='review_score',
            y='days_early',
            text_auto='.1f',
            title='How Delivering Early Affects Review Scores',
            labels={'days_early': 'Average Days Delivered Early', 'review_score': 'Customer Rating (Stars)'},
            color='days_early',
            color_continuous_scale='Greens',
            template='plotly_white'
        )

        fig11.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=True 
        )
        st.plotly_chart(fig11)


        fig_box = px.box(
            final_df, 
            x="review_score", 
            y="delay_vs_estimated_days",
            color="review_score",
            title="Delivery Delay Distribution per Review Score",
            labels={
                "review_score": "Review Score (Stars)",
                "delay_vs_estimated_days": "Days (Delay > 0 / Early < 0)"
            },
            category_orders={"review_score": [1, 2, 3, 4, 5]},
            color_discrete_sequence=px.colors.qualitative.Vivid
        )

        # تحسين المحور الرأسي عشان الرسمة تكون أوضح
        fig_box.update_layout(yaxis_range=[-30, 60], title_x=0.5) 

        st.plotly_chart(fig_box, use_container_width=True)

with tab_sales:
    st.header("Sales Performance Analysis")
    col1, col2 = st.columns(2)

    with col1:
        # نمو الطلبات الشهري (Fig 2 في كودك)
        monthly_orders = final_df.groupby('order_month')['order_id'].nunique().reset_index()

        fig2 = px.area(
            monthly_orders,
            x='order_month',
            y='order_id',
            title='Monthly Orders Growth Trend (2016 - 2018)',
            markers=True,
            template='plotly_white',
            labels={'order_month': 'Month', 'order_id': 'Number of Orders'}
        )

        fig2.update_traces(
            line_color='#3498db',
            marker=dict(size=8, color='#2c3e50'),
            fill='tozeroy'
        )

        fig2.update_layout(
            title_x=0.5,
            hovermode='x unified'
        )

        fig2.add_annotation(
            x='2017-11-01',
            y=7500,
            text='Rapid growth phase',
            showarrow=True,
            arrowhead=2
        )
        st.plotly_chart(fig2, use_container_width=True, key="sales_monthly_orders")
        st.info("""
        **Insight:** Orders grew strongly from late 2016 and peaked in November 2017, likely due to seasonal campaigns like Black Friday. In 2018, demand stabilized at a high level, indicating the business reached a mature and steady growth phase.
        """)

    with col2:
        # الأرباح الشهرية (Fig 3 في كودك)
        monthly_revenue = final_df.groupby('order_month')['price'].sum().reset_index()
        monthly_revenue = monthly_revenue[monthly_revenue['price'] > 0]

        fig3 = px.area(
            monthly_revenue,
            x='order_month',
            y='price',
            title='Analysis of monthly revenue trends (2016 - 2018)',
            markers=True,
            labels={'order_month': 'month', 'price': 'Total revenue'},
            template='plotly_white'
        )

        fig3.update_traces(line_color='#27ae60') 
        fig3.update_layout(
            title_x=0.5,
            yaxis_tickformat='.2s', 
            hovermode='x unified'
        )

        fig3.add_annotation(
            x=monthly_revenue.loc[monthly_revenue['price'].idxmax(), 'order_month'],
            y=monthly_revenue['price'].max(),
            text="Peak Revenue",
            showarrow=True,
            arrowhead=2
        )

        fig3.update_xaxes(tickangle=45)
        st.plotly_chart(fig3, use_container_width=True, key="sales_monthly_revenue")
        st.info("""
            **Insight:** Revenue grows steadily through 2017 and peaks sharply in November, showing strong alignment between sales volume and total revenue, with the late-2018 drop caused by incomplete data rather than real decline.

        """)

# الفئات الأكثر مبيعاً (Fig 4 في كودك)
    top_categories = (
    final_df.groupby('product_category_name')['price']
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

    fig4 = px.bar(
        top_categories,
        x='product_category_name',
        y='price',
        title='Top 10 Product Categories by Revenue',
        text_auto='.3s',
        labels={'product_category_name': 'Product Category', 'price': 'Total Revenue'},
        color='price',
        color_continuous_scale='Viridis',
        template='plotly_white'
    )

    fig4.update_layout(
        title_x=0.5,
        xaxis_tickangle=-45 
    )

    st.plotly_chart(fig4, use_container_width=True, key="sales_top_categories")
    st.info("""
    **Insight:**Health & Beauty and Watches & Gifts are the strongest revenue drivers, showing high customer demand and strong buying power.
            """)

# --- التبويب الثاني: اللوجستيات والتوصيل ---
with tab_logistics:
    st.header("Shipping & Delivery Logistics")

    # توزيع التأخير (Fig 5 في كودك)
    filtered_df = final_df[
    final_df['delay_vs_estimated_days'].between(-60, 60)
    ]

    fig5 = px.histogram(
        filtered_df,    
        x='delay_vs_estimated_days',
        nbins=60,
        title='Delivery Delay vs Estimated Date Distribution',
        template='plotly_white',
        opacity=0.8
    )

    fig5.add_vline(x=0, line_dash="dash", line_color="red",
                annotation_text="Promised Date")

    fig5.update_layout(title_x=0.5)
    st.plotly_chart(fig5, use_container_width=True, key="logistics_delay_hist")
    st.info("""
    **Insight:** Most orders are delivered earlier than promised, but even a small number of late deliveries can strongly affect customer satisfaction and should be closely monitored.
            """)

    # التوصيل حسب الولاية (Fig 6 في كودك)
    state_delivery = (
    final_df.groupby('customer_state')['delivery_to_customer_days']
    .mean()
    .sort_values()
    .reset_index()
    )

    fig6 = px.bar(
        state_delivery,
        x='customer_state',
        y='delivery_to_customer_days',
        text_auto='.1f', 
        title='Average Delivery Time by Customer State',
        labels={'customer_state': 'Customer State', 'delivery_to_customer_days': 'Avg Delivery Days'},
        color='delivery_to_customer_days',
        color_continuous_scale='Reds',
        template='plotly_white'
    )

    fig6.update_layout(
        title_x=0.5,
        xaxis_title='State Code',
        yaxis_title='Average Days to Deliver'
    )

    st.plotly_chart(fig6, use_container_width=True, key="logistics_state_delivery")
    st.info("""
    **Insight:** Delivery speed varies strongly by state, with regions closer to main hubs (like SP) receiving orders much faster than remote states, highlighting a clear geographic logistics gap.""")

# --- التبويب الثالث: رضا العملاء والتقييمات ---
with tab_reviews:
    st.header("Customer Feedback & Experience")
    c1, c2 = st.columns(2)

    with c1:
        # توزيع التقييمات (Fig 7)
        review_counts = final_df['review_score'].value_counts().sort_index().reset_index()

        fig7 = px.bar(
            review_counts,
            x='review_score',
            y='count',
            text_auto='.2s',
            title='Overall Customer Review Score Distribution',
            labels={'review_score': 'Review Score (Stars)', 'count': 'Number of Reviews'},
            color='review_score',
            color_discrete_map={
                1:'#c0392b',
                2:'#e67e22',
                3:'#f1c40f',
                4:'#2ecc71',
                5:'#27ae60'
            },
            template='plotly_white'
        )


        fig7.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )
        st.plotly_chart(fig7, use_container_width=True, key="reviews_dist")
        st.info("""
    **Insight:** Most customers are highly satisfied, with 5-star reviews clearly dominating the dataset.

    Negative feedback is concentrated at 1 star, which suggests that when issues happen, they strongly impact customer experience.""")

        review_revenue = (
        final_df.groupby('review_score')['price']
        .sum()
        .reset_index()
    )

        fig9 = px.bar(
            review_revenue,
            x='review_score',
            y='price',
            text_auto='.3s', 
            title='Total Revenue by Review Score',
            labels={'review_score': 'Review Score (Stars)', 'price': 'Total Revenue'},
            color='price',
            color_continuous_scale='Greens', 
            template='plotly_white'
        )

        fig9.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )

        st.plotly_chart(fig9,use_container_width=True, key="reviews_dist2")
        st.info("""
    **Insight:** “Most of the company’s revenue comes from 5-star customers, which clearly shows that customer satisfaction directly drives business revenue.”""")
    with c2:
        # علاقة وقت التوصيل بالتقييم (Fig 8)
        review_delivery = (
        final_df.groupby('review_score')['delivery_to_customer_days']
        .mean()
        .reset_index()
        )

        fig8 = px.bar(
            review_delivery,
            x='review_score',
            y='delivery_to_customer_days',
            text_auto='.1f',
            title='Average Delivery Time vs Customer Review Score',
            labels={'review_score': 'Review Score (Stars)', 'delivery_to_customer_days': 'Avg Days to Deliver'},
            color='delivery_to_customer_days',
            color_continuous_scale='Reds_r', 
            template='plotly_white'
        )

        fig8.update_layout(
            title_x=0.5,
            xaxis_tickmode='linear',
            coloraxis_showscale=False
        )
        st.plotly_chart(fig8, use_container_width=True, key="reviews_delivery_time")
        st.info("""
    **Insight:** Faster delivery clearly leads to higher customer ratings, while long delivery times drive low reviews.""")


        customer_counts = final_df.groupby('customer_unique_id')['order_id'].nunique().reset_index()
        customer_counts.columns = ['customer_unique_id', 'order_count']

        customer_counts['customer_type'] = customer_counts['order_count'].apply(
            lambda x: 'Repeat Customer' if x > 1 else 'One-time Customer'
        )

        loyalty_summary = customer_counts['customer_type'].value_counts().reset_index()
        loyalty_summary.columns = ['Type', 'Count']
        loyalty_summary['Percentage'] = (loyalty_summary['Count'] / loyalty_summary['Count'].sum()) * 100


        fig_loyalty = px.pie(
            loyalty_summary, 
            values='Count', 
            names='Type',
            title='Customer Loyalty: One-time vs. Repeat Buyers',
            hole=0.5,
            color_discrete_sequence=['#636EFA', '#EF553B'], 
            hover_data=['Percentage']
        )

        fig_loyalty.update_traces(textinfo='percent+label')
        st.plotly_chart(fig_loyalty,use_container_width=True)
        st.info("""
        **Insight:** The business relies heavily on new customers, with very few users making repeat purchases, which highlights a clear opportunity to improve customer retention and loyalty.
        """)

    st.subheader("Deep Dive: How Delivery Delay Impacts Ratings")

    fig_box = px.box(
        final_df, 
        x="review_score", 
        y="delay_vs_estimated_days",
        color="review_score",
        title="Delivery Delay Distribution per Review Score",
        labels={
            "review_score": "Review Score (Stars)",
            "delay_vs_estimated_days": "Days (Delay > 0 / Early < 0)"
        },
        category_orders={"review_score": [1, 2, 3, 4, 5]},
        color_discrete_sequence=px.colors.qualitative.Vivid
    )

    # تحسين المحور الرأسي عشان الرسمة تكون أوضح
    fig_box.update_layout(yaxis_range=[-30, 60], title_x=0.5) 

    st.plotly_chart(fig_box, use_container_width=True, key='review_box')

    st.info("""
    **Insight:** Most 5-star reviews have a negative delay (delivered early). 
    As the delay increases (moves above 0), the density of 1-star reviews significantly increases.
    """)
# --- التبويب الرابع: التحليل الجغرافي ---
with tab_geo:
    st.header("Geographic Revenue Distribution")

    # نصيب الولايات من الأرباح (Fig 10)
    state_revenue = final_df.groupby('customer_state')['price'].sum().reset_index().sort_values(by='price',ascending=False)

    top_states = state_revenue.iloc[:7].copy()

    other_states = state_revenue.iloc[7:].copy()

    others_row = pd.DataFrame({
        'customer_state':'Others',
        'price':[other_states['price'].sum()]
    })

    plot_data = pd.concat([top_states, others_row])

    fig10 = px.pie(
        plot_data,
        names='customer_state',
        values='price',
        title='Total Revenue Share by Customer State', 
        hole=0.4, 
        color_discrete_sequence=px.colors.qualitative.Prism 
    )

    fig10.update_traces(
        textposition='inside', 
        textinfo='percent+label', 
        hovertemplate = "State: %{label}<br>Total Revenue: R$ %{value:,.2f}<br>Share: %{percent}" 
    )

    fig10.update_layout(
        legend_title_text='States',
        title_x=0.5, 
        font=dict(size=14) 
    )
    st.plotly_chart(fig10, use_container_width=True, key="geo_revenue_share")
    st.info("""
**Insight:** Insight: Most of the platform’s revenue comes from São Paulo, while the majority of other states contribute relatively small shares.
            """)
