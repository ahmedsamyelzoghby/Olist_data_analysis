# 🛍️ Olist E-commerce Dashboard

## 📌 Project Overview
This project is an **Interactive Dashboard** made with **Python** and **Streamlit**. It analyzes the **Olist Store** (a large online shop in Brazil). The dashboard helps us understand sales trends, shipping speed, and how happy the customers are.

## 📊 Business Key Results (KPIs)
The dashboard shows four main numbers to see how the business is doing:
- **Total Orders:** The number of all orders made.
- **Total Revenue:** The total money earned in (R$).
- **Avg. Review Score:** The average customer rating (out of 5 stars).
- **Unique Customers:** The number of people who shopped with us.

## 🚀 What is inside the Dashboard?
The dashboard is divided into easy parts (Tabs):

1. **💰 Sales & Trends:**
   * Shows how sales grew from 2016 to 2018.
   * Finds the best selling products like *Health & Beauty* and *Watches*.
   * Shows that November 2017 was the busiest month (Black Friday).

2. **🚚 Shipping & Delivery:**
   * Checks if orders arrive on time or late.
   * Shows delivery speed in different cities in Brazil.

3. **⭐ Customer Satisfaction:**
   * Shows that fast delivery makes customers give 5 stars.
   * Analyzes customer loyalty (most customers shop only one time).

4. **🌎 Sales by States:**
   * Shows which states in Brazil make the most money (like Sao Paulo).

## 💡 Important Discoveries
* **Shipping Matters:** Fast delivery is the main reason customers give a 5-star rating.
* **Top Market:** Sao Paulo (SP) is the biggest city for sales.
* **Customer Loyalty:** Most shoppers buy only once, so we need a plan to keep them coming back.

## 🛠️ Tools Used
- **Dashboard:** Streamlit.
- **Charts:** Plotly Express.
- **Data:** Pandas.

## 💻 How to Run the Project
1. **Download the Project:** Save all folders and files on your computer.
2. **Organize Folders:** Make sure your folders look like this:
    ```text
    ├── Home_Page_Dashboard.py
    ├── pages/
    │   └── Visualizations_Page.py
    ├── clean data/
    │   └── final_df
    └── README.md
    ```
3. **Install Tools:**
   ```bash
   pip install pandas streamlit plotly
4.  **Start the App:** Type this command to open the dashboard:
    ```
    streamlit run Home_Page_Dashboard.py
## 📁 Project Structure
- `Home_Page_Dashboard.py`: The main page with the summary.
- `Visualizations_Page.py`: The page with all the charts and filters.
- `clean data/final_df.csv`: The folder that has the clean data files.